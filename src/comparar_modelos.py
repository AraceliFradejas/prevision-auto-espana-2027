"""Comparo candidatos fijados en desarrollo y congelo mi selección por categoría."""
import argparse
import hashlib
import json
import platform
import warnings
from pathlib import Path

import numpy as np
import statsmodels
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from prevision_auto import ROOT, forecast, metrics, month_number, month_text, validate_snapshot, write_csv

FEATURES = ['tendencia', 'seno_1', 'coseno_1', 'seno_2', 'coseno_2']


def fingerprint(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def calendar_features(months, start):
    result = []
    for month in months:
        number = month_number(month)
        angle = 2 * np.pi * (number % 12) / 12
        result.append([(number - start) / 12, np.sin(angle), np.cos(angle),
                       np.sin(2 * angle), np.cos(2 * angle)])
    return np.asarray(result, dtype=float)


def predict_model(history, origin, targets, candidate):
    """Filtro las entradas por fecha antes de cualquier ajuste o transformación."""
    known = {m: v for m, v in sorted(history.items()) if m <= origin}
    if origin not in known or any(t <= origin for t in targets):
        raise ValueError('Origen ausente u objetivos no futuros')
    name = candidate['nombre']
    if name.startswith('ingenuo_'):
        return [float(forecast(known, origin, target, name)[0]) for target in targets], {'modelo': name}
    months = list(known)
    y = np.asarray(list(known.values()), dtype=float)
    if name == 'ridge_calendario':
        if candidate['armonicos'] != 2:
            raise ValueError('En esta versión implemento dos armónicos')
        start = month_number(months[0])
        x = calendar_features(months, start)
        mean, sd = x.mean(axis=0), x.std(axis=0)
        sd = np.where(sd == 0, 1, sd)
        z = (x - mean) / sd
        intercept = float(y.mean())
        weights = np.linalg.solve(z.T @ z + candidate['alpha'] * np.eye(z.shape[1]), z.T @ (y - intercept))
        future = (calendar_features(targets, start) - mean) / sd
        contributions = future * weights
        unbounded = intercept + contributions.sum(axis=1)
        predictions = np.maximum(0, unbounded)
        explanation = {'modelo': name, 'intercepto': intercept, 'n_entrenamiento': len(y),
                       'medias_entradas': dict(zip(FEATURES, mean.tolist())),
                       'desviaciones_entradas': dict(zip(FEATURES, sd.tolist())),
                       'coeficientes_estandarizados': dict(zip(FEATURES, weights.tolist())),
                       'contribuciones': [dict(mes=m, intercepto=intercept,
                           **dict(zip(FEATURES, c.tolist())),
                           correccion_no_negatividad=float(p - u), prediccion=float(p))
                           for m, c, u, p in zip(targets, contributions, unbounded, predictions)]}
    elif name == 'ets_add_amortiguado':
        if len(y) < 24:
            raise ValueError('Necesito al menos dos estaciones')
        scale = max(float(y.mean()), 1.0)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter('always')
            fit = ExponentialSmoothing(y / scale, trend=candidate['tendencia'],
                damped_trend=candidate['amortiguada'], seasonal=candidate['estacionalidad'],
                seasonal_periods=candidate['periodo'], initialization_method=candidate['inicializacion']).fit(
                    optimized=True, use_brute=True, remove_bias=False)
        if not fit.mle_retvals.get('success', False):
            raise ValueError('El ajuste ETS no ha convergido')
        horizon = max(month_number(m) - month_number(origin) for m in targets)
        all_future = np.asarray(fit.forecast(horizon)) * scale
        predictions = np.asarray([max(0.0, all_future[month_number(m) - month_number(origin) - 1]) for m in targets])
        level = float(fit.level[-1] * scale)
        trend = float(fit.trend[-1] * scale)
        phi = float(fit.params['damping_trend'])
        season = np.asarray(fit.season[-candidate['periodo']:]) * scale
        parts = []
        for target, prediction in zip(targets, predictions):
            h = month_number(target) - month_number(origin)
            trend_part = trend * sum(phi ** k for k in range(1, h + 1))
            season_part = float(season[(h - 1) % candidate['periodo']])
            unbounded = level + trend_part + season_part
            if not np.isclose(max(0, unbounded), prediction, rtol=1e-8, atol=1e-6):
                raise ValueError('Mi descomposición ETS no reconstruye la predicción')
            parts.append({'mes': target, 'nivel': level, 'tendencia_amortiguada': trend_part,
                          'estacionalidad': season_part,
                          'correccion_no_negatividad': float(prediction - unbounded),
                          'prediccion': float(prediction)})
        explanation = {'modelo': name, 'n_entrenamiento': len(y), 'escala': scale,
            'convergencia': True, 'avisos': [str(w.message) for w in caught],
            'contribuciones': parts,
            'parametros': {k: float(v) for k, v in fit.params.items() if np.isscalar(v) and isinstance(v, (int, float, np.number)) and np.isfinite(v)}}
    else:
        raise ValueError(f'Candidato desconocido: {name}')
    if not np.isfinite(predictions).all():
        raise ValueError('He obtenido predicciones no finitas')
    return predictions.tolist(), explanation


def histories_from(snapshot):
    rows, audit = validate_snapshot(snapshot)
    return {name: {r['mes']: r['matriculaciones'] for r in rows if r['propulsion'] == name}
            for name in snapshot['armonizacion']}, audit


def compare(snapshot, protocol, config, output):
    histories, audit = histories_from(snapshot)
    if audit['fin'] != protocol['corte_inicial']:
        raise ValueError('El corte no coincide con mi protocolo')
    rows, failures, diagnostics = [], [], []
    for category, history in histories.items():
        for candidate in config['candidatos']:
            for fold in protocol['desarrollo']:
                start, end = map(month_number, fold['objetivos'])
                targets = [month_text(n) for n in range(start, end + 1)]
                try:
                    predictions, info = predict_model(history, fold['origen'], targets, candidate)
                except ValueError as exc:
                    failures.append({'propulsion': category, 'modelo': candidate['nombre'],
                                     'origen': fold['origen'], 'motivo': str(exc)})
                    continue
                diagnostics.append({'propulsion': category, 'origen': fold['origen'], **info})
                for target, predicted in zip(targets, predictions):
                    rows.append({'origen': fold['origen'], 'mes': target,
                        'horizonte': month_number(target) - month_number(fold['origen']),
                        'propulsion': category, 'modelo': candidate['nombre'],
                        'observado': history[target], 'prediccion': predicted})
    scores, selected = [], {}
    expected = sum(month_number(f['objetivos'][1]) - month_number(f['objetivos'][0]) + 1 for f in protocol['desarrollo'])
    for category in histories:
        options = []
        for candidate in config['candidatos']:
            group = [r for r in rows if r['propulsion'] == category and r['modelo'] == candidate['nombre']]
            if len(group) != expected:
                continue
            score = {'propulsion': category, 'modelo': candidate['nombre'], **metrics(group)}
            scores.append(score)
            options.append(score)
        if not options:
            raise ValueError(f'No dispongo de candidatos válidos para {category}')
        winner = min(options, key=lambda x: x['MAE'])
        selected[category] = winner['modelo']
    selected_rows = [r for r in rows if r['modelo'] == selected[r['propulsion']]]
    total_rows = []
    for fold in protocol['desarrollo']:
        for n in range(month_number(fold['objetivos'][0]), month_number(fold['objetivos'][1]) + 1):
            target = month_text(n)
            parts = [r for r in selected_rows if r['origen'] == fold['origen'] and r['mes'] == target]
            if len(parts) != len(histories):
                raise ValueError('He perdido una categoría en la reconciliación')
            total_rows.append({'origen': fold['origen'], 'mes': target,
                'observado': sum(r['observado'] for r in parts),
                'prediccion': sum(r['prediccion'] for r in parts)})
    lock = {'version': config['version'], 'config_sha256': fingerprint(config),
            'protocolo_sha256': fingerprint(protocol), 'snapshot_sha256': fingerprint(snapshot),
            'modelos_por_propulsion': selected,
            'criterio': config['criterio'], 'reserva_evaluada_al_seleccionar': False,
            'metricas_total_desarrollo_suma_categorias': metrics(total_rows),
            'advertencia': 'He seleccionado los modelos con estos mismos errores de desarrollo; pueden resultar optimistas. Todavía necesito una evaluación final independiente.'}
    output.mkdir(parents=True, exist_ok=True)
    for filename, obj in [('seleccion_congelada.json', lock), ('metricas_desarrollo.json', scores),
                          ('incidencias_ajuste.json', failures), ('diagnosticos_desarrollo.json', diagnostics)]:
        (output / filename).write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + '\n')
    write_csv(output / 'backtest_desarrollo.csv', rows)
    return lock, scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'results/modelos_v1')
    args = parser.parse_args()
    snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
    protocol = json.loads((ROOT / 'docs/protocolo_evaluacion.json').read_text())
    config = json.loads((ROOT / 'docs/candidatos_modelos_v1.json').read_text())
    lock, scores = compare(snapshot, protocol, config, args.output)
    print(json.dumps({'seleccion': lock, 'candidatos_evaluados': len(scores)}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
