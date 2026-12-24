# SCRIPT: CUTS_AND_LOOPS
# Exact finite-group test of the loop-core rule, then SU(3) on two squares sharing a link.
import csv, itertools
import numpy as np
rng = np.random.default_rng(7)

def cyclic(n): return np.array([[(i + j) % n for j in range(n)] for i in range(n)])
def s3():
    P = list(itertools.permutations(range(3))); ix = {p: i for i, p in enumerate(P)}
    return np.array([[ix[tuple(p[q[k]] for k in range(3))] for q in P] for p in P])
def inverse(T):
    e = [i for i in range(len(T)) if (T[i] == np.arange(len(T))).all()][0]
    return np.array([list(r).index(e) for r in T]), e
def classes(T):
    I, _ = inverse(T); n = len(T)
    c = [min(T[T[g, x], I[g]] for g in range(n)) for x in range(n)]; u = sorted(set(c))
    return np.array([u.index(x) for x in c]), len(u)
def core(K, E):
    K = set(K)
    while True:
        d = {}
        for k in K:
            for v in E[k]: d[v] = d.get(v, 0) + 1
        loose = [k for k in K if min(d[E[k][0]], d[E[k][1]]) == 1]
        if not loose: return tuple(sorted(K))
        K -= set(loose)
def around(T, U, path):
    I, e = inverse(T); g = np.full(U[0].shape, e)
    for k, s in path: g = T[g, U[k] if s > 0 else I[U[k]]]
    return g
def kept(mu, psi, K):            # variance of E[psi | links in K]
    ax = tuple(i for i in range(mu.ndim) if i not in K)
    d = mu.sum(axis=ax, keepdims=True); f = (mu * psi).sum(axis=ax, keepdims=True) / d
    return float((d * (f - (mu * psi).sum()) ** 2).sum())
def cuts(m): return [K for r in range(m + 1) for K in itertools.combinations(range(m), r)]

E2 = [(0,1),(4,3),(3,0),(1,4),(1,2),(2,5),(5,4)]
A = [(3,1),(1,1),(2,1),(0,1)]; B = [(4,1),(5,1),(6,1),(3,-1)]; H = B[:3] + A[1:]
print('1. LOOP-CORE RULE, exact, random gauge-invariant interacting measures')
for name, T in (('Z2', cyclic(2)), ('Z3', cyclic(3)), ('S3', s3())):
    U = np.indices((len(T),) * 7); cl, nc = classes(T); L = [cl[around(T, U, P)] for P in (A, B, H)]
    for beta in (0., 1., 3.):
        mu = np.exp(beta * sum(rng.normal(size=nc)[x] for x in L)); mu /= mu.sum()
        psi = sum(rng.normal(size=nc)[x] for x in L) + np.prod([rng.normal(size=nc)[x] for x in L], axis=0)
        V = kept(mu, psi, tuple(range(7))); S = {K: kept(mu, psi, K) / V for K in cuts(7)}
        free = [K for K in S if not core(K, E2)]
        w0 = max(S[K] for K in free); w1 = max(abs(S[K] - S[core(K, E2)]) for K in S)
        assert len(S) == 128 and len(free) == 112 and w0 < 1e-20 and w1 < 1e-12
        print(f'  {name} beta={beta}: 128 cuts, 112 loop-free; most kept by a loop-free cut {w0:.0e}; worst S(K)-S(core K) {w1:.0e}')
U = np.indices((2,) * 7); la = (1 - 2 * around(cyclic(2), U, A)).astype(float)
mu = np.exp(0.7 * sum(1 - 2 * U[k] for k in (1, 2, 3))); mu /= mu.sum()
x = kept(mu, la, (0,)); assert x > 0.01
print(f'  control, gauge symmetry broken: loop-free cut now keeps {x:.4f}')

print('2. TRIANGLE + SQUARE, no interaction')
mu = np.ones((2,) * 7) / 128
psi = (1 - 2 * ((U[0] + U[1] + U[2]) & 1)) + 2 * (1 - 2 * ((U[3] + U[4] + U[5] + U[6]) & 1))
P = np.poly1d([0.])
for K in cuts(7): P = P + kept(mu, psi, K) * np.poly1d([1, 0]) ** len(K) * np.poly1d([-1, 1]) ** (7 - len(K))
print('  survival polynomial, powers 0..4:', np.round(P.coeffs[::-1], 9) + 0., ' slope/value at p=1:', P.deriv()(1) / P(1))

