# SCRIPT: two_channels_v2.py
#
# Two-loop correlators on a thin tube of unit cubes, finite gauge groups.
# Cross-section one square, loops A and B are squares L cubes apart.
# Weight of a plaquette with holonomy x: exp(beta Re chi(x)), chi the trace.
#
#   C     = E chi(V W)    - E chi(V) E chi(W) / d
#   C_rev = E chi(V W^-1) - E chi(V) E chi(W^-1) / d
#   D     = E chi(V W^-1) - E chi(V W)
#   Cov   = E chi(V) conj(chi(W)) - E chi(V) E conj(chi(W))
#
# V is the holonomy of A, W that of B carried back along the path, d = chi(1).
# Writes fused_loop_channels_v2.csv and fused_loop_channels_v2.png and
# two_channels_v2_checks.json beside itself.
#
# Jeromie Beasley, 24 December 2026.

import csv
import itertools
import json
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()


# ------------------------------------------------------------------ groups
def closure(gens, name):
    els = [np.eye(gens[0].shape[0], dtype=complex)]

    def key(M):
        return tuple(np.round(np.concatenate([M.real.ravel(), M.imag.ravel()]), 7) + 0.0)

    idx = {key(els[0]): 0}
    i = 0
    while i < len(els):
        for g in gens:
            Y = els[i] @ g
            if key(Y) not in idx:
                idx[key(Y)] = len(els)
                els.append(Y)
        i += 1
    n = len(els)
    MT = np.array([[idx[key(a @ b)] for b in els] for a in els])
    INV = np.array([int(np.where(MT[a] == 0)[0][0]) for a in range(n)])
    R = np.array(els)
    return dict(name=name, n=n, MT=MT, INV=INV, R=R, chi=np.trace(R, axis1=1, axis2=2), d=R.shape[1])


I2 = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1, -1]).astype(complex)
ROT = np.array([[-0.5, -np.sqrt(3) / 2], [np.sqrt(3) / 2, -0.5]], dtype=complex)


def Zn(N):
    return closure([np.array([[np.exp(2j * np.pi / N)]])], 'Z%d' % N)


Q8 = closure([-1j * SX, -1j * SY], 'Q8')
S3 = closure([ROT, SZ], 'S3')
A4 = closure([np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=complex),
              np.diag([1, -1, -1]).astype(complex)], 'A4')
BT = closure([-1j * SX, 0.5 * (I2 - 1j * (SX + SY + SZ))], '2T')
assert [G['n'] for G in (Q8, S3, A4, BT)] == [8, 6, 12, 24]


def weight(G, beta):
    r = G['chi'].real
    return np.exp(beta * (r - r.max()))


# ------------------------------------------------- the tube, on loop holonomy
class Chain:
    """One slice to the next acts on the loop holonomy alone, with kernel
    h*h*h*h (x y^-1), h the plaquette weight and * group convolution."""

    def __init__(self, G, beta):
        n, MT, INV = G['n'], G['MT'], G['INV']
        h = weight(G, beta)

        def conv(a, b):
            return np.array([sum(a[y] * b[MT[INV[y], x]] for y in range(n)) for x in range(n)])

        k = conv(conv(h, h), conv(h, h))
        self.G = G
        self.s = np.sqrt(h)
        M = self.s[:, None] * k[MT[:, INV]] * self.s[None, :]
        mu, V = np.linalg.eigh((M + M.T) / 2)
        order = np.argsort(mu)[::-1]
        self.lam = np.clip(mu[order] / mu[order][0], 0, None)
        self.V = V[:, order]
        self.c = self.V.T @ self.s

    def joint(self, L):
        P = self.s[:, None] * ((self.V * self.lam ** L) @ self.V.T) * self.s[None, :]
        return P / P.sum()

    def coef(self, f):
        return self.V.T @ (self.s * f)

    def Z(self, L):
        return float(np.sum(self.lam ** L * self.c ** 2))

    def conn(self, f, g, L):
        """E f(V)g(W) - E f E g, written as a sum over pairs of modes so that
        the leading term never has to cancel in floating point."""
        a, b, c, w = self.coef(f), self.coef(g), self.c, self.lam ** L
        da = np.outer(a, c) - np.outer(c, a)
        db = np.outer(b, c) - np.outer(c, b)
        return (np.outer(w, w) * da * db).sum() / 2 / self.Z(L) ** 2

    def channels(self, L):
        G, d = self.G, self.G['d']
        chi = G['chi']
        V0 = G['R'] - chi[:, None, None] * np.eye(d) / d
        F = Fr = 0
        for i in range(d):
            for j in range(d):
                a = self.coef(V0[:, i, j])
                w = self.lam[1:] ** L
                F = F + np.sum(w * a[1:] * self.coef(V0[:, j, i])[1:])
                Fr = Fr + np.sum(w * a[1:] * self.coef(V0[:, i, j].conj())[1:])
        F, Fr = F / self.Z(L), Fr / self.Z(L)
        Q = self.conn(chi, chi, L)
        Cov = self.conn(chi, chi.conj(), L)
        D = Fr - F + 2 * self.conn(chi.imag, chi.imag, L) / d
        out = dict(C=F + Q / d, C_rev=Fr + Cov / d, D=D, Cov=Cov, Q=Q, F=F, F_rev=Fr)
        assert max(abs(np.imag(v)) for v in out.values()) < 1e-9
        return {k: float(np.real(v)) for k, v in out.items()}


