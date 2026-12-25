# SCRIPT: T3_SHAPE_GLUE
# "Keep the shape of what you drop", as a gluing step. Two equal blocks of l tops, each solved in full, are joined.
# Keep P = (m lowest states of the left block) x (m lowest of the right). Drop Q. With A = PHP, S = PHQ HP (the exact shape), d = bottom of QHQ (computed, the best possible floor):
#   forgot : levels of A alone (an upper reading, no bound)        norm  : A - z - |S|/(d-z)      shape : A - z - S/(d-z)
# lower bound on the tick = (largest z with at most one negative direction) - (Ritz bottom r). This is his certificate with the true hidden floor in place of the allocated one.
# window = d - E0. Question: what does the pair (window, bound) do when the block doubles, if the tick lives, and if it dies?
import sys, time; sys.path.insert(0, '../e_old_wall')
from chain import *
import scipy.sparse.linalg as sla
def block(st, l, lam):
    K, P, Z, q = st; d = len(K); H = np.diag(K).astype(float); I = np.eye(d); PR, ZR = P, Z; PL, ZL = P, Z
    for i in range(1, l):
        D = H.shape[0]; H = np.kron(H, I) + np.kron(np.eye(D), np.diag(K)) - lam * ((np.kron(PR, P.T) + np.kron(PR.T, P)) / 2 + np.kron(ZR, Z))
        PR, ZR = np.kron(np.eye(D), P), np.kron(np.eye(D), Z); PL, ZL = np.kron(PL, I), np.kron(ZL, I)
    e, U = np.linalg.eigh(H); return e, [U.T @ X @ U for X in (PR, ZR, PL, ZL)]
T0 = time.time()
for nm, st, lam, ls in (('three dir LIVES', site('O3', 1), 2., (1, 2, 3, 4)), ('two dir, dies', site('O2', 1), 6., (1, 2, 3, 4, 5)), ('spin 1 LIVES (edge spins)', site('SP', 1), -1., (2, 4)), ('spin 1/2, dies', site('SP', .5), -1., (2, 4, 6, 8))):
    print('\n' + nm, 'lam', lam); print('   l   m    tick     window  window/tick   forgot    norm bound  shape bound  shape/tick   weight dropped')
    for l in ls:
        e, (PR, ZR, PL, ZL) = block(st, l, lam); D = len(e)
        def h(v):
            X = v.reshape(D, D); return (e[:, None] * X + X * e - lam * ((PR @ X @ PL + PR.T @ X @ PL.T) / 2 + ZR @ X @ ZL.T)).ravel()
        op = lambda f: sla.LinearOperator((D * D, D * D), matvec=f, dtype=float)
        w, V = sla.eigsh(op(h), k=5, which='SA', tol=1e-9); o = np.argsort(w); w = w[o]; v0 = V[:, o[0]].reshape(D, D); tick = w[1] - w[0]
        for m in sorted({k for k in range(1, 14) if k < D and e[k] - e[k - 1] > 1e-7 and k >= 3})[:2]:
            mask = np.zeros((D, D), bool); mask[:m, :m] = 1; mask = mask.ravel(); big = 1e3
            def hq(v): x = np.where(mask, 0, v); y = h(x); return np.where(mask, big * v, y)
            d = sla.eigsh(op(hq), k=1, which='SA', tol=1e-8)[0][0]; idx = np.flatnonzero(mask); B = np.zeros((D * D, len(idx))); B[idx, range(len(idx))] = 1
            HB = np.array([h(B[:, j]) for j in range(len(idx))]).T; A = HB[idx]; HQ = HB.copy(); HQ[idx] = 0; S = HQ.T @ HQ; a = np.linalg.eigvalsh(A); r = a[0]; nS = np.linalg.eigvalsh(S)[-1]
            def bound(M):
                lo, hi = r - 50, d - 1e-9
                for _ in range(60):
                    z = (lo + hi) / 2; neg = (np.linalg.eigvalsh(A - z * np.eye(len(a)) - M / (d - z)) < 0).sum(); lo, hi = (z, hi) if neg <= 1 else (lo, z)
                return lo - r
            bs, bn = bound(S), bound(nS * np.eye(len(a)))
            print('  %2d  %2d  %.5f  %.5f   %6.2f    %.5f   %8.4f    %8.4f    %6.3f      %.4f   %.0f s' % (l, m, tick, d - w[0], (d - w[0]) / tick, a[1] - a[0], bn, bs, bs / tick, 1 - (v0[:m, :m] ** 2).sum(), time.time() - T0), flush=True)
