# SCRIPT: conferral_v2.py
#
# Numbers and figure for the conferral report. Imports two_channels_v2.py
# (which must sit in the same folder).
#
# Jeromie Beasley, 24 December 2026.

import csv
import itertools
import json
import os
import numpy as np
import matplotlib.pyplot as plt
import two_channels_v2 as t

HERE = os.path.dirname(os.path.abspath(t.__file__))
GROUPS = [t.S3, t.Q8, t.A4, t.BT, t.Zn(3), t.Zn(4)]
BETAS = [round(0.05 * i, 2) for i in range(1, 61)]
checks, rows = {}, []

for G in GROUPS:
    for b in BETAS:
        ch = t.Chain(G, b)
        for L in (1, 2):
            o = ch.channels(L)
            rows.append([G['name'], L, b, o['C'], o['F'], o['Q'] / G['d'], o['Cov'], o['F_rev']])
with open(os.path.join(HERE, 'conferral_v2.csv'), 'w', newline='') as fh:
    out = csv.writer(fh)
    out.writerow(['group', 'cubes', 'beta', 'C', 'F', 'Q_over_d', 'Cov', 'F_rev'])
    out.writerows(rows)


def sel(g, L):
    return [r for r in rows if r[0] == g and r[1] == L]


checks['peak_abs_C_one_cube'] = {}
checks['at_beta_1'] = {}
for G in GROUPS:
    s = sel(G['name'], 1)
    m = max(s, key=lambda r: abs(r[3]))
    checks['peak_abs_C_one_cube'][G['name']] = [m[2], m[3]]
    one = [r for r in s if r[2] == 1.0][0]
    two = [r for r in sel(G['name'], 2) if r[2] == 1.0][0]
    checks['at_beta_1'][G['name']] = dict(C=one[3], F=one[4], Q_over_d=one[5], Cov=one[6], C_two_cubes=two[3])

checks['A4_at_beta_075_C_and_Cov'] = [[r[3], r[6]] for r in sel('A4', 1) if r[2] == 0.75][0]
q = sel('Q8', 1)
checks['Q8_betas_with_C_negative'] = [r[2] for r in q if r[3] < 0]
checks['Q8_F_negative_and_Cov_positive_on_grid'] = bool(all(r[4] < 0 and r[6] > 0 for r in q))
checks['Q8_small_beta'] = {str(r[2]): [r[3], r[6]] for r in q if r[2] in (0.25, 0.5, 0.75)}
checks['2T_C_negative_at_every_grid_beta'] = bool(all(r[3] < 0 for r in sel('2T', 1)))

ch = t.Chain(t.S3, 1.0)
seq = [ch.channels(L) for L in range(1, 21)]
checks['S3_C_step_ratios'] = [seq[i]['C'] / seq[i + 1]['C'] for i in range(19)]
checks['S3_Cov_step_ratios'] = [seq[i]['Cov'] / seq[i + 1]['Cov'] for i in range(19)]

# comparison with the version 1 data file, if it is reachable
old = os.environ.get('CONFERRAL_V1_CSV')
if old:
    new = {(r[0], r[1], r[2]): r for r in rows}
    d_c = d_cov = 0.0
    n = 0
    for x in csv.DictReader(open(old)):
        if x['action'] != 'all':
            continue
        r = new[(x['group'], int(x['cubes']), round(float(x['beta']), 2))]
        d_c = max(d_c, abs(r[3] - float(x['conferral_C'])))
        # version 1 did not conjugate the second trace in this column
        d_cov = max(d_cov, abs(r[5] * (r[0] in ('Z3',)) + r[6] * (r[0] != 'Z3') - float(x['cov_chiA_chiB'])))
        n += 1
    checks['version1_csv_rows_compared_maxdiff_C_Cov'] = [n, d_c, d_cov]

# character identity, all pairs of S3
G = t.S3
chi, MT, INV, n = G['chi'], G['MT'], G['INV'], G['n']
checks['S3_character_identity_worst'] = float(max(
    abs(np.mean([chi[MT[MT[MT[a, x], b], INV[x]]] for x in range(n)]) - chi[a] * chi[b] / G['d'])
    for a in range(n) for b in range(n)))

# free path but the two loops coupled to each other: independence removed
r = chi.real
checks['S3_free_path_coupled_loops_C'] = {}
for g_ in (0.3, -0.3):
    w = t.weight(G, 1.0)
    Pxy = np.outer(w, w) * np.exp(g_ * np.outer(r, r))
    checks['S3_free_path_coupled_loops_C'][str(g_)] = t.direct(G, Pxy / Pxy.sum())['C']

