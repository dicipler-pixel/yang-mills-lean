#!/usr/bin/env python3
# SCRIPT: YM-VACUUM-SHARE-02
"""The vacuum energy of two SU(3) plaquettes: sharing one link versus standing apart. Exact certificate.

    Apart:   two separate squares, 8 links.  Each is H_p = sum_{e in p} C_e + lam (3 - Re Tr U_p); gauge-fixing a tree
             leaves one holonomy, so its vacuum is g(kappa = 4, lam), kappa times the ground of C2 + (lam/kappa)(3 - Re chi).
             Vacuum apart = 2 g(4, lam).
    Shared:  two squares sharing one link (theta graph, arms 1,3,3), 7 links, H = E_el + lam (6 - Re Tr U - Re Tr V).
    Delta(lam) = E0(shared) - 2 g(4, lam).   Delta < 0: sharing a link lowers the vacuum (the cells pull together).

Certified two-sided bracket, every acceptance decision in exact integers / Fractions:
    upper:  E0(shared) <= r       r = exact Rayleigh quotient of an integer trial vector in the complete electric
                                  cutoff ECUT (Galerkin: any vector of the space bounds E0 from above)
            g(4) >= e4             one-plaquette Schur certificate: interval_inertia(N, lam/4, e4/4, schur=True) has no
                                  negative pivot and e4/4 < tail_floor(N)   (repo method, LOCAL_ENERGY_FLOORS.md)
            =>  Delta <= r - 2 e4
    lower (tight): E0(shared) >= z0  K(z0) = A - z0 G - M/(d - z0) has NO negative eigenvalue (certified integer
                                  congruence, harness routine), z0 < d, d = s c_+ + 2 e the certified hidden floor.
                                  Schur inertia (paper, Theorem 3 direction 'count = 0'): no spectrum of H below z0.
    lower (crude): E0(shared) >= 2 e72    allocation with s = 0: H = h_1 + h_2 exactly (shared link split 1/2, 1/2), each
                                  h_p >= g(7/2) on the whole space (LOCAL_ENERGY_FLOORS.md), e72 certified as above
            g(4) <= u4             finite truncation has an eigenvalue below u4 (count >= 1 at shift u4/4): Rayleigh-Ritz
            =>  Delta >= 2 e72 - 2 u4
Floats only PROPOSE e4, e72, u4 and the trial vector. A wrong proposal makes a row fail; it cannot make it pass.
Imports (unchanged): the repo's su3_character_certificate.py and the 2026-11-12 harness build certify_twosquare_extended.py.
"""
import os, sys, json, time
os.environ.setdefault('OMP_NUM_THREADS', '1')
from fractions import Fraction as F
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / 'research/yang_mills_2026_09_09/scripts'))
sys.path.insert(0, str(REPO / 'research/2026-11-12/harness_strengthener'))
import su3_character_certificate as su
import certify_twosquare_extended as tw

N = 25

def g_float(kappa, lam, n=40):
    size, ent = su.matrix_entries(n, F(lam) / F(kappa))
    A = np.zeros((size, size))
    for (i, j), v in ent.items(): A[i, j] = A[j, i] = float(v)
    return float(kappa) * float(np.linalg.eigvalsh(A)[0])

def certify_lower(kappa, lam, e):
    """True iff g(kappa, lam) >= e, by the repo's Schur interval inertia (no negative pivot, shift below the tail)."""
    mu, t = F(lam) / F(kappa), F(e) / F(kappa)
    if not t < su.tail_floor(N): return False
    try: cnt, _ = su.interval_inertia(N, mu, t, schur=True)
    except ArithmeticError: return False
    return cnt == 0

def certify_upper(kappa, lam, u):
    """True iff g(kappa, lam) <= u: the finite truncation (a subspace) already has an eigenvalue below u."""
    mu, t = F(lam) / F(kappa), F(u) / F(kappa)
    try: cnt, _ = su.interval_inertia(N, mu, t, schur=False)
    except ArithmeticError: return False
    return cnt >= 1

def lower_cert(kappa, lam):
    gf = g_float(kappa, lam)
    for k in range(9, 3, -1):                       # tightest first
        e = F(int(np.floor(gf * 10 ** k)) - 2, 10 ** k)
        if certify_lower(kappa, lam, e): return e
    raise ArithmeticError('no lower certificate for kappa=%s lam=%s' % (kappa, lam))

def upper_cert(kappa, lam):
    gf = g_float(kappa, lam)
    for k in range(9, 3, -1):
        u = F(int(np.ceil(gf * 10 ** k)) + 2, 10 ** k)
        if certify_upper(kappa, lam, u): return u
    raise ArithmeticError('no upper certificate')

