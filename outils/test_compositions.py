import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from atelier import edition, lot
from compositions import MODELES, R, composer
from moteur import valeur


class TestsCompositions(unittest.TestCase):
    def test_collection(self):
        self.assertGreaterEqual(len(MODELES),30)
        R.use_palette('#ffcc22','#336644')
        for key in MODELES:
            with self.subTest(key=key):
                plan = composer({'modele':key})
                for c in plan.calques.values():
                    for t in (0,.5,1):
                        ET.fromstring('<svg>'+valeur(c.dessin,t)+'</svg>')
                self.assertEqual((R.C1,R.C2),('#ffcc22','#336644'))

    def test_gabarits_et_repli(self):
        for m, cadre in [('dialogue',[60,440,2]),('mur',[540,1120,1190])]:
            with self.assertRaises(ValueError):
                edition(dict(plans=[dict(modele=m,cadre=cadre)]))
        f = dict(modele='mer',essais=2,repli='navire',duree=3)
        self.assertEqual(edition(dict(plans=[f])),[dict(modele='navire',duree=3)])

    def test_numeros(self):
        with tempfile.TemporaryDirectory() as d:
            data = dict(palette=['#983129','#658556'],pilotes=[5,17],plans=[
                dict(numero=n,modele='seuil',titre='Essai') for n in (5,17)])
            self.assertEqual(lot(data,Path(d),'pilotes')['plans'],[5,17])
            data['plans'][1]['numero'] = 5
            with self.assertRaises(ValueError):
                lot(data,Path(d),'fixe')

    def test_expression(self):
        f = dict(modele='dialogue')
        def face(e):
            return composer(dict(f,expression=e)).calques['sujet'].dessin(.5)
        self.assertNotEqual(face('joie'),face('inquiet'))

    def test_raccord_et_cache(self):
        data = dict(palette=['#983129','#658556'],pilotes=[1],plans=[
            dict(modele='seuil',sujet='objet',repere=[x,420],effets=[],duree=.5) for x in (100,200)],
            raccords=[[1,2,'sujet',20]])
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d)
            plugin = dest/'livre.py'
            plugin.write_text("""MODULES={'objet':lambda t,f:'<circle cx="500" cy="400" r="90"/>'}""")
            lot(data,dest,'pilotes',plugin=plugin)
            self.assertEqual(lot(data,dest,'fixe',plugin=plugin)['cache'],1)
            data['plans'][1]['repere'][0] = 170
            self.assertEqual(lot(data,dest,'fixe',plugin=plugin)['cache'],1)
            self.assertIn('70.0 px',lot(data,dest,'essai',plugin=plugin)['alertes'][-1])

    def test_calques(self):
        f = dict(modele='navire',calques={'vol':'-'})
        self.assertNotIn('vol',composer(f).calques)
        with self.assertRaises(ValueError):
            composer(dict(f,calques={'inconnu':'-'}))


if __name__=='__main__':
    unittest.main()
