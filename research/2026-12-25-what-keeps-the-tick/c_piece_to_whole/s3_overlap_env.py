# SCRIPT: S3_OVERLAP_ENV
# Overlap c' of two neighbouring heat-bath steps with the REAL surroundings: each of the two spins (or links)
# feels k other neighbours (staples), each +-beta, so the field is an odd/even multiple of beta, not free.
# Pair law: tick >= 1 - g*c'(beta). Find where it dies.
import numpy as np, itertools
def corr(J, a, b):
    s = np.array([1, -1.]); W = np.exp(J * np.outer(s, s) + a * s[:, None] + b * s[None, :]); W /= W.sum()
    m1 = (W.sum(1) * s).sum(); m2 = (W.sum(0) * s).sum(); e = (W * np.outer(s, s)).sum()
    return (e - m1 * m2) / np.sqrt((1 - m1**2) * (1 - m2**2))
def cprime(beta, k):
    f = [beta * (k - 2 * j) for j in range(k + 1)]
    return max(abs(corr(beta, a, b)) for a in f for b in f)
for name, g, k in [('Ising chain', 2, 1), ('Ising square sheet', 4, 3), ('Ising cubic', 6, 5), ('Z2 gauge sheet', 6, 1), ('Z2 gauge 3D', 12, 3), ('Z2 gauge 4D', 18, 5)]:
    bs = np.linspace(0.005, 6, 1200); ok = [b for b in bs if 1 - g * cprime(b, k) > 0]
    alive = 'ALL beta' if len(ok) == len(bs) else f'beta < {max(ok):.4f}'
    print(f'{name:20s} g={g:2d} other neighbours k={k}: pair law alive for {alive}; c\' at beta=0.2,1,5: {cprime(0.2,k):.4f} {cprime(1,k):.4f} {cprime(5,k):.4f}')
