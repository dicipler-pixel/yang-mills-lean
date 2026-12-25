# SCRIPT: m1_memory_rebuild
# Rebuild of 4_memory toys 1, 2, 3 by my own road (maker's scripts not opened).
# Chain: M = R(th_1) B(t_1) R(th_2) B(t_2) ..., B(t) = [[cosh t/2, sinh t/2],[sinh t/2, cosh t/2]],
# R(th) = diag(e^{i th/2}, e^{-i th/2}). alpha = M[0,0], |alpha| = cosh(tau/2), T = 1/|alpha|^2.
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.integrate import quad
OUT = '../r2_open/m1_memory_rebuild.out'
lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def B(t):
    c, s = np.cosh(t/2), np.sinh(t/2); return np.array([[c, s], [s, c]], complex)
def R(th):
    return np.diag([np.exp(1j*th/2), np.exp(-1j*th/2)])
def chain(ts, ths):
    M = np.eye(2, dtype=complex)
    for t, th in zip(ts, ths):
        M = M @ R(th) @ B(t)
    return M
rng = np.random.default_rng(7)

say('[toy 2] lateness at seam j: 2 d(arg alpha)/d(th_j) against T (cosh tau_L + cosh tau_R)/2')
say('  by hand: d arg alpha/d th = (|A11|^2|B11|^2 - |A12|^2|B21|^2)/(2|alpha|^2) = (T/2)(cosh tau_A + cosh tau_B)/2')
worst = 0
for trial in range(300):
    N = rng.integers(2, 12)
    ts = rng.uniform(0.1, 2.0, N); ths = rng.uniform(0, 2*np.pi, N)
    j = rng.integers(1, N)
    h = 1e-6
    tp = ths.copy(); tp[j] += h; tm = ths.copy(); tm[j] -= h
    dphi = (np.angle(chain(ts, tp)[0, 0]) - np.angle(chain(ts, tm)[0, 0]))
    dphi = (dphi + np.pi) % (2*np.pi) - np.pi
    late = 2*dphi/(2*h)
    A = chain(ts[:j], ths[:j]); Bm = chain(ts[j:], np.concatenate([[0.0], ths[j+1:]]))
    tauA = 2*np.arccosh(abs(A[0, 0])); tauB = 2*np.arccosh(abs(Bm[0, 0]))
    T = 1/abs(chain(ts, ths)[0, 0])**2
    pred = T*(np.cosh(tauA) + np.cosh(tauB))/2
    worst = max(worst, abs(late - pred)/pred)
say('  300 random chains, worst relative miss', f'{worst:.2e}')

say('\n[toy 2] one seam between walls A and A')
for A in [2.0, 8.0]:
    Tf = lambda f: 1/abs(chain([A, A], [0.0, f])[0, 0])**2
    avg = quad(Tf, 0, 2*np.pi, limit=400)[0]/(2*np.pi)
    say(f'  A={A}: plain average T {avg:.6f}, sech A = {1/np.cosh(A):.6f}')
    fbest = np.pi  # my convention: the open seam sits at f = pi
    for bits in [4, 8]:
        w = 2*np.pi/2**bits
        avgb = quad(Tf, fbest - w/2, fbest + w/2, limit=400, points=[fbest])[0]/w
        say(f'    {bits} bits (seam known to one bin of {2**bits}): average T {avgb:.4f}, gain {avgb/avg:.1f}')
    # current over lateness at the seam for several f
    ratios = []
    for f in [0.3, 1.0, 2.5, np.pi]:
        M = chain([A, A], [0.0, f]); T = 1/abs(M[0, 0])**2
        late = T*(np.cosh(A) + np.cosh(A))/2
        ratios.append(T/late)
    say(f'    current / lateness at four seam angles: {np.round(ratios, 8)}  sech A = {1/np.cosh(A):.8f}')

say('\n[toy 2] many seams, total offset 20, equal pieces, T = 1 (closed walk): least lateness')
def lateness_closed(phis, N, s):
    F = np.eye(3); ds = []
    ch, sh = np.cosh(s), np.sinh(s)
    Bx = np.array([[ch, sh, 0], [sh, ch, 0], [0, 0, 1.0]])
    pts = []
    for j in range(N):
        if j > 0:
            c, sn = np.cos(phis[j-1]), np.sin(phis[j-1])
            Rz = np.array([[1, 0, 0], [0, c, -sn], [0, sn, c]])
            F = F @ Rz
        F = F @ Bx
        pts.append(F[:, 0].copy())
    return pts
def objective(phis, N, s):
    pts = lateness_closed(phis, N, s)
    return np.log(sum(p[0] for p in pts[:-1]))
def closure(phis, N, s):
    p = lateness_closed(phis, N, s)[-1]
    return np.array([p[1], p[2]])
L = 20.0
for N in [2, 3, 4, 6, 10, 40]:
    s = L/N
    if N == 2:
        best = np.cosh(10.0)
    else:
        best = np.inf
        starts = [np.array([np.pi if j % 2 == 0 else -np.pi for j in range(N-1)])]
        starts += [np.full(N-1, 2*np.pi/N)]
        starts += [rng.uniform(-np.pi, np.pi, N-1) for _ in range(10 if N < 20 else 4)]
        for x0 in starts:
            try:
                r = minimize(objective, x0, args=(N, s), method='SLSQP',
                             constraints=[{'type': 'eq', 'fun': closure, 'args': (N, s)}],
                             options={'maxiter': 600, 'ftol': 1e-12})
            except Exception:
                continue
            if np.max(np.abs(closure(r.x, N, s))) < 1e-6:
                best = min(best, np.exp(r.fun))
    bound = (N-1) + L*L/(8*(N-1))
    say(f'  N={N:3d}: least lateness found {best:10.2f}  empty road {N-1:3d}  extra {best-(N-1):9.3f}  floor (N-1)+L^2/(8(N-1)) = {bound:.3f}  L^2/8N = {L*L/(8*N):.3f}')
