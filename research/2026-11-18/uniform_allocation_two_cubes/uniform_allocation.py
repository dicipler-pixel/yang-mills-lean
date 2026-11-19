#!/usr/bin/env python3
# SCRIPT: YM-UNIFORM-ALLOC-01
"""Audit remark 2 (2026-11-12): is the uniform split kappa_p = 20/11 (times 1 - s) on all eleven faces of the two
adjacent cubes a FEASIBLE allocation in the sense of LOCAL_ENERGY_FLOORS.md, i.e. are there weights a_pe > 0 with
    sum_{e in p} a_pe = 20/11 for every face p,   sum_{p containing e} a_pe <= 1 for every link e ?
(Common factor 1 - s dropped.) The totals are 11 * 20/11 = 20 = number of links, so every link must be used fully.
Floats propose (LP, maximising the smallest weight); the answer is accepted only after an exact rational check.
Also checks the necessary Hall condition for every set of faces exhaustively (2^11 sets), exactly."""
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np
from scipy.optimize import linprog

V = [(x, y, z) for x in range(3) for y in range(2) for z in range(2)]          # 3 x 2 x 2 grid: two cubes sharing a face
E = [(a, b) for a in V for b in V if a < b and sum(abs(a[i] - b[i]) for i in range(3)) == 1]
def faces():
    out = []
    for a in V:
        for i, j in ((0, 1), (0, 2), (1, 2)):
            b = list(a); b[i] += 1; c = list(a); c[j] += 1; d = list(a); d[i] += 1; d[j] += 1
            b, c, d = tuple(b), tuple(c), tuple(d)
            if b in V and c in V and d in V:
                out.append([tuple(sorted(x)) for x in ((a, b), (a, c), (b, d), (c, d))])
    return out
P = faces()
assert len(V) == 12 and len(E) == 20 and len(P) == 11, (len(V), len(E), len(P))
inc = [(p, E.index(e)) for p, f in enumerate(P) for e in f]
k = F(20, 11)
# LP: variables a_(p,e) and t; maximise t; a >= t; face sums = 20/11; link sums <= 1
nv = len(inc) + 1
A_eq = np.zeros((len(P), nv)); b_eq = np.full(len(P), 20 / 11)
A_ub = np.zeros((len(E) + len(inc), nv)); b_ub = np.zeros(len(E) + len(inc))
for v, (p, e) in enumerate(inc):
    A_eq[p, v] = 1; A_ub[e, v] = 1
for e in range(len(E)): b_ub[e] = 1
for v in range(len(inc)): A_ub[len(E) + v, v] = -1; A_ub[len(E) + v, -1] = 1
c = np.zeros(nv); c[-1] = -1
res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * nv, method='highs')
print('LP status', res.status, 'largest possible smallest weight (float)', -res.fun)
# rationalise: round to /6600, then repair face sums exactly on one link per face and verify everything exactly
a = [F(round(x * 6600), 6600) for x in res.x[:-1]]
for p in range(len(P)):
    vs = [v for v, (q, e) in enumerate(inc) if q == p]
    a[vs[0]] += k - sum(a[v] for v in vs)
ok_face = all(sum(a[v] for v, (q, e) in enumerate(inc) if q == p) == k for p in range(len(P)))
link = [sum(a[v] for v, (q, e2) in enumerate(inc) if e2 == e) for e in range(len(E))]
ok_link = all(x <= 1 for x in link); ok_pos = all(x > 0 for x in a)
print('exact: face sums all 20/11:', ok_face, '| link sums <= 1:', ok_link, '| all weights > 0:', ok_pos,
      '| smallest weight', min(a), '| link sums', sorted(set(link)))
# Hall condition, exact, every set of faces S: |S| * 20/11 <= number of links touched by S
worst = None
for m in range(1, 12):
    for S in combinations(range(11), m):
        touched = len({e for p in S for e in P[p]}); slack = touched - m * k
        if worst is None or slack < worst[0]: worst = (slack, S)
print('Hall: smallest slack over all 2047 face sets', worst[0], 'at', worst[1])
assert ok_face and ok_link and ok_pos and worst[0] >= 0
print('RESULT: the uniform split 20/11 IS a feasible allocation with all weights positive (exact).')
