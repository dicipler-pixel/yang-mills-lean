# SCRIPT: T2_PULL_AND_WALL
# Two of his moves on chains whose tick is known to live or die. Nothing about excited levels enters either reading.
#  PULL (vacuum between plaquettes, 18 Nov): his Delta = E0(joined) - E0(apart). With a middle M between two ends A, B of a rooms each:
#       V(M) = E0(A M B) - E0(A M) - E0(M B) + E0(M) = E0(M+2a) - 2 E0(M+a) + E0(M).  The local seam cancels; only what reaches across M is left.
#  WALL (string floor / source and sink, 10 Nov): hold the first and last top along a line, both the same way or opposite ways.
#       W(L) = E0(opposite) - E0(same).  This is the source/sink pair turned into a disagreement at the two ends.
# Prediction written first. Tick lives: V and W fall like e^(-L/xi). Tick dies as v/L: V ~ -pi v a^2/(12 M^3), W ~ 1/L.
# So the local slope  p = -d ln|.| / d ln L  grows without limit when the tick lives and settles (3 for the pull, 1 for the wall) when it dies.
import sys, time; sys.path.insert(0, '../e_old_wall')
from chain import *
T0 = time.time(); Ls = (4, 8, 12, 16, 20, 24, 28, 32); a = 4
def slopes(x, y): return [-(np.log(abs(y[i + 1] / y[i]))) / np.log(x[i + 1] / x[i]) if y[i + 1] * y[i] > 0 else float('nan') for i in range(len(y) - 1)]
jobs = [('three dir LIVES', site('O3', 1), 2., 'O3'), ('two dir, dies', site('O2', 2), 2., 'O2'), ('two dir, LIVES (small lam)', site('O2', 2), .6, 'O2'), ('three dir cap2 LIVES', site('O3', 2), 2., 'O3'),
        ('spin 1/2, dies', site('SP', .5), -1., 'S'), ('spin 1 LIVES', site('SP', 1), -1., 'S')]
for nm, st, lam, k in jobs[int(sys.argv[1]):int(sys.argv[2])]:
    big = len(st[0]) >= 9; m = 90 if k != 'S' else 100; m = 80 if big else m; E = []; err = 0
    for L in Ls[:6] if big else Ls:
        c = Chain(st, L, lam, m, int(st[3].max() * L / 2) if k == 'S' else 0); E.append(c.run(9, 1e-10, 16)); err = max(err, c.err)
    V = [E[i + 2] - 2 * E[i + 1] + E[i] for i in range(len(E) - 2)]; Lm = [l + a for l in Ls[:len(V)]]
    print('\n%s  lam %s  dropped %.0e  %.0f s' % (nm, lam, err, time.time() - T0)); print('  E0', [round(e, 9) for e in E])
    print('  pull V, length L = M + 4 =', Lm); print('   V    ', ['%.3e' % v for v in V]); print('   slope', ['%.2f' % p for p in slopes(Lm, V)], ' L^3 V', ['%.4f' % (v * l ** 3) for v, l in zip(V, Lm)], flush=True)
    if k == 'S': continue
    W = []; LW = (4, 8, 16, 24) if big else (4, 8, 16, 32); nc = k == 'O2'; mw = 50 if nc else 70
    for L in LW:
        e = [Chain(st, L, lam, mw, 0, f, nc).run(7, 1e-8, 14) for f in ((1, 1), (1, -1))]; W.append(e[1] - e[0])
    print('  wall W, L =', LW); print('   W    ', ['%.6f' % w for w in W]); print('   slope', ['%.2f' % p for p in slopes(LW, W)], ' L W', ['%.4f' % (w * l) for w, l in zip(W, LW)], ' %.0f s' % (time.time() - T0), flush=True)
