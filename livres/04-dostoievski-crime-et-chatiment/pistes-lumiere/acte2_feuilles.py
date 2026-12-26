"""Les deux feuilles de acte2.py, avec les raccords et les planches voisines gardées : acte2-raccords-1.jpg (7 à 18), acte2-raccords-2.jpg (20 à 22, 30 à 32)."""
import cv2,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent; F=lambda n,b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf',n)
neuf=lambda n: Image.open(D/f'acte2-{n:02d}.jpg')
def garde(f,i): a=Image.open(D/f); return a.crop((26+843*i,72,26+843*i+816,72+1028))
def feuille(nom,lignes,w=560):
    h=w*1360//1080; H=h+150; im=Image.new('RGB',(max(len(l) for l in lignes)*(w+26)+26,len(lignes)*H+20),'#f3eedd'); d=ImageDraw.Draw(im)
    for j,l in enumerate(lignes):
        for i,(t,a,r,g) in enumerate(l):
            x,y=26+i*(w+26),20+j*H; d.text((x,y),t,font=F(22),fill='#1b171b'); im.paste(a.convert('RGB').resize((w,h),Image.LANCZOS),(x,y+36))
            if g: d.rectangle((x+8,y+44,x+110,y+74),fill='#1b171b'); d.text((x+16,y+47),'gardée',font=F(19),fill='#f3eedd')
            if r:
                mots=r.split(); L=['']
                for m in mots:
                    if d.textlength(L[-1]+' '+m,font=F(18,0))>w-6: L.append('')
                    L[-1]=(L[-1]+' '+m).strip()
                for k,u in enumerate(L): d.text((x,y+42+h+k*23),u,font=F(18,0),fill='#8f1526')
    im.save(D/nom,quality=92)
n=lambda k,t,r: (t if k==22 else f'{k} · {t}',neuf(k),r,0)
feuille('acte2-raccords-1.jpg',[
 [n(7,'comme Napoléon','7 → 8 : on recule, ce mur était derrière une fenêtre ; l’ombre rapetisse et devient la vieille : le chapeau, son chignon, la cocarde, son écharpe'),n(8,'une vieille usurière','8 → 9 : on continue de reculer jusqu’à la rue (9, 10 et 11 : la suite existante)'),n(12,'il monte chez elle','11 → 12 : la doublure rouge du manteau devient le tapis de l’escalier. 12 → 13 : on monte jusqu’à la porte'),n(13,'la sonnette','13 → 14 : on s’approche, la porte s’entrouvre'),n(14,'la porte s’entrouvre','14 → 15 : la porte cède, le papier éclairé remplit l’image')],
 [n(15,'et c’est fait','15 → 16 : on suit la hache jusqu’au plancher rouge'),n(16,'(crac)','16 → 17 : la fente s’élargit, la lumière dedans devient la porte'),('17 · Lizaveta rentre trop tôt',garde('suite-17-20.jpg',0),'17 → 18 : la même porte passe au rouge',1),('18 · Il frappe encore',garde('suite-17-20.jpg',1),'18 → 19 : on sort par la porte, on court',1)]])
feuille('acte2-raccords-2.jpg',[
 [('19 · Puis il s’enfuit',garde('suite-17-20.jpg',2),'19 → 20 : un mur noir passe, le porche s’ouvre',1),n(20,'le butin sous une pierre','Le rouble du plan 2 roule, la pierre tombe dessus, l’herbe pousse. 20 → 21 : le soleil rouge devient celui de la fièvre'),('21 · La fièvre',garde('suite-21-25.jpg',0),'21 → 22 : ses yeux se ferment ; une allumette éclaire le juge',1)],
 [n(22,'22, 23 · Le juge attend','La porte est ouverte, il peut partir, il reste. 23 → 24 : la fumée fait un rond, c’est la lune'),('30 · Il se dénonce',garde('suite-30-33.jpg',0),'30 → 31 : on plonge dans le blanc de la feuille, c’est la neige',1),n(31,'Huit ans de bagne','31 → 32 : le soleil reste et rougit, la neige devient le fleuve')]])
