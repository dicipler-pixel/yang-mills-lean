# SCRIPT: TOPS
# Local matrices for chains of quantum tops, exact (small) and matrix-product (long) solvers.
# H = sum_i K_i - lam * sum_i sum_a N_a(i) N_a(i+1),  plus optional end fields and a charge penalty.
#   O3(lmax): top with three directions, K = L^2/2, N = unit vector, levels l <= lmax  (the cap keeps the full rotation symmetry)
#   O2(nmax): top with two directions,  K = n^2/2, N = (cos, sin), |n| <= nmax          (the cap keeps the rotation symmetry)
#   SP(s):    spin s, K = 0, N = S, lam = -1 gives the antiferromagnetic chain
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from math import sqrt

def O2(nmax):
    n = np.arange(-nmax, nmax + 1); d = len(n)
    up = np.eye(d, k=-1)                      # |n> -> |n+1>
    return np.diag(n ** 2 / 2.0), [(up + up.T) / 2, 1j * (up - up.T) / 2 * -1], np.diag(n.astype(float))

def O3(lmax):
    st = [(l, m) for l in range(lmax + 1) for m in range(-l, l + 1)]; ix = {s: i for i, s in enumerate(st)}; d = len(st)
    z = np.zeros((d, d)); pl = np.zeros((d, d))
    for (l, m), i in ix.items():
        if (l + 1, m) in ix:
            v = sqrt(((l + 1) ** 2 - m * m) / ((2 * l + 1) * (2 * l + 3))); z[ix[l + 1, m], i] = z[i, ix[l + 1, m]] = v
        # x + i y raises m by one
        if (l + 1, m + 1) in ix: pl[ix[l + 1, m + 1], i] += -sqrt((l + m + 1) * (l + m + 2) / ((2 * l + 1) * (2 * l + 3)))
        if (l - 1, m + 1) in ix: pl[ix[l - 1, m + 1], i] += sqrt((l - m) * (l - m - 1) / ((2 * l - 1) * (2 * l + 1)))
    x = (pl + pl.T) / 2; y = (pl - pl.T) / 2j
    return np.diag([l * (l + 1) / 2.0 for l, m in st]), [x, y, z], np.diag([float(m) for l, m in st])

def SP(s):
    d = int(2 * s + 1); m = s - np.arange(d); pl = np.zeros((d, d))
    for i in range(1, d): pl[i - 1, i] = sqrt(s * (s + 1) - m[i] * (m[i] + 1))
    return np.zeros((d, d)), [(pl + pl.T) / 2, (pl - pl.T) / 2j, np.diag(m)], np.diag(m)

def realify(Ns):
    # sum_a N_a N_a' is real; use pairs (A, B) with real matrices: y part = -(iy)(iy)'
    out = []
    for N in Ns:
        if np.abs(np.imag(N)).max() > 1e-14: out.append((np.real(1j * N), -np.real(1j * N)))
        else: out.append((np.real(N), np.real(N)))
    return out

def exact(site, L, lam, ends=None, ring=False):
    K, Ns, Q = site; P = realify(Ns); d = K.shape[0]
    I = lambda n: sp.identity(d ** n, format='csr')
    H = sp.csr_matrix((d ** L, d ** L))
    for i in range(L): H = H + sp.kron(sp.kron(I(i), sp.csr_matrix(K)), I(L - 1 - i))
    for i in range(L - 1):
        for A, B in P: H = H - lam * sp.kron(sp.kron(I(i), sp.kron(sp.csr_matrix(A), sp.csr_matrix(B))), I(L - 2 - i))
    if ring:
        for A, B in P: H = H - lam * sp.kron(sp.kron(sp.csr_matrix(A), I(L - 2)), sp.csr_matrix(B))
    if ends is not None:
        H = H + sp.kron(sp.csr_matrix(ends[0]), I(L - 1)) + sp.kron(I(L - 1), sp.csr_matrix(ends[1]))
    return H.tocsr()

