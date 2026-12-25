# SCRIPT: g2_price_curve
# Follow-up to g1_helper: the price curve below the single-defect level, a counter helper for
# comparison, and the 4_memory door helper done with a kept ratio (no overflow).
import numpy as np
from scipy.linalg import eigh_tridiagonal
OUT = '../r2_open/g2_price_curve.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
q = 5.0
G = (q-1)/(q+1); t = np.log(q); wall = np.arcsin(G)
a_same, w_hill, v_val = np.sqrt(q)/(q+1), q/(q+1), 1/(q+1)
def bond(s1, s2):
    if s1 == s2: return a_same
    return w_hill if s1 > 0 else v_val
def bonds(s):
    s = np.asarray(s, float)
    return 1.0/np.sqrt((1 + q**(-s[:-1]))*(1 + q**(s[1:])))
def slowest(s):
    a = bonds(s); n = len(s)
    lam = eigh_tridiagonal(np.zeros(n), a, eigvals_only=True, select='i', select_range=(n-1, n-1))[0]
    return np.arccos(min(lam, 1.0))
def thresholds(lam0):
    disc = lam0**2 - 4*a_same**2
    dm = (lam0 - np.sqrt(disc))/2
    dp_s, dm_s = dm, dm
    for it in range(20000):
        np_ = min(a_same**2/(lam0 - dp_s), w_hill**2/(lam0 - dm_s) if lam0 > dm_s else np.inf)
        nm_ = min(a_same**2/(lam0 - dm_s), v_val**2/(lam0 - dp_s) if lam0 > dp_s else np.inf)
        if abs(np_-dp_s) + abs(nm_-dm_s) < 1e-15: break
        dp_s, dm_s = np_, nm_
    return dp_s, dm_s
def helped_row(sig, lam0, thr):
    need = {1.0: thr[0], -1.0: thr[1]}
    out = np.empty_like(sig); flips = 0
    out[0] = sig[0]; d = lam0
    if d < need[out[0]]:
        out[0] = -out[0]; flips += 1
    for n in range(1, len(sig)):
        c = sig[n]
        dn = lam0 - bond(out[n-1], c)**2/d
        if dn < need[c] - 1e-13:
            c = -c; flips += 1
            dn = lam0 - bond(out[n-1], c)**2/d
        out[n] = c; d = dn
    return out, flips
rng = np.random.default_rng(23)
single = 0.3313289922
say(f'single turned-over face: {single:.6f} = {single/wall:.4f} of the wall')

say('\n[1] price curve, lazy pivot helper, N = 3000, 8 rows; also shown: least slowest swing of the helped rows')
for p in [0.5, 0.8, 0.95]:
    for fr in [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.44, 0.45, 0.46]:
        lam0 = np.cos(fr*wall); thr = thresholds(lam0)
        pr = []; mn = []; hl = []
        for rep in range(8):
            nat = np.where(rng.random(3000) < p, 1.0, -1.0)
            row, fl = helped_row(nat, lam0, thr); pr.append(fl/3000); mn.append(slowest(row))
            hl.append(np.mean((row[:-1] > 0) & (row[1:] < 0)))
        say(f'  p={p:4.2f} k0={fr:4.2f} wall: price {np.mean(pr):.4f}  (flip-every-down {1-p:.2f}, ratio {np.mean(pr)/(1-p):.3f}); hills per step {np.mean(hl):.4f}; least slowest {np.min(mn)/wall:.4f} wall')

say('\n[2] counter helper (kept integer = ups since the last down): allow a down only after m ups, and never two downs together')
for p in [0.5, 0.95]:
    for m in [1, 2, 3, 5, 8, 20]:
        pr = []; mn = []
        for rep in range(8):
            nat = np.where(rng.random(3000) < p, 1.0, -1.0)
            out = nat.copy(); cnt = m; fl = 0
            for n in range(len(out)):
                if out[n] < 0:
                    if cnt >= m: cnt = 0
                    else: out[n] = 1.0; fl += 1; cnt += 1
                else:
                    cnt += 1
            pr.append(fl/3000); mn.append(slowest(out))
        say(f'  p={p} m={m:2d}: price {np.mean(pr):.4f}; least slowest {np.min(mn):.4f} = {np.min(mn)/wall:.4f} wall')

say('\n[3] the 4_memory goal on this row (door open at k0): kept ratio gamma = beta/alpha, one flip a step')
def door(nature, k, mode):
    g = 0j; logA = 0.0; flips = 0
    for c in nature:
        best = None
        for j, sgn in enumerate([c, -c]):
            cc, ss = np.cosh(sgn*t/2), np.sinh(sgn*t/2)
            ratio = np.exp(1j*k)*cc + g*np.exp(-1j*k)*ss
            gn = (np.exp(1j*k)*ss + g*np.exp(-1j*k)*cc)/ratio
            val = np.log(abs(ratio))
            if best is None or (mode == 'home' and val < best[0] - 1e-14) or (mode == 'out' and val > best[0] + 1e-14):
                best = (val, gn, j)
        logA += best[0]; g = best[1]; flips += best[2]
    return -2*logA, flips   # ln(1/T)
for fr in [0.3, 0.5, 0.9, 1.2]:
    k = fr*wall
    for p in [0.5, 0.95]:
        res = {}
        for mode in ['home', 'out', 'none']:
            L = []; F = []
            for rep in range(6):
                nat = np.where(rng.random(2000) < p, 1.0, -1.0)
                if mode == 'none':
                    M = 0j; la = 0.0
                    lt, fl = door(nat, k, 'home') if False else (None, None)
                    # plain row: accept nature always
                    g = 0j; logA = 0.0
                    for c in nat:
                        cc, ss = np.cosh(c*t/2), np.sinh(c*t/2)
                        ratio = np.exp(1j*k)*cc + g*np.exp(-1j*k)*ss
                        g = (np.exp(1j*k)*ss + g*np.exp(-1j*k)*cc)/ratio; logA += np.log(abs(ratio))
                    L.append(-2*logA); F.append(0)
                else:
                    lt, fl = door(nat, k, mode); L.append(lt); F.append(fl/2000)
            res[mode] = (np.median(L), np.mean(F))
        say(f'  k={fr} wall p={p}: ln(1/T) after 2000 faces: home {res["home"][0]:.3f} (price {res["home"][1]:.3f}), '
            f'out {res["out"][0]:.0f} (price {res["out"][1]:.3f}), no helper {res["none"][0]:.0f}')
open(OUT, 'w').write('\n'.join(lines)+'\n')
