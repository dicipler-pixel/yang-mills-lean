# SCRIPT: TUBE
# Gauge rooms in a tube one room round, endless along x. One link P_x loops round the tube at each x; one link U_x joins x to x+1.
# Walk along x and set every U_x = 1 (open ends allow it). What the U links carried becomes the total turning charge to the left of the cut. EXACT map:
#   colour group U(1):   tops of two directions,  H = sum n_x^2 (times kin)            - lam sum N_x.N_{x+1}        (nothing on the cuts: the charge is zero)
#   colour group SU(2):  tops of FOUR directions, H = kin sum j(j+1) + string * sum_cuts |T_1+...+T_x|^2 - lam sum N_x.N_{x+1},  T = turning of the last three directions, whole chain a singlet
# (Re tr P P'^-1 = 2 N.N' for SU(2).)  string = kin is the gauge theory; string = 0 is the plain four-direction chain.  Centre: N -> -N, parity of 2j.
# Cap: loops up to j = 1/2 on each round link (5 states), which keeps the group and the centre exactly.
import numpy as np
add = lambda a, b: (((a >> 1) + (b >> 1)) << 1) | ((a ^ b) & 1)
neg = lambda a: ((-(a >> 1)) << 1) | (a & 1)
def site4(kin):
    r = 2 ** -.5; P = np.zeros((5, 5)); Z = np.zeros((5, 5)); N0 = np.zeros((5, 5)); T = np.zeros((5, 5))      # 0:s 1:n0 2:+ 3:0 4:-
    N0[0, 1] = N0[1, 0] = .5; Z[0, 3] = Z[3, 0] = .5; P[2, 0] = -r; P[0, 4] = r; T[2, 3] = T[3, 4] = 2 ** .5
    q = np.array([0, 1, (1 << 1) | 1, 1, (-1 << 1) | 1]); return dict(K=kin * np.array([0, .75, .75, .75, .75]), q=q, ops=dict(P=(3, P), Z=(1, Z), N0=(1, N0), M=((-1 << 1) | 1, P.T), T=(2, T)))
