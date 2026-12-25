# SCRIPT: CHAIN
# Two-block variational solver (White's method) with a conserved charge, for H = sum K_i - lam sum N(i).N(i+1) + end fields.
# The coupling is written  N.N' = (P M' + M P')/2 + Z Z'  with P = Nx + i Ny (raises the charge by one), M = its transpose.
import numpy as np
from math import sqrt

def site(kind, cap):
    if kind == 'O2':
        n = np.arange(-cap, cap + 1); d = len(n); return n ** 2 / 2., np.eye(d, k=-1), np.zeros((d, d)), n
    if kind == 'O3':
        st = [(l, m) for l in range(cap + 1) for m in range(-l, l + 1)]; ix = {s: i for i, s in enumerate(st)}; d = len(st); z = np.zeros((d, d)); p = np.zeros((d, d))
        for (l, m), i in ix.items():
            if (l + 1, m) in ix: z[ix[l + 1, m], i] = z[i, ix[l + 1, m]] = sqrt(((l + 1) ** 2 - m * m) / ((2 * l + 1) * (2 * l + 3)))
            if (l + 1, m + 1) in ix: p[ix[l + 1, m + 1], i] = -sqrt((l + m + 1) * (l + m + 2) / ((2 * l + 1) * (2 * l + 3)))
            if (l - 1, m + 1) in ix: p[ix[l - 1, m + 1], i] = sqrt((l - m) * (l - m - 1) / ((2 * l - 1) * (2 * l + 1)))
        return np.array([l * (l + 1) / 2. for l, m in st]), p, z, np.array([m for l, m in st])
    s = cap; d = int(2 * s + 1); m = s - np.arange(d); p = np.zeros((d, d))   # 'SP', charge counted in units of m, shifted to whole numbers
    for i in range(1, d): p[i - 1, i] = sqrt(s * (s + 1) - m[i] * (m[i] + 1))
    return np.zeros(d), p, np.diag(m), np.round(m + s).astype(int)

