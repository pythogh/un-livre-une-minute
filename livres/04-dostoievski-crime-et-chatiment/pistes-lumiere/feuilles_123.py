"""La feuille (plans 1 à 3) et leurs raccords. python3 feuilles_123.py, après couchant.py"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
D=Path(__file__).resolve().parent; F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
T=('1 · Il tue une vieille femme.','2 · Pas pour l’argent : pour vérifier une idée.','3 · Personne n’aura besoin de l’arrêter.','4 · Saint-Pétersbourg (inchangé)')
def feuille(nom,titre,C):
    o=Image.new('RGB',(3400,1263),'#f4eedf'); d=ImageDraw.Draw(o); d.text((24,40),titre,fill='#8f1526',font=F(38),anchor='lm')
    for i,f in enumerate((f'{nom}-1',f'{nom}-2',f'{nom}-3','melange-4')): x=24+i*843; o.paste(Image.open(D/f'{f}.jpg').resize((819,1031),Image.LANCZOS),(x,150)); d.text((x,117),T[i],fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1218),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(D/f'{nom}.jpg',quality=92)
feuille('couchant','Plans 1 à 3 · Le couchant',('1 → 2 : le soleil reste, la chambre s’en va, le fleuve monte','2 → 3 : le soleil reste, le chemin d’or devient la route','3 → 4 : le soleil reste, on glisse vers le fleuve'))
