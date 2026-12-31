"""Livre 2 · 19 → 22, deux idées où un seul geste fait le choc (images fixes, étape par étape, à juger).
H : le soleil abattu. Il remplissait l'image ; au premier coup il tombe comme une pierre dans la mer, et c'est la nuit. Les quatre autres coups : quatre étoiles.
I : le recul. On est tout contre le couteau ; à chaque coup, on est projeté beaucoup plus loin.
PYTHONPATH=outils python3 …/tirs5.py"""
from tirs import *
import lot25 as L25
OUT = 'out/camus-tirs5'; BR_ = L16.BR
NUITS = {JA: '#132f57', JO: '#10284b', JF: '#0c2040', BF: '#0b1f3d', BL: '#0b1a33', CR: '#6f9fd8', PAP: '#6f9fd8', '#17508f': '#0f2747', '#1b5ca4': '#122d52', '#2f7fd2': '#17386a', '#4a93dd': '#1d447c', '#6faae6': '#2a568f', '#a9cdf2': '#3f6ea8', '#123a70': '#081730', INK: '#050a14', BN: '#0a1830', '#14294b': '#0a1830', '#17315a': '#0c1e3c', '#3a3438': '#10203a'}
def sombre(s, M):
    for i, a in enumerate(M): s = s.replace(f'"{a}"', f'"@{i}@"')
    for i, a in enumerate(M): s = s.replace(f'"@{i}@"', f'"{M[a]}"')
    return s
def decor(A, X, Y, nuit=False, soleil=True):
    """Toute la plage, sans personne, dans le cadre voulu : écran = (X + A x, Y + A y)."""
    t = 41.1; z = G_.z17(t); r = A/z; s = plage_vide(t)
    if not soleil: s = re.sub(r'<ellipse cx="[\d.]+" cy="[\d.]+" rx="(\d+\.?\d*)" ry="\1" fill="#ffb612"[^>]*/>', '', s, count=1)
    s = s.replace('M-900 -900H2000V2300H-900Z', 'M-9000 -9000H9000V9000H-9000Z').replace('M-900 420H2000V2300H-900Z', 'M-9000 420H9000V9000H-9000Z')
    s = g(f'translate({X-r*540*(1-z):.2f} {Y-r*760*(1-z):.2f}) scale({r:.5f})', s); return sombre(s, NUITS) if nuit else s
def gens(t, nuit=False):
    """Le rocher, les ombres et les deux hommes, comme à la fin du 19."""
    o = L16.ombre
    if nuit: L16.ombre = lambda *q, **k: ''                    # plus de soleil, plus d'ombre
    try: s = L25.sans_tir(lambda: L16.scene(t, 0))
    finally: L16.ombre = o
    for a, b in L23.APRES: s = s.replace(a, a+b)
    s = re.sub(r'<path d="M0 -26L40 -60L58[^>]*/>', '', s)
    if nuit: s = s.replace(f'"{JF}"', '"#0c2040"').replace(f'"{teinte(JF, BR_, .55)}"', '"#081730"').replace('"#1b2f52"', '"#3f6ea8"'); s = re.sub(r'(<g transform="matrix\([^"]*"[^>]*>.*?</g>)', lambda m: m[1], s)
    return s
def cadre(t): _, Z, V = L11.vue19(t); a = V(0, 0); b = V(1000, 0); return (b[0]-a[0])/1000, *a
def etoile(x, y, k): return el(x, y, 34*k, 34*k, '#2a568f')+g(f'translate({x} {y}) scale({k})', p('M0 -44Q5 -7 40 0Q7 5 0 44Q-5 7 -40 0Q-7 -5 0 -44Z', JA))
ET = [(300, 190, 1.0), (560, 120, .8), (820, 250, .9), (150, 380, .75), (660, 370, .85)]


def H(k):
    t = (43.95, 44.24, 44.42, 46.5)[k]; A = cadre(t); hz = A[2]+A[0]*420
    if k == 0: return fond(JA)+gens(43.05)
    s = decor(*A, nuit=True, soleil=False)
    if k == 1: s += el(440, 860, 700, 700, JA)                       # il remplissait tout : il se ramasse et tombe
    if k == 2:
        s += clip(f'M-10 -10H1100V{hz:.0f}H-10Z', el(400, hz+40, 190, 190, JA)); r = random.Random(3)
        s += ''.join(g(f'translate({400+sg*x} {hz+3:.0f}) scale({sg*k_} {k_})', p('M-16 0C-8 -70 14 -128 66 -150C40 -112 26 -62 22 0Z', '#a9cdf2')+el(84, -160, 9, 11, '#a9cdf2')) for sg in (-1, 1) for x, k_ in ((192, 1.0), (222, .62), (246, .36)))
        s += ''.join(tr(f'M{400-w:.0f} {hz+y:.0f}H{400+w:.0f}', JA, 7) for y, w in ((14, 170), (32, 120), (52, 84), (74, 46)))
    s += gens(t, True)
    return s+''.join(etoile(*e) for e in (ET[:1] if k == 2 else ET if k == 3 else []))


def I_(k):
    if k == 0:                                                 # tout contre le couteau
        t = 43.6; A = cadre(t); px, py = L11.sur_lame(t, *L11.REFLET); x, y = A[1]+A[0]*px, A[2]+A[0]*py; return fond(JA)+g(f'translate(540 560) scale(5.2) translate({-x:.1f} {-y:.1f})', gens(t))
    t = 46.2; A = cadre(t); z = (None, .62, .34, .20)[k]; cx, cy = A[1]+A[0]*560, A[2]+A[0]*860; T = (540-z*cx, 760-z*cy)
    s = decor(A[0]*z, T[0]+z*A[1], T[1]+z*A[2]); return s+g(f'translate({T[0]:.1f} {T[1]:.1f}) scale({z})', gens(t))


L_ = [('H · le soleil abattu', H, ('juste avant', '« il tire »', 'aussitôt après', '« encore quatre fois »')), ('I · le recul', I_, ('juste avant', '« il tire »', '« encore… »', '« …quatre fois »'))]
def dessine(k): k = int(round(k)); return L_[k//4][1](k % 4)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(8))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 700, 881, 26; im = Image.new('RGB', (4*w+5*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for j, (n, _, T) in enumerate(L_):
        for i in range(4): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(4*j+i):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), (n+' · ' if not i else '')+T[i], font=f, fill='#241e21')
    im.save('out/envoi/coups-de-feu-un-seul-geste.jpg', quality=91)
