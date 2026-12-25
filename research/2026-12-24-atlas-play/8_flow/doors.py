# SCRIPT: doors.py
# Library: a sheet of L x M rooms, a rank-k projector in each room (fibre C^r), plain doors inside,
# door C (clock) on the x wrap, door S^d (shift) on the y wrap. Connection energy E- = sum_edges |P_i - U P_j U*|^2.
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import numpy as np
from scipy.optimize import minimize

def clock_shift(r, d=1):
    w = np.exp(2j*np.pi/r)
    C = np.diag(w**np.arange(r)); S = np.roll(np.eye(r), 1, axis=0).astype(complex)
    return C, np.linalg.matrix_power(S, d)

def ad(U, P): return np.einsum('ab,...bc,dc->...ad', U, P, U.conj())

def fwd(P, U, axis):               # neighbour one step ahead, carried back through the door
    Q = np.roll(P, -1, axis=axis).copy()
    ix = [slice(None)]*P.ndim; ix[axis] = -1
    Q[tuple(ix)] = ad(U, Q[tuple(ix)])
    return Q
def bwd(P, U, axis):
    Q = np.roll(P, 1, axis=axis).copy()
    ix = [slice(None)]*P.ndim; ix[axis] = 0
    Q[tuple(ix)] = ad(U.conj().T, Q[tuple(ix)])
    return Q

def proj(V):
    G = np.linalg.inv(np.einsum('...ba,...bc->...ac', V.conj(), V))
    return np.einsum('...ab,...bc,...dc->...ad', V, G, V.conj()), G

def energy_P(P, doors, sign=-1):
    return sum(np.sum(abs(P + sign*fwd(P, U, a))**2) for a, U in enumerate(doors))

def solve(shape, r, k, doors, seed=0, V0=None, sign=-1, maxiter=6000, gtol=1e-8):
    rng = np.random.default_rng(seed); sh = tuple(shape)+(r, k)
    if V0 is None: V0 = rng.normal(size=sh)+1j*rng.normal(size=sh)
    n = V0.size; edges = len(shape)*np.prod(shape)
    def f(x):
        V = (x[:n]+1j*x[n:]).reshape(sh); P, G = proj(V)
        F = [fwd(P, U, a) for a, U in enumerate(doors)]
        e = 4*0 + 2*k*edges + sign*2*sum(np.sum(P.conj()*q).real for q in F)
        T = sum(F)+sum(bwd(P, U, a) for a, U in enumerate(doors))
        g = sign*2*2*(T@V - P@(T@V))@G
        return e, np.concatenate([g.real.ravel(), g.imag.ravel()])
    o = minimize(f, np.concatenate([V0.real.ravel(), V0.imag.ravel()]), jac=True, method='L-BFGS-B',
                 options=dict(maxiter=maxiter, maxfun=2*maxiter, maxcor=20, ftol=1e-15, gtol=gtol))
    V = (o.x[:n]+1j*o.x[n:]).reshape(sh)
    return o.fun, proj(V)[0]

def face_flux(P, doors):           # phase of the ordered product round each face, 2D only
    A, B = doors
    Px = fwd(P, A, 0); Py = fwd(P, B, 1); Pxy = fwd(Px, B, 1)   # adjoint doors commute: well defined
    r = P.shape[-1]; k = int(round(np.trace(P[0,0]).real))
    M = Px@Pxy@Py@P                # act on the k-plane, take det on it
    w, v = np.linalg.eigh(P); V = v[..., r-k:]
    m = np.einsum('...ba,...bc,...cd->...ad', V.conj(), M, V)
    return np.angle(np.linalg.det(m))
