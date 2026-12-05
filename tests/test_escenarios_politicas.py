"""Compruebo conservación de totales y calendario de mi sensibilidad económica."""
import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from escenarios_politicas import project_month


class PolicyScenarioTests(unittest.TestCase):
    def test_sin_transmision_conservo_base_y_mezcla(self):
        self.assertEqual(project_month({'BEV':100,'HEV':200},.1,0,{'BEV':.5,'HEV':2}),{'BEV':100,'HEV':200})

    def test_cambio_mezcla_no_crea_volumen(self):
        result=project_month({'BEV':100,'HEV':200},0,1,{'BEV':.5,'HEV':2})
        self.assertAlmostEqual(sum(result.values()),300)
        self.assertLess(result['BEV'],100)
        self.assertGreater(result['HEV'],200)

    def test_impacto_y_transmision_parcial(self):
        result=project_month({'BEV':100,'HEV':200},-.1,.5,{'BEV':1,'HEV':1})
        self.assertAlmostEqual(sum(result.values()),285)

    def test_rechazo_parametros_sin_sentido(self):
        for impact,trans,weights in [(float('nan'),1,{'BEV':1}),(-1,1,{'BEV':1}),(0,2,{'BEV':1}),(0,1,{'BEV':0}),(0,1,{'HEV':1})]:
            with self.assertRaises(ValueError):project_month({'BEV':100},impact,trans,weights)


if __name__=='__main__':unittest.main()
