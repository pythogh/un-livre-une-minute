"""Production locale en lots. Aucun accès réseau, aucune écriture dans img."""
import argparse
import hashlib
import json
import math
import re
import runpy
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from atelier import controle, raccords, cadence
from book import load_books
from v3 import rendu
from v4 import MODELES, ROOT, HERE, SOURCES, composer, R


def planche(items, dest, cols=5, width=216):
    cols = min(cols,len(items))
    h = round(width*1360/1080)
    sheet = Image.new('RGB',(cols*(width+12)+12, math.ceil(len(items)/cols)*(h+36)+12),'#f8f2e5')
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default(size=16)
    for i,(label,file) in enumerate(items):
        x,y = 12+i%cols*(width+12),12+i//cols*(h+36)
        with Image.open(file) as im:
            sheet.paste(im.resize((width,h),Image.Resampling.LANCZOS),(x,y))
        draw.text((x,y+h+5),label,font=font,fill='#251f25')
    sheet.save(dest,quality=91)


def catalogue(dest):
    books = load_books((ROOT/'index.html').read_text())
    refs = {}
    for c,k in zip('KCH',('kafka','camus','horla')):
        for j,p in enumerate(books[k]['P'],1):
            refs[f'{c}{j:02}'] = ROOT/'img'/f'{p[3]}_{p[4]//2}.jpg'
    planche([(m['ref']+'  '+n,refs[m['ref']]) for n,m in MODELES.items()],dest/'references.jpg',7,192)
    planche(list(refs.items()),dest/'archives.jpg',9,140)


def verifier(f):
    m = MODELES[f['modele']]
    subject = f.get('sujet',m['sujet'])
    if subject=='portrait':
        x,y,z = f.get('cadre',(540,686,1.27))
        if not .65<=z<=1.5 or x-170*z<0 or x+170*z>1080 or y-240*z<0 or y+290*z>1360:
            raise ValueError('Portrait hors gabarit')
    elif subject=='loin':
        x,y,h = f.get('cadre',(540,1120,510))
        if not 80<=h<=880 or h>y or y>1340 or min(x,1080-x)<.18*h:
            raise ValueError('Silhouette hors gabarit')
    if f.get('classe','modele') not in ('modele','variante','original'):
        raise ValueError('Classe inconnue')


def edition(data):
    plans = []
    for j,f in enumerate(data['plans'],1):
        if isinstance(f,str):
            f = dict(modele=f)
        if f.get('essais',0)>=2:
            if not f.get('repli'):
                raise ValueError(f'Plan {j} : choisir un modèle de repli')
            f = {**{k:f[k] for k in ('acteur','duree','fps','numero','titre') if k in f},'modele':f['repli']}
        if 'acteur' in f:
            f = {**data['acteurs'][f['acteur']],**f}
        verifier(f)
        plans.append(f)
    if not plans:
        raise ValueError('Épisode vide')
    return plans


def empreinte(files):
    h = hashlib.sha256()
    for file in files:
        h.update(file.read_bytes())
    return h.hexdigest()


