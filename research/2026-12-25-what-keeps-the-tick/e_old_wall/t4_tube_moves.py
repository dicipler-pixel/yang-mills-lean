# SCRIPT: T4_TUBE_MOVES
# SU(2) gauge rooms in a tube one room round (map in tube.py). All states neutral.  even / odd = centre parity (N -> -N): odd means one string wound round the tube.
# even tick = E1 - E0 both even.  centre floor = E0(odd) - E0(even).  pull V = E0(L+8) - 2 E0(L+4) + E0(L), listed at L+4.
import sys, time; sys.path.insert(0, '../e_old_wall')
from tube import *
T0 = time.time(); Ls = (4, 8, 12, 16, 20, 24)
for lam, g in ((2., 1.), (2., 0.), (5., 1.), (5., 0.), (12., 1.), (12., 0.)):
    ev, od, E0, err = [], [], [], 0
    for L in Ls:
        c = Tube(L, lam, g, 70); e = c.run(6, 1e-7, 10, 2 if L in (8, 16, 24) else 1); E0.append(e[0]); err = max(err, c.err)
        if L in (8, 16, 24): ev.append(e[1] - e[0]); od.append(Tube(L, lam, g, 70, 1).run(6, 1e-7, 10)[0] - e[0])
    V = [E0[i + 2] - 2 * E0[i + 1] + E0[i] for i in range(len(E0) - 2)]; x = Ls[1:-1]
    sl = [-np.log(abs(V[i + 1] / V[i])) / np.log(x[i + 1] / x[i]) for i in range(len(V) - 1)]
    print('lam %-4s string %s | even tick at 8,16,24: %s | centre floor: %s | pull at 8..20: %s slope %s | dropped %.0e  %.0f s' % (lam, g, ' '.join('%.4f' % z for z in ev), ' '.join('%.4f' % z for z in od), ' '.join('%.1e' % v for v in V), ' '.join('%.1f' % z for z in sl), err, time.time() - T0), flush=True)
