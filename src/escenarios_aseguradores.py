"""Exploro oportunidades bajo supuestos públicos; no estimo ventas validadas."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

from prevision_auto import ROOT, write_csv


def weights_with_remainder(weights):
    if not weights or any(not math.isfinite(v) or not 0 <= v <= 1 for v in weights.values()):
        raise ValueError('Necesito pesos finitos entre cero y uno')
    total = sum(weights.values())
    if total > 1 + 1e-12:
        raise ValueError('No puedo repartir más del 100% del mercado')
    return dict(weights, **{'Resto del mercado': max(0.0, 1 - total)})


def scenario(volume, fraction, weight):
    if any(not math.isfinite(x) for x in (volume, fraction, weight)) or volume < 0:
        raise ValueError('Necesito un volumen finito no negativo')
    if not 0 <= fraction <= 1 or not 0 <= weight <= 1:
        raise ValueError('Necesito fracciones entre cero y uno')
    return volume * fraction * weight


def load(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def run(output):
    config = json.loads((ROOT / 'docs/hipotesis_aseguradoras_v1.json').read_text())
    weights = weights_with_remainder(config['grupos_primas_2024']['pesos'])
    bases = {
        'seleccion_modelos_v1': load(ROOT / 'results/seleccion_v1/prevision_2027.csv'),
        'referencia_estacional': load(ROOT / 'results/baseline_v1/prevision_referencia_2027.csv'),
    }
    group_rows, direct_rows = [], []
    for base_name, rows in bases.items():
        months = sorted({r['mes'] for r in rows})
        if len(months) != 12 or any(not m.startswith('2027-') for m in months):
            raise ValueError('Necesito doce meses de 2027')
        for fraction in config['fracciones_alcance']:
            for month in months:
                categories = [r for r in rows if r['mes'] == month and r['propulsion'] != 'TOTAL']
                total = sum(float(r['prediccion']) for r in categories)
                published = [float(r['prediccion']) for r in rows if r['mes'] == month and r['propulsion'] == 'TOTAL']
                if len(categories) != 7 or len(published) != 1 or not math.isclose(total, published[0], rel_tol=1e-10):
                    raise ValueError('Mi base de matriculaciones no es coherente')
                for row in categories:
                    volume = float(row['prediccion'])
                    for group, weight in weights.items():
                        group_rows.append({'base_matriculaciones': base_name, 'mes': month,
                            'propulsion': row['propulsion'], 'fraccion_alcance': fraction,
                            'grupo': group, 'peso_primas_2024': weight,
                            'oportunidades_hipoteticas': scenario(volume, fraction, weight),
                            'estado': 'escenario_no_ventas_observadas'})
                electrified = sum(float(r['prediccion']) for r in categories
                                  if r['propulsion'] in config['linea_directa_segmento_2024']['categorias_aplicadas'])
                weight = config['linea_directa_segmento_2024']['referencia_nuevas_matriculaciones_segmento']
                direct_rows.append({'base_matriculaciones': base_name, 'mes': month,
                    'fraccion_alcance': fraction, 'referencia_segmento_2024': weight,
                    'oportunidades_hipoteticas': scenario(electrified, fraction, weight),
                    'estado': 'escenario_LineaDirecta_segmento_separado_no_agregar_al_total'})
    annual = []
    for base in bases:
        for fraction in config['fracciones_alcance']:
            for group in weights:
                value = sum(r['oportunidades_hipoteticas'] for r in group_rows
                            if r['base_matriculaciones'] == base and r['fraccion_alcance'] == fraction and r['grupo'] == group)
                annual.append({'base_matriculaciones': base, 'fraccion_alcance': fraction,
                               'grupo': group, 'oportunidades_hipoteticas': value})
    direct_annual = [{'base_matriculaciones': base, 'fraccion_alcance': fraction,
                     'oportunidades_hipoteticas': sum(r['oportunidades_hipoteticas'] for r in direct_rows
                         if r['base_matriculaciones'] == base and r['fraccion_alcance'] == fraction)}
                    for base in bases for fraction in config['fracciones_alcance']]
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / 'escenarios_grupos.csv', group_rows)
    write_csv(output / 'escenario_linea_directa_segmento.csv', direct_rows)
    inputs = ['docs/hipotesis_aseguradoras_v1.json', 'results/seleccion_v1/prevision_2027.csv',
              'results/baseline_v1/prevision_referencia_2027.csv']
    summary = {'hipotesis': config, 'grupos_anual': annual, 'linea_directa_segmento_anual_no_agregar': direct_annual,
               'sha256_entradas': {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in inputs}}
    (output / 'resumen_escenarios.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    print(json.dumps(direct_annual, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/escenarios_v1')
    run(parser.parse_args().output)
