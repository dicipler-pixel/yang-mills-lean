# SCRIPT: T0_CALIBRATE
# Checks before any use: (1) the capped tops keep their rotation symmetry, (2) matrix-product energies equal exact ones.
import sys, os, time; sys.path.insert(0, '../e_old_wall')
from tops import *
for nm, s in (('O3 cap1', O3(1)), ('O3 cap2', O3(2)), ('O2 cap2', O2(2)), ('spin 1', SP(1)), ('spin 1/2', SP(.5))):
    K, N, Q = s; lam = -1 if 'spin' in nm else 1.5; L = {25: 4}.get(1, 5 if K.shape[0] == 9 else 6)
    x, y = N[0], N[1]; print(nm, 'charge turns x into y:', np.abs((Q @ x - x @ Q) - 1j * y).max().round(14), end=' ')
    e = np.sort(sla.eigsh(exact(s, L, lam), k=5, which='SA')[0]); t = time.time()
    a = DMRG(s, L, lam, 60).run(); b = DMRG(s, L, lam, 60, mu=4., q0=1.).run()
    print('L', L, 'exact', e.round(7), 'mps', round(a, 8), round(b, 8), round(time.time() - t, 1), 's', flush=True)
for nm, s, lams in (('O3 cap2', O3(2), (1.5, 2, 2.5, 3)), ('O2 cap2', O2(2), (.6, 1, 1.5, 2)), ('spin 1', SP(1), (-1,)), ('spin 1/2', SP(.5), (-1,))):
    for lam in lams:
        r = []; t = time.time()
        for L in (8, 16):
            a = DMRG(s, L, lam, 40); ea = a.run(6, 1e-7); b = DMRG(s, L, lam, 40, mu=4., q0=1.).run(6, 1e-7); r += [round(b - ea, 5)]
        print(nm, lam, 'tick at 8, 16:', r, 'dropped weight', '%.1e' % a.err, round(time.time() - t, 1), 's', flush=True)
