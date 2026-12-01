# Bitácora 01B — Mi Hoja de Campo y su Comparación con los Datos Reales

Antes de abrir el archivo del INS, diseñé la hoja de campo que yo llevaría en la tabla de notas durante las cuatro noches de captura. Mi objetivo era anotar lo necesario para responder la pregunta del equipo sin volver el trabajo inmanejable a la medianoche.

---

## 1. La hoja de campo que diseñé

### Datos de la casa y la noche (se llena una vez por vivienda-noche)
- **Identificación:** código de campaña, fecha (`AAAA-MM-DD`), municipio, localidad y código único de vivienda.
- **Ubicación:** latitud y longitud por GPS.
- **Equipo y tiempo real:** número de colectores, código de quien está adentro y quien está afuera, hora de inicio, hora de cierre y minutos perdidos si tocó pausar por aguacero.
- **Entorno y protección:** si la vivienda tiene mosquiteros (MILD), rociado reciente (RRI) o ninguno; lluvia esa noche y en la semana previa; viento; cercanía a charcas o al río; presencia de animales domésticos afuera.

### Registro hora a hora (aspirador bucal con cebo humano protegido)
| Hora | Colector adentro | Capturas adentro (anotar `0` si no cae nada) | Código de vial | Colector afuera | Capturas afuera (anotar `0` si no cae nada) | Código de vial | Notas (lluvia, rotación, daño) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `17:00–18:00` | | | | | | | |
| `18:00–19:00` | | | | | | | |
| `...` | | | | | | | |
| `04:00–05:00` | | | | | | | |

### Cierre al amanecer y laboratorio
- Total de viales usados (meta: máximo 1–2 mosquitos por vial para no dañar alas ni escamas), estado de la sílica gel, conteo final por especie identificada y horas reales de microscopio.

---

## 2. Qué vi cuando comparé mi hoja con el estudio real (`occurrence.txt` y `eml.xml`)

### Cosas valiosas que registró el INS y yo no había pensado
1. **Notas de auditoría geográfica (`georeferenceRemarks`):** cuando unas coordenadas no coincidían con el municipio (`92` registros en Guapi), en vez de dejar el error oculto, las anularon y dejaron anotado el motivo.
2. **Estándar Darwin Core y notas taxonómicas (`taxonRemarks`):** dejaron claro que los registros de *An. neivai* corresponden al complejo *An. neivai s.s.*, además de permisos, institución y responsables de identificación.
3. **Códigos jerárquicos de vivienda (`parentEventID`) y evento (`eventID`):** gracias a eso pude seguir la misma casa durante más de dos años y comprobar que el «efecto vivienda» es real y persistente.
4. **Jornadas de noche completa (`12` a `14` horas) rotando a los dos colectores cada hora:** inicialmente yo solo había pensado en `6` horas, pero en campo trabajaron desde las `17:00` hasta las `05:00` (o `07:00` en línea base).

### Cosas que eché de menos en los datos publicados
1. **Separación por hora y entre adentro/afuera:** aunque `eml.xml` cuenta que en campo separaron frascos por hora y por intra/peridomicilio, el archivo publicado suma todo en un solo total por evento y especie. Por eso no pude validar mis curvas horarias ni la proporción adentro vs. afuera.
2. **Ceros explícitos:** cuando una especie no cayó en una campaña, simplemente no existe fila (`1,135` ceros ocultos), y tampoco queda anotado por qué no hubo capturas en junio.
3. **Intervenciones de la vivienda (`MILD` vs. `RRI`):** el estudio se hizo para comparar mosquiteros contra rociado, pero esa etiqueta no está publicada en `occurrence.txt`.
4. **Clima local real:** no hay registros de lluvia diaria, marea, humedad ni temperatura nocturna, y la elevación es solo un número fijo por municipio (`4 m` o `7 m`).
5. **Validación de fechas al ingresar los datos:** aparecieron `15` eventos con fechas invertidas o rangos de dos meses que dejaron vacíos `eventDate`, `year` y `month`.
