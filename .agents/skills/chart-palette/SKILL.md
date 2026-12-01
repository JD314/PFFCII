---
name: chart-palette
description: Usar siempre que se creen gráficas, dashboards o páginas web con visualizaciones de datos. Define la paleta de 3 colores, neutros y reglas de accesibilidad que deben aplicarse.
---

# Paleta
Variables CSS (definirlas en `:root` y redefinirlas en modo oscuro):

```css
:root {
  --c1: #4C78A8; --c2: #E5A04B; --c3: #2F7F79;
  --bg: #FAFAF8; --text: #2B2F36; --grid: #E6E8EB;
}
@media (prefers-color-scheme: dark) {
  :root {
    --c1: #7FA3CC; --c2: #EDB872; --c3: #5DB3AC;
    --bg: #1B1E23; --text: #E4E6EA; --grid: #343941;
  }
}
```

# Reglas
- Usar solo `--c1`, `--c2`, `--c3` para series de datos, en ese orden.
- Con más de 3 series: variar opacidad o patrón, nunca agregar colores nuevos.
- Nunca usar negro puro (`#000000`) ni blanco puro (`#FFFFFF`); usar `--text` y `--bg`.
- Cuadrícula sutil con `--grid`, líneas finas (`1px`), estilo discontinuo (`--`) y `alpha=0.7`.
- No depender solo del color: añadir etiquetas directas o leyenda con marcadores.
- Texto sobre fondo con contraste mínimo 4.5:1.

# Aplicación en Python (Matplotlib / Seaborn / Plotly)
Cuando se generen gráficas en Python, definir las constantes equivalentes de la paleta al inicio del script o notebook y aplicarlas mediante `rcParams` / `layout`:

```python
C1 = "#4C78A8"
C2 = "#E5A04B"
C3 = "#2F7F79"
BG = "#FAFAF8"
TEXT = "#2B2F36"
GRID = "#E6E8EB"
```

- Fondo de figura y ejes: `BG`.
- Textos, títulos, ejes y bordes: `TEXT`.
- Cuadrícula: `color=GRID`, `linestyle="--"`, `linewidth=1.0`, `alpha=0.7`.

# Checklist antes de entregar
- [ ] Solo se usan los 3 colores y los neutros definidos
- [ ] Funciona en modo claro y oscuro
- [ ] Series distinguibles sin color (etiquetas/marcadores)
- [ ] Colores definidos como variables CSS, no hardcodeados
- [ ] Cuadrícula con estilo `--` y `alpha=0.7` donde aplique
