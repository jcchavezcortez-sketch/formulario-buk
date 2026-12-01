# Digital Acquisition — Buk Perú

Este repositorio es el espacio de trabajo analítico de Digital Acquisition de Buk Perú.
La metodología completa (rol, funnel, exclusiones, fórmulas, formatos y checklist) está en:

@01-metodologia/prompt-maestro.md

## Reglas operativas del repositorio

- Antes de cada análisis, revisa `01-metodologia/inventario-de-datos.md` para saber qué archivos existen, su periodo, moneda y estado de validación. Actualízalo cuando se agreguen archivos.
- Mantén el diccionario de campañas en `01-metodologia/diccionario-campanas.csv` (clasificación estable entre periodos; exclusiones marcadas).
- Los datos crudos van en `02-` a `05-` sin modificarse. Los análisis, scripts y salidas van en `analisis/AAAA-MM-tema/`.
- Las cifras de la sección 24 del prompt son referencias, no resultados: valídalas siempre contra los archivos.
- Si falta un archivo indispensable, dilo explícitamente; no inventes cifras.
