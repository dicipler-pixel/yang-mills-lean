# SCRIPT: g1_helper
# GLUE: the tree row of 5_balls given the helper of 4_memory (one kept number, one sign flip a step).
# Map (EXACT, derived in GLUE.md): the row at frequency k is the 4_memory chain with step offset
# t = ln q (Smith Gamma = tanh(t/2) = (q-1)/(q+1)), every seam angle fixed at 2k, signs = face signs.
# Eliminating the edges gives a Jacobi chain with bonds a = sqrt(q)/(q+1) (sign kept),
# w = q/(q+1) (hill, up then down), v = 1/(q+1) (valley, down then up): the 2_walls chain with
# v + w = 1, w - v = Gamma, a = sqrt(v w).
# Holding the wall at level k0  <=>  every pivot d_n of (cos k0 - J) stays positive (Sylvester).
# The kept number is the pivot d_n = cos k0 - a_{n-1}^2 / d_{n-1}; one bit = accept or flip.
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
OUT = '../r2_open/g1_helper.out'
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
rng = np.random.default_rng(11)

say('[0] the map, checked: 4_memory chain (boost s ln q, seam 2k) with clamped ends vs the Jacobi row')
def B(x):
    c, s_ = np.cosh(x/2), np.sinh(x/2); return np.array([[c, s_], [s_, c]], complex)
def Rk(k): return np.diag([np.exp(1j*k), np.exp(-1j*k)])
def clamp_fn(s, k):
    v = Rk(k) @ np.array([1.0, -1.0], complex)
    for si in s:
        v = Rk(k) @ (B(si*t) @ v)
        v = v/np.linalg.norm(v)
    return (v[0] + v[1]).imag   # the clamped string keeps (A, -conj A), so this sum is purely imaginary
s = np.ones(30); s[15] = -1
ks = np.linspace(0.05, 0.72, 2000); f = [clamp_fn(s, x) for x in ks]
r = [brentq(lambda x: clamp_fn(s, x), ks[i], ks[i+1]) for i in range(len(ks)-1) if f[i]*f[i+1] < 0]
say(f'  one turned over, 30 faces: 4_memory chain root {r[0]:.10f}   Jacobi row {slowest(s):.10f}')
say(f'  2_walls numbers: v+w = {v_val+w_hill}, w-v = {w_hill-v_val:.6f} = Gamma, sqrt(vw) = {np.sqrt(v_val*w_hill):.6f} = a; ln(w/v) = {np.log(w_hill/v_val):.6f} = ln q = t')

say('\n[1] safe thresholds: least pivot from which some future keeps every pivot positive')
def thresholds(lam0):
    # d*_+ and d*_- by value iteration; start from the constant-continuation root (always safe)
    disc = lam0**2 - 4*a_same**2
    if disc < 0: return None
    dm = (lam0 - np.sqrt(disc))/2
    dp_s, dm_s = dm, dm
    for it in range(5000):
        np_ = min(a_same**2/(lam0 - dp_s), w_hill**2/(lam0 - dm_s) if lam0 > dm_s else np.inf)
        nm_ = min(a_same**2/(lam0 - dm_s), v_val**2/(lam0 - dp_s) if lam0 > dp_s else np.inf)
        if abs(np_-dp_s) + abs(nm_-dm_s) < 1e-15: break
        dp_s, dm_s = np_, nm_
    return dp_s, dm_s, dm
def helped_row(nature, lam0, thr, reverse=False):
    sig = nature.copy()
    if reverse: sig = -sig[::-1]   # the helper reads the row from the far end
    dp, dm, _ = thr
    need = {1.0: dp, -1.0: dm}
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
    if reverse: out = -out[::-1]
    return out, flips
fr_list = [0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.99, 0.999]
for fr in fr_list:
    th = thresholds(np.cos(fr*wall))
    say(f'  k0 = {fr:5.3f} wall: d*_up {th[0]:.5f}  d*_down {th[1]:.5f}  (constant-continuation root {th[2]:.5f})')

say('\n[2] price of holding level k0 against random signs (N = 4000, 12 rows each); last column checks the held row by eigenvalue')
N = 4000
table = {}
for p in [0.5, 0.8, 0.95]:
    for fr in fr_list:
        k0 = fr*wall; lam0 = np.cos(k0); th = thresholds(lam0)
        prices = []; mins = []; raw = []
        for rep in range(12):
            nat = np.where(rng.random(N) < p, 1.0, -1.0)
            row, fl = helped_row(nat, lam0, th)
            prices.append(fl/N); mins.append(slowest(row))
            if rep < 3: raw.append(slowest(nat))
        table[(p, fr)] = np.mean(prices)
        say(f'  nature p={p:4.2f} k0={fr:5.3f} wall: price {np.mean(prices):.4f} +- {np.std(prices)/np.sqrt(12):.4f} flips/step; '
            f'held slowest min over rows {np.min(mins):.5f} >= k0 {k0:.5f}: {np.min(mins) >= k0 - 1e-9};  unhelped {np.mean(raw):.4f}')
say('  reference: flipping every down costs 1-p, and leaves only up runs (the wall exactly)')

say('\n[3] does the price per step settle as the row grows? (p = 0.5, k0 = 0.9 wall)')
k0 = 0.9*wall; lam0 = np.cos(k0); th = thresholds(lam0)
for N2 in [250, 1000, 4000, 16000]:
    pr = []
    for rep in range(8):
        nat = np.where(rng.random(N2) < 0.5, 1.0, -1.0)
        row, fl = helped_row(nat, lam0, th); pr.append(fl/N2)
    say(f'  N={N2:6d}: price {np.mean(pr):.4f}')

