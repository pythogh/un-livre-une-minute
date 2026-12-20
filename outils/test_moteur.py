import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

from PIL import Image, ImageSequence

import mouvements as m
import riso as R
from moteur import Plan, Calque, rendu
from controle import controle, raccords, cadence, atelier
from book import load_books


class TestsMoteur(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)

    def test_effets(self):
        for t in (0,.44,1):
            svg = ''.join([m.visage(t,540,500,voix=[0,1,0]),m.oiseaux(t,400,300),
                           m.etoiles(t,[(300,400,.6)]),m.vagues(t,400),m.vapeur(t,400,600),
                           m.eclat(t,500,700),m.rayons(t,300,600),m.poussiere(t,350,480,100,200),
                           m.ecriture('<g/>',t,(0,0,500,600),'ligne1'),m.apparition('<g/>',t),
                           m.ombre('<g/>',t,(450,800)),m.camera('<g/>',t)])
            ElementTree.fromstring(R.doc(svg,5,False))
        self.assertEqual(m.regard(.44)['yeux'],'fermes')
        self.assertEqual(m.impact(1),0)
        self.assertNotEqual(m.marche(0),m.marche(.15))
        self.assertEqual(m.epaules(1)['bras_p'],R.pose('face')['bras_p'])

    def test_controles(self):
        a,b=[self.d/x for x in ('a.jpg','b.jpg')]
        Image.new('RGB',(540,680),'white').save(a)
        Image.new('RGB',(540,680),'red').save(b)
        self.assertTrue(controle([a,b,a,b],1600))
        self.assertTrue(controle([a,b,b,b],1600))
        self.assertFalse(controle([a,b,b,b],1600,[(.3,1)]))
        with self.assertRaises(FileNotFoundError):
            controle([self.d/'absent.jpg'],200)
        Image.new('RGB',(10,10)).save(a)
        with self.assertRaises(ValueError):
            controle([a],500)
        self.assertEqual(sum(cadence(2060,17)),2060)
        points={1:{'reperes':{'pomme':{'fin':[10,10]}}},2:{'reperes':{'pomme':{'debut':[10,20]}}}}
        self.assertTrue(raccords(points,[(1,2,'pomme',9)]))
        self.assertFalse(raccords(points,[(1,2,'pomme',10)]))

    def test_cache_et_bords(self):
        sujet=Calque('<rect x="250" y="350" width="910" height="1100" fill="#222"/>',
                      position=lambda t:(-30*t,0),marge=50,repere=(400,600),
                      bords=(('right',600,1350),('bottom',500,980)))
        stats=rendu(Plan(.5,{'corps':sujet}),self.d)
        self.assertEqual((stats['images'],stats['rasterisations'],stats['bords']),(4,1,4))
        self.assertEqual(stats['reperes']['corps']['fin'],[370,600])
        sujet.marge=0
        with self.assertRaisesRegex(ValueError,'marge insuffisante'):
            rendu(Plan(.5,{'corps':sujet}),self.d)
        self.assertFalse((self.d/'plan.json').exists())

    def test_export_isole(self):
        root=self.d
        entry=dict(au='Essai',ep='01',ti='Test',P=[[1,'Texte','Plan','ancien',1]])
        original='/*BOOKS*/{\n"test": '+json.dumps(entry)+'\n}/*END-BOOKS*/'
        (root/'index.html').write_text(original)
        (root/'img').mkdir()
        Image.new('RGB',(540,680)).save(root/'img/ancien_0.jpg')
        d=root/'rendus/1'
        d.mkdir(parents=True)
        for i,col in enumerate(('white','red','black')):
            Image.new('RGB',(540,680),col).save(d/f'{i:03}.jpg')
        (d/'plan.json').write_text(json.dumps(dict(duree=1,n=3,mode='final')))
        atelier('test',[1],d.parent,True,True,root)
        self.assertEqual(original,(root/'index.html').read_text())
        pkg=next(root.glob('out/controle/*/publication-*'))
        self.assertEqual(load_books((pkg/'index.html').read_text())['test']['P'][0][4],3)
        with Image.open(pkg.parent/'01.webp') as im:
            self.assertEqual(sum((f.load(),f.info['duration'])[1] for f in ImageSequence.Iterator(im)),1000)


if __name__=='__main__':
    unittest.main()
