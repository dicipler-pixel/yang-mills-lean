# SCRIPT: S1_PIECE_CHAIN
# Piece-to-whole test on chains. H = sum of dropped-projectors P_i, neighbours overlap, far ones commute.
# Law derived in NOTES: if the open piece of m projectors has slowest tick eps_m > 1/m, then every ring has
# tick >= m/(m-1) * (eps_m - 1/m).  m = 2: tick >= 1 - 2c, c = overlap of neighbouring dropped-projectors.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
np.set_printoptions(precision=6, suppress=True)

def gap_dense(H, tol=1e-9):
    w = np.linalg.eigvalsh(H); nz = w[w > tol]; return nz[0], int((w <= tol).sum())

print('--- A. two projectors: tick of P+Q is 1 - c, c = cos(angle) (price sin^2 = 1 - c^2)')
rng = np.random.default_rng(1)
for th in [80, 60, 45, 20]:
    t = np.radians(th); u = np.array([1, 0, 0.]); v = np.array([np.cos(t), np.sin(t), 0])
    H = np.outer(u, u) + np.outer(v, v); g, k = gap_dense(H)
    print(f'angle {th:3d}  c={np.cos(t):.6f}  tick={g:.6f}  1-c={1-np.cos(t):.6f}  kernel {k}')

print('--- B. leaning ladder: P_i on direction (e_i - q e_{i+1})/sqrt(1+q^2). c = q/(1+q^2) = 1/(2 cosh t), t = ln q')
def ladder(L, q, ring=False):
    n = L if ring else L + 1
    H = np.zeros((n, n))
    for i in range(L):
        v = np.zeros(n); v[i] = 1; v[(i + 1) % n] = -q; v /= np.sqrt(1 + q * q); H += np.outer(v, v)
    return H
for q in [1.0, 1.1, 1.5, 2.0, 3.0]:
    c = q / (1 + q * q); row = []
    for L in [8, 32, 128, 512]:
        w = np.linalg.eigvalsh(ladder(L, q)); row.append(w[1])
    wr = np.linalg.eigvalsh(ladder(512, q, True))
    print(f'q={q:3.1f} c={c:.5f} piece law 1-2c={1-2*c:.6f} | open tick L=8,32,128,512: {np.array(row)} | ring 512 lowest two: {wr[:2]}')

print('--- C. the tie q = 1 (plain ladder, c = 1/2 exactly): piece tick against the numbers it must beat')
print(' m  eps_m      1/m (mine)   6/((m+1)(m+2)) (KNOWN Gosset-Mozgunov)   eps_m/GM')
for m in [2, 3, 5, 10, 20, 50, 200, 1000]:
    e = 1 - np.cos(np.pi / (m + 1)); gm = 6 / ((m + 1) * (m + 2))
    print(f'{m:5d} {e:.6e} {1/m:.6e} {gm:.6e}   {e/gm:.5f}')
print(' limit of last column: pi^2/12 =', np.pi**2 / 12)

print('--- D. how big a piece the leaning ladder needs, per lean (first m with eps_m > 1/m), and bound vs truth')
for q in [1.02, 1.05, 1.1, 1.2, 1.5]:
    c = q / (1 + q * q); true = 1 - 2 * c; first = None
    for m in range(2, 4000):
        e = np.linalg.eigvalsh(ladder(m, q))[1] if m < 400 else None
        if e is None: break
        if e > 1 / m: first = (m, e, m / (m - 1) * (e - 1 / m)); break
    print(f'q={q} true tick={true:.6f} corr length 1/ln q={1/np.log(q):.2f} first passing m={first}')

print('--- E. AKLT (spin 1, drop total spin 2 on each neighbour pair): open pieces and rings')
sx = np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / np.sqrt(2); sz = np.diag([1., 0, -1]); sy = np.array([[0, -1j, 0], [1j, 0, -1j], [0, 1j, 0]]) / np.sqrt(2)
SS = sum(np.kron(a, a) for a in (sx, sy, sz)).real
P2 = SS / 2 + SS @ SS / 6 + np.eye(9) / 3
def chain(n, ring):
    H = sp.csr_matrix((3**n, 3**n))
    for i in range(n - 1 + (1 if ring else 0)):
        j = (i + 1) % n
        if j == i + 1:
            H = H + sp.kron(sp.kron(sp.identity(3**i), P2), sp.identity(3**(n - i - 2)))
        else:  # wrap bond (n-1,0): cyclic shift trick
            P4 = P2.reshape(3, 3, 3, 3)
            A = sp.lil_matrix((3**n, 3**n))
            # build via permutation: move last site to front
            idx = np.arange(3**n); last = idx % 3; rest = idx // 3; perm = last * 3**(n - 1) + rest
            B = sp.kron(P2, sp.identity(3**(n - 2))).tocsr()
            Pm = sp.csr_matrix((np.ones(3**n), (perm, idx)), shape=(3**n, 3**n))
            H = H + Pm.T @ B @ Pm
    return H.tocsr()
eps = {}
for n in range(2, 8):
    H = chain(n, False); w = np.linalg.eigvalsh(H.toarray()) if 3**n <= 2187 else None
    g = w[w > 1e-9][0]; m = n - 1; eps[m] = g
    b = m / (m - 1) * (g - 1 / m) if m > 1 else float('nan')
    print(f'open piece m={m} projectors: eps={g:.6f} must beat 1/m={1/m:.6f} -> ring bound {b:.6f}')
for n in range(4, 10):
    H = chain(n, True)
    if 3**n <= 2187: w = np.linalg.eigvalsh(H.toarray())
    else: w = np.sort(sla.eigsh(H, k=6, which='SA', return_eigenvectors=False))
    print(f'ring N={n}: lowest {w[:3]}')
c = 1 - eps[2]; print('AKLT neighbour overlap c = 1 - eps_2 =', c, ' angle deg', np.degrees(np.arccos(c)))
