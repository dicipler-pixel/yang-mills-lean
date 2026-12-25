# SCRIPT: S5_DOUBLING
# Doubling cost on closed tori (ends joined), tried where the answer is known.
# x(L,T) = -ln[ Z(L,2T) / Z(L,T)^2 ] = -ln(sum p_i^2), p_i = share of level i of the row-to-row step at T rows.
# Row: exact, a -> a^2. Sheet: square torus x(L) = -ln[Z(L,2L)/Z(L,L)^2], L up to 12.
import numpy as np
np.set_printoptions(precision=5, suppress=True)
print('--- ROW (Ising ring of N rooms): a = tanh(beta)^N, x = 2 ln(1+a) - ln(1+a^2); doubling sends a -> a^2')
for beta in [0.3, 1.0, 2.0, 3.0]:
    row = []
    for N in [4, 8, 16, 32, 64, 128]:
        a = np.tanh(beta)**N; row.append(2*np.log1p(a) - np.log1p(a*a))
    print(f'beta={beta}: x at N=4..128: {np.array(row)}   ln2={np.log(2):.5f}  tick -ln tanh beta={-np.log(np.tanh(beta)):.5f}')
def levels(L, beta):
    n = 2**L; st = np.arange(n); s = 1 - 2*((st[:, None] >> np.arange(L)) & 1)
    v = np.exp(0.5*beta*(s*np.roll(s, 1, axis=1)).sum(1))
    w1 = np.array([[np.exp(beta), np.exp(-beta)], [np.exp(-beta), np.exp(beta)]]); W = np.array([[1.0]])
    for _ in range(L): W = np.kron(W, w1)
    T = v[:, None]*W*v[None, :]
    lam = np.linalg.eigvalsh(T); return np.log(np.abs(lam[::-1]) + 1e-300)
def lnZ(ll, T):
    m = ll[0]*T; return m + np.log(np.exp(ll*T - m).sum())
bc = 0.5*np.log(1 + np.sqrt(2))
betas = [0.30, 0.38, 0.42, bc, 0.46, 0.50, 0.60]
Ls = [2, 3, 4, 5, 6, 8, 10, 12]
X = {}
for b in betas:
    for L in Ls:
        ll = levels(L, b); X[(b, L)] = 2*lnZ(ll, L) - lnZ(ll, 2*L)
        if L == 12: X[(b, 'gap')] = ll[0] - ll[1]
print('--- SHEET (Ising square torus): doubling cost x(L); beta_c = %.5f' % bc)
print(' beta    ' + ' '.join(f'L={L:<7d}' for L in Ls) + ' row-step tick at L=12')
for b in betas:
    print(f'{b:.5f} ' + ' '.join(f'{X[(b,L)]:.5f} ' for L in Ls) + f'  {X[(b,"gap")]:.5f}')
print('--- does doubling square the cost?  x(2L)/x(L)^2 for L -> 2L pairs (2,4),(3,6),(4,8),(5,10),(6,12)')
for b in betas:
    print(f'{b:.5f} ' + ' '.join(f'{X[(b,2*L)]/X[(b,L)]**2:9.4f}' for L in (2, 3, 4, 5, 6)) + '   x(2L)-x(L): ' + ' '.join(f'{X[(b,2*L)]-X[(b,L)]:+.5f}' for L in (2, 3, 4, 5, 6)))
# continuum value at the critical point (KNOWN Ising torus sum): Z = (|th2|+|th3|+|th4|)/(2|eta|), q = exp(-2 pi t)
def Zc(t):
    q = np.exp(-2*np.pi*t); n = np.arange(1, 200)
    eta = q**(1/24)*np.prod(1 - q**n)
    th3 = 1 + 2*np.sum(q**(n*n/2)); th4 = 1 + 2*np.sum((-1)**n*q**(n*n/2)); th2 = 2*np.sum(q**((n - .5)**2/2))
    return (th2 + th3 + th4)/(2*eta)
print('continuum critical cost 2 ln Z(1) - ln Z(2) =', 2*np.log(Zc(1.0)) - np.log(Zc(2.0)))
print('--- time-side bound from one size: tick(L) >= (1/L) ln(P/(1-P)), P = exp(-x), valid when P > 1/2')
for b in [0.30, 0.38, 0.42]:
    for L in (6, 12):
        P = np.exp(-X[(b, L)]); print(f'beta={b} L={L}: bound {np.log(P/(1-P))/L:.5f}   true row-step tick at L=12 {X[(b,"gap")]:.5f}')
