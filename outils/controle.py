"""Contrôle, aperçu et préparation locale d'une sélection. Voir moteur.md."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import shutil
import tempfile

from PIL import Image, ImageChops, ImageDraw, ImageStat

from book import load_books, img_name, slug

ROOT = Path(__file__).resolve().parents[1]


def cadence(ms,n):
    if n == 1:
        return [ms]
    end = min(100,round(.05*ms))
    cuts = [round(i*(ms-end)/(n-1)) for i in range(n)]+[ms]
    return [b-a for a,b in zip(cuts,cuts[1:])]


def index_ancien(p,ms):
    n = p[4]
    seq = p[6] if len(p)>6 else None
    if len(p)>7 and p[7]=='once':
        ends = cadence(round(p[0]*1000),n)
        for j,d in enumerate(ends):
            if ms<d:
                return j
            ms -= d
        return n-1
    if seq:
        for i,s in enumerate(seq):
            if ms<round(1000*s):
                return i
        return len(seq)+int((ms-round(1000*seq[-1]))/125)%(n-len(seq))
    return (ms//125)%n


def controle(paths,ms,pauses=()):
    if not paths or ms<=0 or min(cadence(ms,len(paths)))<=0:
        raise ValueError('Nombre ou durée invalide')
    h,thumbs=[],[]
    for file in paths:
        with Image.open(file) as im:
            if im.size!=(540,680) or im.mode!='RGB':
                raise ValueError(f'Format inattendu {file}')
            im.load()
            h.append(hashlib.sha256(im.tobytes()).digest())
            mini=im.resize((135,170))
            thumbs.append(mini)
    n=len(h)
    alerts=[]
    if n>1:
        scores=[ImageChops.difference(a,b) for a,b in zip(thumbs,thumbs[1:])]
        tail=0
        for v in reversed(scores):
            if max(ImageStat.Stat(v).mean)>.32 or max(hi for _,hi in v.getextrema())>=20:
                break
            tail+=1
        if tail and sum(cadence(ms,n)[-tail-1:])>=350 and not any(a<=(n-tail-1)/(n-1) and b>=1 for a,b in pauses):
            alerts.append('fin presque fixe sur %d images'%(tail+1))
        for period in range(2,n//2+1):
            if len(set(h[:period]))>1 and h[period:]==h[:-period]:
                alerts.append(f'boucle exacte de {period} images')
                break
    return alerts


def raccords(dossiers,regles):
    alerts=[]
    for a,b,nom,seuil in regles:
        x=dossiers[a]['reperes'][nom]['fin']
        y=dossiers[b]['reperes'][nom]['debut']
        distance=math.dist(x,y)
        if distance>seuil:
            alerts.append(f'{a} → {b} {nom} écart {distance:.1f} px')
    return alerts


def planche(items,dest):
    w,h=270,340
    for j in range(0,len(items),8):
        batch=items[j:j+8]
        sheet=Image.new('RGB',(min(4,len(batch))*(w+12)+12,math.ceil(len(batch)/4)*(h+40)+12),'#f8f2e5')
        draw=ImageDraw.Draw(sheet)
        for k,(i,path) in enumerate(batch):
            x=12+k%4*(w+12)
            y=12+k//4*(h+40)
            with Image.open(path) as im:
                sheet.paste(im.resize((w,h)),(x,y))
            draw.text((x+3,y+h+3),f'{i:02}',fill='#201f21',font_size=21)
        sheet.save(dest/f'lot-{j//8+1:02}.jpg',quality=92)


def compare(paths,old,p,dest):
    frames=[]
    ms=round(p[0]*1000)
    # Union des changements des deux versions pour éviter de sauter un geste court.
    boundaries={0,ms}
    for size,once in [(len(paths),True),(len(old),len(p)>7 and p[7]=='once')]:
        if once:
            t=0
            for dt in cadence(ms,size):
                t+=dt
                boundaries.add(t)
    if len(p)<=7 or p[7]!='once':
        seq=[round(s*1000) for s in (p[6] or [])] if len(p)>6 else []
        boundaries.update(x for x in seq if 0<x<ms)
        boundaries.update(range(seq[-1] if seq else 0,ms,125))
    cuts=sorted(boundaries)
    new=[p[0],None,None,None,len(paths),'',None,'once']
    for t in cuts[:-1]:
        pair=Image.new('RGB',(728,478),'#f8f2e5')
        draw=ImageDraw.Draw(pair)
        for x,files,spec,label in [(0,old,p,'AVANT'),(368,paths,new,'APRÈS')]:
            with Image.open(files[index_ancien(spec,t)]) as im:
                pair.paste(im.resize((360,453)),(x,25))
            draw.text((x+8,4),label,fill='black',font_size=15)
        frames.append(pair)
    frames[0].save(dest,save_all=True,append_images=frames[1:],loop=0,quality=86,
                   duration=[b-a for a,b in zip(cuts,cuts[1:])])


def atelier(livre,selection,source=None,comparatif=False,preparer=False,root=ROOT):
    html=(root/'index.html').read_text()
    books=load_books(html)
    entry=books[livre]
    folder=slug(entry)
    dest=root/'out'/'controle'/folder
    dest.mkdir(parents=True,exist_ok=True)
    alertes,items,ready,metas=[],[],{},{}
    total=0
    if preparer and not source:
        raise ValueError('Indiquer --source')
    for i in selection or range(1,len(entry['P'])+1):
        if not 1<=i<=len(entry['P']):
            raise ValueError(i)
        p=entry['P'][i-1]
        old=[root/'img'/f'{p[3]}_{j}.jpg' for j in range(p[4])] if p[3] else []
        if not source and not old:
            continue
        if source:
            d=source/str(i)
            meta=json.loads((d/'plan.json').read_text())
            metas[i]=meta
            if round(meta['duree']*1000)!=round(p[0]*1000):
                raise ValueError(f'Plan {i} durée différente du storyboard')
            final=meta['mode']=='final'
            if final and (meta.get('images',meta['n'])!=meta['n'] or meta['n']<2):
                raise ValueError(f'Plan {i} incomplet')
            if not final and (preparer or comparatif):
                raise ValueError('Rendu final requis')
            paths=[d/f'{j:03}.jpg' for j in range(meta['n'])] if final else [d/f"{meta['n']//2:03}.jpg"]
        else:
            paths=old
        notes=controle(paths,round(p[0]*1000),metas.get(i,{}).get('pauses',()))
        if not source and (len(p)<8 or p[7]!='once'):
            notes=[msg for msg in notes if not msg.startswith('boucle')]
        alertes.extend(f'{i:02} {a}' for a in notes)
        total+=len(paths)
        items.append((i,paths[len(paths)//2]))
        if comparatif and source and old:
            compare(paths,old,p,dest/f'{i:02}.webp')
        if preparer:
            name=img_name(entry,i)
            ready[i]=(name,paths)
            suffix=p[8:]
            p[3:]=[name,len(paths),'',None,'once']+suffix
    if source and (source/'raccords.json').exists():
        rules=json.loads((source/'raccords.json').read_text())
        alertes+=raccords(metas,[r for r in rules if r[0] in metas and r[1] in metas])
    planche(items,dest)
    if preparer:
        if alertes:
            print("À relire avant intégration",alertes)
        # Répertoire autonome hors de l'arbre publié. Seule la ligne du livre est remplacée.
        start=html.index('/*BOOKS*/')
        key=json.dumps(livre,ensure_ascii=False)
        pos=html.index('\n'+key+':',start)+1
        end=html.index('\n',pos)
        line=key+': '+json.dumps(entry,ensure_ascii=False)+(',' if html[pos:end].endswith(',') else '')
        updated=html[:pos]+line+html[end:]
        if load_books(updated)!=books:
            raise ValueError('Écart de catalogue')
        with tempfile.TemporaryDirectory(dir=dest) as tmp:
            package=Path(tmp)/'publication'
            for i,(name,paths) in ready.items():
                target=package/'img'/folder
                target.mkdir(exist_ok=True,parents=True)
                for j,file in enumerate(paths):
                    shutil.copyfile(file,package/'img'/f'{name}_{j}.jpg')
            (package/'index.html').write_text(updated)
            (package/'selection.json').write_text(json.dumps({
                'livre':livre, 'plans':list(ready), 'index_sha256':hashlib.sha256(html.encode()).hexdigest(),
                'alertes':alertes},ensure_ascii=False,indent=2))
            package.rename(dest/('publication-'+Path(tmp).name))
    bilan=dict(plans=len(items),images=total,alertes=alertes)
    (dest/'bilan.json').write_text(json.dumps(bilan,ensure_ascii=False,indent=2))
    return bilan


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('livre')
    parser.add_argument('plans',type=int,nargs='*')
    parser.add_argument('--source',type=Path)
    parser.add_argument('--comparatif',action='store_true')
    parser.add_argument('--preparer',action='store_true')
    print(atelier(**{('selection' if k=='plans' else k):v for k,v in vars(parser.parse_args()).items()}))
