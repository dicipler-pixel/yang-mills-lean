# SCRIPT: SU3_CUBE_GAP
# One-link resampling gap of an open SU(3) cube, Wilson weight exp(beta/3 Re tr U_face) on all six faces.
# gap = min over gauge-invariant psi of  sum_e E|psi - E_e psi|^2 / Var psi.
# The minimum is taken over 59 C-even and 28 C-odd loop functions, so every value is an UPPER estimate.
# Cross-fitting: the function is chosen on 3/4 of the data and scored on the rest.
import csv, itertools, multiprocessing as mp
import numpy as np
H = lambda x: np.conj(np.swapaxes(x, -1, -2)); I3 = np.eye(3, dtype=complex)
V = list(itertools.product((0, 1), repeat=3)); L = {}
for v in V:
    for m in range(3):
        if v[m] == 0: L[(v, m)] = len(L)
def step(v, m):
    s = 1 if v[m] == 0 else -1; w = tuple(x + s * (i == m) for i, x in enumerate(v))
    return (L[(min(v, w), m)], s), w
faces = []
for a, b in ((0, 1), (1, 2), (0, 2)):
    for s in (0, 1):
        v = tuple(s if i == 3 - a - b else 0 for i in range(3)); p = []
        for m in (a, b, a, b): q, v = step(v, m); p.append(q)
        faces.append(p)
found = {}
def walk(start, v, path, seen):
    for m in range(3):
        q, w = step(v, m)
        if path and q[0] == path[-1][0]: continue
        if w == start and len(path) >= 3: found.setdefault(frozenset(x[0] for x in path + [q]), path + [q])
        elif w != start and w not in seen: walk(start, w, path + [q], seen | {w})
for v in V: walk(v, v, [], {v})
fk = [frozenset(k for k, _ in f) for f in faces]
loops = faces + sorted((l for k, l in found.items() if k not in fk), key=len); assert len(loops) == 28
def prod(U, p):
    g = None
    for k, s in p:
        x = U[:, k] if s > 0 else H(U[:, k]); g = x if g is None else g @ x
    return g
around = []
for e in range(12):
    R = []
    for f in faces:
        if e in [k for k, _ in f]:
            g = f if dict(f)[e] > 0 else [(k, -s) for k, s in reversed(f)]; j = [k for k, _ in g].index(e); R.append(g[j+1:] + g[:j])
    around.append(R)
staple = lambda U, e: sum(prod(U, R) for R in around[e])
def su2(q0, q1, q2, q3): return np.stack([np.stack([q0 + 1j*q3, q2 + 1j*q1], -1), np.stack([-q2 + 1j*q1, q0 - 1j*q3], -1)], -2)
def heatbath(rng, U, S, beta, n):
    M = len(U)
    for _ in range(n):
        for a, b in ((0, 1), (1, 2), (0, 2)):
            W = U[:, [a, b], :] @ S[:, :, [a, b]]
            q = np.stack([(W[:,0,0] + W[:,1,1]).real, (W[:,0,1] + W[:,1,0]).imag, (W[:,0,1] - W[:,1,0]).real, (W[:,0,0] - W[:,1,1]).imag], 1) / 2
            k = np.linalg.norm(q, axis=1); al = 2 * beta / 3 * k; x0 = np.empty(M); todo = np.arange(M)
            while len(todo):
                A = al[todo]; r = rng.random((4, len(todo))) + 1e-300; small = A < 1.5
                lam = -(np.log(r[0]) + np.cos(2*np.pi*r[1])**2 * np.log(r[2])) / np.maximum(A, 1e-12)
                c = np.where(small, 2*r[0] - 1, 1 - lam)
                ok = np.where(small, r[3] < np.sqrt(np.maximum(0, 1 - c*c)) * np.exp(A*(c - 1)), (r[3]**2 <= 1 - lam/2) & (c >= -1))
                x0[todo[ok]] = c[ok]; todo = todo[~ok]
            z = rng.normal(size=(M, 3)); z *= (np.sqrt(np.maximum(0, 1 - x0**2)) / np.linalg.norm(z, axis=1))[:, None]
            v = q / np.maximum(k, 1e-300)[:, None]; v[k < 1e-12] = (1, 0, 0, 0)
            U[:, [a, b], :] = su2(x0, *z.T) @ H(su2(*v.T)) @ U[:, [a, b], :]
    Q, R = np.linalg.qr(U); d = np.diagonal(R, axis1=1, axis2=2); Q = Q * (d / abs(d))[:, None, :]
    return Q / np.exp(1j * np.angle(np.linalg.det(Q)) / 3)[:, None, None]
pairs = [(i, j) for i in range(6) for j in range(i, 6)]
def feats(U):
    t = np.stack([np.trace(prod(U, l), axis1=1, axis2=2) for l in loops], 1); f = t[:, :6]
    return np.concatenate([t.real, abs(f)**2] + [(f[:, [i]] * f[:, [j]]).real for i, j in pairs] + [(f[:, [i]] * f[:, [j]].conj()).real for i, j in pairs if i < j], 1), t.imag
def best(D, G):
    w, Q = np.linalg.eigh(G); k = w > 1e-6 * w[-1]; T = Q[:, k] / np.sqrt(w[k]); return T @ np.linalg.eigh(T.T @ D @ T)[1][:, 0]
def run(a):
    beta, M, meas, seed = a; rng = np.random.default_rng(seed); U = np.broadcast_to(I3, (M, 12, 3, 3)).copy(); acc = []
    def sweep(n):
        for _ in range(n):
            for e in range(12): U[:, e] = heatbath(rng, U[:, e], staple(U, e), beta, 2)
    sweep(60)
    for _ in range(meas):
        sweep(3); F = feats(U); D = [0, 0]
        for e in range(12):
            W = U.copy(); W[:, e] = heatbath(rng, np.broadcast_to(I3, (M, 3, 3)).copy(), staple(U, e), beta, 8)
            for c, g in enumerate(feats(W)): x = F[c] - g; D[c] = D[c] + x.T @ x / (2 * M)
        acc.append([(D[c], F[c].T @ F[c] / M, F[c].mean(0)) for c in (0, 1)])
    def comb(R, c):
        D, G, m = [sum(r[c][k] for r in R) / len(R) for k in (0, 1, 2)]; return D, G - np.outer(m, m)
    out = [beta, sum(x[0][2][:6].mean() for x in acc) / meas / 3]
    for c in (0, 1):
        s = []
        for b in range(4):
            v = best(*comb([r for i, r in enumerate(acc) if i % 4 != b], c)); D, G = comb([r for i, r in enumerate(acc) if i % 4 == b], c)
            s.append((v @ D @ v) / (v @ G @ v))
        out += [float(np.mean(s)), float(np.std(s, ddof=1) / 2)]
    print('beta=%6g  mean face=%.4f   C-even %.4f +- %.4f   C-odd %.4f +- %.4f' % tuple(out), flush=True); return out
if __name__ == '__main__':
    B = [0, 1, 2, 3, 4.5, 6, 8, 11, 16, 25, 50, 150]
    with mp.Pool(2) as P: R = P.map(run, [(b, 4000, 24, 100 + i) for i, b in enumerate(B)], chunksize=1)
    with open('su3_cube_gap.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['beta', 'mean_face', 'gap_C_even', 'err', 'gap_C_odd', 'err']); w.writerows(R)
