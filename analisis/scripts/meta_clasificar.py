"""Clasificación preliminar de campañas Meta por reglas de nombre -> diccionario-campanas.csv.
Las reglas son un borrador: las campañas en 'revisar' requieren validación del Digital Acquisition Lead."""
import re, sys, os, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); from meta_load import load

EXCLUIR = [  # (regex, motivo)
    (r'evento', 'Evento'),
    (r'(^|-)pd(-|$)|people-?day', 'People Day'),
    (r'estudio|research|radiografia', 'Research'),
    (r'quiz', 'Quiz'),
    (r'research', 'Research'),
]
REVISAR = [
    (r'webinar', 'Webinar: ¿evento o captación de Leads?'),
    (r'encuesta', 'Encuesta: ¿Research/Quiz o captación?'),
    (r'marcaempleadora|sorteo|fiestaspatrias|building-happiness|workinprogress|comunidad|buktalks|dia-de-los-rrhh|buktaminas',
     'Nombre no indica claramente adquisición'),
]
PRODUCTO = [(r'remuneraciones|planilla|nomina|quintacategoria|utilidades|grati|cts', 'Nómina'),
            (r'asistencia', 'Asistencia'), (r'firmaelectronica|firma', 'Firma Digital'),
            (r'evaluacion-de-desempeno|onboarding|reconocimiento|talento', 'Talento / Gestión de Personas (validar)'),
            (r'software|plataforma|demo', 'Plataforma integral'), (r'duo-perfecto', 'Dúo Perfecto (validar productos)')]

def objetivo(n):
    if 'video-demo' in n: return 'Video Demo'
    if '-mql-' in n or '-conversiones-' in n: return 'Conversión'
    if '-recursos-' in n: return 'Recursos'
    if '-leads-' in n or '-contactos-' in n: return 'Leads'
    if 'trafico' in n or 'alcance' in n: return 'Tráfico / Awareness'
    return 'Sin determinar'

def clasificar(n):
    l = n.lower()
    for rx, m in EXCLUIR:
        if re.search(rx, l): return 'No', m
    for rx, m in REVISAR:
        if re.search(rx, l): return 'Revisar', m
    return 'Sí', ''

def producto(n):
    l = n.lower()
    for rx, p in PRODUCTO:
        if re.search(rx, l): return p
    return 'Sin determinar'

if __name__ == '__main__':
    df = load()
    c = df.groupby('campana').agg(inversion=('inversion','sum'), desde=('fecha','min'), hasta=('fecha','max')).reset_index()
    rows = []
    for _, r in c.iterrows():
        inc, mot = clasificar(r.campana)
        rows.append(dict(plataforma='Meta Ads', nombre_campana=r.campana, variantes_historicas='', objetivo=objetivo(r.campana.lower()),
            producto=producto(r.campana), tipo_busqueda='', formato='(a nivel anuncio)',
            estrategia='Always On' if re.search(r'-aon-|-ao$|-ao-', r.campana.lower()) else ('Temporal' if 'temporal' in r.campana.lower() else ''),
            incluir_performance=inc, motivo_exclusion=mot,
            notas=f"inversion={r.inversion:.2f}; {r.desde.date()} a {r.hasta.date()}"))
    out = pd.DataFrame(rows).sort_values(['incluir_performance','nombre_campana'])
    p = os.path.join(os.path.dirname(__file__), '..', '..', '01-metodologia', 'diccionario-campanas.csv')
    out.to_csv(p, index=False)
    c = c.merge(out[['nombre_campana','incluir_performance','motivo_exclusion']], left_on='campana', right_on='nombre_campana')
    print(c.groupby('incluir_performance').inversion.agg(['sum','count']).round(0))
    for k in ['No','Revisar']:
        print(f'\n== {k}'); print(c[c.incluir_performance==k].sort_values('inversion',ascending=False)[['campana','inversion','motivo_exclusion']].round(0).to_string(index=False))
