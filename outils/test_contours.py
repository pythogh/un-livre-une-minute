import unittest
from xml.etree import ElementTree as ET
import riso

class Contours(unittest.TestCase):
    def test_sujets_et_pieces(self):
        for svg in (riso.layer_filter('F', 3), riso.piece_filter('P', 3)):
            merged = [node.get('in') for node in ET.fromstring(svg).iter('feMergeNode')]
            self.assertEqual(merged, ['shadow', 'wob'])
            self.assertNotIn('result="border"', svg)

    def test_blanc_interieur(self):
        body = '<circle cx="80" cy="90" r="30" fill="#ffffff"/>'
        self.assertIn('#ffffff', riso.doc(body, 3, True))
