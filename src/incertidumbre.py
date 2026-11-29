"""Describo bandas empíricas sin prometer cobertura probabilística."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

from prevision_auto import ROOT, write_csv


def read_csv(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def empirical_radius(errors, level):
    if not 0 < level < 1 or not errors:
        raise ValueError('Necesito errores y un nivel entre cero y uno')
    values = sorted(float(e) for e in errors)
    if any(not math.isfinite(e) or e < 0 for e in values):
        raise ValueError('Necesito errores absolutos finitos no negativos')
    rank = math.ceil((len(values) + 1) * level)
    return values[rank - 1] if rank <= len(values) else None


def bounds(prediction, radius):
    if prediction < 0 or radius < 0 or not math.isfinite(prediction + radius):
        raise ValueError('Predicción y radio deben ser finitos no negativos')
    return max(0.0, prediction - radius), prediction + radius


def add_totals(rows):
    output = list(rows)
    keys = {(r['origen'], r['mes']) for r in rows}
    for origin, month in sorted(keys):
        group = [r for r in rows if r['origen'] == origin and r['mes'] == month]
        output.append({'origen': origin, 'mes': month, 'propulsion': 'TOTAL',
                       'observado': sum(float(r['observado']) for r in group),
                       'prediccion': sum(float(r['prediccion']) for r in group)})
    return output


def run(output):
    config = json.loads((ROOT / 'docs/protocolo_bandas_v1.json').read_text())
    lock = json.loads((ROOT / 'docs/seleccion_modelos_v1.json').read_text())
    development = read_csv(ROOT / 'results/modelos_v1/backtest_desarrollo.csv')
    protocol = json.loads((ROOT / 'docs/protocolo_evaluacion.json').read_text())
    allowed_origins = {fold['origen'] for fold in protocol['desarrollo']}
    if any(r['origen'] not in allowed_origins or r['mes'][:4] not in {'2024', '2025'} for r in development):
        raise ValueError('No puedo calibrar mis bandas con datos ajenos a desarrollo')
    development = [r for r in development if r['modelo'] == lock['modelos_por_propulsion'][r['propulsion']]]
    development = add_totals(development)
    reserve = add_totals(read_csv(ROOT / 'results/seleccion_v1/backtest_reserva_2026.csv'))
    future = read_csv(ROOT / 'results/seleccion_v1/prevision_2027.csv')
    categories = list(lock['modelos_por_propulsion']) + ['TOTAL']
    radii, diagnostic, bands = {}, [], []
    for category in categories:
        errors = [abs(float(r['prediccion']) - float(r['observado']))
                  for r in development if r['propulsion'] == category]
        if len(errors) != 24:
            raise ValueError(f'Esperaba 24 errores de desarrollo para {category}')
        radius = empirical_radius(errors, config['nivel_referencia'])
        if radius is None:
            raise ValueError(f'No dispongo de banda finita para {category}')
        radii[category] = {'n': len(errors), 'radio': radius, 'nivel_referencia': config['nivel_referencia']}
        checked = [r for r in reserve if r['propulsion'] == category]
        covered, widths = 0, []
        for row in checked:
            lower, upper = bounds(float(row['prediccion']), radius)
            covered += lower <= float(row['observado']) <= upper
            widths.append(upper - lower)
        diagnostic.append({'propulsion': category, 'n': len(checked), 'meses_cubiertos': covered,
                           'cobertura_observada': covered / len(checked),
                           'anchura_media': sum(widths) / len(widths)})
        for row in [r for r in future if r['propulsion'] == category]:
            lower, upper = bounds(float(row['prediccion']), radius)
            bands.append({'mes': row['mes'], 'propulsion': category,
                          'prediccion': float(row['prediccion']), 'limite_inferior': lower,
                          'limite_superior': upper, 'estado': 'banda_empirica_orientativa_sin_garantia'})
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / 'bandas_2027.csv', bands)
    inputs = ['docs/protocolo_bandas_v1.json', 'docs/seleccion_modelos_v1.json',
              'results/modelos_v1/backtest_desarrollo.csv', 'results/seleccion_v1/backtest_reserva_2026.csv',
              'results/seleccion_v1/prevision_2027.csv']
    result = {'protocolo': config, 'radios_desarrollo': radii, 'diagnostico_2026': diagnostic,
              'sha256_entradas': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in inputs}}
    (output / 'diagnostico_bandas.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    print(json.dumps(diagnostic, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/incertidumbre_v1')
    run(parser.parse_args().output)