class Chain:
    def __init__(s, st, L, lam, m, target=0, f=(0, 0), nocharge=False):
        K, P, Z, q = st; s.d = len(K); s.L, s.lam, s.m, s.t = L, lam, m, 0 if nocharge else target
        s.q = np.zeros(s.d, int) if nocharge else q; s.K = K; s.P = P; s.Z = Z; s.f = f; s.X = (P + P.T) / 2 if nocharge else Z
        s.err = 0; s.nc = nocharge; s.build()
    def on(s, i):
        h = np.diag(s.K).astype(float)
        if i == 0: h = h - s.lam * s.f[0] * s.X
        if i == s.L - 1: h = h - s.lam * s.f[1] * s.X
        return h
    # a block: {'n': {charge: dim}, 'H': {Q: mat}, 'P': {Q: mat to Q+1}, 'Z': {Q: mat}}
    def empty(s): return dict(n={0: 1}, H={0: np.zeros((1, 1))}, P=None, Z=None)
    def dq(s): return 0 if s.nc else 1
    def enlarge(s, B, i):
        off, n = {}, {}
        for x in range(s.d):
            for Q, k in B['n'].items(): off[(Q + s.q[x], x)] = (n.get(Q + s.q[x], 0), k); n[Q + s.q[x]] = n.get(Q + s.q[x], 0) + k
        h = s.on(i); H = {Q: np.zeros((k, k)) for Q, k in n.items()}; Z = {Q: np.zeros((k, k)) for Q, k in n.items()}
        dq = s.dq(); P = {Q: np.zeros((n[Q + dq], k)) for Q, k in n.items() if Q + dq in n}
        for (Q, x), (o, k) in off.items():
            b = Q - s.q[x]; sl = slice(o, o + k); H[Q][sl, sl] += B['H'][b]
            for y in range(s.d):
                if (Q, y) in off and b == Q - s.q[y]:
                    o2, k2 = off[Q, y]; s2 = slice(o2, o2 + k2); I = np.eye(k)
                    if h[y, x]: H[Q][s2, sl] += h[y, x] * I
                    if s.Z[y, x]: Z[Q][s2, sl] += s.Z[y, x] * I
                if (Q + dq, y) in off and Q + dq - s.q[y] == b and s.P[y, x]:
                    o2, k2 = off[Q + dq, y]; P[Q][o2:o2 + k2, sl] += s.P[y, x] * np.eye(k)
                if B['P'] is not None and (Q, y) in off:
                    o2, k2 = off[Q, y]; s2 = slice(o2, o2 + k2); c = Q - s.q[y]
                    if c == b and s.Z[y, x]: H[Q][s2, sl] -= s.lam * s.Z[y, x] * B['Z'][b]
                    if c == b + dq and s.P[x, y] and b in B['P']: H[Q][s2, sl] -= s.lam / 2 * s.P[x, y] * B['P'][b]      # P(block) M(site)
                    if c == b - dq and s.P[y, x] and c in B['P']: H[Q][s2, sl] -= s.lam / 2 * s.P[y, x] * B['P'][c].T    # M(block) P(site)
        return dict(n=n, H=H, P=P, Z=Z, off=off)
    def rot(s, E, U):
        n = {Q: u.shape[1] for Q, u in U.items()}; dq = s.dq()
        return dict(n=n, H={Q: U[Q].T @ E['H'][Q] @ U[Q] for Q in U}, Z={Q: U[Q].T @ E['Z'][Q] @ U[Q] for Q in U},
                    P={Q: U[Q + dq].T @ E['P'][Q] @ U[Q] for Q in U if Q + dq in U and Q in E['P']})
    def mv(s, A, B, psi):
        lam, t, dq = s.lam, s.t, s.dq(); out = {}
        for Q, x in psi.items():
            y = A['H'][Q] @ x + x @ B['H'][t - Q].T - lam * (A['Z'][Q] @ x @ B['Z'][t - Q].T); out[Q] = out.get(Q, 0) + y
        for Q, x in psi.items():
            if Q + dq in psi: out[Q + dq] = out[Q + dq] - lam / 2 * (A['P'][Q] @ x @ B['P'][t - Q - dq])          # P left, M right
            if Q - dq in psi: out[Q - dq] = out[Q - dq] - lam / 2 * (A['P'][Q - dq].T @ x @ B['P'][t - Q].T)      # M left, P right
        return out
    def solve(s, A, B, g, nit, tol):
        keys = [Q for Q in A['n'] if s.t - Q in B['n']]; sh = {Q: (A['n'][Q], B['n'][s.t - Q]) for Q in keys}
        of = np.cumsum([0] + [a * b for a, b in sh.values()]); pk = lambda d: np.concatenate([d[Q].ravel() for Q in keys]); up = lambda v: {Q: v[of[j]:of[j + 1]].reshape(sh[Q]) for j, Q in enumerate(keys)}
        if g is None: v = np.random.default_rng(3).normal(size=of[-1])
        else: v = np.concatenate([(g[Q] if Q in g else np.zeros(sh[Q])).ravel() for Q in keys]) + 1e-9 * np.random.default_rng(3).normal(size=of[-1])
        v /= np.linalg.norm(v); V = [v]; al = []; be = []
        for k in range(min(nit, of[-1])):
            w = pk(s.mv(A, B, up(V[-1]))); al.append(V[-1] @ w); M = np.array(V); w = w - M.T @ (M @ w); w = w - M.T @ (M @ w); b = np.linalg.norm(w)
            e, U = np.linalg.eigh(np.diag(al) + np.diag(be, 1) + np.diag(be, -1))
            if b * abs(U[-1, 0]) < tol or b < 1e-12: break
            be.append(b); V.append(w / b)
        n = len(al); return e[0], up(np.array(V[:n]).T @ U[:, 0])
    def split(s, psi, left):
        t = s.t; dec = {}; al = []
        for Q, x in psi.items():
            u, S, vt = np.linalg.svd(x, full_matrices=False); dec[Q] = (u, S, vt); al += [(z, Q) for z in S]
        al.sort(reverse=True); S2 = np.array([a[0] for a in al]); k = min(s.m, int((S2 > 1e-9).sum())); s.err = max(s.err, float((S2[k:] ** 2).sum())); s.spec = S2[:k]; cnt = {}
        for z, Q in al[:k]: cnt[Q] = cnt.get(Q, 0) + 1
        if left: return {Q: dec[Q][0][:, :c] for Q, c in cnt.items()}, {Q: dec[Q][1][:c, None] * dec[Q][2][:c] for Q, c in cnt.items()}
        return {t - Q: dec[Q][2][:c].T for Q, c in cnt.items()}, {Q: dec[Q][0][:, :c] * dec[Q][1][:c] for Q, c in cnt.items()}
    def build(s):
        # warm-up: grow both blocks keeping low states of a small superblock
        L = s.L; s.LB = [None] * (L + 1); s.RB = [None] * (L + 1); s.U = [None] * L; s.V = [None] * L; s.LB[0] = s.empty(); s.RB[L] = s.empty(); keep = 24
        for i in range(L - 1, 0, -1):
            E = s.enlarge(s.RB[i + 1], i); ev = []; dec = {}
            for Q, h in E['H'].items():
                e, u = np.linalg.eigh(h); dec[Q] = u; ev += [(z, Q) for z in e]
            ev.sort(); cnt = {}
            for z, Q in ev[:keep]: cnt[Q] = cnt.get(Q, 0) + 1
            if s.t or 'SPQ' in s.__dict__:
                for Q in dec: cnt[Q] = max(cnt.get(Q, 0), min(2, dec[Q].shape[1]))
            s.V[i] = {Q: dec[Q][:, :c] for Q, c in cnt.items()}; s.RB[i] = s.rot(E, s.V[i])
    def run(s, sweeps=10, tol=1e-9, nit=12):
        L = s.L; g = None; old = 1e9; mm = s.m
        for k in range(sweeps):
            s.m = min(mm, 16 * 2 ** k); s.err = 0
            for i in range(L - 1):
                A = s.enlarge(s.LB[i], i); B = s.enlarge(s.RB[i + 2], i + 1)
                e, psi = s.solve(A, B, g, nit if g is not None else 40, 1e-10); s.E = e
                if i == L - 2: break
                U, R = s.split(psi, True); s.U[i] = U; s.LB[i + 1] = s.rot(A, U); g = s.shift_right(U, R, B, s.V[i + 2])
            for i in range(L - 2, -1, -1):
                A = s.enlarge(s.LB[i], i); B = s.enlarge(s.RB[i + 2], i + 1)
                if i < L - 2: e, psi = s.solve(A, B, g, nit, 1e-10); s.E = e
                if i == (L - 2) // 2: s.mid = s.split(psi, False) and s.spec.copy()
                if i == 0: g = psi; break
                V, R = s.split(psi, False); s.V[i + 1] = V; s.RB[i + 1] = s.rot(B, V); g = s.shift_left(V, R, A, s.U[i - 1])
            if abs(s.E - old) < tol and s.m == mm: break
            old = s.E
        s.m = mm; return s.E
    def shift_right(s, U, R, B, V):
        # R[Q]: new-left(Q) x enlarged-right(t-Q) = (site x, block b);  V: block b basis inside next enlarged right
        g = {}; nl = {Q: u.shape[1] for Q, u in U.items()}; off = {}; n = {}
        for x in range(s.d):
            for Q, k in nl.items(): off[(Q + s.q[x], x)] = n.get(Q + s.q[x], 0); n[Q + s.q[x]] = n.get(Q + s.q[x], 0) + k
        for Q, r in R.items():
            for x in range(s.d):
                if (s.t - Q, x) in B['off']:
                    o, k = B['off'][s.t - Q, x]; b = s.t - Q - s.q[x]; Q2 = Q + s.q[x]
                    if Q2 not in g: g[Q2] = np.zeros((n[Q2], V[b].shape[0]))
                    g[Q2][off[Q2, x]:off[Q2, x] + r.shape[0]] += r[:, o:o + k] @ V[b].T
        return g
    def shift_left(s, V, R, A, U):
        g = {}; nr = {Q: v.shape[1] for Q, v in V.items()}; off = {}; n = {}
        for x in range(s.d):
            for Q, k in nr.items(): off[(Q + s.q[x], x)] = n.get(Q + s.q[x], 0); n[Q + s.q[x]] = n.get(Q + s.q[x], 0) + k
        for Q, r in R.items():
            for x in range(s.d):
                if (Q, x) in A['off']:
                    o, k = A['off'][Q, x]; b = Q - s.q[x]; c = s.t - Q; c2 = c + s.q[x]
                    if b not in g: g[b] = np.zeros((U[b].shape[0], n[c2]))
                    g[b][:, off[c2, x]:off[c2, x] + r.shape[1]] += U[b] @ r[o:o + k]
        return g

