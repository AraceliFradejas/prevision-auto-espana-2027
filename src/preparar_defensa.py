"""Preparo ejemplos numéricos de mi defensa a partir de resultados reproducibles."""
import csv
import json
import math

from prevision_auto import ROOT


def load_csv(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def main():
    snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
    explanations = json.loads((ROOT / 'results/seleccion_v1/explicaciones_2027.json').read_text())
    scores = json.loads((ROOT / 'results/seleccion_v1/metricas_reserva.json').read_text())
    cell_errors = {system: sum(row['MAE'] * row['n'] for row in scores
                              if row['sistema'] == system and row['propulsion'] != 'TOTAL')
                   for system in ['ingenuo_estacional_12', 'seleccion_congelada']}
    market_errors = {row['sistema']: row['MAE'] * row['n'] for row in scores if row['propulsion'] == 'TOTAL'}
    rows = load_csv(ROOT / 'results/seleccion_v1/backtest_reserva_2026.csv')
    total = []
    for month in sorted({r['mes'] for r in rows}):
        group = [r for r in rows if r['mes'] == month]
        observed = sum(float(r['observado']) for r in group)
        predicted = sum(float(r['prediccion']) for r in group)
        error = predicted - observed
        total.append({'mes': month, 'observado': observed, 'prediccion': predicted,
                      'error': error, 'error_absoluto': abs(error), 'error_cuadrado': error ** 2})
    sum_abs = sum(r['error_absoluto'] for r in total)
    sum_squared = sum(r['error_cuadrado'] for r in total)
    sum_observed = sum(r['observado'] for r in total)
    info = explanations['BEV']
    raw = dict(zip(['tendencia', 'seno_1', 'coseno_1', 'seno_2', 'coseno_2'], [6.0, 0.0, 1.0, 0.0, 1.0]))
    ridge = []
    january = next(r for r in info['contribuciones'] if r['mes'] == '2027-01')
    for feature, value in raw.items():
        mean = info['medias_entradas'][feature]
        sd = info['desviaciones_entradas'][feature]
        z = (value - mean) / sd
        weight = info['coeficientes_estandarizados'][feature]
        contribution = z * weight
        if not math.isclose(contribution, january[feature], abs_tol=1e-7):
            raise ValueError('Mi ejemplo de Ridge no reproduce la explicación guardada')
        ridge.append({'variable': feature, 'valor_original': value, 'media_train': mean,
                      'desviacion_train': sd, 'valor_estandarizado': z,
                      'coeficiente': weight, 'contribucion': contribution})
    result = {
        'autora': 'Araceli Fradejas Muñoz',
        'armonizacion_octubre_2026': next(r for r in snapshot['meses'] if r['month'] == '2026-10'),
        'errores_total_reserva': total,
        'calculo_metricas_total': {'n': len(total), 'suma_errores_absolutos': sum_abs,
            'suma_errores_cuadrados': sum_squared, 'suma_observado': sum_observed,
            'MAE': sum_abs / len(total), 'RMSE': math.sqrt(sum_squared / len(total)),
            'WAPE_porcentaje': 100 * sum_abs / sum_observed,
            'sesgo': sum(r['error'] for r in total) / len(total)},
        'ridge_BEV_enero_2027': {'intercepto': info['intercepto'], 'pasos': ridge, 'resultado': january},
        'suavizado_gasolina_enero_2027': next(r for r in explanations['gasolina']['contribuciones'] if r['mes'] == '2027-01'),
        'importancia_componentes_2027': {
            category: sorted([{'componente': key, 'media_contribucion_absoluta': sum(abs(row[key]) for row in future) / len(future)}
                for key in future[0] if key not in ['mes', 'intercepto', 'nivel', 'prediccion', 'correccion_no_negatividad']],
                key=lambda x: x['media_contribucion_absoluta'], reverse=True)
            for category, explanation in explanations.items()
            for future in [[row for row in explanation['contribuciones'] if row['mes'].startswith('2027')]]
        },
        'negocio': {'error_absoluto_desglose_estacional_10_meses': cell_errors['ingenuo_estacional_12'],
            'error_absoluto_desglose_seleccion_10_meses': cell_errors['seleccion_congelada'],
            'reduccion_unidades_error_desglose': cell_errors['ingenuo_estacional_12'] - cell_errors['seleccion_congelada'],
            'incremento_unidades_error_total': market_errors['seleccion_congelada'] - market_errors['ingenuo_estacional_12']},
    }
    (ROOT / 'docs/ejemplos_defensa.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    print(json.dumps(result['calculo_metricas_total'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
