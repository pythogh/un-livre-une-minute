"""Compositions paramétrables sur le moteur. Voir moteur.md."""
import csv
import runpy
import sys
from functools import lru_cache
from math import sin, pi
from pathlib import Path
from xml.sax.saxutils import escape

import riso as R
import mouvements as M
from moteur import Calque, Plan

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
with (HERE/'compositions.tsv').open(encoding='utf8') as f:
    MODELES = {row['id']: row for row in csv.DictReader(f, delimiter='\t')}
SOURCES = {k: next((ROOT/'livres').glob(p)) for k,p in
           zip('KCH', ('01*/*.py','02*/dessin/cam.py','03*/*.py'))}
EXPRESSIONS = dict(calme=('droits','fine'), inquiet=('tristes','moue'),
                   joie=('arques','sourire'), surprise=('leves','ouverte'),
                   colere=('fronces','fine'))


@lru_cache(None)
def source(code):
    # Ces bibliothèques historiques initialisent une palette à l'import.
    old = R.C1,R.C2,R.INK,R.PAPER,R.SHADOW
    paths = sys.path[:]
    try:
        return runpy.run_path(str(SOURCES[code]))
    finally:
        sys.path[:] = paths
        R.use_palette(*old)


def dessin(code, nom, *args):
    lib = source(code)
    svg = lib[nom](*args)
    # Substitution simultanée, y compris si les deux encres sont inversées.
    return (svg.replace(lib['C1'],'__c1__').replace(lib['C2'],'__c2__')
            .replace('__c1__',R.C1).replace('__c2__',R.C2))


def portrait(t, fiche, duree):
    x,y,z = fiche.get('cadre',(540,686,1.27))
    sourcils,bouche = EXPRESSIONS[fiche.get('expression','calme')]
    visage = dict(sourcils=sourcils,bouche=bouche)
    visage.update(fiche.get('visage',{}))
    yeux = dict(duree=duree,arrivee=fiche.get('regard',(8,-3)),
                clignements=fiche.get('clignements',(.42,)))
    tete = M.visage(t,0,0,1,yeux=yeux,voix=fiche.get('voix'),**visage)
    habit = R.reperage('M-290 900L-268 309Q-261 240 -77 200L0 279L80 200Q262 241 268 310L296 900Z',
                       fiche.get('habit',R.C2))
    col = f'<path d="M-89 198L0 256L88 198L121 226L46 304L0 264L-45 304L-117 226Z" fill="{R.PAPER}" stroke="{R.INK}" stroke-width="5"/>'
    return M.groupe(tete+habit+col,x,y+M.respiration(t),zoom=z,pivot=(0,0))


def sujet(nom, code, t, f, duree):
    k = round(3*t)
    if nom == 'portrait':
        return portrait(t,f,duree)
    if nom == 'dos':
        return M.groupe(f'<path fill="{R.INK}" d="M215 1470L237 1160Q245 1075 445 1010L445 956Q383 885 389 770C389 568 700 569 696 779Q697 883 636 952L636 1011Q826 1071 843 1160L866 1470Z"/>',y=M.respiration(t))
    if nom == 'loin':
        p = R.Pen(52)
        R.silhouette(p,*f.get('cadre',(540,1120,510)),pose=2,back=R.C2)
        return p.svg()
    if nom == 'son':
        mot = escape(f.get('texte','DONG'))
        taille = min(224,1350/max(1,len(mot)))
        return M.groupe(f'<text x="540" y="748" font-family="Arial" font-weight="bold" text-anchor="middle" font-size="{taille}" fill="{R.PAPER}" stroke="{R.INK}" stroke-width="7">{mot}</text>',angle=-6,zoom=.92+.13*sin(pi*t))
    args = dict(carafe=(1,),sun=(1,0),house=(True,),ship=(0,),
                page_turn=(t,),floating_rose=(t,),swimmers=(t,),trio=(t,))
    return dessin(code,nom,*args.get(nom,(k,)))


def effet(nom,t):
    if nom in ('rai','lueur','reflet'):
        dx = 180*M.doux(t) if nom=='rai' else 130*sin(pi*t)
        col = R.INK if nom=='rai' else R.PAPER
        alpha = M.lumiere(t,.19) if nom=='lueur' else .17
        w = 80 if nom=='reflet' else 490
        return M.groupe(f'<path d="M530 -50h{w}l-630 1500h-{w}Z" fill="{col}"/>',dx,opacite=alpha)
    if nom=='pluie':
        return ''.join(f'<path d="M{(j*157-350*t)%1200} {(j*79+740*t)%1500-80}l-25 55" stroke="{R.PAPER}" stroke-width="4"/>' for j in range(110))
    if nom=='ondes':
        return ''.join(f'<circle cx="540" cy="680" r="{80+135*j+130*t}" fill="none" stroke="{R.INK}" stroke-width="6"/>' for j in range(6))
    args = dict(vagues=(981,),oiseaux=(110,129),vapeur=(476,729),
                poussiere=(112,84,857,970),rayons=(540,680),eclat=(812,445,.7),
                etoiles=([(196,167,.5),(486,95,.36),(760,242,.68)],))
    return getattr(M,nom)(t,*args[nom])


