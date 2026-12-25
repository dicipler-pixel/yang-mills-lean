# SCRIPT: S2_SHEET_NOISE
# (A) leaning sheet: pair test and star test against the true tick.
# (B) noise: heat-bath steps are kept/dropped projectors (conditional expectation = restrict so the inside cancels).
#     overlap of neighbouring steps c = tanh(beta); piece law tick >= 1 - g*c, g = number of overlapping neighbours.
# (C) Ising chain: how the piece size m needed grows with beta. (D) Z2 gauge sheet: true tick in the plaquette sector.
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sla
np.set_printoptions(precision=6, suppress=True)

print('--- A. leaning sheet (square mesh, each edge drops direction e_i - q e_j)')
def sheet(L, q):
    n = L * L; H = np.zeros((n, n)); idx = lambda x, y: (x % L) * L + (y % L)
    for x in range(L):
        for y in range(L):
            for dx, dy in ((1, 0), (0, 1)):
                v = np.zeros(n); v[idx(x, y)] = 1; v[idx(x + dx, y + dy)] = -q; H += np.outer(v, v) / (1 + q * q)
    return H
for q in [1.0, 1.2, 2.0, 3.0]:
    c = q / (1 + q * q)
    w = np.sort(np.linalg.eigvalsh(sheet(24, q)))
    wv = np.array([1, 1, -q, -q.__float__()]); G = np.diag(1 - wv**2 / (1 + q * q)) + np.outer(wv, wv) / (1 + q * q)
    es = np.linalg.eigvalsh(G)[0]
    pair = 1 - (4 * c + 1 / (1 + q * q) + q * q / (1 + q * q))
    print(f'q={q}: true tick torus 24x24 lowest two {w[:2]} formula 2(1-2c)={2*(1-2*c):.6f} | pair test 1-sum c = {pair:.4f} | star tick {es:.6f} must beat 0.5 -> bound {2*es-1:.4f}')

print('--- B. overlap of two neighbouring heat-bath steps, Ising pair with fields a,b from the rest: c = |corr|, sup at a=b=0')
def corr(J, a, b):
    s = np.array([1, -1.]); W = np.exp(J * np.outer(s, s) + a * s[:, None] + b * s[None, :]); W /= W.sum()
    m1 = (W.sum(1) * s).sum(); m2 = (W.sum(0) * s).sum(); e = (W * np.outer(s, s)).sum()
    return (e - m1 * m2) / np.sqrt((1 - m1**2) * (1 - m2**2))
for J in [0.2, 0.5, 1.0]:
    best = max(abs(corr(J, a, b)) for a in np.linspace(-3, 3, 61) for b in np.linspace(-3, 3, 61))
    print(f'beta={J}: sup over fields {best:.6f}  tanh beta {np.tanh(J):.6f}')
print(' piece law (pairs): tick >= 1 - g tanh(beta). dies at beta* = artanh(1/g):')
for name, g, bc in [('Ising chain', 2, 'none (true tick 1 - tanh 2beta > 0 always)'), ('Ising square sheet', 4, '0.4407'), ('Ising cubic', 6, '0.2217'),
                    ('Z2 gauge sheet (links sharing a face)', 6, 'none'), ('Z2 gauge 3D', 12, '0.7613'), ('Z2 gauge 4D', 18, '0.4407')]:
    print(f'  {name:40s} g={g:2d} beta*={np.arctanh(1/g):.4f}   where order really sets in: {bc}')

print('--- C. Ising chain heat bath, open piece of m sites, ends frozen in the worst way: first beta where eps_m <= 1/m')
def piece_gap(m, beta):
    worst = 9
    for bl, br in ((1, 1), (1, -1)):
        states = list(itertools.product([1, -1], repeat=m)); n = len(states); pos = {s: i for i, s in enumerate(states)}
        E = lambda s: -beta * (bl * s[0] + br * s[-1] + sum(s[i] * s[i + 1] for i in range(m - 1)))
        w = np.array([np.exp(-E(s)) for s in states]); S = np.zeros((n, n))
        for i, s in enumerate(states):
            for k in range(m):
                t = list(s); t[k] = -t[k]; j = pos[tuple(t)]
                S[i, i] += w[j] / (w[i] + w[j]); S[i, j] -= np.sqrt(w[i] * w[j]) / (w[i] + w[j])
        ev = np.linalg.eigvalsh(S); worst = min(worst, ev[1])
    return worst
for m in [2, 3, 4, 6, 8, 10]:
    lo, hi = 0.0, 3.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if piece_gap(m, mid) > 1 / m: lo = mid
        else: hi = mid
    e = piece_gap(m, lo * 0.8)
    print(f'm={m:2d}: passes up to beta={lo:.4f}; true tick there 1-tanh(2beta)={1-np.tanh(2*lo):.5f}; m*true={m*(1-np.tanh(2*lo)):.3f}')

print('--- D. Z2 gauge sheet, heat bath on links, open L x L faces, gauge-invariant (face) sector. EXACT one-face rate 4(1 - tanh 2beta)')
def gauge_gap(L, beta):
    nP = L * L; n = 2**nP; pid = lambda x, y: x * L + y
    links = []
    for x in range(L + 1):
        for y in range(L):   # vertical-type link between faces (x-1,y),(x,y)
            links.append([pid(a, y) for a in (x - 1, x) if 0 <= a < L])
    for x in range(L):
        for y in range(L + 1):
            links.append([pid(x, b) for b in (y - 1, y) if 0 <= b < L])
    st = np.arange(n); bits = ((st[:, None] >> np.arange(nP)) & 1); spin = 1 - 2 * bits; lw = beta * spin.sum(1)
    rows, cols, vals = [], [], []; diag = np.zeros(n)
    for fl in links:
        mask = sum(1 << p for p in fl); j = st ^ mask; d = lw[j] - lw
        r = 1 / (1 + np.exp(-d)); diag += r
        rows.append(st); cols.append(j); vals.append(-1 / (2 * np.cosh(d / 2)))
    S = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)) + sp.diags(diag)
    if n <= 512: ev = np.linalg.eigvalsh(S.toarray())
    else: ev = np.sort(sla.eigsh(S, k=4, sigma=-1e-3, which='LM', return_eigenvectors=False))
    return ev[1]
for beta in [0.1, 0.5, 1.0, 1.5]:
    row = [gauge_gap(L, beta) for L in (2, 3, 4)]
    print(f'beta={beta}: tick L=2,3,4: {np.array(row)}  4(1-tanh 2beta)={4*(1-np.tanh(2*beta)):.6f}  pair law on full link space 1-6tanh(beta)={1-6*np.tanh(beta):.4f}')
