"""Compruebo que no invento bandas finitas ni extremos negativos."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from incertidumbre import empirical_radius, bounds


class BandTests(unittest.TestCase):
    def test_no_asigno_banda_finita_con_solo_dos_errores_al_90(self):
        self.assertIsNone(empirical_radius([1, 2], .9))

    def test_rechazo_errores_no_finitos(self):
        with self.assertRaises(ValueError):
            empirical_radius([1, float('nan')], .9)

    def test_mantengo_la_prediccion_dentro_de_la_banda_no_negativa(self):
        lower, upper = bounds(2, 5)
        self.assertEqual(lower, 0)
        self.assertLessEqual(lower, 2)
        self.assertGreaterEqual(upper, 2)


if __name__ == '__main__':
    unittest.main()
