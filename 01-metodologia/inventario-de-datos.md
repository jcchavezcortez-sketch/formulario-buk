# Inventario de datos

Registrar cada archivo al cargarlo. Estado: Pendiente / Validado / Con observaciones.

| Archivo | Carpeta | Fuente | Periodo | Granularidad | Moneda | Parcial/Final | Filtros aplicados | Estado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| meta_Ene-Mar_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-01-01 a 2025-03-31 | Diaria × campaña × conjunto × anuncio | USD | Final | Ninguno visible | Validado | 892 filas, $32,215.80 |
| meta_Abr-Jun_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-04-01 a 2025-06-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,330 filas, $53,637.97 |
| meta_Jul-Set_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-07-01 a 2025-09-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,426 filas, $67,853.00 |
| meta_Ene-Mar_26.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-01-01 a 2026-03-31 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,723 filas, $134,377.09 |
| meta_Abr-Jun_26.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-04-01 a 2026-06-30 | Diaria × anuncio | USD | Final | Ninguno visible | Con observaciones | 2,474 filas, $131,972.51. Sin filas el 2026-06-21 |

## Archivos prioritarios pendientes

| Archivo | Prioridad | Carpeta destino | Para qué sirve |
|---|---|---|---|
| Export histórico Meta Ads 2025–2026 | Alta | 02-data-paid-hubspot/meta-ads | Inversión, campañas y creativos |
| Export histórico Google Ads | Alta | 02-data-paid-hubspot/google-ads | Inversión y resultados |
| Reportes de keywords Google Ads | Alta | 02-data-paid-hubspot/google-ads | Optimización de búsqueda |
| HubSpot Leads y Lead Fits | Alta | 02-data-paid-hubspot/hubspot | Calidad de adquisición |
| HubSpot MELs | Alta | 02-data-paid-hubspot/hubspot | Generación de demanda |
| Negocios MEL calificados | Alta | 02-data-paid-hubspot/hubspot | Eficiencia MOFU |
| Pipeline MOFU | Alta | 02-data-paid-hubspot/hubspot | Atribución e influencia |
| Histórico de MQLs | Alta | 02-data-paid-hubspot/hubspot | Funnel comercial |
| Histórico de oportunidades | Alta | 02-data-paid-hubspot/hubspot | Generación de negocio |
| Reporte de cierres | Alta | 02-data-paid-hubspot/hubspot | Clientes y rentabilidad |
| Reporte de No Califica | Alta | 02-data-paid-hubspot/hubspot | Calidad comercial |
| Presupuesto 2026 | Alta | 04-presupuestos-objetivos | Ejecución y resultados históricos |
| Proyecciones 2027 | Alta | 04-presupuestos-objetivos | Metas y planificación |
| OKRs digitales | Alta | 04-presupuestos-objetivos | Objetivos estratégicos |
| Google Search Console | Alta | 03-seo-competencia/search-console | Rendimiento orgánico |
| SEMrush Buk y competidores | Media | 03-seo-competencia/semrush | Posicionamiento competitivo |
| Buk Guide PDF | Alta | 05-branding-reportes/guia-marca | Branding de documentos |
| Memos semanales anteriores | Alta | 05-branding-reportes/memos | Estilo de comunicación |
| Reportes de directorio anteriores | Alta | 05-branding-reportes/directorio | Nivel de análisis ejecutivo |

## Notas de validación — Meta Ads (tanda 1)

- Hoja usada: `Raw Data Report` (la `Formatted Report` es la misma data con una columna vacía extra).
- Sin filas de totales ni duplicados exactos. 60 filas comparten nombre de campaña/conjunto/anuncio/día pero son anuncios distintos (ID distinto en el enlace de vista previa): se conservan.
- `Resultados` es la conversión de optimización de Meta y mezcla 11 tipos (registros, clientes potenciales, contactos, visitas, form_submit, etc.). No equivale a MQLs ni Leads de HubSpot y no se suma entre tipos. Vacío = sin resultado reportado, no cero validado.
- CTR disponible: CTR único de enlace (clics únicos en el enlace / impresiones).
- Huecos de cobertura Meta: oct–dic 2025 y jul–nov 2026.
- Clasificación preliminar en `diccionario-campanas.csv`: 70 incluidas, 11 excluidas, 24 por revisar.
