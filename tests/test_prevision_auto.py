"""Compruebo horizontes, ausencia de fuga y rechazo de datos inconsistentes."""
import copy
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('prevision_auto', ROOT / 'src/prevision_auto.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TemporalTests(unittest.TestCase):
    def test_horizonte_catorce_no_utiliza_noviembre_futuro(self):
        history = {'2025-11': 100, '2026-10': 200, '2026-11': 999999}
        self.assertEqual(module.forecast(history, '2026-10', '2027-11', 'ingenuo_estacional_12'), (100, '2025-11'))
        history['2026-11'] = -123
        self.assertEqual(module.forecast(history, '2026-10', '2027-11', 'ingenuo_estacional_12')[0], 100)

    def test_objetivos_2027_son_h3_a_h14(self):
        origin = module.month_number('2026-10')
        self.assertEqual(module.month_number('2027-01') - origin, 3)
        self.assertEqual(module.month_number('2027-12') - origin, 14)

    def test_wape_sin_observaciones_positivas_no_definido(self):
        self.assertIsNone(module.metrics([{'prediccion': 1, 'observado': 0}])['WAPE'])

    def test_rechazo_huecos_y_totales_inconsistentes(self):
        snapshot = json.loads((ROOT / 'docs/snapshot_anfac.json').read_text())
        changed = copy.deepcopy(snapshot)
        del changed['meses'][3]
        with self.assertRaises(ValueError):
            module.validate_snapshot(changed)
        changed = copy.deepcopy(snapshot)
        changed['meses'][0]['atomic']['BEV'] += 1
        with self.assertRaises(ValueError):
            module.validate_snapshot(changed)


if __name__ == '__main__':
    unittest.main()