say('\n[4] what the helped row looks like (p = 0.5): share of hills, valleys and kept signs among bonds')
for fr in [0.5, 0.9, 0.99]:
    k0 = fr*wall; lam0 = np.cos(k0); th = thresholds(lam0)
    nat = np.where(rng.random(20000) < 0.5, 1.0, -1.0)
    row, fl = helped_row(nat, lam0, th)
    hills = np.mean((row[:-1] > 0) & (row[1:] < 0)); vals = np.mean((row[:-1] < 0) & (row[1:] > 0))
    S = np.cumsum(row)
    runs = np.diff(np.flatnonzero(np.diff(row) != 0))
    say(f'  k0={fr} wall: hills {hills:.4f} valleys {vals:.4f} kept {1-hills-vals:.4f}; net climb per step {S[-1]/len(S):+.3f}; '
        f'mean run length {np.mean(runs):.2f}, shortest run between turns {np.min(runs) if len(runs) else None}')

say('\n[5] backwards (a): the same helper reading the row from the far end')
for p in [0.5, 0.95]:
    for fr in [0.5, 0.9, 0.99]:
        k0 = fr*wall; lam0 = np.cos(k0); th = thresholds(lam0)
        pf = []; pb = []; mb = []
        for rep in range(8):
            nat = np.where(rng.random(4000) < p, 1.0, -1.0)
            r1, f1 = helped_row(nat, lam0, th); r2, f2 = helped_row(nat, lam0, th, reverse=True)
            pf.append(f1/4000); pb.append(f2/4000); mb.append(slowest(r2))
        say(f'  p={p} k0={fr} wall: price forward {np.mean(pf):.4f}  backward {np.mean(pb):.4f}; backward row slowest min {np.min(mb):.5f} >= {k0:.5f}')

say('\n[6] backwards (b): the opposite goal. A breaker with the same kept number pulls the slowest swing under k0')
def turned_over_block(m, N=400):
    s = np.ones(N); s[N//2:N//2+m] = -1; return slowest(s)
vals = {m: turned_over_block(m) for m in range(1, 8)}
for m in vals:
    say(f'  {m} consecutive faces turned over in an all-up row: slowest {vals[m]:.5f}')
for fr in [0.5, 0.2, 0.1, 0.01]:
    need = min(m for m in vals if vals[m] < fr*wall) if any(vals[m] < fr*wall for m in vals) else None
    say(f'  to pull the slowest swing under {fr} wall the breaker needs {need} flips in all, whatever the length (price per step -> 0)')
say(f'  ratio of successive levels: ' + ' '.join(f'{vals[m]/vals[m+1]:.4f}' for m in range(1, 7)) + f'   sqrt q = {np.sqrt(q):.4f}')

say('\n[7] backwards (c): the 4_memory goal on the same row: keep the door OPEN at k0 below the wall')
def door(nature, k, mode):
    M = np.eye(2, dtype=complex); flips = 0
    for c in nature:
        cands = []
        for sgn in [c, -c]:
            Mn = M @ Rk(k) @ B(sgn*t)
            cands.append(Mn)
        T0 = 1/abs(cands[0][0, 0])**2; T1 = 1/abs(cands[1][0, 0])**2
        pick = 0
        if mode == 'home' and T1 > T0: pick = 1
        if mode == 'out' and T1 < T0: pick = 1
        flips += pick
        M = cands[pick]; M = M/np.sqrt(abs(np.linalg.det(M)))
    return 1/abs(M[0, 0])**2, flips
for fr in [0.5, 0.9]:
    k = fr*wall
    for p in [0.5, 0.95]:
        Ts = []; Fs = []
        for rep in range(10):
            nat = np.where(rng.random(2000) < p, 1.0, -1.0)
            T_, f_ = door(nat, k, 'home'); Ts.append(T_); Fs.append(f_/2000)
        To = []; Fo = []
        for rep in range(10):
            nat = np.where(rng.random(2000) < p, 1.0, -1.0)
            T_, f_ = door(nat, k, 'out'); To.append(T_); Fo.append(f_/2000)
        say(f'  k0={fr} wall, p={p}: pull home -> mean T {np.mean(Ts):.4f} at price {np.mean(Fs):.4f};  push out -> mean T {np.mean(To):.2e} at price {np.mean(Fo):.4f}')

say('\n[8] 2_walls glue: the alternating row is the v,w chain; a slip in it holds a swing at the quarter turn')
for N3 in [41, 81, 161]:
    alt = np.array([1 if i % 2 == 0 else -1 for i in range(N3)], float)
    slip = alt.copy(); slip[N3//2:] = -slip[N3//2:]
    a = bonds(slip); lam = eigh_tridiagonal(np.zeros(N3), a, eigvals_only=True)
    a0 = bonds(alt); lam0s = eigh_tridiagonal(np.zeros(N3), a0, eigvals_only=True)
    say(f'  N={N3}: plain alternating, eigenvalues nearest 0: {np.sort(np.abs(lam0s))[:2]};  with one slip: {np.sort(np.abs(lam))[:2]}  (k = pi/2 means lambda = 0)')
say(f'  gap of the alternating row around the quarter turn: half-width pi/2 - arccos(Gamma) = {np.pi/2 - np.arccos(G):.6f} = wall {wall:.6f}')
open(OUT, 'w').write('\n'.join(lines)+'\n')