BOND = [(.5, 'P', 'M'), (.5, 'M', 'P'), (1, 'Z', 'Z'), (1, 'N0', 'N0')]
class Tube:
    def __init__(s, L, lam, string, m, parity=0, kin=1., mu=2.): s.S = site4(kin); s.L, s.lam, s.g, s.m, s.t, s.mu = L, lam, string, m, parity, mu; s.d = 5
    def cas(s, n, T, Q):                                    # T^2 on sector Q
        z = Q >> 1; k = n[Q]; C = z * (z + 1) * np.eye(k)   # T^2 = Tz(Tz+1) + T- T+
        if Q in T: C = C + T[Q].T @ T[Q]
        return C
    def enlarge(s, B):
        off, n = {}, {}; S = s.S
        for x in range(s.d):
            for Q, k in B['n'].items(): R = add(Q, S['q'][x]); off[R, x] = (n.get(R, 0), k, Q); n[R] = n.get(R, 0) + k
        O = {}
        for a, (sh, X) in S['ops'].items():
            O[a] = {Q: np.zeros((n[add(Q, sh)], k)) for Q, k in n.items() if add(Q, sh) in n}
            for (Q, x), (o, k, b) in off.items():
                R = add(Q, sh)
                for y in range(s.d):
                    if X[y, x] and (R, y) in off and off[R, y][2] == b: o2 = off[R, y][0]; O[a][Q][o2:o2 + k, o:o + k] += X[y, x] * np.eye(k)
                if a == 'T' and (R, x) in off:              # total raising: block part too
                    o2, k2, c = off[R, x]
                    if b in B['O'].get('T', {}) : O[a][Q][o2:o2 + k2, o:o + k] += B['O']['T'][b]
        H = {Q: np.zeros((k, k)) for Q, k in n.items()}
        for (Q, x), (o, k, b) in off.items():
            H[Q][o:o + k, o:o + k] += B['H'][b] + S['K'][x] * np.eye(k)
            for c, a, a2 in BOND:
                X = S['ops'][a2][1]; sh = S['ops'][a][0]
                if a in B['O'] and b in B['O'][a]:
                    for y in range(s.d):
                        if X[y, x] and (Q, y) in off: o2, k2, b2 = off[Q, y]; H[Q][o2:o2 + k2, o:o + k] -= s.lam * c * X[y, x] * B['O'][a][b]
        E = dict(n=n, H=H, O=O, off=off); E['C'] = {Q: s.cas(n, O['T'], Q) for Q in n}
        if s.g:
            for Q in n: H[Q] += s.g * E['C'][Q]
        return E
    def rot(s, E, U):
        O = {a: {Q: U[add(Q, s.S['ops'][a][0])].T @ E['O'][a][Q] @ U[Q] for Q in U if add(Q, s.S['ops'][a][0]) in U} for a in E['O']}
        return dict(n={Q: u.shape[1] for Q, u in U.items()}, H={Q: U[Q].T @ E['H'][Q] @ U[Q] for Q in U}, O=O)
    def rq(s, Q): return add(s.t, neg(Q))
    def mv(s, A, B, psi):
        out = {}; r = s.rq
        for Q, x in psi.items():
            hl = A['H'][Q] - .5 * s.g * A['C'][Q] + s.mu * A['C'][Q]; hr = B['H'][r(Q)] - .5 * s.g * B['C'][r(Q)] + s.mu * B['C'][r(Q)]
            out[Q] = out.get(Q, 0) + hl @ x + x @ hr + 2 * s.mu * (Q >> 1) * (r(Q) >> 1) * x
        for Q, x in psi.items():
            for c, a, a2 in BOND:
                R = add(Q, s.S['ops'][a][0])
                if R in psi: out[R] = out[R] - s.lam * c * (A['O'][a][Q] @ x @ B['O'][a2][r(Q)].T)
            R = add(Q, 2)
            if R in psi: out[R] = out[R] + s.mu * (A['O']['T'][Q] @ x @ B['O']['T'][r(R)])          # T+ left, T- right
            R = add(Q, -2)
            if R in psi: out[R] = out[R] + s.mu * (A['O']['T'][R].T @ x @ B['O']['T'][r(Q)].T)
        return out
    def solve(s, A, B, g, nit, tol, nev):
        keys = [Q for Q in A['n'] if s.rq(Q) in B['n']]; sh = {Q: (A['n'][Q], B['n'][s.rq(Q)]) for Q in keys}; of = np.cumsum([0] + [a * b for a, b in sh.values()])
        up = lambda v: {Q: v[of[j]:of[j + 1]].reshape(sh[Q]) for j, Q in enumerate(keys)}; pk = lambda d: np.concatenate([d[Q].ravel() for Q in keys]); rng = np.random.default_rng(3)
        lo, res = [], []
        for ev in range(nev):                               # one level at a time, each kept at right angles to those below
            v = rng.normal(size=of[-1]) if g is None else sum([np.concatenate([(g[ev][Q] if Q in g[ev] else np.zeros(sh[Q])).ravel() for Q in keys]), 1e-8 * rng.normal(size=of[-1])])
            for u in lo: v = v - (u @ v) * u
            v /= np.linalg.norm(v); V = [v]; al = []; be = []
            for k in range(min(nit, of[-1] - ev)):
                w = pk(s.mv(A, B, up(V[-1])));  al.append(V[-1] @ w); M = np.array(lo + V)
                for _ in range(2): w = w - M.T @ (M @ w)
                b = np.linalg.norm(w); e, U = np.linalg.eigh(np.diag(al) + np.diag(be, 1) + np.diag(be, -1))
                if b * abs(U[-1, 0]) < tol or b < 1e-12: break
                be.append(b); V.append(w / b)
            v = np.array(V[:len(al)]).T @ U[:, 0]; lo.append(v / np.linalg.norm(v)); res.append(e[0])
        return res, [up(v) for v in lo]
    def basis(s, psis, left):
        dec = {}; al = []; r = s.rq
        for Q in psis[0]:
            M = np.concatenate([p[Q] if left else p[Q].T for p in psis], 1); u, S, _ = np.linalg.svd(M, full_matrices=False); K = Q if left else r(Q); dec[K] = u; al += [(z, K) for z in S]
        al.sort(reverse=True); z = np.array([a[0] for a in al]); k = min(s.mm, int((z > 1e-8).sum()))
        while 0 < k < len(z) and z[k - 1] - z[k] < 1e-6 * z[k - 1]: k -= 1       # do not cut through a multiplet
        s.err = max(s.err, float((z[k:] ** 2).sum() / len(psis))); cnt = {}
        for _, Q in al[:k]: cnt[Q] = cnt.get(Q, 0) + 1
        return {Q: dec[Q][:, :c] for Q, c in cnt.items()}
    def push(s, psis, U, E2, V, left):
        # move the guess one step: psi -> U^T psi, then regroup the site
        out = []; r = s.rq; nn = {Q: u.shape[1] for Q, u in U.items()}; off, n = {}, {}
        for x in range(s.d):
            for Q, k in nn.items(): R = add(Q, s.S['q'][x]); off[R, x] = n.get(R, 0); n[R] = n.get(R, 0) + k
        for p in psis:
            g = {}
            for Q, u in U.items():
                PQ = p.get(Q if left else r(Q));
                if PQ is None: continue
                c = u.T @ (PQ if left else PQ.T); R = r(Q)
                for x in range(s.d):
                    if (R, x) in E2['off']:
                        o, k, b = E2['off'][R, x]; Q2 = add(Q, s.S['q'][x]); G = g.setdefault(Q2, np.zeros((n[Q2], V[b].shape[0]))); G[off[Q2, x]:off[Q2, x] + c.shape[0]] += c[:, o:o + k] @ V[b].T
            out.append(g if left else {r(Q): G.T for Q, G in g.items()})
        return out
    def run(s, sweeps=8, tol=1e-8, nit=12, nev=1):
        L = s.L; e0 = dict(n={0: 1}, H={0: np.zeros((1, 1))}, O={}); s.mm = s.m; LB = [e0] + [None] * L; RB = [None] * L + [e0]; U = [None] * L; V = [None] * L
        for i in range(L - 1, 0, -1):
            E = s.enlarge(RB[i + 1]); ev = []; dec = {}
            for Q, h in E['H'].items(): e, u = np.linalg.eigh(h); dec[Q] = u; ev += [(round(z, 8), Q) for z in e]
            ev.sort(); k = min(len(ev), 40)
            while k < len(ev) and ev[k][0] - ev[k - 1][0] < 1e-6: k += 1
            cnt = {}
            for _, Q in ev[:k]: cnt[Q] = cnt.get(Q, 0) + 1
            V[i] = {Q: dec[Q][:, :c] for Q, c in cnt.items()}; RB[i] = s.rot(E, V[i])
        g = None; old = 1e9
        for k in range(sweeps):
            s.mm = min(s.m, 30 * 2 ** k); s.err = 0
            for i in range(L - 1):
                A, B = s.enlarge(LB[i]), s.enlarge(RB[i + 2]); e, p = s.solve(A, B, g, nit if g else 40, 1e-9, nev)
                if i == L - 2: break
                U[i] = s.basis(p, True); LB[i + 1] = s.rot(A, U[i]); g = s.push(p, U[i], B, V[i + 2], True)
            for i in range(L - 2, -1, -1):
                if i < L - 2: A, B = s.enlarge(LB[i]), s.enlarge(RB[i + 2]); e, p = s.solve(A, B, g, nit, 1e-9, nev)
                if i == 0: g = p; break
                V[i + 1] = s.basis(p, False); RB[i + 1] = s.rot(B, V[i + 1]); g = s.push(p, V[i + 1], A, U[i - 1], False)
            s.E = e
            if abs(e[-1] - old) < tol and s.mm == s.m: break
            old = e[-1]
        return s.E