def composer(f, acteurs=None, modules=None):
    """Les modules du livre sont des fonctions (t, fiche) -> fragment SVG."""
    modules = modules or {}
    mode = MODELES[f['modele']]
    code = mode['ref'][0]
    duree = f.get('duree',2)
    perso = {**(acteurs or {}).get(f.get('acteur'),{}),**f}
    R.use_finish('propre')
    native = code=='H' and f.get('natif',mode['sujet']!='portrait')
    if native and not {'sujet','decor','effets','texte','repere','bords','arguments'}.intersection(f):
        layers = calques_horla(int(mode['ref'][1:]),perso,modules)
        return Plan(duree,layers,f.get('fps',8),tuple(f.get('pauses',[])))
    decor = f.get('decor',mode['decor'])
    args = {'flat_bg':[R.C1],'cell_bg':[True],'library_bg':[mode['id']=='livre']}
    bg = (modules[decor](0,f) if decor in modules else
          dessin(code,decor,*f.get('arguments',args.get(decor,[]))))
    layers = {'fond':Calque(bg+R.toile(.38)+R.gaufrage(.42),False,graine=3)}
    nom = f.get('sujet',mode['sujet'])
    if nom!='-':
        def actor(t):
            return modules[nom](t,perso) if nom in modules else sujet(nom,code,t,perso,duree)
        borders = []
        if nom in ('portrait','dos'):
            x = perso.get('cadre',(540,))[0] if nom=='portrait' else 540
            borders = [('bottom',x-40,x+40)]
        fixed = nom in ('loin','ship','carafe','sun','house') and nom not in modules
        layers['sujet'] = Calque(actor(.5) if fixed else actor,
            bords=f.get('bords',borders),repere=f.get('repere'),graine=7)
    for name in f.get('effets',[mode['effet']]):
        layers[name] = Calque(lambda t,n=name: modules[n](t,f) if n in modules else effet(n,t),False)
    return Plan(duree,layers,f.get('fps',8),tuple(f.get('pauses',[])))


@lru_cache(None)
def atelier_horla():
    """Charge les calques publiés, sans exécuter le programme de rendu."""
    from importlib import import_module
    path = SOURCES['H'].parent/'dessin'
    old = R.C1,R.C2,R.INK,R.PAPER,R.SHADOW
    paths = sys.path[:]
    try:
        sys.path.insert(0,str(path))
        R.use_palette('#7b3fe4','#7fd6c2',shadow='#000000')
        module = import_module('generer')
        if Path(module.__file__).resolve().parent != path.resolve():
            raise ImportError('Conflit de modules dans le dossier dessin')
        return module
    finally:
        sys.path[:] = paths
        R.use_palette(*old)


def calques_horla(numero,fiche,modules):
    from dataclasses import replace
    engine = atelier_horla()
    old = R.C1,R.C2,R.INK,R.PAPER,R.SHADOW
    try:
        R.use_palette('#7b3fe4','#7fd6c2',shadow='#000000')
        plan = engine.plan(numero)
    finally:
        R.use_palette(*old)

    def convert(raw):
        return (raw.replace('#7b3fe4','__v4a__').replace('#7fd6c2','__v4b__')
                .replace('__v4a__',R.C1).replace('__v4b__',R.C2))

    def wrap(raw):
        if not callable(raw):
            return convert(raw)
        def animation(t):
            target = R.C1,R.C2,R.INK,R.PAPER,R.SHADOW
            try:
                R.use_palette('#7b3fe4','#7fd6c2',shadow='#000000')
                svg = raw(t)
            finally:
                R.use_palette(*target)
            return convert(svg)
        return animation

    changes = fiche.get('calques',{})
    unknown = changes.keys()-plan.calques.keys()
    if unknown:
        raise ValueError(f'Calques absents {unknown}')
    layers = {}
    for key,c in plan.calques.items():
        name = changes.get(key)
        if name=='-':
            continue
        drawing = (lambda t,n=name: modules[n](t,fiche)) if name else wrap(c.dessin)
        layers[key] = replace(c,dessin=drawing)
    return layers
