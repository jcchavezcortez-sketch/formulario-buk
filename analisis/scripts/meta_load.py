"""Carga y consolida los exports trimestrales de Meta Ads (hoja 'Raw Data Report')."""
import glob, os, pandas as pd
BASE = os.path.join(os.path.dirname(__file__), '..', '..', '02-data-paid-hubspot', 'meta-ads')

def load():
    frames = []
    for f in sorted(glob.glob(os.path.join(BASE, 'meta_*.xlsx'))):
        df = pd.read_excel(f, sheet_name='Raw Data Report', header=2).iloc[:, 1:]
        df['archivo'] = os.path.basename(f)
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    df = df.rename(columns={'Nombre de la campaña':'campana','Nombre del conjunto de anuncios':'conjunto',
        'Nombre del anuncio':'anuncio','Día':'fecha','Entrega del anuncio':'entrega','Importe gastado (USD)':'inversion',
        'Alcance':'alcance','Impresiones':'impresiones','Clics únicos en el enlace':'clics_unicos_enlace',
        'Tipo de resultado':'tipo_resultado','Resultados':'resultados','Reproducciones de vídeo al 100\xa0%':'video_100',
        'Enlace de vista previa':'preview','Frecuencia':'frecuencia'})
    df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')
    for c in ['inversion','alcance','impresiones','clics_unicos_enlace','resultados','video_100']:
        df[c] = pd.to_numeric(df[c].replace('', pd.NA), errors='coerce')
    return df
