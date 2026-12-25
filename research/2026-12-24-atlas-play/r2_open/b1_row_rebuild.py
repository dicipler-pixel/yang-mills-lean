# SCRIPT: b1_row_rebuild
# Rebuild of 5_balls toys 1 and 3 by my own road, without the maker's scripts.
# Road: the row of faces is a Z-weighted string with unit edges (u continuous, Z u' balanced).
# Eliminating the edges gives a Jacobi chain on the nodes with zero diagonal and bonds
#   a_n = Z_n / sqrt((Z_{n-1}+Z_n)(Z_n+Z_{n+1})),  eigenvalue lambda = cos k.
# With Z_n/Z_{n-1} = q^{s_n}: kept sign -> sqrt(q)/(q+1); up then down (hill) -> q/(q+1);
# down then up (valley) -> 1/(q+1); a flat face s=0 gives its own bonds.
# Slowest swing = arccos(largest eigenvalue). Cross-check: direct shooting on the string.
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
OUT = '../r2_open/b1_row_rebuild.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)

q = 5.0
G = (q-1)/(q+1)
wall = np.arcsin(G)

def bonds(signs):
    # signs s_1..s_N for the N nodes; bond between node n and n+1 sits on edge n
    # a_n = 1/sqrt((1 + q^-s_n)(1 + q^s_{n+1})), from local ratios only (no overflow)
    s = np.asarray(signs, float)
    return 1.0/np.sqrt((1 + q**(-s[:-1]))*(1 + q**(s[1:])))

def slowest(signs):
    a = bonds(np.asarray(signs, float))
    n = len(a)+1
    lam = eigh_tridiagonal(np.zeros(n), a, eigvals_only=True, select='i', select_range=(n-1, n-1))[0]
    return np.arccos(min(lam, 1.0))

def shoot(signs, k):
    # direct string: state (u, p=Z u'), u(0)=0; return u at far end
    lz = np.concatenate([[0.0], np.cumsum(signs)])*np.log(q)
    Z = np.exp(lz - lz.max())
    u, p = 0.0, 1.0
    for z in Z:
        u, p = np.cos(k)*u + np.sin(k)/(k*z)*p, -z*k*np.sin(k)*u + np.cos(k)*p
    return u

say('q =', q, ' Gamma =', G, ' wall arcsin Gamma =', wall)
say('cos(wall) =', np.cos(wall), ' 2 sqrt q/(q+1) =', 2*np.sqrt(q)/(q+1))
say('node return Gamma^2 =', G**2, ' 4/9 =', 4/9)
say('bond identity: kept-sign bond^2 = hill bond * valley bond:', (np.sqrt(q)/(q+1))**2, q/(q+1)/(q+1))

say('\n[A] all up, Dirichlet both ends')
for N in [10, 40, 160, 640, 2560]:
    k = slowest(np.ones(N))
    exact = np.arccos(2*np.sqrt(q)/(q+1)*np.cos(np.pi/(N+1)))
    say(f'N={N:5d} slowest={k:.6f} formula arccos(2a cos(pi/(N+1)))={exact:.6f} (k-wall)N^2={(k-wall)*N*N:.3f}')
# cross check by shooting at N = 40
N = 40; s = np.ones(N)
k0 = slowest(s)
ks = np.linspace(0.05, 1.2, 4000); v = [shoot(s, x) for x in ks]
roots = [brentq(lambda x: shoot(s, x), ks[i], ks[i+1]) for i in range(len(ks)-1) if v[i]*v[i+1] < 0]
say('shooting check N=40: first root', roots[0], ' Jacobi', k0)

say('\n[B] defects in the middle of an all-up row (depth-free values)')
def mid(N, patch):
    s = np.ones(N); j = N//2
    s[j:j+len(patch)] = patch
    return slowest(s)
cases = {'one face taken out (s=0)': [0], 'two taken out': [0,0], 'three taken out':[0,0,0],
         'one turned over': [-1], 'two turned over': [-1,-1], 'three turned over': [-1,-1,-1],
         'two turned over, apart by 5': [-1,1,1,1,1,1,-1]}
for name, patch in cases.items():
    vals = [mid(N, patch) for N in [40, 160, 640]]
    say(f'{name:30s}', ' '.join(f'{x:.4f}' for x in vals))
for name, patch in cases.items():
    pass
