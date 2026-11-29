"""Compruebo que mis transformaciones y explicaciones respeten el corte."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
try:
    import comparar_modelos as models
except ModuleNotFoundError as exc:
    if exc.name not in ('numpy', 'statsmodels', 'scipy', 'pandas'):
        raise
    models = None


@unittest.skipIf(models is None, 'Instalo las dependencias opcionales para comprobar los modelos')
class ModelTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / 'docs/candidatos_modelos_v1.json').read_text())
        start = models.month_number('2021-01')
        self.history = {models.month_text(start + i): 100 + 3 * i + 10 * (i % 12)
                        for i in range(60)}
        self.ridge = next(c for c in self.config['candidatos'] if c['nombre'] == 'ridge_calendario')

    def test_datos_futuros_no_cambian_prediccion_ni_escalado(self):
        targets = ['2024-01', '2024-12']
        predictions, explanation = models.predict_model(self.history, '2023-10', targets, self.ridge)
        changed = {m: (v if m <= '2023-10' else 9999999) for m, v in self.history.items()}
        actual, changed_explanation = models.predict_model(changed, '2023-10', targets, self.ridge)
        self.assertEqual(predictions, actual)
        self.assertEqual(explanation, changed_explanation)
        self.assertEqual(explanation['n_entrenamiento'], 34)

    def test_mis_contribuciones_reconstruyen_la_prediccion(self):
        predictions, explanation = models.predict_model(self.history, '2023-10', ['2024-01', '2024-12'], self.ridge)
        for prediction, row in zip(predictions, explanation['contribuciones']):
            reconstructed = row['intercepto'] + sum(row[f] for f in models.FEATURES) + row['correccion_no_negatividad']
            self.assertAlmostEqual(prediction, reconstructed)
            self.assertGreaterEqual(prediction, 0)

    def test_ets_no_ve_valores_posteriores_al_origen(self):
        ets = next(c for c in self.config['candidatos'] if c['nombre'] == 'ets_add_amortiguado')
        targets = ['2024-01', '2024-12']
        expected, info = models.predict_model(self.history, '2023-10', targets, ets)
        changed = {m: (v if m <= '2023-10' else 9999999) for m, v in self.history.items()}
        actual, _ = models.predict_model(changed, '2023-10', targets, ets)
        self.assertEqual(expected, actual)
        self.assertEqual(info['n_entrenamiento'], 34)

    def test_no_evalúo_una_seleccion_con_snapshot_modificado(self):
        from evaluar_seleccion import verify_lock
        snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
        protocol = json.loads((ROOT / 'docs/protocolo_evaluacion.json').read_text())
        lock = json.loads((ROOT / 'docs/seleccion_modelos_v1.json').read_text())
        verify_lock(lock, snapshot, protocol, self.config)
        snapshot['meses'][0]['atomic']['BEV'] += 1
        with self.assertRaises(ValueError):
            verify_lock(lock, snapshot, protocol, self.config)

if __name__ == '__main__':
    unittest.main()
