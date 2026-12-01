"""Carga de reportes HubSpot (no versionados) con las fechas que definen cada etapa."""
import os, pandas as pd
H = os.path.join(os.path.dirname(__file__), '..', '..', '02-data-paid-hubspot', 'hubspot')
CORTE = '2026-12-01'
ARCHIVOS = {  # nombre: (archivo, columna de fecha de la etapa, unidad)
    'leads': ('hs_leads', 'Date entered "Lead (Pipeline de etapa del ciclo de vida)"', 'contacto'),
    'mels': ('hs_mels', 'Date entered "Marketing Engaged Lead (Pipeline de etapa del ciclo de vida)"', 'contacto'),
    'pipeline_mofu': ('hs_pipeline-mofu', 'Fecha de creación', 'negocio MEL'),
    'mel_calificados': ('hs_negocios-mel-calificados', 'Fecha paso Calificado - MEL ', 'negocio MEL'),
    'mqls': ('hs_mqls', 'Date entered "Lead calificado por marketing (Pipeline de etapa del ciclo de vida)"', 'contacto'),
    'opps': ('hs_opps-inbound', 'Fecha Primera Reunion Realizada', 'negocio Sales'),
    'cierres': ('hs_clientes-cerrados', 'Fecha de cierre', 'negocio Sales'),
}
def load(nombre):
    f, col, _ = ARCHIVOS[nombre]
    df = pd.read_excel(os.path.join(H, f'{f}_{CORTE}.xlsx'), dtype={'Record ID': str})
    df['fecha_etapa'] = pd.to_datetime(df[col], errors='coerce')
    df['mes'] = df['fecha_etapa'].dt.to_period('M')
    return df
