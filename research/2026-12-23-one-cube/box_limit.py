# SCRIPT: BOX_LIMIT
# Very large beta: links become independent colour copies of a Gaussian field with energy |curl x|^2.
# The lowest gauge-invariant functions are quadratic. Exact gap of one-link resampling on those, open box of side n.
import itertools, numpy as np, scipy.sparse.linalg as sla
def gap(n, d):
    V = list(itertools.product(range(n + 1), repeat=d)); L = {}; F = []
    for v in V:
        for m in range(d):
            if v[m] < n: L[(v, m)] = len(L)
    up = lambda v, m: tuple(x + (i == m) for i, x in enumerate(v))
    for v in V:
        for a, b in itertools.combinations(range(d), 2):
            if v[a] < n and v[b] < n:
                r = np.zeros(len(L)); r[L[(v, a)]] += 1; r[L[(up(v, a), b)]] += 1; r[L[(up(v, b), a)]] -= 1; r[L[(v, b)]] -= 1; F.append(r)
    C = np.array(F); U, s, _ = np.linalg.svd(C, full_matrices=False); k = int((s > 1e-9).sum()); assert k == len(L) - len(V) + 1
    u = U[:, :k].T @ C; u /= np.linalg.norm(u, axis=0); A = u @ u.T; big = 2 * np.linalg.eigvalsh(A)[-1]
    def f(x):
        Y = x.reshape(k, k); X = (Y + Y.T) / 2; q = np.einsum('ie,ij,je->e', u, X, u)
        return (A @ X + X @ A - (u * q) @ u.T + big * (Y - Y.T) / 2).ravel()
    return sla.eigsh(sla.LinearOperator((k * k, k * k), matvec=f, dtype=float), k=1, which='SA', tol=1e-9)[0][0]
for d, N in ((3, 6), (4, 3)):
    for n in range(1, N + 1): g = gap(n, d); print(f'dimension {d}  side {n}  gap {g:.6f}  side^2*gap {g*n*n:.3f}', flush=True)
