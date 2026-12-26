"""Les feuilles des deux pistes (plans 1 à 3) et leurs raccords. python3 feuilles_123.py, après coupe.py et puits.py"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
D=Path(__file__).resolve().parent; F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
T=('1 · Il tue une vieille femme.','2 · Pas pour l’argent : pour vérifier une idée.','3 · Personne n’aura besoin de l’arrêter.','4 · Saint-Pétersbourg (déjà validé)')
def feuille(nom,titre,C):
    o=Image.new('RGB',(3400,1263),'#f4eedf'); d=ImageDraw.Draw(o); d.text((24,40),titre,fill='#8f1526',font=F(38),anchor='lm')
    for i,f in enumerate((f'{nom}-1',f'{nom}-2',f'{nom}-3','melange-4')): x=24+i*843; o.paste(Image.open(D/f'{f}.jpg').resize((819,1031),Image.LANCZOS),(x,150)); d.text((x,117),T[i],fill='#231d20',font=F(29),anchor='lm')
    for i,t in enumerate(C): d.text((24+(i+1)*843-12,1218),t,fill='#8f1526',font=F(25,0),anchor='mm')
    o.save(D/f'{nom}.jpg',quality=92)
feuille('coupe','Piste A · La maison coupée',('1 → 2 : on glisse avec lui, dans le même escalier','2 → 3 : on le suit jusqu’à la rue','3 → 4 : on glisse encore, le soleil et le fleuve arrivent'))
feuille('puits','Piste B · Le puits',('1 → 2 : rien ne bouge, elle n’est plus là, l’or a coulé','2 → 3 : on plonge jusqu’en bas, le rond du sol devient le bassin','3 → 4 : le soleil du bassin devient celui du ciel'))