def direct(G, P):
    """the same quantities straight from the joint law P of (V, W)"""
    chi, MT, INV, d = G['chi'], G['MT'], G['INV'], G['d']
    pv, pw = P.sum(1), P.sum(0)
    EA, EB = pv @ chi, pw @ chi
    same = (P * chi[MT]).sum()
    rev = (P * chi[MT[:, INV]]).sum()
    return dict(C=(same - EA * EB / d).real, C_rev=(rev - EA * np.conj(EB) / d).real,
                D=(rev - same).real,
                Cov=((P * np.outer(chi, chi.conj())).sum() - EA * np.conj(EB)).real,
                Q=((P * np.outer(chi, chi)).sum() - EA * EB).real)


# ---------------------------------------------- calibration by enumeration
def enumerate_cube(G, beta):
    """joint law of the two face holonomies of one cube, by summing all n^8
    settings of the eight face links (the four connecting links set to 1)"""
    n, MT, INV = G['n'], G['MT'], G['INV']
    h = weight(G, beta)
    lv = np.array(list(itertools.product(range(n), repeat=4)))
    W = MT[MT[MT[lv[:, 0], lv[:, 1]], lv[:, 2]], lv[:, 3]]
    hop = h[MT[:, INV]]
    P = np.zeros((n, n))
    onehot = np.zeros((len(lv), n))
    onehot[np.arange(len(lv)), W] = h[W]
    for s in range(0, len(lv), 256):
        rows = lv[s:s + 256]
        K = hop[rows[:, 0]][:, lv[:, 0]]
        for i in range(1, 4):
            K = K * hop[rows[:, i]][:, lv[:, i]]
        np.add.at(P, W[s:s + 256], h[W[s:s + 256]][:, None] * (K @ onehot))
    return P / P.sum()


def flux_identity(N, L, trials=50000, seed=1):
    rng = np.random.default_rng(seed)
    bad = control = 0
    for _ in range(trials):
        u = rng.integers(0, N, size=(L + 1, 4))
        W = u.sum(1) % N
        A, B = int(W[0]), int(W[L])
        sides = sum(int(u[k, i]) - int(u[k + 1, i]) for k in range(L) for i in range(4))
        bad += (sides - (A - B)) % N != 0
        control += (sides - (A + B)) % N != 0
    return int(bad), control / trials


CASES = [(Q8, 1.0), (Q8, 1.25), (A4, 1.0), (S3, 1.0), (BT, 1.0), (Zn(3), 1.0), (Zn(4), 1.0),
         (Zn(5), 1.0), (Zn(6), 1.0), (Zn(7), 1.0), (Zn(8), 1.0)]
LMAX = 20
checks = {}

# enumeration against the reduced chain
checks['enumeration_max_diff'] = {}
for G in (Q8, S3, A4, Zn(3), Zn(4)):
    diff = float(np.abs(enumerate_cube(G, 1.0) - Chain(G, 1.0).joint(1)).max())
    checks['enumeration_max_diff'][G['name']] = diff

rows, table, worst_direct, worst_identity = [], [], 0.0, {}
for G, beta in CASES:
    ch = Chain(G, beta)
    prev = None
    for L in range(1, LMAX + 1):
        o = ch.channels(L)
        if L <= 3:
            ref = direct(G, ch.joint(L))
            worst_direct = max(worst_direct, max(abs(o[k] - ref[k]) for k in ref))
            key = '%s beta=%.2f' % (G['name'], beta)
            res = abs(ref['C'] + ref['C_rev'] - ref['Cov'])
            worst_identity[key] = max(worst_identity.get(key, 0.0), res)
        mc = md = ''
        if prev is not None:
            mc = float(np.log(abs(prev['Cov'] / o['Cov'])))
            md = float(np.log(abs(prev['D'] / o['D'])))
        rows.append([G['name'], beta, L, o['C'], o['C_rev'], o['D'], o['Cov'], o['Q'], o['F'], o['F_rev'], mc, md])
        prev = o
    table.append(dict(group=G['name'], beta=beta, m_Cov=mc, m_D=md, difference=md - mc))

