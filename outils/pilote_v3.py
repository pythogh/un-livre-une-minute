"""Banc d'essai hors publication. Réutilise quatre dessins existants du Horla."""
import runpy
import sys
from pathlib import Path
from book import load_books
from v3 import Plan, Calque, rendu
import mouvements as m
import riso as R

root = Path(__file__).resolve().parents[1]
H = runpy.run_path(str(next((root/'livres').glob('03*/*py'))))
P = load_books((root/'index.html').read_text())['horla']['P']


def plan(i):
    R.use_finish('brouillon')
    if i == 1:
        layers = dict(table=Calque(H['night_table_bg'](),False),
                      eau=Calque(lambda t:m.groupe(H['carafe'](1-m.doux(t)),angle=-2)))
    elif i == 4:
        layers = dict(fleuve=Calque(H['river_bg'](),False),
                      navire=Calque(H['ship'](0),position=lambda t:(round(120*t),round(m.respiration(t,4))),marge=125))
    elif i == 17:
        layers = dict(bibliotheque=Calque(H['library_bg'](),False),
                      livre=Calque(lambda t:m.groupe(H['page_turn'](m.doux(t)),y=-20,zoom=1.3,angle=-1.5,pivot=(500,900))))
    elif i == 24:
        reflet = R.Pen(1021)
        H['group'](reflet,H['place'](800,640,.95,0),H['narrator'],eye="dot",brow="calm")
        image = m.groupe(reflet.svg())
        miroir = (f'<clipPath id="glace"><path d="{R.poly(H["MIRROR"])}"/></clipPath>'
                  f'<g clip-path="url(#glace)"><g transform="translate(1600 0) scale(-1 1)">{image}</g></g>')
        layers = dict(armoire=Calque(H['armoire_bg'](0.),False),
                      reflet=Calque(miroir,False,position=lambda t:(0,round(m.respiration(t,9.5)))),
                      homme=Calque(H['at_mirror'](0),position=lambda t:(0,round(m.respiration(t,12))),marge=24))
    else:
        raise ValueError(i)
    return Plan(P[i-1][0],layers)


if __name__ == '__main__':
    for i in [1,4,17,24]:
        mode = sys.argv[1] if len(sys.argv)>1 else 'essai'
        print(i, rendu(plan(i),root/'out'/'pilote-v3'/str(i),mode,1 if mode=='final' else .5),flush=True)
