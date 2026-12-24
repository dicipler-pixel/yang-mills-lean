# SCRIPT: two_channels.py
#
# Two channels in the two-loop correlator of lattice gauge theory.
#
#   C      = E chi(U_A U_B)    - E chi(U_A) E chi(U_B) / chi(e)
#   C_rev  = E chi(U_A U_B^-1) - E chi(U_A) E chi(U_B) / chi(e)
#   D      = E chi(U_A U_B^-1) - E chi(U_A U_B)
#   Cov    = E[chi(U_A) chi(U_B)] - E chi(U_A) E chi(U_B)
#
# Lattice: a tube of unit cubes, 2 x 2 x (L+1) vertices.  Loops A and B are the
# two end faces, L plaquettes apart.  Gauge-fixing the rails along the tube to
# the identity turns the system into a one-dimensional chain: level k carries
# four rung variables, coupling only to level k+1, through four independent
# hops plus one on-site factor.  The transfer matrix then factorises as a
# Kronecker product of four copies of a single-rung hop matrix, so any
# separation is exactly computable.
#
#   Z = d^T (H D)^L 1,   D = diag(d),   H = h (x) h (x) h (x) h
#
# Jeromie Beasley, 24 December 2026.

import itertools
import numpy as np


# ------------------------------------------------------------------ groups
def grp(mats, name):
    n = len(mats)

    def find(X):
        for t, Y in enumerate(mats):
            if np.allclose(X, Y, atol=1e-9):
                return t
        raise ValueError(name + " is not closed under multiplication")

    MT = np.array([[find(mats[a] @ mats[b]) for b in range(n)] for a in range(n)])
    INV = np.array([next(b for b in range(n) if MT[a, b] == 0) for a in range(n)])
    return dict(
        n=n, MT=MT, INV=INV, RHO=np.array(mats),
        CHI=np.array([np.trace(X) for X in mats], complex),
        CHIE=float(np.trace(mats[0]).real), name=name, dim=mats[0].shape[0],
    )


I2 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]])
sz = np.array([[1, 0], [0, -1]], dtype=complex)

Q8 = grp([I2, -I2, -1j * sx, 1j * sx, -1j * sy, 1j * sy, -1j * sz, 1j * sz], "Q8")

_rot = lambda t: np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]], dtype=complex)
_ref = lambda t: np.array([[np.cos(t), np.sin(t)], [np.sin(t), -np.cos(t)]], dtype=complex)
S3 = grp([_rot(0), _rot(2 * np.pi / 3), _rot(4 * np.pi / 3),
          _ref(0), _ref(2 * np.pi / 3), _ref(4 * np.pi / 3)], "S3")


def _a4():
    A = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=complex)
    B = np.diag([1.0, -1, -1]).astype(complex)
    cur, changed = [np.eye(3, dtype=complex)], True
    while changed:
        changed = False
        for X in list(cur):
            for G in (A, B):
                Y = X @ G
                if not any(np.allclose(Y, Z) for Z in cur):
                    cur.append(Y)
                    changed = True
    return cur


A4 = grp(_a4(), "A4")
Zn = lambda N: grp([np.array([[np.exp(2j * np.pi * a / N)]]) for a in range(N)], "Z%d" % N)


