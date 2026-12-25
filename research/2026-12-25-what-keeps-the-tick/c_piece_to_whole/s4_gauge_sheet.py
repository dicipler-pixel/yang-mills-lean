# SCRIPT: S4_GAUGE_SHEET
# Z2 gauge sheet, heat bath on links (rate 1 each), open L x L faces, gauge-invariant (face) sector.
# EXACT (NOTES): the mean of one face obeys a closed linear law; bulk rate 4(1 - tanh 2beta), no L in it.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def gauge_gap(L, beta):
    nP = L * L; n = 2**nP; pid = lambda x, y: x * L + y; links = []
    for x in range(L + 1):
        for y in range(L): links.append([pid(a, y) for a in (x - 1, x) if 0 <= a < L])
    for x in range(L):
        for y in range(L + 1): links.append([pid(x, b) for b in (y - 1, y) if 0 <= b < L])
    st = np.arange(n); bits = ((st[:, None] >> np.arange(nP)) & 1); lw = beta * (1 - 2 * bits).sum(1)
    rows, cols, vals = [], [], []; diag = np.zeros(n)
    for fl in links:
        mask = sum(1 << p for p in fl); j = st ^ mask; d = lw[j] - lw
        diag += 1 / (1 + np.exp(-d)); rows.append(st); cols.append(j); vals.append(-1 / (2 * np.cosh(d / 2)))
    S = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)) + sp.diags(diag)
    if n <= 512: return np.linalg.eigvalsh(S.toarray())[1]
    return np.sort(sla.eigsh(S, k=3, which='SA', tol=1e-7, return_eigenvectors=False))[1]
for beta in [0.1, 0.5, 1.0, 1.5]:
    row = [gauge_gap(L, beta) for L in (1, 2, 3, 4)]
    print(f'beta={beta}: tick L=1,2,3,4: {np.round(row,6)}  bulk 4(1-tanh 2beta)={4*(1-np.tanh(2*beta)):.6f}  pair law 1-6c\'')