def exact(L, lam, string, kin=1., mu=2.):
    S = site4(kin); d = 5; I = np.eye; op = lambda X, i: np.kron(np.kron(I(d ** i), X), I(d ** (L - 1 - i))); O = {a: X for a, (_, X) in S['ops'].items()}; H = sum(op(np.diag(S['K']), i) for i in range(L))
    for i in range(L - 1): H = H - lam * sum(c * op(O[a], i) @ op(O[b], i + 1) for c, a, b in BOND)
    Tz = np.diag([0, 0, 1., 0, -1]); par = 1.
    for x in range(L):
        Tp = sum(op(O['T'], i) for i in range(x + 1)); tz = sum(op(Tz, i) for i in range(x + 1)); H = H + (mu if x == L - 1 else string) * (Tp.T @ Tp + tz @ tz + tz)
    P = np.diag([1., -1, -1, -1, -1]); par = np.array([1.])
    for i in range(L): par = np.kron(par, np.diag(P))
    out = []
    for s_ in (1, -1):
        k = np.flatnonzero((par == s_) & (np.abs(np.diag(tz)) < .1)); out.append(np.linalg.eigvalsh(H[np.ix_(k, k)])[:3].round(7))
    return out
if __name__ == '__main__':
    import time
    for L, lam, g in ((4, 4., 1.), (4, 4., 0.), (4, 12., 1.)):
        t = time.time(); print('L', L, 'lam', lam, 'string', g, 'exact even, odd:', *exact(L, lam, g), ' mine:', np.round(Tube(L, lam, g, 60, 0).run(nev=2), 7), np.round(Tube(L, lam, g, 60, 1).run(), 7), round(time.time() - t, 1), 's', flush=True)
