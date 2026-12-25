# SCRIPT: g3_followups
# (1) Why the greedy door helper failed at 0.9 wall: which short periodic sign patterns pass there?
# (2) Backward run repaired: a helper that keeps one integer (running ups minus downs) and
#     commits to the majority direction; price both ways at levels above the single-defect level.
import numpy as np
from itertools import product
from scipy.linalg import eigh_tridiagonal
OUT = '../r2_open/g3_followups.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
q = 5.0; G = (q-1)/(q+1); t = np.log(q); wall = np.arcsin(G)
def cell_trace(pattern, k):
    M = np.eye(2, dtype=complex)
    for sg in pattern:
        c, s = np.cosh(sg*t/2), np.sinh(sg*t/2)
        M = M @ np.diag([np.exp(1j*k), np.exp(-1j*k)]) @ np.array([[c, s], [s, c]])
    return M.trace().real
say('[1] periodic patterns that pass (|trace| < 2) at k = fr * wall')
for fr in [0.3, 0.5, 0.9, 1.2]:
    k = fr*wall; ok = []
    for L in range(1, 7):
        for pat in product([1, -1], repeat=L):
            if pat[0] != 1: continue
            if abs(cell_trace(pat, k)) < 2: ok.append(''.join('+' if x > 0 else '-' for x in pat))
    say(f'  fr={fr}: {len(ok)} passing patterns up to period 6; shortest: {sorted(ok, key=len)[:6]}')
def bonds(s):
    s = np.asarray(s, float); return 1.0/np.sqrt((1 + q**(-s[:-1]))*(1 + q**(s[1:])))
def slowest(s):
    a = bonds(s); n = len(s)
    lam = eigh_tridiagonal(np.zeros(n), a, eigvals_only=True, select='i', select_range=(n-1, n-1))[0]
    return np.arccos(min(lam, 1.0))
say('\n[2] majority helper: keeps D = ups - downs seen so far; goes down until ups lead by 10, then up for good: one valley at most, never a hill')
rng = np.random.default_rng(5)
for p in [0.05, 0.5, 0.95]:
    for direction in ['forward', 'backward']:
        pr = []; mn = []
        for rep in range(8):
            nat = np.where(rng.random(4000) < p, 1.0, -1.0)
            sig = nat if direction == 'forward' else -nat[::-1]
            D = 0; out = np.empty_like(sig); fl = 0; state = -1.0
            for n, c in enumerate(sig):
                D += c
                # start going down (always safe: a later turn is a valley); turn up once, for good,
                # when ups lead downs by 10; a hill is never made
                if state < 0 and D >= 10: state = 1.0
                out[n] = state; fl += (state != c)
            if direction == 'backward': out = -out[::-1]
            pr.append(fl/4000); mn.append(slowest(out))
        say(f'  p={p} {direction}: price {np.mean(pr):.4f} (min(p,1-p) = {min(p,1-p):.2f}); least slowest {np.min(mn)/wall:.4f} wall')
open(OUT, 'w').write('\n'.join(lines)+'\n')