# ------------------------------------------------------- the tube, exactly
class Tube:
    """Transfer matrix for the tube of cubes at one coupling."""

    def __init__(self, G, beta):
        n, MT, INV, CHI = G["n"], G["MT"], G["INV"], G["CHI"]
        self.G, self.n = G, n
        lv = np.array(list(itertools.product(range(n), repeat=4)))
        self.W = np.array([MT[MT[MT[a, b], c], d] for a, b, c, d in lv])
        self.nst = len(lv)
        h = np.array([[CHI[MT[u, INV[v]]].real for v in range(n)] for u in range(n)])
        self.hs = np.exp(beta * (h - h.max()))
        self.d = np.exp(beta * (CHI[self.W].real - CHI[self.W].real.max()))

    def _H(self, v):
        n = self.n
        t = v.reshape(n, n, n, n)
        for ax in range(4):
            t = np.moveaxis(np.tensordot(self.hs, t, axes=([1], [ax])), 0, ax)
        return t.reshape(self.nst)

    def propagate(self, vecs, L):
        """Advance every vector by the SAME (H D)^L, with one shared scale per
        step so the normalisation cancels in every ratio taken afterwards."""
        vs = [v.astype(complex) for v in vecs]
        for _ in range(L):
            vs = [self._H(self.d * v) for v in vs]
            s = max(np.abs(v).max() for v in vs)
            if s > 0:
                vs = [v / s for v in vs]
        return vs

    def obs(self, L):
        G, m = self.G, self.G["dim"]
        CHI, W = G["CHI"], self.W
        rA = G["RHO"][W]
        one = np.ones(self.nst, complex)
        chW = CHI[W]
        # chi(xy)    = sum_ab rho(x)_ab rho(y)_ba
        # chi(xy^-1) = sum_ab rho(x)_ab conj(rho(y)_ab)      (rho unitary)
        rights = ([one, chW]
                  + [rA[:, b, a] for a in range(m) for b in range(m)]
                  + [np.conj(rA[:, a, b]) for a in range(m) for b in range(m)])
        vs = self.propagate(rights, L)
        dv = self.d.astype(complex)
        den = dv @ vs[0]
        f = lambda Fs, j: ((dv * Fs) @ vs[j]) / den
        EA, EB, EAtB = f(chW, 0), f(one, 1), f(chW, 1)
        EAB = sum(f(rA[:, a, b], 2 + a * m + b) for a in range(m) for b in range(m))
        EABi = sum(f(rA[:, a, b], 2 + m * m + a * m + b) for a in range(m) for b in range(m))
        ce = G["CHIE"]
        return dict(C=EAB - EA * EB / ce, Crev=EABi - EA * EB / ce,
                    cov=EAtB - EA * EB, D=EABi - EAB)


# --------------------------------------------- the flux identity, as a check
def flux_identity(N, L, trials=50000, seed=1):
    """Summing the four side plaquettes of slice k gives W_k - W_(k+1), and
    summing over slices telescopes, so the total flux through the connecting
    tube equals A - B identically.  The A + B column is the control."""
    rng = np.random.default_rng(seed)
    bad = bad_control = 0
    for _ in range(trials):
        u = rng.integers(0, N, size=(L + 1, 4))
        W = u.sum(1) % N
        A, B = int(W[0]), int(W[L])
        sides = sum(int(u[k, i]) - int(u[k + 1, i]) for k in range(L) for i in range(4))
        bad += (sides - (A - B)) % N != 0
        bad_control += (sides - (A + B)) % N != 0
    return bad, bad_control, trials


def running_mass(vals):
    return [(-np.log(vals[j] / vals[j - 1]) if vals[j] > 1e-15 and vals[j - 1] > 1e-15
             else float("nan")) for j in range(1, len(vals))]


if __name__ == "__main__":
    print("flux identity   sides - (A - B) = 0 ?")
    for N in (3, 4, 5, 7):
        for L in (1, 2, 5, 9):
            bad, ctl, t = flux_identity(N, L)
            print("  Z%d L=%d: violations %d/%d   [control fires %d/%d]" % (N, L, bad, t, ctl, t))

    print("\nladder   m = -ln(|X(L)|/|X(L-1)|) per plaquette")
    for G, beta in ((Q8, 1.0), (Q8, 1.25), (A4, 1.0), (S3, 1.0), (Zn(3), 1.0), (Zn(4), 1.0)):
        t = Tube(G, beta)
        o = [t.obs(L) for L in range(1, 13)]
        cov = [abs(x["cov"]) for x in o]
        dd = [abs(x["D"]) for x in o]
        mc, md = running_mass(cov), running_mass(dd)
        pc, pd = np.nanmedian(mc[3:8]), np.nanmedian(md[3:8])
        print("  %-3s beta=%.2f   m_Cov %s   m_D %.4f"
              % (G["name"], beta, ("%.4f" % pc) if np.isfinite(pc) else "none (|Cov| at roundoff)", pd))