# average of one loop, sides in place and sides removed, S3 at beta 1
w = t.weight(G, 1.0)
checks['S3_one_loop_average_intact_cut'] = [float((t.Chain(G, 1.0).joint(1).sum(1) @ r)), float((w @ r) / w.sum())]

# two squares (4 links each) joined by a bridge link: all 6^9 link settings, no gauge fixing
g = np.indices((n,) * 9).reshape(9, -1).astype(np.int8)


def square(i):
    return MT[MT[MT[g[i], g[i + 1]], INV[g[i + 2]]], INV[g[i + 3]]]


U, W, P = square(0), square(4), g[8]
del g
back = MT[MT[P, W], INV[P]]
worst = 0.0
for b in (0.5, 1.0, 2.0):
    h = t.weight(G, b)
    wt = h[U] * h[W]
    Z = wt.sum()
    EA, EB = (wt * chi[U].real).sum() / Z, (wt * chi[W].real).sum() / Z
    C = (wt * chi[MT[U, back]].real).sum() / Z - EA * EB / G['d']
    worst = max(worst, abs(float(C)))
checks['S3_dumbbell_full_enumeration_max_abs_C'] = worst


# two-square cross-section, one cube long, S3: does F depend on the route?
def wide_F(beta):
    lv = np.indices((n,) * 7)  # b01 b12 t34 t45 v03 v14 v25
    b01, b12, t34, t45, v03, v14, v25 = lv
    left = MT[MT[b01, v14], MT[INV[t34], INV[v03]]]
    right = MT[MT[b12, v25], MT[INV[t45], INV[v14]]]
    h = t.weight(G, beta)
    face = h[left] * h[right]
    hop = h[MT[:, INV]]
    V0 = G['R'].real - chi.real[:, None, None] * np.eye(2) / 2
    at1 = MT[MT[INV[b01], left], b01]
    at2 = MT[MT[INV[b12], at1], b12]

    def step(v):
        v = v * face
        for ax in range(7):
            v = np.moveaxis(np.tensordot(hop, v, axes=([1], [ax])), 0, ax)
        return v * face

    Z = step(np.ones((n,) * 7)).sum()
    out = []
    for hol in (left, at1, at2):
        F = 0.0
        for i in range(2):
            for j in range(2):
                F += (step(V0[:, i, j][hol]) * V0[:, j, i][hol]).sum()
        out.append(float(F / Z))
    return out


checks['two_square_tube_F_route_near_shared_far'] = {str(b): wide_F(b) for b in (0.5, 1.0)}
with open(os.path.join(HERE, 'conferral_v2_checks.json'), 'w') as fh:
    json.dump(checks, fh, indent=1)

# ------------------------------------------------------------------ figure
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.1), layout='constrained')
style = [('S3', '#1c4f9c', '-', 'o'), ('Q8', '#b4442c', '--', 's'), ('A4', '#2e7d4f', '-.', '^'), ('Z3', '#7a4f9c', ':', 'd')]
for name, col, ls, mk in style:
    s = sel(name, 1)
    a.plot([r[2] for r in s], [r[3] for r in s], color=col, ls=ls, marker=mk, markevery=6, ms=4, label=name)
w = [t.weight(t.S3, x) for x in BETAS]
a.plot(BETAS, [t.direct(t.S3, np.outer(v, v) / v.sum() ** 2)['C'] for v in w], color='#555555', ls=(0, (1, 1)), lw=2, label='S3, sides removed')
a.set_xlabel('coupling beta')
a.set_ylabel('C')
a.set_title('one cube')
a.legend(frameon=False)
for L, col, mk in ((1, '#1c4f9c', 'o'), (2, '#7b9ccc', 's')):
    s = sel('S3', L)
    b.semilogy(BETAS, [r[3] for r in s], color=col, marker=mk, markevery=6, ms=4, label='L = %d' % L)
b.set_xlabel('coupling beta')
b.set_ylabel('C')
b.set_title('S3, one and two cubes apart')
b.legend(frameon=False, loc='lower center')
for ax, letter in ((a, 'a'), (b, 'b')):
    ax.spines[['top', 'right']].set_visible(False)
    ax.text(-0.19, 1.04, letter, transform=ax.transAxes, fontweight='bold', fontsize=11)
fig.savefig(os.path.join(HERE, 'conferral_v2.png'), dpi=400)
print(json.dumps(checks, indent=1))
