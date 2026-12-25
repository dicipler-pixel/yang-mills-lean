# SCRIPT: b3_clocks
# 5_balls toy 4 rebuilt: clocks at rates n d hung from one beam.
# My reading: H = diag(n d) - i g 1 1^T (lossy beam) or + g 1 1^T (springy beam).
# Secular equation: 1 + i g sum_n 1/(E - n d) = 0 and sum_n 1/(E - n d) = (pi/d) cot(pi E/d)
# give tan(pi E/d) = -i kappa with kappa = pi g/d (EXACT for the endless even row).
import numpy as np
OUT = '../r2_open/b3_clocks.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
d = 1.0
n = np.arange(-200, 201)
for kappa in [2/3, 3/2, 0.3, 3.0]:
    g = kappa*d/np.pi
    H = np.diag(n*d).astype(complex) - 1j*g*np.ones((len(n), len(n)))
    E = np.linalg.eigvals(H)
    mid = E[np.argsort(np.abs(E.real))][:5]
    # take clocks near the centre (away from the row's ends)
    c = E[np.abs(E.real) < 20]
    loss = np.median(-c.imag)
    shift = np.median(np.abs(c.real - np.round(c.real)))
    exact = (d/np.pi)*np.arctanh(kappa) if kappa < 1 else (d/np.pi)*np.arctanh(1/kappa)
    say(f'lossy kappa={kappa:.4f}: median loss {loss:.5f}  exact {exact:.5f}  median offset from whole tooth {shift:.4f}  (largest single loss {np.max(-E.imag):.2f})')
for kappa in [0.5, 2.0]:
    g = kappa*d/np.pi
    H = np.diag(n*d) + g*np.ones((len(n), len(n)))
    E = np.linalg.eigvalsh(H)
    c = E[np.abs(E) < 20]
    sh = np.median(c - np.floor(c))
    say(f'springy kappa={kappa}: median shift {sh:.5f}  (d/pi) arctan kappa = {np.arctan(kappa)/np.pi:.5f}')
say('kappa=1 is the match: tan(pi E/d) = -i has no finite solution (the loss runs off to infinity)')
open(OUT, 'w').write('\n'.join(lines)+'\n')
