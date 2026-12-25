# SCRIPT: T5_CENTRE
# Mining the odd spot of T4: on the one-room tube the wound-string floor can die while the group has not changed. Scan lam, the string strength, and the loop cap.
# Site matrices for any cap: harmonic polynomials on the unit sphere in four dimensions, built from exact moments, charges by turning about the third axis.
import sys, time; sys.path.insert(0, '../e_old_wall')
import tube
from tube import *
from math import factorial
from itertools import product
def mom(a, b, c, d):                                     # average of n0^a z^b w^c wbar^d, w = x + i y
    if c != d or a % 2 or b % 2: return 0.
    df = lambda k: 1 if k <= 0 else k * df(k - 2); tot = 0; n = a + b + 2 * c
    for k in range(c + 1): tot += factorial(c) / factorial(k) / factorial(c - k) * df(a - 1) * df(b - 1) * df(2 * k - 1) * df(2 * (c - k) - 1)
    den = 1
    for j in range(n // 2): den *= 4 + 2 * j
    return tot / den
ip = lambda f, g: sum(x * y * mom(p[0] + r[0], p[1] + r[1], p[3] + r[2], p[2] + r[3]) for p, x in f.items() for r, y in g.items())
def mul(f, e, c=1.): return {tuple(np.add(p, e)): c * x for p, x in f.items()}
def raisef(f):
    out = {}
    for (a, b, c, d), x in f.items():
        if b: k = (a, b - 1, c + 1, d); out[k] = out.get(k, 0) - b * x
        if d: k = (a, b + 1, c, d - 1); out[k] = out.get(k, 0) + 2 * d * x
    return out
def site(kin, cap2):
    B, deg, q = [], [], []
    for D in range(cap2 + 1):
        for p in product(range(D + 1), repeat=4):
            if sum(p) != D: continue
            f = {p: 1.}
            for _ in range(2):
                for g in B:
                    s = ip(g, f)
                    for k, x in g.items(): f[k] = f.get(k, 0) - s * x
            n = ip(f, f)
            if n > 1e-10: B.append({k: x / n ** .5 for k, x in f.items()}); deg.append(D); q.append(((p[2] - p[3]) << 1) | (D & 1))
    mat = lambda F: np.array([[ip(g, F(f)) for f in B] for g in B]); P = mat(lambda f: mul(f, (0, 0, 1, 0)))
    return dict(K=kin * np.array([D / 2 * (D / 2 + 1) for D in deg]), q=np.array(q), ops=dict(P=(3, P), Z=(1, mat(lambda f: mul(f, (0, 1, 0, 0)))), N0=(1, mat(lambda f: mul(f, (1, 0, 0, 0)))), M=((-1 << 1) | 1, P.T), T=(2, mat(raisef))))
def make(L, lam, g, m, par, cap2):
    c = Tube(L, lam, g, m, par); c.S = site(1., cap2); c.d = len(c.S['q']); return c
if __name__ == '__main__':
    T0 = time.time(); print('check: cap 1/2 again, L 4, lam 4 (want -2.7697398, -2.2934039):', round(make(4, 4., 1., 60, 0, 1).run()[0], 7), round(make(4, 4., 1., 60, 1, 1).run()[0], 7), ' states at cap 1:', len(site(1., 2)['q']), flush=True)
    for cap2, m, Ls, jobs in ((1, 60, (8, 16, 32), [(1., 1.), (2., 1.), (3., 1.), (5., 1.), (8., 1.), (12., 1.), (30., 1.), (5., .1), (5., .3), (2., 4.)]), (2, 60, (8, 16), [(2., 1.), (5., 1.), (12., 1.), (5., 0.)])):
        for lam, g in jobs:
            r = []
            for L in Ls:
                c = make(L, lam, g, m, 0, cap2); e = c.run(5, 1e-6, 8, 2); r.append((make(L, lam, g, m, 1, cap2).run(5, 1e-6, 8)[0] - e[0], e[1] - e[0]))
            print('cap j<=%s lam %-4s string %-3s  centre floor at %s: %s   even tick: %s  dropped %.0e  %.0f s' % (cap2 / 2, lam, g, Ls, ' '.join('%.4f' % a for a, b in r), ' '.join('%.4f' % b for a, b in r), c.err, time.time() - T0), flush=True)
