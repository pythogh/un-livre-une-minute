"""La feuille (plans 1 à 3) et leurs raccords. python3 feuilles_123.py, après couchant.py"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
D=Path(__file__).resolve().parent; F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
def feuille(sortie,titre,L,C):
    o=Image.new('RGB',(28+843*len(L),1263),'#f4eedf'); d=ImageDraw.Draw(o); d.text((24,40),titre,fill='#8f1526',font=F(38),anchor='lm')
    for i,(f,t) in enumerate(L): x=24+i*843; o.paste(Image.open(D/f'{f}.jpg').resize((819,1031),Image.LANCZOS),(x,150)); d.text((x,117),t,fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1218),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(D/f'{sortie}.jpg',quality=92)
P1,P2,P4=('couchant-1','1 · Il tue une vieille femme.'),('couchant-2','2 · Pas pour l’argent : pour vérifier une idée.'),('melange-4','4 · Saint-Pétersbourg (inchangé)')
feuille('couchant-a','Plan 3, idée A · Les troncs',(P1,P2,('couchant-3a','3 · Personne n’aura besoin de l’arrêter.'),P4),('1 → 2 : le soleil reste, la chambre s’en va, le fleuve monte','2 → 3 : le soleil reste, les troncs entrent des deux côtés','3 → 4 : les troncs sortent, le dernier garde le feuillage du 4'))
feuille('couchant-b','Plan 3, idée B · La barque',(P1,P2,('couchant-3b','3 · Personne n’aura besoin de l’arrêter.'),P4),('1 → 2 : le soleil reste, la chambre s’en va, le fleuve monte','2 → 3 : le soleil et le fleuve restent, la barque entre','3 → 4 : le soleil et le fleuve restent, la ville arrive'))
