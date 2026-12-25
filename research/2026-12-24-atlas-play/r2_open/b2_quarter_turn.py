# SCRIPT: b2_quarter_turn
# Does the alternating row (up, down, up, down) carry the all-up spectrum moved a quarter turn?
# Jacobi road: test whether {1 - lambda_alt^2} contains {lambda_up^2} for some pairing of sizes.
import numpy as np
from scipy.linalg import eigh_tridiagonal
OUT = '../r2_open/b2_quarter_turn.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
q = 5.0
def bonds(s):
    s = np.asarray(s, float)
    return 1.0/np.sqrt((1 + q**(-s[:-1]))*(1 + q**(s[1:])))
def spec(s):
    a = bonds(s); return eigh_tridiagonal(np.zeros(len(s)), a, eigvals_only=True)
for Nup in [5, 10, 20]:
    lu2 = np.unique(np.round(spec(np.ones(Nup))**2, 10))
    for Nal in range(Nup-2, 2*Nup+4):
        alt = [1 if i % 2 == 0 else -1 for i in range(Nal)]
        la = spec(alt)
        c = np.unique(np.round(1 - la**2, 10))
        hit = np.sum([np.any(np.abs(c - x) < 1e-8) for x in lu2])
        if hit >= len(lu2) - 1:
            say(f'Nup={Nup} Nalt={Nal}: {hit} of {len(lu2)} all-up values of lambda^2 found as 1 - lambda_alt^2')
say('reading: the quarter-turn twin in the Jacobi (string) road, with the sizes matched as printed')
open(OUT, 'w').write('\n'.join(lines)+'\n')
