# Inventario de datos

Registrar cada archivo al cargarlo. Estado: Pendiente / Validado / Con observaciones.

| Archivo | Carpeta | Fuente | Periodo | Granularidad | Moneda | Parcial/Final | Filtros aplicados | Estado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| meta_Ene-Mar_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-01-01 a 2025-03-31 | Diaria × campaña × conjunto × anuncio | USD | Final | Ninguno visible | Validado | 892 filas, $32,215.80 |
| meta_Abr-Jun_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-04-01 a 2025-06-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,330 filas, $53,637.97 |
| meta_Jul-Set_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-07-01 a 2025-09-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,426 filas, $67,853.00 |
| meta_Oct-Dic_25.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2025-10-01 a 2025-12-31 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,815 filas, $99,886.39 |
| meta_Ene-Mar_26.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-01-01 a 2026-03-31 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 1,723 filas, $134,377.09 |
| meta_Abr-Jun_26.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-04-01 a 2026-06-30 | Diaria × anuncio | USD | Final | Ninguno visible | Con observaciones | 2,474 filas, $131,972.51. Sin filas el 2026-06-21 |
| meta_Jul-Set_26.xlsx | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-07-01 a 2026-09-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 3,395 filas, $123,657.16. Nueva nomenclatura `pe-performance-<objetivo>-...` |
| meta_Oct-Nov_26.xlsx (no versionado) | 02-data-paid-hubspot/meta-ads | Meta Ads | 2026-10-01 a 2026-11-30 | Diaria × anuncio | USD | Final | Ninguno visible | Validado | 2,363 filas, $84,853.42 |
| gads_conversion-actions.csv (no versionado) | 02-data-paid-hubspot/google-ads | Google Ads | 2025-01-01 a 2026-12-01 | Diaria × campaña | USD | Final (1-dic parcial) | Solo 5 campañas Search | Con observaciones | $521,444. Sin clics (solo CTR). Faltan campañas pausadas/eliminadas: ago–nov 2026 cubre $141.4K vs $157.6K de la cuenta (-10%). Faltan 3 días |
| gads_search-terms.csv (no versionado) | 02-data-paid-hubspot/google-ads | Google Ads | ago–nov 2026 | Mensual × término × keyword | USD | Final | — | Validado | 74,972 filas incl. filas Total. Términos = $80.2K (51% del gasto; el resto es "Other search terms") |
| gads_landing-pages.csv (no versionado) | 02-data-paid-hubspot/google-ads | Google Ads | ago–nov 2026 | Diaria × acción de conversión × landing | USD | Final | — | Con observaciones | Costo no segmentable por acción (0 en filas). 13 acciones de conversión |
| hs_leads_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Entrada a Lead 2025-01-02 a 2026-12-01 | Contacto | — | Corte 2026-12-01 | Leads PE | Validado | 28,089 contactos únicos; Lead FIT Sí = 10,646 |
| hs_mels_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Entrada a MEL 2025-01-02 a 2026-12-01 | Contacto | — | Corte 2026-12-01 | MELs PE | Validado | 11,676 contactos. Estrategia MOFU nunca True a nivel contacto |
| hs_mqls_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Entrada a MQL 2025-01-02 a 2026-12-01 | Contacto | — | Corte 2026-12-01 | MQLs PE | Validado | 7,685 contactos. Etapa de Seguimiento incluye No califica (34.3%) |
| hs_opps-inbound_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Primera reunión realizada 2025-01-02 a 2026-11-30 | Negocio Sales | Por confirmar | Corte 2026-12-01 | Equipo de origen = Marketing - Inbound | Validado | 3,588 OPPs; Estrategia MOFU True = 803; 807 cerradas |
| hs_pipeline-mofu_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Creación 2025-01-02 a 2026-12-01 | Negocio MEL (pipeline PE - MOFU SDR) | — | Corte 2026-12-01 | Pipeline MOFU PE | Validado | 10,116 negocios únicos. 5 etapas. Sin propiedad Estrategia MOFU |
| hs_negocios-mel-calificados_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Paso a calificado 2025-01-08 a 2026-11-30 | Negocio MEL calificado | — | Corte 2026-12-01 | Etapa = Calificado (PE - MOFU SDR) | Validado | 857 negocios; 846 están en el pipeline (11 creados antes de 2025) |
| hs_clientes-cerrados_2026-12-01.xlsx | 02-data-paid-hubspot/hubspot (no versionado) | HubSpot | Cierre 2025-01-07 a 2026-11-30 | Negocio de venta cerrado | Por confirmar | Corte 2026-12-01 | Etapa = Cerrado (PE Buk - Sales) | Con observaciones | 869 cierres. Moneda y tipo de valor (MRR?) por confirmar. Sin vínculo por ID con negocios MEL |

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

## Notas de validación — tanda 2

- Meta Ads ahora cubre ene-2025 a set-2026 completo (salvo 2026-06-21). Falta oct–nov 2026.
- Desde jul-2026 Meta usa nomenclatura nueva; las campañas `pe-performance-eventos-evento-webinar-*` sugieren que los webinars se tratan como eventos (pendiente de confirmar).
- HubSpot: los archivos no se versionan porque el repositorio es público (.gitignore).
- Los cierres no comparten Record ID con el pipeline MOFU: son negocios del pipeline de Sales. Para vincular MEL → OPP → cierre se necesita el reporte de oportunidades o una propiedad de asociación.
- Ningún reporte trae la propiedad `Estrategia MOFU`.

## Notas de validación — tanda 3

- OPP fechada por `Fecha Primera Reunion Realizada` (hipótesis: es la definición oficial de OPP; por confirmar).
- 807 de los 869 cierres están en el reporte de OPPs Inbound (mismo Record ID). Los 62 restantes no tienen equipo de origen Marketing - Inbound.
- `Estrategia MOFU` existe en OPPs (negocio). En MELs (contacto) viene vacía o False: usar la de negocio.
- Canonical Channel / Campaign ID solo cubren parte del periodo (muchos vacíos): no sirven solos para atribución histórica.
- Meta Ads queda completo ene-2025 a nov-2026 (salvo 2026-06-21).

## Notas de validación — tanda 4 (Google Ads)

- El reporte de campañas incluye solo 5 campañas con nombre actual. HubSpot muestra MQLs/OPPs de campañas que no están (sistemasdeplanillas-broad, firmaelectronica-broad, softwarerrhh-phrase, evaluaciondesempeno-broad, planillas-phrase-2, nomina-phrase-1/2, people-analytics). Falta export con campañas pausadas y eliminadas.
- Campañas renombradas jul–ago 2026 (equivalencia por fechas de inicio, por confirmar): controlasistencia-broad → asistencia-broad-ao; search-aon-brand-exact → brand-exact-ao; softwarerrhh-phrase-2 → software-integral-phrase-2-ao; admin-broad → admin-broad-ao.
- Conversiones de Google mezclan acciones GA4 y offline de HubSpot: no se usan como MQLs.