print('3. SU(3), two squares sharing a link, Wilson weight exp(beta/3 Re tr) on each square')
N = 240; t = 2 * np.pi * np.arange(N) / N; X, Y = np.meshgrid(t + 1e-3, t + 2.1e-3, indexing='ij')
z1, z2 = np.exp(1j * X.ravel()), np.exp(1j * Y.ravel()); z3 = 1 / (z1 * z2)
haar = np.abs((z1 - z2) * (z2 - z3) * (z1 - z3)) ** 2; haar /= haar.sum()
def alt(a, b): return (z1**a*(z2**b - z3**b) - z2**a*(z1**b - z3**b) + z3**a*(z1**b - z2**b))
dim = lambda r: (r[0] + 1) * (r[1] + 1) * (r[0] + r[1] + 2) // 2
irreps = [(p, q) for p in range(46) for q in range(46 - p)]; den = alt(2, 1)
C = {r: alt(r[0] + r[1] + 2, r[1] + 1) / den for r in irreps}
def su3(beta, cut):
    w = np.exp(beta / 3 * ((z1 + z2 + z3).real - 3)) * haar; w /= w.sum()
    c = {r: ((w * C[r]).sum() / dim(r)).real for r in irreps}
    h = haar * sum(dim(r) * c[r] ** 2 * C[r] for r in irreps).real
    R = [r for r in irreps if 0 < sum(r) <= cut]; F = np.array([C[r] for r in R])
    def tri(m): return np.linalg.qr(((F - (F @ m)[:, None]) * np.sqrt(np.clip(m, 0, None))).T)[1]
    G = F - (F @ w)[:, None]; M = (G.conj() * w) @ F.T * np.array([c[r] for r in R])
    rho = np.linalg.svd(np.linalg.solve(tri(w).conj().T, M) @ np.linalg.inv(tri(h)), compute_uv=False)[0]
    u = c[(1, 0)]; v = c[(1, 1)]; var = 1 + 8 * v - 9 * u * u
    return rho, u * var, u * u * var / (1 + 8 * v * v - 9 * u ** 4), u
rows = []
print('  beta   raw overlap   angle overlap   order disagreement   kept by one square')
for beta in (0.001, 1, 2, 4, 6, 9, 12, 18, 25):
    a, b = su3(beta, 8), su3(beta, 10); assert abs(a[0] - b[0]) < 1e-4
    rho, raw, S, u = b; rows.append([beta, raw, rho, rho * np.sqrt(1 - rho * rho), S, u])
    print('  %5g   %.5f       %.5f         %.5f              %.5f' % tuple(rows[-1][:5]))
print('  limit                 0.50000         %.5f              0.25000   (Gaussian argument in the note)' % (3 ** .5 / 4))
with open('su3_two_squares.csv', 'w', newline='') as f:
    q = csv.writer(f); q.writerow(['beta','raw_overlap','angle_overlap','order_disagreement','kept_by_one_square','mean_trace_over_3']); q.writerows(rows)

print('4. INDEPENDENT CHECK at beta=6, 200000 random SU(3) pairs')
def wilson(n, beta):
    out = []; k = 0
    while k < n:
        Z = rng.normal(size=(200000, 3, 3)) + 1j * rng.normal(size=(200000, 3, 3)); Q, R = np.linalg.qr(Z)
        d = np.diagonal(R, axis1=1, axis2=2); Q = Q * (d / abs(d))[:, None, :]; g = Q / (np.linalg.det(Q) ** (1 / 3))[:, None, None]
        g = g[rng.random(len(g)) < np.exp(beta / 3 * (np.trace(g, axis1=1, axis2=2).real - 3))]; out.append(g); k += len(g)
    return np.concatenate(out)[:n]
a, b = wilson(200000, 6), wilson(200000, 6); ta, tb, th = (np.trace(x, axis1=1, axis2=2) for x in (a, b, a @ b))
raw = (np.conj(tb - tb.mean()) * (th - th.mean())).mean().real; S = (ta.mean().real / 3) ** 2 * np.var(ta) / np.var(th)
e = rows[4]; print(f'  raw overlap {raw:.4f} (exact {e[1]:.4f}); kept by one square {S:.4f} (exact {e[4]:.4f})')
assert abs(raw - e[1]) < 0.01 and abs(S - e[4]) < 0.004
