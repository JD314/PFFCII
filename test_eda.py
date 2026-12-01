import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv('dwca-ins_mosquiteros_malaria-v1.0/occurrence.txt', sep='\t', low_memory=False)

# 1. Limpieza
chete = df[df['locality'].fillna('').str.contains('Cheté|Chete', case=False)].copy()

# Imputar row 1307
mask_na = chete['eventDate'].isna()
if mask_na.sum() > 0:
    chete.loc[mask_na, 'eventDate'] = '2023-01-10/2023-01-25'
    chete.loc[mask_na, 'year'] = 2023
    chete.loc[mask_na, 'month'] = 1

chete['noches'] = chete['samplingEffort'].str.extract(r'(\d+)\s+noches?')[0].astype(float)
chete['horas_noche'] = chete['samplingEffort'].str.extract(r'(\d+)\s*h')[0].astype(float)
chete['sitio'] = chete['parentEventID']
chete['campana'] = chete['eventID'].str.extract(r'-(\d+)')[0].astype(int)

# Eventos
events = chete.groupby('eventID', as_index=False).agg(
    campana=('campana', 'first'),
    sitio=('sitio', 'first'),
    eventDate=('eventDate', 'first'),
    year=('year', 'first'),
    month=('month', 'first'),
    noches=('noches', 'first'),
    horas_noche=('horas_noche', 'first'),
    albimanus=('individualCount', lambda x: x[chete.loc[x.index, 'scientificName'] == 'Anopheles albimanus'].sum()),
    neivai=('individualCount', lambda x: x[chete.loc[x.index, 'scientificName'] == 'Anopheles neivai'].sum()),
    apicimacula=('individualCount', lambda x: x[chete.loc[x.index, 'scientificName'] == 'Anopheles apicimacula'].sum()),
    total_mosquitos=('individualCount', 'sum')
)

events['sitio_horas'] = events['noches'] * events['horas_noche']
events['persona_horas'] = events['sitio_horas'] * 2
events['tasa_sitio_noche'] = events['total_mosquitos'] / events['noches']
events['tasa_persona_hora'] = events['total_mosquitos'] / events['persona_horas']

print('Events shape:', events.shape)
print(events.head(5))

# Test Chete1 vs Chete2
c1 = events[events['sitio'] == 'Chete1']['tasa_persona_hora']
c2 = events[events['sitio'] == 'Chete2']['tasa_persona_hora']

stat, pval = stats.mannwhitneyu(c1, c2, alternative='two-sided')
print(f'Mann-Whitney U: stat={stat:.2f}, p-val={pval:.4e}')

# Overdispersion test
mean_c = events['total_mosquitos'].mean()
var_c = events['total_mosquitos'].var()
print(f'Total mosquitos: Mean={mean_c:.2f}, Var={var_c:.2f}, Var/Mean ratio={var_c/mean_c:.2f}')
