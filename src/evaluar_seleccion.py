"""Evalúo una selección congelada y genero mis estimaciones de 2027.

No modifico los modelos elegidos después de observar los errores de reserva.
"""
import argparse
import json
from pathlib import Path

from comparar_modelos import fingerprint, histories_from, predict_model
from prevision_auto import ROOT, forecast, metrics, month_number, month_text, write_csv


def verify_lock(lock, snapshot, protocol, config):
    for key, obj in [('snapshot_sha256', snapshot), ('protocolo_sha256', protocol), ('config_sha256', config)]:
        if lock[key] != fingerprint(obj):
            raise ValueError(f'He cambiado {key}; no evalúo una selección incompatible')
    if lock['reserva_evaluada_al_seleccionar'] is not False:
        raise ValueError('La selección no declara una reserva independiente')
    if set(lock['modelos_por_propulsion']) != set(snapshot['armonizacion']):
        raise ValueError('La selección no cubre todas mis categorías')


def evaluate(snapshot, protocol, config, lock, output):
    verify_lock(lock, snapshot, protocol, config)
    histories, audit = histories_from(snapshot)
    if audit['fin'] != protocol['corte_inicial']:
        raise ValueError('El corte no coincide con el protocolo')
    candidates = {c['nombre']: c for c in config['candidatos']}
    fold = protocol['reserva']
    targets = [month_text(n) for n in range(month_number(fold['objetivos_disponibles'][0]),
                                          month_number(fold['objetivos_disponibles'][1]) + 1)]
    rows = []
    for category, history in histories.items():
        selected = lock['modelos_por_propulsion'][category]
        predictions, _ = predict_model(history, fold['origen'], targets, candidates[selected])
        for target, value in zip(targets, predictions):
            rows.append({'propulsion': category, 'modelo': selected, 'origen': fold['origen'],
                         'mes': target, 'horizonte': month_number(target) - month_number(fold['origen']),
                         'observado': history[target], 'prediccion': value})
    scores = []
    for category, history in histories.items():
        group = [r for r in rows if r['propulsion'] == category]
        scores.append({'propulsion': category, 'sistema': 'seleccion_congelada', **metrics(group)})
        for method in protocol['referencias']:
            base = [{'observado': history[t], 'prediccion': forecast(history, fold['origen'], t, method)[0]}
                    for t in targets]
            scores.append({'propulsion': category, 'sistema': method, **metrics(base)})
    total = []
    for target in targets:
        parts = [r for r in rows if r['mes'] == target]
        total.append({'mes': target, 'observado': sum(r['observado'] for r in parts),
                      'prediccion': sum(r['prediccion'] for r in parts)})
    scores.append({'propulsion': 'TOTAL', 'sistema': 'seleccion_congelada', **metrics(total)})
    market = {r['month']: r['reported_total'] for r in snapshot['meses']}
    for method in protocol['referencias']:
        base = [{'observado': market[t], 'prediccion': forecast(market, fold['origen'], t, method)[0]} for t in targets]
        scores.append({'propulsion': 'TOTAL', 'sistema': method, **metrics(base)})
    origin = audit['fin']
    future = [month_text(n) for n in range(month_number(origin) + 1, month_number('2027-12') + 1)]
    predictions, explanations = [], {}
    for category, history in histories.items():
        selected = lock['modelos_por_propulsion'][category]
        values, info = predict_model(history, origin, future, candidates[selected])
        explanations[category] = info
        for target, value in zip(future, values):
            predictions.append({'propulsion': category, 'modelo': selected, 'origen': origin,
                'mes': target, 'horizonte': month_number(target) - month_number(origin),
                'prediccion': value, 'unidad': 'turismos', 'estado': 'estimacion_modelos_v1_no_polizas'})
    for target in future:
        value = sum(r['prediccion'] for r in predictions if r['mes'] == target and r['propulsion'] != 'TOTAL')
        predictions.append({'propulsion': 'TOTAL', 'modelo': 'suma_categorias', 'origen': origin,
            'mes': target, 'horizonte': month_number(target) - month_number(origin),
            'prediccion': value, 'unidad': 'turismos', 'estado': 'estimacion_modelos_v1_no_polizas'})
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / 'backtest_reserva_2026.csv', rows)
    write_csv(output / 'prevision_2027.csv', [r for r in predictions if r['mes'].startswith('2027')])
    write_csv(output / 'prevision_h1_h14.csv', predictions)
    for name, content in [('metricas_reserva.json', scores), ('explicaciones_2027.json', explanations)]:
        (output / name).write_text(json.dumps(content, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    metadata = {'seleccion_sha256': fingerprint(lock), 'reserva': fold, 'origen_prevision': origin,
        'criterio': 'He evaluado la selección sin sustituir modelos tras observar la reserva.',
        'limitaciones': ['Mi reserva cubre diez meses y horizontes 3–12, no los horizontes 13–14.',
            'No dispongo todavía de intervalos de predicción evaluados.',
            'Mi estimación describe matriculaciones, no ventas de seguros.']}
    (output / 'evaluacion.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/seleccion_v1')
    args = parser.parse_args()
    snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
    protocol = json.loads((ROOT / 'docs/protocolo_evaluacion.json').read_text())
    config = json.loads((ROOT / 'docs/candidatos_modelos_v1.json').read_text())
    lock = json.loads((ROOT / 'docs/seleccion_modelos_v1.json').read_text())
    scores = evaluate(snapshot, protocol, config, lock, args.output)
    print(json.dumps([r for r in scores if r['propulsion'] == 'TOTAL'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
