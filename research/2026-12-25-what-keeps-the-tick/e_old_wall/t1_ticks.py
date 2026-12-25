# SCRIPT: T1_TICKS
# The slowest tick itself (first level above the vacuum), chains with open ends, before any of his moves is tried.
import sys, time; sys.path.insert(0, '../e_old_wall')
from chain import *
T0 = time.time()
for nm, st, lams, m in (('three dir, cap 1', site('O3', 1), (1, 2, 3, 6, 20), 60), ('two dir, cap 1', site('O2', 1), (1, 2, 3, 6), 60),
                        ('three dir, cap 2', site('O3', 2), (1.5, 2, 3), 70), ('two dir, cap 2', site('O2', 2), (.6, 1, 2), 60), ('spin 1/2', site('SP', .5), (-1,), 60)):
    for lam in lams:
        r = []
        for L in (8, 16, 32):
            h = L // 2 if 'spin' in nm else 0
            c = Chain(st, L, lam, m, h); a = c.run(5, 1e-7); b = Chain(st, L, lam, m, h + 1).run(5, 1e-7); r.append(b - a)
        print('%-17s lam %-4s tick at 8, 16, 32: %.5f %.5f %.5f   ratio %.3f %.3f   dropped %.0e   %.0f s' % (nm, lam, *r, r[1] / r[0], r[2] / r[1], c.err, time.time() - T0), flush=True)
