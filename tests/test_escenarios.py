"""Compruebo que mis escenarios conservan el volumen y rechazan pesos imposibles."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from escenarios_aseguradores import weights_with_remainder, scenario


class ScenarioTests(unittest.TestCase):
    def test_conservo_el_resto_sin_normalizar_los_grupos(self):
        weights = weights_with_remainder({'A': .2, 'B': .3})
        self.assertEqual(weights['A'], .2)
        self.assertEqual(weights['B'], .3)
        self.assertAlmostEqual(sum(scenario(1000, .75, w) for w in weights.values()), 750)

    def test_rechazo_un_reparto_superior_al_mercado(self):
        with self.assertRaises(ValueError):
            weights_with_remainder({'A': .8, 'B': .3})

    def test_rechazo_porcentajes_como_80_en_lugar_de_fracciones(self):
        with self.assertRaises(ValueError):
            scenario(100, 1, 80)


if __name__ == '__main__':
    unittest.main()
