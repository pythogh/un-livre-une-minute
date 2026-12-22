"""Une marche humaine, de profil. Le bassin avance à vitesse régulière ; les pas sont plantés d'avance au sol et n'en bougent plus ;
genoux déduits, déroulé talon → plante → pointe, bras portés par la jambe opposée, arrêt avec un dernier pas qui rejoint l'autre.
m = Marche(arrivee, periode, pas) ; m.corps(t) → pièces pour homme(allure=…). Vers la gauche, unités du personnage (700 de haut)."""
import math
from corps import pli
def _s(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def _q(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)
TALON, POINTE, CHEV = -18, 62, 34


def _cheville(X, d):
    """Pied planté, talon à plat en X+TALON : position de la cheville (avant, hauteur) quand il bascule de d degrés (> 0 : pointe levée)."""
    a = math.radians(d); px = TALON if d >= 0 else POINTE; dx, dy = -px, CHEV
    return X+px+dx*math.cos(a)-dy*math.sin(a), dx*math.sin(a)+dy*math.cos(a)


class Marche:
    def __init__(m, arrivee, periode=.56, pas=168, n=10):
        """arrivee : instant où le dernier pied se pose. Abscisse 0 = bassin à l'arrêt."""
        m.P, m.L, m.n = periode, pas, n; m.T = [arrivee+(i-n)*periode for i in range(n+1)]
        m.X = [i*pas for i in range(n)]+[(n-1)*pas+30]; m.fin = (n-1)*pas+15; m.X = [x-m.fin for x in m.X]
        m.t1 = m.T[n-1]; m.v = pas/periode; m.D = 1.42*periode; m.x1 = m.X[n-1]-.44*pas

    def bassin(m, t):
        if t <= m.t1: return m.x1+m.v*(t-m.t1)
        u = min(1, (t-m.t1)/m.D); h = m.v*m.D                         # Hermite : même vitesse au départ, zéro à l'arrivée
        return (2*u**3-3*u*u+1)*m.x1+(u**3-2*u*u+u)*h

    def pied(m, i, t):
        """Pied qui a fait le pas i (dernier posé) : cheville et bascule."""
        P, T = m.P, m.T[i]; suit = i+2 <= m.n; dep = T+1.22*P; att = 0 if i == m.n or m.X[0] == -15 and i < 2 else 17
        roule = lambda t: att*(1-_s(T, T+.17*P, t))-(46*_s(T+.70*P, dep+.10*P, t) if suit else 0)
        if not suit or t <= dep: d = roule(t); return (*_cheville(m.X[i], d), d)
        u = (t-dep)/(m.T[i+2]-dep); d0 = roule(dep); a = _cheville(m.X[i], d0); at2 = 0 if i+2 == m.n else 17; b = _cheville(m.X[i+2], at2)
        d = d0*(1-_s(0, .62, u))+at2*_s(.45, .95, u); w = u+.13*math.sin(2*math.pi*(u-.5))      # lancé puis ralenti
        x = a[0]+(b[0]-a[0])*w; y = a[1]+(b[1]-a[1])*_s(0, .8, u)+20*math.sin(math.pi*u)**1.2
        c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); bas = min(px*s-CHEV*c for px in (TALON, POINTE)); return x, max(y, -bas+5*math.sin(math.pi*u)), d

    def corps(m, t):
        x = m.bassin(t); i = max([k for k in range(m.n+1) if m.T[k] <= t], default=1); i = max(1, i); vit = (1-_q(m.t1, m.t1+m.D, t))*(_s(m.j[0], m.j[1], t) if hasattr(m, 'j') else 1)
        F = {k % 2: m.pied(k, t) for k in (i-1, i)}
        ph = (t-m.T[0])/m.P; H = 342+4.6*(1-vit)-5.5*vit*math.cos(2*math.pi*(ph-.04))
        J = []
        for k in (1, 0):
            X, y, d = F[k]; A = (-(X-x), H-y); L = math.hypot(*A)
            if L > 313: A = (A[0]*313/L, A[1]*313/L)
            J.append((pli((0, 0), A, 158, 156, 1), A, math.radians(d)))
        def main(k):
            rel = (F[k][0]-x)/100; a = 17*rel+2; e = 13+8*vit+9*max(0, rel)*vit; r1, r2 = math.radians(a), math.radians(a+e)
            return 4-124*math.sin(r1)-114*math.sin(r2), -552+124*math.cos(r1)+114*math.cos(r2)
        lean = -2.6*vit+1.1*_s(m.t1, m.t1+.6*m.D, t)*(1-_s(m.t1+.6*m.D, m.t1+1.5*m.D, t))         # il se redresse un peu en s'arrêtant
        return H, J, main(0), main(1), lean, .9*vit*math.cos(2*math.pi*(ph-.02))


class Depart(Marche):
    """Part de l'arrêt : bassin en 0, premier pied levé vers debut + 1.2 période, puis marche régulière."""
    def __init__(m, debut, periode=.56, pas=168, n=16):
        m.P, m.L, m.n = periode, pas, n; m.T = [debut+(i-.6)*periode for i in range(n+1)]; m.X = [-15, 15]+[15+pas*(.72+i) for i in range(n-1)]
        m.v = pas/periode; m.D = 1.42*periode; m.t1 = 1e9; m.j = (m.T[2]-1.15*periode, m.T[2], m.X[2]-.44*pas)

    def bassin(m, t):
        a, b, x = m.j
        if t <= a: return 0.
        if t >= b: return x+m.v*(t-b)
        u = (t-a)/(b-a); return (3*u*u-2*u**3)*x+(u**3-u*u)*m.v*(b-a)

    def corps(m, t):
        if t < m.T[1]: t = m.T[1]
        H, J, a, b, l, k = super().corps(t); return H, J, a, b, l*_s(m.j[0], m.j[1], t), k
