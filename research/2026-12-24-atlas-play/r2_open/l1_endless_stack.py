# SCRIPT: l1_endless_stack
# 1_light toy 1 rebuilt: like faces, Smith step g, equal turn phi between faces.
# Cell = B(tau) R(2 phi) with tanh(tau/2) = g. Band (light passes) when sin^2 phi > g^2.
# Colour average = mean over phi in [0, pi).
import numpy as np
from scipy.integrate import quad
OUT = '../r2_open/l1_endless_stack.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def T_stack(N, g, phi):
    tau = 2*np.arctanh(g); c, s = np.cosh(tau/2), np.sinh(tau/2)
    Bm = np.array([[c, s], [s, c]], complex)
    Rm = np.diag([np.exp(1j*phi), np.exp(-1j*phi)])
    M = Bm.copy()
    for k in range(N-1):
        M = M @ Rm @ Bm
    return 1/abs(M[0, 0])**2
for g in [0.2, 0.5, 1/np.sqrt(2), 0.9]:
    out = []
    for N in [1, 2, 3, 10, 30, 100]:
        # average over colour by fine quadrature in phi (needles at large N: many points)
        npts = 20000 if N < 50 else 200000
        ph = (np.arange(npts) + 0.5)*np.pi/npts
        tau = 2*np.arctanh(g); c, s = np.cosh(tau/2), np.sinh(tau/2)
        # vectorised product
        a = np.full(npts, c, complex); b = np.full(npts, s, complex)
        for k in range(N-1):
            # [a b] row times R B :  a' = a e^{i phi} c + b e^{-i phi} s ; b' = a e^{i phi} s + b e^{-i phi} c
            ea, eb = a*np.exp(1j*ph), b*np.exp(-1j*ph)
            a, b = ea*c + eb*s, ea*s + eb*c
        out.append(np.mean(1/np.abs(a)**2))
    lim = quad(lambda p: np.sqrt(max(0.0, 1 - g*g/np.sin(p)**2)), np.arcsin(g), np.pi - np.arcsin(g))[0]/np.pi
    say(f'g={g:.4f}: colour-mean pass N=1,2,3,10,30,100: ' + ' '.join(f'{x:.6f}' for x in out) + f'   limit integral {lim:.10f}  1-g = {1-g:.10f}')
say('check N=1 equals 1-g^2 and N=2 by formula: at g=1/2,', T_stack(1, 0.5, 0.3), 0.75)
# half-endless stack at g^2 = 1/2: light gets in with 1 - |r_inf|^2, r_inf the fixed point of the cell map
def r_inf(g, phi):
    tau = 2*np.arctanh(g); c, s = np.cosh(tau/2), np.sinh(tau/2)
    M = np.array([[c, s], [s, c]], complex) @ np.diag([np.exp(1j*phi), np.exp(-1j*phi)])
    # Bloch vector decaying/forward into the stack: eigenvector of M with |eigenvalue| <= 1 branch (in band: the one carrying flux inward)
    w, V = np.linalg.eig(M)
    # in band the eigenvalues are on the circle; choose the forward-flux one: |v0| > |v1|
    best = None
    for j in range(2):
        v = V[:, j]
        if abs(v[0]) > abs(v[1]) + 1e-14:
            best = v
    if best is None:
        return 1.0
    return abs(best[1]/best[0])
for g in [0.5, 1/np.sqrt(2), 0.8]:
    ph = (np.arange(40000) + 0.5)*np.pi/40000
    vals = np.array([1 - r_inf(g, p)**2 for p in ph])
    say(f'g={g:.4f}: half-endless stack, colour-mean entry {vals.mean():.6f}   share of colours that pass {np.mean(np.sin(ph)**2 > g*g):.4f}   1 - 2/pi = {1-2/np.pi:.6f}')
open(OUT, 'w').write('\n'.join(lines)+'\n')