say('  floor proof: cosh d >= 1 + d^2/2, and each step <= d_prev + d_next, so sum d >= L/2 and sum d^2 >= L^2/(4(N-1))')

say('\n[toy 3] threshold for one and two bits')
def drift(a, half):
    # cosh a - sinh a cos ph written without cancellation
    f = lambda ph: np.log((np.exp(a)*(1-np.cos(ph)) + np.exp(-a)*(1+np.cos(ph)))/2)
    return quad(f, -half, half, points=[0.0], limit=200)[0]/(2*half)
def Ti2(x):
    return quad(lambda u: np.arctan(u)/u, 0, x)[0]
for a in [0.5, 1.5, 2.5]:
    say(f'  a={a}: inward-half drift {drift(a, np.pi/2):.10f}   2 ln cosh(a/2) - (4/pi) Ti2(tanh(a/2)) = {2*np.log(np.cosh(a/2)) - 4/np.pi*Ti2(np.tanh(a/2)):.10f}')
roots = []
for bits in [1, 2, 3, 4, 5]:
    half = np.pi/2**bits
    r = brentq(lambda a: drift(a, half), 0.1, 25)
    roots.append(r)
    say(f'  {bits} bit(s): threshold a* = {r:.4f}' + (f'   step from previous {r - roots[-2]:.4f}  (2 ln 2 = {2*np.log(2):.4f})' if bits > 1 else ''))

say('\n[toy 3] simulation, Poincare disk, fresh random angle each seam, helper keeps the running Gamma and one bit')
def run(a, nchain, nseam, helper, record):
    g = np.tanh(a/2)
    w = np.zeros(nchain, complex)
    out = {}
    for n in range(1, nseam+1):
        z = g*np.exp(1j*rng.uniform(0, 2*np.pi, nchain))
        w1 = (w + z)/(1 + np.conj(w)*z)
        if helper:
            w2 = (w - z)/(1 - np.conj(w)*z)
            w = np.where(np.abs(w2) < np.abs(w1), w2, w1)
        else:
            w = w1
        if n in record:
            out[n] = (np.mean(1 - np.abs(w)**2), np.mean(2*np.arctanh(np.minimum(np.abs(w), 1-1e-16))))
    return out
res = run(1.0, 4000, 4000, True, {10, 100, 1000, 4000})
for n in sorted(res):
    say(f'  a=1, helper: seams {n:5d} mean T {res[n][0]:.4f}  mean offset {res[n][1]:.3f}')
res = run(3.0, 1000, 4000, True, {10, 100, 1000, 4000})
for n in sorted(res):
    say(f'  a=3, helper: seams {n:5d} mean T {res[n][0]:.2e}  mean offset (capped by double precision near the rim) {res[n][1]:.2f}')
say(f'  a=1 no memory: drift 2 ln cosh(1/2) per seam = {2*np.log(np.cosh(0.5)):.5f}, times 4000 = {4000*2*np.log(np.cosh(0.5)):.1f}')
say(f'  a=3 helper drift per seam (far out) = {drift(3.0, np.pi/2):.4f}, times 4000 = {4000*drift(3.0, np.pi/2):.0f}')

say('\n[toy 1] nested words: reversing one level keeps the offset; counts of sizes')
t0, th0 = 0.7123, 1.3171   # generic step and seam, my pick
def word_M(w):
    return chain(t0*np.asarray(w, float), np.full(len(w), th0))
u = np.array([1, -1, -1, 1, -1]); v = np.array([1, 1, -1])
def nest(u, v): return np.concatenate([ui*v for ui in u])
base = word_M(nest(u, v)); rev_in = word_M(nest(u, v[::-1])); rev_out = word_M(nest(u[::-1], v))
say(f'  |alpha| base {abs(base[0,0]):.12f}  inner reversed {abs(rev_in[0,0]):.12f}  outer reversed {abs(rev_out[0,0]):.12f}')
say(f'  echo phase arg(beta): {np.angle(base[0,1]):.6f} {np.angle(rev_in[0,1]):.6f} {np.angle(rev_out[0,1]):.6f}')
def all_sizes(N):
    Bp, Bm = B(t0), B(-t0); Rr = R(th0)
    P = np.array([Rr @ Bp, Rr @ Bm])
    M = P.copy()
    for k in range(1, N):
        M = np.concatenate([M @ P[0], M @ P[1]])   # word bits: older letters high
    return np.abs(M[:, 0, 0])**2
def orbit_count(N):
    # words modulo global flip and reversal
    seen = set(); c = 0
    for x in range(2**N):
        if x in seen: continue
        w = [(x >> (N-1-i)) & 1 for i in range(N)]
        forms = set()
        for ww in [w, w[::-1]]:
            for f in [0, 1]:
                forms.add(int(''.join(str(b ^ f) for b in ww), 2))
        seen |= forms; c += 1
    return c
for N in list(range(2, 15)) + [18]:
    sz = all_sizes(N)
    distinct = len(np.unique(np.round(np.log(sz), 9)))
    oc = orbit_count(N) if N <= 14 else None
    say(f'  N={N:2d}: distinct sizes {distinct:6d}' + (f'   classes under flip+reversal {oc:6d}   extra coincidences {oc - distinct}' if oc else ''))
open(OUT, 'w').write('\n'.join(lines)+'\n')