def lot(data,dest,mode,selection=None,plugin=None):
    plans = edition(data)
    ids = [f.get('numero',j) for j,f in enumerate(plans,1)]
    if any(type(n) is not int or n<1 for n in ids) or ids != sorted(set(ids)):
        raise ValueError('Numéros du storyboard attendus en ordre croissant, sans doublon')
    nums = selection or (data['pilotes'] if mode=='pilotes' else ids)
    if not nums or any(n not in ids for n in nums):
        raise ValueError('Sélection invalide')
    stage = 'fixe' if mode=='pilotes' else mode
    dest = dest/stage
    dest.mkdir(exist_ok=True,parents=True)
    modules = runpy.run_path(str(plugin))['MODULES'] if plugin else {}
    palette = data['palette']
    R.use_palette(*palette,shadow='#19151b')
    files = [HERE/name for name in ('v3.py','v4.py','riso.py','mouvements.py','compositions.tsv','atelier_v4.py')]
    files.extend(sorted((SOURCES['H'].parent/'dessin').glob('*.py')))
    files.extend([HERE/'pilote_v3.py',HERE/'render.py'])
    engine = empreinte(files+list(SOURCES.values())+([plugin] if plugin else []))
    stats, alerts, thumbs, frames, times = {},[],[],[],[]
    noise = np.random.default_rng(42).normal(0,8,(680,540,1))
    noise = (noise+np.maximum(0,noise-10)*4).astype('int16')
    hits = 0
    for j,f in zip(ids,plans):
        key = hashlib.sha256(json.dumps([engine,f,palette,stage],sort_keys=True).encode()).hexdigest()
        folder = dest/f'{j:02}'/key[:20]
        manifest = folder/'controle.json'
        if j not in nums and not manifest.exists():
            continue
        if mode=='pilotes' and j not in nums:
            continue
        if manifest.exists():
            info = json.loads(manifest.read_text())
            paths = [folder/p for p in info['fichiers']]
            if not all(p.is_file() for p in paths):
                manifest.unlink()
        if not manifest.exists():
            if j not in nums:
                continue
            plan = composer(f,modules=modules)
            info = rendu(plan,folder,stage,1 if stage=='final' else .5)
            paths = sorted(folder.glob('*.jpg'))
            for path in paths:
                src = path.with_suffix('.png') if stage=='final' else path
                with Image.open(src) as im:
                    rgb = np.asarray(im.convert('RGB').resize((540,680),Image.Resampling.LANCZOS))
                Image.fromarray((rgb+noise).clip(0,255).astype('uint8')).save(path,quality=92,subsampling=0)
            info['fichiers'] = [p.name for p in paths]
            info['cle'] = key
            manifest.write_text(json.dumps(info))
        else:
            hits += 1
        stats[j] = info
        ms = round(1000*info['duree'])
        if len(paths)!=info['images'] or (stage=='final' and len(paths)!=info['n']):
            raise ValueError(f'Plan {j} incomplet')
        for a in controle(paths,ms,info['pauses']):
            alerts.append(f'{j:02} {a}')
        thumbs.append((f"{j:02}  {f.get('titre', f['modele'])}",paths[len(paths)//2]))
        if stage=='final':
            for p in paths:
                with Image.open(p) as im:
                    frames.append(im.resize((270,340)))
            times.extend(cadence(ms,len(paths)))
    if stage!='fixe':
        for a,b,nom,seuil in data.get('raccords',[]):
            if a in stats and b in stats:
                alerts.extend(raccords(stats,[(a,b,nom,seuil)]))
            else:
                alerts.append(f'Raccord {a}-{b} incomplet')
    planche(thumbs,dest/'planche.jpg',4 if len(thumbs)<=4 else 6)
    if frames:
        frames[0].save(dest/'lecture.webp',save_all=True,append_images=frames[1:],duration=times,loop=0,quality=78)
    rapport = dict(plans=list(stats),cache=hits,alertes=alerts,images=sum(s['images'] for s in stats.values()),
                   manquants=sorted(set(ids)-stats.keys()),
                   repartition={c:sum(f.get('classe','modele')==c for f in plans) for c in ('modele','variante','original')},
                   dossiers={j:f"{j:02}/{s['cle'][:20]}" for j,s in stats.items()})
    (dest/'bilan.json').write_text(json.dumps(rapport,ensure_ascii=False,indent=2))
    print(dest,rapport['images'],'images,',hits,'plans réutilisés, alertes',alerts)
    return rapport


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['catalogue','pilotes','fixe','essai','final'])
    parser.add_argument('fiche',nargs='?',type=Path)
    parser.add_argument('plans',nargs='*',type=int)
    parser.add_argument('--modules',type=Path)
    opt = parser.parse_args()
    base = ROOT/'out'/'v4'
    base.mkdir(exist_ok=True,parents=True)
    if opt.mode=='catalogue':
        catalogue(base)
    else:
        if not opt.fiche:
            parser.error('Fiche JSON requise')
        data = json.loads(opt.fiche.read_text())
        if not re.fullmatch('[a-z0-9_-]+',data['id']):
            parser.error('Identifiant invalide')
        lot(data,base/data['id'],opt.mode,opt.plans,opt.modules)