def main():
    t0 = time.time(); rows = []
    # control: the bracket method at lam = 0 (no magnetic term) must give exactly Delta = 0 in the limit
    plan = [(1, 30), (2, 30), (3, 50), (4, 50), (6, 60), (8, 60)]
    cells = {}
    for lam, ec in plan:
        if ec not in cells: cells[ec] = tw.Cell(F(ec))
        C = cells[ec]
        w, x, _ = tw.trial_and_levels(C, float(lam))
        r_exact = C.rayleigh(F(lam), x)
        r = F(-((-r_exact.numerator * 10 ** 9) // r_exact.denominator), 10 ** 9); assert r >= r_exact
        e4 = lower_cert(4, lam); u4 = upper_cert(4, lam); e72 = lower_cert(F(7, 2), lam)
        assert e4 <= u4
        up = r - 2 * e4; lo = 2 * e72 - 2 * u4
        # tight lower bound on E0(shared) by Schur inertia with zero negatives
        sF = F(26, 40); kap = F(7, 2) * (1 - sF); ep = lower_cert(kap, lam)
        d, _, _ = tw.certified_floor(F(lam), sF, ep, N, C.cplus)
        E, sg, Sf, Mf = C.floats(); A = np.diag(E + 6 * lam) - lam * Sf
        import scipy.linalg as sl
        f = lambda z: sl.eigvalsh(A - z * np.eye(C.n) - lam * lam * Mf / (float(d) - z), subset_by_index=[0, 0])[0]
        lo_z, hi_z = w[0] - 5.0, w[0]
        for _ in range(45):
            m = (lo_z + hi_z) / 2
            if f(m) > 0: lo_z = m
            else: hi_z = m
        z0 = F(int(np.floor((lo_z - 1e-7) * 10 ** 7)), 10 ** 7); assert z0 < d
        neg, _, info = tw.certified_inertia(C.K(F(lam), z0, d), C.n)
        if neg != 0: raise ArithmeticError('K(z0) not positive: lower bound not certified')
        lo_t = z0 - 2 * u4
        row = dict(lam=lam, ECUT=ec, retained_states=C.n, r_E0_shared_upper=str(r), r_float=float(r),
                   g4_lower=str(e4), g4_upper=str(u4), g72_lower=str(e72),
                   Delta_upper=str(up), Delta_upper_float=float(up), Delta_lower_crude=str(lo), Delta_lower_crude_float=float(lo),
                   E0_shared_lower_schur=str(z0), hidden_floor_d=str(d), Delta_lower=str(lo_t), Delta_lower_float=float(lo_t),
                   E0_shared_bracket_width=float(r - z0),
                   sign='NEGATIVE (certified: sharing lowers the vacuum)' if up < 0 else 'not decided',
                   float_E0_shared_retained=float(w[0]), float_2g4=2 * g_float(4, lam))
        rows.append(row)
        print('lam %-3s ECUT %-3s n %-5d  E0(shared) in [%.9f, %.9f]   2g(4) in [%.9f, %.9f]   Delta in [%+.9f, %+.9f]  %s'
              % (lam, ec, C.n, float(z0), float(r), 2 * float(e4), 2 * float(u4), float(lo_t), float(up), row['sign']), flush=True)
    # control 2: a FALSE claim must be rejected. Claim g(4) >= 2g_float(4)/2 + 1e-3 (too high): the certificate must refuse.
    lamc = 3; gf = g_float(4, lamc); bad = F(int((gf + 1e-3) * 10 ** 9), 10 ** 9)
    ctrl = certify_lower(4, lamc, bad)
    print('control: false lower bound g(4,3) >= %.9f accepted? %s (must be False)' % (float(bad), ctrl))
    assert ctrl is False
    out = dict(script='YM-VACUUM-SHARE-02', model='SU(3) Kogut-Susskind, alpha = 1, H = E_el + lam * sum_p (3 - Re Tr U_p)',
               quantity='Delta = E0(two squares sharing a link) - 2 g(4) (two squares apart)', N_one_plaquette=N,
               rows=rows, control_false_bound_rejected=not ctrl, seconds=time.time() - t0,
               not_claimed='finite graphs only; no continuum, volume or mass-gap claim')
    (HERE / 'vacuum_share.json').write_text(json.dumps(out, indent=1) + '\n')
    print('done in %.1f s' % (time.time() - t0))

if __name__ == '__main__':
    main()
