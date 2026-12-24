# SCRIPT: levels_transport.py
# Level-by-level comparison for SU(2) and SU(3), three dimensions.
# INPUT, not re-derived here: the certified polynomials of Corollary 19 and the closure (12.4)
# of Daugherty, Ward, Ryan, zenodo.25430404 v1.4.1. Everything after that is exact fractions.
from fractions import Fraction as F
import math
import numpy as np

r3 = F(7217, 12500)
cR = F(15379, 2500)

def polys(N, a):
    D = F
    if N == 2:
        sig = 4*a + F(181, 26)*a**2 + D('21.7024')*a**3 + D('145.0973')*a**4
        T = 8*a + F(326, 13)*a**2 + D('117.9725')*a**3 + D('1072.5621')*a**4
        E1 = [D('0.000001'), D('0.000003'), D('371.0502'), D('1018.4021'), D('2021.5154'), D('5624.9238')]
        E2 = [D('0.000001'), D('0.000017'), D('3262.4086'), D('11077.6778'), D('25682.6880'), D('82386.3341')]
    else:
        sig = F(1, 6)*(16*a + F(882022, 58905)*a**2) + D('3.8846')*a**3 + D('9.0761')*a**4
        T = r3/6*(64*a + F(6642056, 58905)*a**2) + D('24.9358')*a**3 + D('78.4164')*a**4
        E1 = [D('0.000001'), D('0.105193'), D('48.5452'), D('29.4881'), D('27.5982'), D('27.3945')]
        E2 = [D('0.000001'), D('0.523154'), D('372.6966'), D('267.4007'), D('291.2177'), D('332.1089')]
    s = lambda c: sum(x*a**(i + 3) for i, x in enumerate(c))
    return sig, T, s(E1), s(E2)

def data(N, x):
    a = x*(F(2, 3) if N == 2 else F(3, 8))
    sig, T, E1, E2 = polys(N, a)
    return F(N, 4), sig, sig - F(2, N)*a, sig - (8 - cR)/N*a, T, E1, E2

def closes(N, x, G, K):
    rho, sig, sop, Q, T, E1, E2 = data(N, x)
    return rho > sig and E1 < (rho - sig)*G and E2 + Q*K + T*G < (rho - sop - K - G/2)*K

def theta(N, x):
    # smallest usable K; returns None if (12.4) does not close
    rho, sig, sop, Q, T, E1, E2 = data(N, x)
    if rho <= sig:
        return None
    G = F(math.floor(E1/(rho - sig)*10**9) + 1, 10**9)
    B, C = float(rho - sop - G/2 - Q), float(E2 + T*G)
    d = B*B - 4*C
    if d <= 0:
        return None
    K = F(math.floor((B - math.sqrt(d))/2*10**7) + 2, 10**7)
    return 1 - 2*(Q + K)/rho if closes(N, x, G, K) else None

print('calibration: their printed barriers close at the ends of Theorems 9 and 10:',
      closes(2, F(41, 500), F(427, 500000), F(43, 1250)), closes(3, F(3, 10), F(2401, 1000000), F(729, 10000)))
print('false control, SU(3) at b/a = 0.33 must be False:', closes(3, F(33, 100), F(2401, 1000000), F(729, 10000)))
for N, lams in ((2, ['0.01', '0.02', '0.03', '0.04', '0.041', '0.042']),
                (3, ['0.01', '0.025', '0.05', '0.0666', '0.08', '0.09', '0.1', '0.1018'])):
    for l in lams:
        lam = F(l); t = theta(N, lam*N)
        x = 2*lam/(N*N - 1)
        old = float(1 - 32*x - 810*x*x) if N == 3 and x <= F(1, 80) else None
        print('SU(%d) lambda %-7s theta %s  their Theorem 21: %s' % (N, l, None if t is None else math.floor(float(t)*1e4)/1e4, old))

def one_square(N, lam, M=30):
    if N == 2:
        n = np.arange(M); c = 4*(n/2)*(n/2 + 1)
        H = np.diag(c + 2*lam) - lam*(np.eye(M, k=1) + np.eye(M, k=-1))
    else:
        L = [(p, q) for p in range(M) for q in range(M - p)]; ix = {v: i for i, v in enumerate(L)}
        c = np.array([4*(p*p + q*q + p*q + 3*p + 3*q)/3 for p, q in L]); H = np.diag(c + 3*lam)
        for (p, q), i in ix.items():
            for dp, dq in ((1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (-1, 0)):
                j = ix.get((p + dp, q + dq))
                if j is not None:
                    H[i, j] -= lam/2
    e = np.linalg.eigvalsh(H); c = np.sort(c)
    return (e - e[0])[1:13]/c[1:13]
for N, l in ((2, '0.041'), (3, '0.1')):
    r = one_square(N, float(l)); t = float(theta(N, F(l)*N))
    print('one square SU(%d), 12 levels: ratio to lambda = 0 between %.4f and %.4f; allowed %.4f to %.4f' % (N, r.min(), r.max(), t, 1/t))
s = lambda l: math.sqrt(1 - 7.5*l)
print('SU(3) floors here at Umeno windows: 1/37 string %.4f gap %.4f; 1/67 string %.4f gap %.4f' % (4/3*s(1/37), 16/3*s(1/37), 4/3*s(1/67), 16/3*s(1/67)))
print('at 1/48 (their October paper, gap 2.667): gap here %.4f' % (16/3*s(1/48)))
print('SU(2) at lambda 1/95 (October paper, gap 1.5): gap here %.4f' % (3*math.sqrt(1 - 32/3/95)))
