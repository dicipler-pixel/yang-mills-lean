# SCRIPT: S6_HALF
# Why is the neighbour overlap exactly 1/2? Angles between the dropped spaces of steps (1,2) and (2,3), by sector.
import numpy as np
def angles(P, Q):
    w, U = np.linalg.eigh(P); A = U[:, w > .5]; w, V = np.linalg.eigh(Q); B = V[:, w > .5]
    return np.round(np.linalg.svd(A.T.conj() @ B, compute_uv=False), 6)
def spin(s):
    d = int(2*s + 1); m = s - np.arange(d); sz = np.diag(m); sp = np.zeros((d, d))
    for i in range(1, d): sp[i-1, i] = np.sqrt(s*(s+1) - m[i]*(m[i]+1))
    return (sp + sp.T)/2, (sp - sp.T)/(2j), sz
def top_pair_projector(s):
    S = spin(s); d = int(2*s+1); SS = sum(np.kron(a, a) for a in S); tot = 2*s*(s+1)*np.eye(d*d) + 2*SS
    w, U = np.linalg.eigh(tot); J = 2*s; keep = np.abs(w - J*(J+1)) < 1e-8
    return (U[:, keep] @ U[:, keep].conj().T), d
for s, name in [(0.5, 'spin 1/2, drop pair spin 1 (ferromagnet = plain ladder)'), (1.0, 'spin 1, drop pair spin 2 (AKLT)'), (1.5, 'spin 3/2, drop pair spin 3'), (2.0, 'spin 2, drop pair spin 4')]:
    P, d = top_pair_projector(s); P12 = np.kron(P, np.eye(d)); P23 = np.kron(np.eye(d), P)
    c = angles(P12, P23); vals, cnt = np.unique(c, return_counts=True)
    print(name, '-> cosines (value: how many):', dict(zip(vals.tolist(), cnt.tolist())))
# singlet-drop on spin 1/2 (antiferro pair): for contrast
S = spin(0.5); SS = sum(np.kron(a, a) for a in S); P = (0.25*np.eye(4) - SS).real
print('spin 1/2, drop the singlet:', angles(np.kron(P, np.eye(2)), np.kron(np.eye(2), P)))