checks['reduced_formulas_vs_direct_max_diff_L1to3'] = worst_direct
checks['abs_C_plus_Crev_minus_Cov_max_L1to3'] = worst_identity
checks['masses_at_L19_to_20'] = table
checks['pointwise_trace_identity_max_residual'] = {}
for G in (Q8, BT, S3, A4):
    chi, MT, INV = G['chi'], G['MT'], G['INV']
    res = np.abs(chi[MT] + chi[MT[:, INV]] - np.outer(chi, chi)).max()
    checks['pointwise_trace_identity_max_residual'][G['name']] = float(res)
checks['flux_identity_violations_and_control_rate'] = {
    'Z%d L=%d' % (N, L): flux_identity(N, L) for N in (3, 4, 5, 7) for L in (1, 2, 5, 9)}

# unconjugated product correlator in Z4
z4 = [r for r in rows if r[0] == 'Z4']
checks['Z4_L1_Q_and_Cov'] = [z4[0][7], z4[0][6]]
checks['Z4_max_abs_Q_over_Cov'] = max(abs(r[7] / r[6]) for r in z4[:12])

# long separation in the cyclic groups, to see where the running rates settle
checks['cyclic_rates_step_L59_to_60'] = {}
for N in (3, 4, 5, 6, 7, 8):
    ch = Chain(Zn(N), 1.0)
    u, v = ch.channels(59), ch.channels(60)
    checks['cyclic_rates_step_L59_to_60']['Z%d' % N] = [float(np.log(abs(u[k] / v[k]))) for k in ('Cov', 'D')]

# side faces removed: V and W independent, each with the law of one face
checks['cut_max_abs_C_Crev_D'] = {}
for G in (Q8, S3, A4, BT, Zn(3), Zn(4)):
    worst = 0.0
    for beta in [0.05 * i for i in range(1, 61)]:
        w = weight(G, beta)
        P = np.outer(w, w)
        P /= P.sum()
        o = direct(G, P)
        worst = max(worst, abs(o['C']), abs(o['C_rev']), abs(o['D']))
    checks['cut_max_abs_C_Crev_D'][G['name']] = worst

with open(os.path.join(HERE, 'fused_loop_channels_v2.csv'), 'w', newline='') as fh:
    out = csv.writer(fh)
    out.writerow(['group', 'beta', 'separation_L', 'C', 'C_rev', 'D', 'Cov', 'Q_same_orientation_product',
                  'F', 'F_rev', 'm_Cov_running', 'm_D_running'])
    out.writerows(rows)
with open(os.path.join(HERE, 'two_channels_v2_checks.json'), 'w') as fh:
    json.dump(checks, fh, indent=1)

# ------------------------------------------------------------------ figure
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.5), layout='constrained', gridspec_kw=dict(width_ratios=[1, 1.15]))
q = [r for r in rows if r[0] == 'Q8' and r[1] == 1.0 and r[2] <= 12]
Ls = [r[2] for r in q]
a.semilogy(Ls, [abs(r[6]) for r in q], '-o', color='#444444', ms=4, label='|Cov|, two separate loops')
a.semilogy(Ls, [abs(r[5]) for r in q], '--s', color='#b4442c', ms=4, label='|D|, orientation-odd')
a.set_xlabel('separation L (cubes)')
a.set_ylabel('absolute value')
a.set_title('Q8, beta = 1')
a.set_xticks([2, 4, 6, 8, 10, 12])
a.legend(loc='lower left', frameon=False)
names = ['%s, beta %.2f' % (t['group'], t['beta']) if t['group'] == 'Q8' else t['group'] for t in table]
y = np.arange(len(table))
for i, t in enumerate(table):
    b.plot([t['m_Cov'], t['m_D']], [i, i], color='#bbbbbb', lw=1.2, zorder=1)
b.plot([t['m_Cov'] for t in table], y, 'o', ms=8, mfc='white', mec='#444444', mew=1.4, ls='none', label='m(Cov)', zorder=2)
b.plot([t['m_D'] for t in table], y, 's', ms=4.5, color='#b4442c', ls='none', label='m(D)', zorder=3)
b.set_yticks(y, names)
b.invert_yaxis()
b.set_xlabel('decay rate per cube, step L = 19 to 20')
b.set_title('beta = 1 unless marked')
b.set_xlim(1.9, 4.1)
fig.legend(*b.get_legend_handles_labels(), loc='outside lower right', ncols=2, frameon=False)
for ax in (a, b):
    ax.spines[['top', 'right']].set_visible(False)
for ax, letter in ((a, 'a'), (b, 'b')):
    ax.text(-0.14, 1.02, letter, transform=ax.transAxes, fontweight='bold', fontsize=11)
fig.savefig(os.path.join(HERE, 'fused_loop_channels_v2.png'), dpi=400)

print(json.dumps(checks, indent=1))