class DMRG:
    """Two-site variational search over matrix-product states. Real arithmetic."""
    def __init__(s, site, L, lam, m=60, ends=None, mu=0.0, q0=0.0, seed=1, init=None):
        K, Ns, Q = site; P = realify(Ns); s.d = d = K.shape[0]; s.L = L; s.m = m; I = np.eye(d)
        nb = len(P); D = nb + 2 + (1 if mu else 0); s.W = []
        for i in range(L):
            W = np.zeros((D, D, d, d)); W[0, 0] = I; W[-1, -1] = I
            on = K.copy()
            if ends is not None and i == 0: on = on + ends[0]
            if ends is not None and i == L - 1: on = on + ends[1]
            if mu:   # mu (Q - q0)^2
                on = on + mu * (Q @ Q - 2 * q0 * Q) + mu * q0 * q0 / L * I
                W[0, nb + 1] = Q; W[nb + 1, nb + 1] = I; W[nb + 1, -1] = 2 * mu * Q
            for a, (A, B) in enumerate(P): W[0, 1 + a] = A; W[1 + a, -1] = -lam * B
            W[0, -1] = on; s.W.append(W)
        s.D = D; rng = np.random.default_rng(seed)
        if init is not None: s.A = [a.copy() for a in init]
        else:
            s.A = []; k = 6
            for i in range(L):
                l = 1 if i == 0 else k; r = 1 if i == L - 1 else k; s.A.append(rng.normal(size=(l, d, r)))
        for i in range(L - 1, 0, -1):
            l, _, r = s.A[i].shape; q, R = np.linalg.qr(s.A[i].reshape(l, -1).T); s.A[i] = q.T.reshape(-1, d, r)
            s.A[i - 1] = np.tensordot(s.A[i - 1], R.T, (2, 0))
        s.A[0] /= np.linalg.norm(s.A[0])
        e0 = np.zeros((1, D, 1)); e0[0, 0, 0] = 1; eL = np.zeros((1, D, 1)); eL[0, -1, 0] = 1
        s.Le = [e0] + [None] * L; s.Re = [None] * L + [eL]
        for i in range(L - 1, 0, -1): s.Re[i] = s.addR(s.Re[i + 1], s.A[i], s.W[i])
        s.E = None; s.sv = [None] * L; s.err = 0
    def addL(s, E, A, W):
        T = np.tensordot(E, A, (2, 0)); T = np.tensordot(T, W, ((1, 2), (0, 3))); return np.tensordot(A, T, ((0, 1), (0, 3))).transpose(0, 2, 1)
    def addR(s, E, A, W):
        T = np.tensordot(A, E, (2, 2)); T = np.tensordot(T, W, ((1, 3), (3, 1))); return np.tensordot(A, T, ((1, 2), (3, 1))).transpose(0, 2, 1)
    def step(s, i, right, nit, m):
        L, R, W1, W2 = s.Le[i], s.Re[i + 2], s.W[i], s.W[i + 1]
        th = np.tensordot(s.A[i], s.A[i + 1], (2, 0)); sh = th.shape
        def mv(v):
            T = np.tensordot(L, v.reshape(sh), (2, 0)); T = np.tensordot(T, W1, ((1, 2), (0, 3)))   # a s2 r | w s1'
            T = np.tensordot(T, W2, ((3, 1), (0, 3)))                                              # a r s1' w s2'
            return np.tensordot(T, R, ((1, 3), (2, 1))).ravel()
        v = th.ravel(); v = v / np.linalg.norm(v); V = [v]; al = []; be = []
        for k in range(nit):
            w = mv(V[-1]); a = V[-1] @ w; al.append(a); w = w - a * V[-1] - (be[-1] * V[-2] if be else 0)
            for u in V: w = w - (u @ w) * u
            b = np.linalg.norm(w)
            if b < 1e-11: break
            be.append(b); V.append(w / b)
        n = len(al); e, U = np.linalg.eigh(np.diag(al) + np.diag(be[:n - 1], 1) + np.diag(be[:n - 1], -1))
        s.E = e[0]; v = sum(U[j, 0] * V[j] for j in range(n)); M = v.reshape(sh[0] * sh[1], -1)
        try: u, S, vt = np.linalg.svd(M, full_matrices=False)
        except np.linalg.LinAlgError: u, S, vt = np.linalg.svd(M + 1e-14 * np.random.randn(*M.shape), full_matrices=False)
        k = max(1, min(m, int((S > 1e-10).sum()))); s.err = max(s.err, float((S[k:] ** 2).sum())); u, S, vt = u[:, :k], S[:k], vt[:k]; S = S / np.linalg.norm(S)
        s.sv[i] = S
        if right: s.A[i] = u.reshape(sh[0], sh[1], k); s.A[i + 1] = (S[:, None] * vt).reshape(k, sh[2], sh[3]); s.Le[i + 1] = s.addL(L, s.A[i], W1)
        else: s.A[i + 1] = vt.reshape(k, sh[2], sh[3]); s.A[i] = (u * S).reshape(sh[0], sh[1], k); s.Re[i + 1] = s.addR(R, s.A[i + 1], W2)
    def run(s, sweeps=12, tol=1e-9, nit=6):
        old = 1e9; L = s.L
        for k in range(sweeps):
            s.err = 0; m = min(s.m, 12 * 2 ** k)
            for i in range(L - 1): s.step(i, True, nit, m)
            for i in range(L - 2, -1, -1): s.step(i, False, nit, m)
            if abs(s.E - old) < tol and m == s.m: break
            old = s.E
        return s.E
