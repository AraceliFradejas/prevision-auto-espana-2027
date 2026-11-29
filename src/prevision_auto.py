"""Audito el histórico público y calculo referencias temporales reproducibles.

Uso exclusivamente la biblioteca estándar. No ajusto un modelo final ni evalúo
la reserva de 2026 en esta primera versión.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import subprocess
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LABELS = {
    'gasolina': 'gasolina', 'diesel': 'diesel', 'electrico': 'BEV',
    'electrico e-rev': 'EREV', 'hibrido enchufable gasolina': 'PHEV_gasolina',
    'hibrido enchufable diesel': 'PHEV_diesel', 'glp': 'GLP',
    'gnc/gnl': 'GNC_GNL', 'hibrido gasolina': 'HEV_gasolina',
    'hibrido diesel': 'HEV_diesel', 'hidrogeno': 'hidrogeno', 'total': 'TOTAL',
}
MONTH_NAMES = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()


def month_number(month):
    year, part = map(int, month.split('-'))
    if not 1 <= part <= 12:
        raise ValueError('Mes fuera de rango')
    return year * 12 + part - 1


def month_text(number):
    return f'{number // 12:04d}-{number % 12 + 1:02d}'


def normalize(text):
    return ''.join(c for c in unicodedata.normalize('NFD', ' '.join(text.lower().split()))
                   if unicodedata.category(c) != 'Mn').replace('–', '-').replace('‐', '-')


def pdf_values(record, pdf_root):
    """Contrasto hash, encabezados y columna mensual de cada PDF local."""
    path = pdf_root / f'{record["month"]}.pdf'
    if hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
        raise ValueError(f'Hash diferente: {path.name}')
    text = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(path), '-'],
                          capture_output=True, text=True, check=True).stdout
    pages = text.split('\f')
    page = pages[record['page_pdf'] - 1]
    if 'matriculaciones de turismos por fuente de energia' not in normalize(page):
        raise ValueError(f'Tabla de otro universo: {path.name}')
    month = MONTH_NAMES[int(record['month'][5:]) - 1]
    if not re.search(r'mes:\s*' + month + r'\b', normalize(page)):
        raise ValueError(f'Mes de encabezado incorrecto: {path.name}')
    headers = re.findall(r'^\s*(\d{4})\s+(\d{4})\s+(\d{4})\s+(\d{4})\s*$', page, re.M)
    if not headers or headers[0][0] != record['month'][:4]:
        raise ValueError(f'Año de columna incorrecto: {path.name}')
    found = {}
    for line in page.splitlines():
        match = re.match(r'^\s*(.*?)\s{2,}(\d[\d.]*)\s+.*%', line)
        if match and normalize(match[1]) in LABELS:
            key = LABELS[normalize(match[1])]
            if key in found:
                raise ValueError(f'Fila repetida: {path.name}/{key}')
            found[key] = int(match[2].replace('.', ''))
    expected = dict(record['atomic'], TOTAL=record['reported_total'])
    if found != expected:
        raise ValueError(f'Diferencia con PDF: {path.name}')


def validate_snapshot(snapshot, pdf_root=None):
    records = sorted(snapshot['meses'], key=lambda x: x['month'])
    keys = [record['month'] for record in records]
    if len(keys) != len(set(keys)) or not keys:
        raise ValueError('Meses duplicados o histórico vacío')
    indices = list(map(month_number, keys))
    if indices != list(range(indices[0], indices[-1] + 1)):
        raise ValueError('Faltan meses en el histórico')
    mapping = snapshot['armonizacion']
    atomic_keys = [key for group in mapping.values() for key in group]
    if len(atomic_keys) != len(set(atomic_keys)):
        raise ValueError('La armonización cuenta categorías dos veces')
    rows = []
    for record in records:
        atomic = record['atomic']
        if set(atomic) != set(atomic_keys):
            raise ValueError(f'Categorías incompletas en {record["month"]}')
        if any(type(v) is not int or v < 0 for v in atomic.values()):
            raise ValueError('Recuentos negativos o no enteros')
        if sum(atomic.values()) != record['reported_total']:
            raise ValueError(f'El total no cuadra en {record["month"]}')
        if not record['pdf_url'].startswith('https://anfac.com/'):
            raise ValueError('Fuente ajena a ANFAC')
        if pdf_root:
            pdf_values(record, pdf_root)
        values = {name: sum(atomic[key] for key in parts) for name, parts in mapping.items()}
        for name, value in values.items():
            rows.append({'mes': record['month'], 'propulsion': name, 'matriculaciones': value,
                         'url_fuente': record['pdf_url'], 'pagina_pdf': record['page_pdf'],
                         'sha256_pdf': record['sha256']})
    annual = []
    for year in sorted({m[:4] for m in keys}):
        group = [r for r in records if r['month'].startswith(year)]
        if len(group) == 12:
            total = sum(r['reported_total'] for r in group)
            ytd = group[-1]['reported_ytd_total']
            annual.append({'ano': int(year), 'suma_documentos_mensuales': total,
                           'acumulado_publicado_diciembre': ytd, 'diferencia': total - ytd})
    audit = {'meses': len(records), 'categorias': len(mapping), 'filas': len(rows),
             'inicio': keys[0], 'fin': keys[-1], 'meses_ausentes': 0,
             'duplicados_mes_categoria': 0, 'sumas_mensuales_correctas': len(records),
             'pdf_contrastados_en_esta_ejecucion': len(records) if pdf_root else 0,
             'comparacion_anual': annual,
             'criterio': 'Conservo las diferencias entre versiones mensuales y acumuladas; no reparto residuos para forzar la igualdad.'}
    return rows, audit


def forecast(history, origin, target, method):
    """Solo consulto valores conocidos en el origen, incluso para h > 12."""
    cut = month_number(origin)
    step = month_number(target) - cut
    if step <= 0:
        raise ValueError('El objetivo debe ser posterior al origen')
    if method == 'ingenuo_ultimo_valor':
        ref = cut
    elif method == 'ingenuo_estacional_12':
        ref = month_number(target)
        while ref > cut:
            ref -= 12
    else:
        raise ValueError(f'Método desconocido: {method}')
    return history[month_text(ref)], month_text(ref)


def metrics(rows):
    errors = [r['prediccion'] - r['observado'] for r in rows]
    total = sum(r['observado'] for r in rows)
    return {'n': len(rows), 'MAE': sum(map(abs, errors)) / len(rows),
            'RMSE': math.sqrt(sum(e * e for e in errors) / len(rows)),
            'WAPE': sum(map(abs, errors)) / total if total else None,
            'sesgo_medio': sum(errors) / len(rows)}


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run(snapshot, protocol, output, pdf_root=None):
    rows, audit = validate_snapshot(snapshot, pdf_root)
    if audit['fin'] != protocol['corte_inicial']:
        raise ValueError('El corte del snapshot no coincide con el protocolo; debo actualizar ambos explícitamente')
    output.mkdir(parents=True, exist_ok=True)
    write_csv(ROOT / 'data/processed/matriculaciones_mensuales.csv', rows)
    categories = list(snapshot['armonizacion'])
    histories = {name: {r['mes']: r['matriculaciones'] for r in rows if r['propulsion'] == name}
                 for name in categories}
    histories['TOTAL'] = {r['month']: r['reported_total'] for r in snapshot['meses']}
    development = []
    for fold in protocol['desarrollo']:
        start, end = map(month_number, fold['objetivos'])
        for name, history in histories.items():
            for method in protocol['referencias']:
                for number in range(start, end + 1):
                    target = month_text(number)
                    prediction, ref = forecast(history, fold['origen'], target, method)
                    development.append({'origen': fold['origen'], 'mes': target,
                        'horizonte': number - month_number(fold['origen']), 'propulsion': name,
                        'modelo': method, 'mes_referencia': ref, 'observado': history[target],
                        'prediccion': prediction})
    scores = []
    for name in histories:
        for method in protocol['referencias']:
            group = [r for r in development if r['propulsion'] == name and r['modelo'] == method]
            scores.append({'propulsion': name, 'modelo': method, **metrics(group)})
    predictions = []
    origin = audit['fin']
    for name, history in histories.items():
        for number in range(month_number(origin) + 1, month_number('2027-12') + 1):
            target = month_text(number)
            prediction, ref = forecast(history, origin, target, 'ingenuo_estacional_12')
            predictions.append({'origen': origin, 'mes': target,
                'horizonte': number - month_number(origin), 'propulsion': name,
                'modelo': 'ingenuo_estacional_12', 'mes_referencia': ref,
                'prediccion': prediction, 'estado': 'referencia_provisional_no_modelo_final'})
    for target in {r['mes'] for r in predictions}:
        group = [r for r in predictions if r['mes'] == target]
        if sum(r['prediccion'] for r in group if r['propulsion'] != 'TOTAL') != next(r['prediccion'] for r in group if r['propulsion'] == 'TOTAL'):
            raise ValueError('Predicciones incoherentes con el total')
    audit['reserva_2026_evaluada'] = False
    audit['limitacion'] = 'Mi auditoría programática no sustituye la revisión visual completa ni demuestra que cada PDF sea la primera publicación histórica.'
    for filename, content in [('auditoria.json', audit), ('metricas_desarrollo.json', scores)]:
        (output / filename).write_text(json.dumps(content, ensure_ascii=False, indent=2) + '\n')
    write_csv(output / 'backtest_desarrollo.csv', development)
    write_csv(output / 'prevision_referencia_2027.csv', [r for r in predictions if r['mes'].startswith('2027')])
    write_csv(output / 'prevision_referencia_h1_h14.csv', predictions)
    metadata = {'autora': 'Araceli Fradejas Muñoz', 'protocolo': protocol['version'],
                'snapshot': snapshot['version'], 'origen': origin,
                'snapshot_sha256': hashlib.sha256(json.dumps(snapshot, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
                'nota': 'Presento una referencia estacional; todavía no he seleccionado ni evaluado el modelo final.'}
    (output / 'ejecucion.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    return audit, scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf-root', type=Path, help='Carpeta opcional con YYYY-MM.pdf y Poppler instalado')
    parser.add_argument('--output', type=Path, default=ROOT / 'results/baseline_v1')
    args = parser.parse_args()
    snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
    protocol = json.loads((ROOT / 'docs/protocolo_evaluacion.json').read_text())
    audit, scores = run(snapshot, protocol, args.output, args.pdf_root)
    print(json.dumps({'auditoria': audit, 'metricas_TOTAL': [r for r in scores if r['propulsion'] == 'TOTAL']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
