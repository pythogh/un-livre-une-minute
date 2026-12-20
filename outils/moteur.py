"""Plans · rendu local des calques, sans navigateur. Voir moteur.md."""
import json
from dataclasses import dataclass
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from time import perf_counter

from PIL import Image
import riso as R
from render import check_edges


@dataclass
class Calque:
    dessin: object                   # fragment SVG ou fonction de t
    sticker: bool = True
    position: object = None          # déplacement en pixels après rendu
    marge: int = 0
    bords: tuple = ()
    graine: int = 5
    repere: object = None            # point local à suivre, avant déplacement
    finition: str = 'propre'
    ombre: tuple = (13,19,10,.36)


@dataclass
class Plan:
    duree: float
    calques: dict
    fps: float = 8
    pauses: tuple = ()                       # intervalles normalisés intentionnels

    def __post_init__(self):
        if self.duree <= 0 or self.fps <= 0 or not self.calques:
            raise ValueError('Durée, cadence ou calques invalides')
        if any(not 0 <= a < b <= 1 for a,b in self.pauses):
            raise ValueError('Pause hors du plan')

    @property
    def n(self):
        return max(2,round(self.duree*self.fps))


def valeur(obj, t):
    return obj(t) if callable(obj) else obj


def rendu(plan, dossier, mode='final', echelle=1):
    """Le mode fixe rend la pose médiane, le mode essai trois instants."""
    import resvg_py
    if mode not in ('fixe','essai','final') or echelle not in (1,.5):
        raise ValueError('Mode ou échelle inconnu')
    if mode == 'final' and echelle != 1:
        raise ValueError('Le rendu final exige la pleine taille')
    dossier = Path(dossier)
    dossier.mkdir(parents=True,exist_ok=True)
    debut = perf_counter()
    n = plan.n
    indices = {'fixe':[n//2], 'essai':sorted({0,n//2,n-1}), 'final':range(n)}[mode]
    w,h = int(R.W*echelle),int(R.H*echelle)
    stats = dict(mode=mode, n=n, duree=plan.duree, pauses=plan.pauses, reperes={}, bords=0)
    manifest = dossier/'plan.json'
    manifest.unlink(missing_ok=True)
    static = {}

    @lru_cache(maxsize=10)
    def raster(doc, m):
        doc = doc.replace('Liberation Mono, monospace','Courier New').replace('Liberation Sans Narrow, sans-serif','Arial').replace('Liberation Sans, sans-serif','Arial')
        fonts = Path('/System/Library/Fonts/Supplemental')
        data = resvg_py.svg_to_bytes(svg_string=doc,width=w+2*m,height=h+2*m,
                                     font_dirs=[str(fonts)] if fonts.exists() else [])
        return Image.open(BytesIO(data)).convert('RGBA')

    for i in indices:
        t = i/(n-1)
        frame = Image.new('RGBA',(w,h),R.PAPER)
        for nom,c in plan.calques.items():
            x,y = valeur(c.position,t) if c.position else (0,0)
            m = round(c.marge*echelle)
            offset = round(x*echelle)-m, round(y*echelle)-m
            if c.position and max(abs(x),abs(y)) > c.marge and c.bords:
                raise ValueError(f"{nom} marge insuffisante pour le déplacement {(x,y)}")
            if nom not in static:
                R.use_finish(c.finition)
                raw = valeur(c.dessin,t)
                doc = R.doc(raw,c.graine,c.sticker,c.ombre,wob=0 if c.sticker else 3.5)
                doc = R.with_bleed(doc,c.marge)
                if not callable(c.dessin):
                    static[nom] = raster(doc,m)
            im = static[nom] if nom in static else raster(doc,m)
            if c.bords:
                spans = [(side,int(a*echelle),round(b*echelle)) for side,a,b in c.bords]
                check_edges(im, spans, offset=offset, size=(w,h), label=f'{dossier.name} {nom} image {i}')
                stats['bords'] += 1
            if c.repere is not None and (i == 0 or i == n-1):
                px,py = valeur(c.repere,t)
                stats['reperes'].setdefault(nom,{})['debut' if i==0 else 'fin'] = [px+x,py+y]
            frame.alpha_composite(im,offset)
        frame=frame.convert('RGB')
        if echelle == 1:
            frame.save(dossier/f'{i:03}.png')
            frame=frame.resize((540,680),Image.Resampling.LANCZOS)
        frame.save(dossier/f'{i:03}.jpg',quality=86,optimize=True)
    stats.update(images=len(indices),rasterisations=raster.cache_info().misses,
                 secondes=round(perf_counter()-debut,2))
    manifest.write_text(json.dumps(stats,ensure_ascii=False,indent=2))
    raster.cache_clear()
    return stats