def exact(st, L, lam, k=4, f=(0, 0), xf=False):
    import scipy.sparse as sp, scipy.sparse.linalg as sla
    K, P, Z, q = st; d = len(K); S = sp.csr_matrix; X = (P + P.T) / 2 if xf else Z
    bond = -lam * ((np.kron(P, P.T) + np.kron(P.T, P)) / 2 + np.kron(Z, Z)); H = 0; I = lambda n: sp.identity(d ** n)
    for i in range(L): H = H + sp.kron(sp.kron(I(i), S(np.diag(K) - lam * X * (f[0] * (i == 0) + f[1] * (i == L - 1)))), I(L - 1 - i))
    for i in range(L - 1): H = H + sp.kron(sp.kron(I(i), S(bond)), I(L - 2 - i))
    return np.sort(sla.eigsh(S(H), k=k, which='SA', tol=1e-11)[0])

if __name__ == '__main__':
    import time
    for nm, st, lam, L, t0, t1 in (('three directions, cap 1', site('O3', 1), 3., 6, 0, 1), ('two directions, cap 1', site('O2', 1), 3., 8, 0, 1), ('two directions, cap 2', site('O2', 2), 2., 6, 0, 1),
                               ('three directions, cap 2', site('O3', 2), 2., 4, 0, 1), ('spin 1', site('SP', 1), -1., 8, 8, 9), ('spin 1/2', site('SP', .5), -1., 12, 6, 7)):
        t = time.time(); print(nm, exact(st, L, lam).round(8), 'mine', round(Chain(st, L, lam, 40, t0).run(), 8), round(Chain(st, L, lam, 40, t1).run(), 8), round(time.time() - t, 1), 's', flush=True)
    for fs in ((1, 1), (1, -1)):
        print('ends', fs, 'three', exact(site('O3', 1), 5, 3., 1, fs).round(8), round(Chain(site('O3', 1), 5, 3., 40, 0, fs).run(), 8), 'two', exact(site('O2', 2), 5, 2., 1, fs, True).round(8), round(Chain(site('O2', 2), 5, 2., 40, 0, fs, True).run(), 8))