s = np.ones(30); s[15] = -1
say('one turned over N=30, Jacobi', slowest(s), ' shooting check:', brentq(lambda x: shoot(s, x), 0.30, 0.36))
say('ratio two/three turned over vs sqrt q:', mid(640,[-1])/mid(640,[-1,-1]), mid(640,[-1,-1])/mid(640,[-1,-1,-1]), np.sqrt(q))
# hill and valley
for N in [40, 80, 160]:
    hill = np.concatenate([np.ones(N//2), -np.ones(N//2)])
    say(f'hill (up then down) N={N}: {slowest(hill):.3e}   valley (down then up): {slowest(-hill):.6f}')
for N in [40, 160, 640]:
    alt = np.array([1 if i%2==0 else -1 for i in range(N)], float)
    say(f'alternating N={N}: {slowest(alt):.5f}')

say('\n[C] quarter turn: alternating row vs all-up row, spectra (EXACT claim cos^2 k_alt = sin^2 k_up)')
N = 41
up = bonds(np.ones(N)); al = bonds(np.array([1 if i%2==0 else -1 for i in range(N)], float))
lu = np.sort(np.abs(eigh_tridiagonal(np.zeros(N), up, eigvals_only=True)))
la = np.sort(np.abs(eigh_tridiagonal(np.zeros(N), al, eigvals_only=True)))
say('max |lambda_alt^2 + lambda_up^2 - 1| over matched pairs:', np.max(np.abs(np.sort(la**2) - np.sort(1 - lu**2))))

say('\n[D] random signs, fraction p up; median slowest swing; fit exponent vs predicted ln q/(2 ln(p/(1-p)))')
rng = np.random.default_rng(1)
Ns = [50, 100, 200, 400, 800, 1600]
for p in [0.95, 0.9, 0.8, 0.65]:
    meds = []
    corrD = []; corrR = []
    for N in Ns:
        ks = []; Ds = []; Rs = []
        for t in range(200):
            s = np.where(rng.random(N) < p, 1.0, -1.0)
            ks.append(slowest(s))
            S = np.concatenate([[0], np.cumsum(s)])
            runmax = np.maximum.accumulate(S); Ds.append(np.max(runmax - S))
            # longest run of downs
            r = best = 0
            for x in s:
                r = r+1 if x < 0 else 0; best = max(best, r)
            Rs.append(best)
        meds.append(np.median(ks))
        if N == 800:
            corrD = np.corrcoef(np.log(ks), Ds)[0,1]; corrR = np.corrcoef(np.log(ks), Rs)[0,1]
    slope = np.polyfit(np.log(Ns), np.log(meds), 1)[0]
    pred = np.log(q)/(2*np.log(p/(1-p)))
    predrun = np.log(q)/(2*np.log(1/(1-p)))
    say(f'p={p}: medians', ' '.join(f'{m:.3f}' for m in meds), f' slope {slope:.3f}  pred(max drop) -{pred:.3f}  pred(longest run) -{predrun:.3f}')
    say(f'      corr(log k, max drop) = {corrD:.3f}   corr(log k, longest down run) = {corrR:.3f}  (N=800)')

say('\n[E] swing onto the endless tree: still part and rungs (toy 1)')
# swing = L flat unit edges (Z=1) from a mirror (Dirichlet) to the mouth; tree = all-up after
# still state: u = x on swing, flux 1, tree resistance sum q^-n = 1/(q-1); energy E_s = L + 1/(q-1)
# light = unit stretch in one swing cell (energy 1). still amplitude c = 1/E_s; energy left in swing = c^2 L
for L in [1, 2, 3, 5]:
    r = 1/(q-1)
    say(f'L={L}: L/(L+1/(q-1))^2 = {L/(L+r)**2:.6f}')
say('  16/25 =', 16/25, ' 32/81 =', 32/81)
# rungs below the wall: Jacobi of swing (flat) + deep tree (depth M), count eigenvalues above cos(wall)
for L in [1, 2, 3, 5, 10, 40]:
    for M in [60]:
        s = np.concatenate([np.zeros(L), np.ones(M)])
        a = bonds(s); n = len(a)+1
        lam = eigh_tridiagonal(np.zeros(n), a, eigvals_only=True)
        above = lam[lam > np.cos(wall) + 1e-9]
        say(f'L={L} swing + {M} tree nodes: eigenvalues above the band edge: {len(above)}  top: {np.round(np.sort(above)[::-1][:4],6)}')
# long swing, light put on one node in the middle: weight on states outside the band (both edges)
for L in [40, 160, 640]:
    s = np.concatenate([np.zeros(L), np.ones(60)])
    a = bonds(s); n = len(a)+1
    lam, vec = eigh_tridiagonal(np.zeros(n), a)
    j = L//2
    w = vec[j,:]**2
    kept = w[np.abs(lam) > np.cos(wall) + 1e-9].sum()
    # remove the near-still top state (lambda ~ 1) which has vanishing weight anyway
    say(f'long swing L={L}, light on middle node: kept share {kept:.4f}   (2/pi) arcsin Gamma = {2/np.pi*wall:.4f}')
open(OUT, 'w').write('\n'.join(lines)+'\n')
