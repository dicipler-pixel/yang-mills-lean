# SCRIPT: 01_MEMORY_IS_THE_CURRENT
# A chain of reflecting steps. At the far end sits a mirror with hidden angle theta.
# The front echo is M(z) = (a z + b)/(c z + d), z = exp(i theta).
# WHY this check proves what it claims: dM/dz = det/(c z + d)^2, and Jensen says the circle
# average of log|c z + d|^2 is log|d|^2 as long as the zero -d/c is outside the circle,
# i.e. |r_back| = |c/d| < 1. So <log memory> must equal log|t t'|. It must BREAK for |c/d| > 1.
import numpy as np
rng = np.random.default_rng(4)
def B(t): return np.array([[np.cosh(t/2), np.sinh(t/2)],[np.sinh(t/2), np.cosh(t/2)]], complex)
def R(p): return np.diag([np.exp(1j*p/2), np.exp(-1j*p/2)])
def chain(N, tmax=1.0, loss=0.0, nonrec=0.0):
    M = np.eye(2, dtype=complex)
    for j in range(N):
        M = M @ B(rng.uniform(0, tmax)) @ R(rng.uniform(0, 2*np.pi) + 1j*loss)
    return M*np.exp(-nonrec/2)   # overall factor: det = exp(-nonrec): one way weaker than the other
Z = np.exp(2j*np.pi*(np.arange(400000)+0.5)/400000)
def report(name, M):
    a,b,c,d = M.ravel(); det = a*d-b*c
    mem = np.abs(det/(c*Z+d)**2)
    print(name.ljust(26), 'log T(in)=%9.5f log|tt`|=%9.5f <log mem>=%9.5f <mem>=%8.5f |r_back|=%.4f max*min=%.6f' % (
        2*np.log(abs(1/d)), np.log(abs(det/d**2)), np.log(mem).mean(), mem.mean(), abs(c/d), mem.max()*mem.min()))
print('lossless, reciprocal')
for N in (1,3,6,10,14): report('N=%d'%N, chain(N))
M = chain(8); tau = 2*np.arccosh(abs(M[1,1])); mem = np.abs(1/(M[1,0]*Z+M[1,1])**2)
print('ends of the memory range: log max, log min, offset tau:', np.log(mem.max()), np.log(mem.min()), tau)
print('lossy (passive)');  [report('N=%d loss .1'%N, chain(N, loss=0.1)) for N in (3,8)]
print('amplifying (loss negative): the ledger must break when |r_back|>1'); [report('N=%d gain .3'%N, chain(N, loss=-0.3)) for N in (2,6,8)]
print('one way weaker (det=exp(-2))'); report('N=6', chain(6, nonrec=2.0))
print('--- hidden clock with q ticks: average of log memory over q equally spaced angles')
M = B(5.0); c,d = M[1]
rr = abs(c/d); T = 1/abs(d)**2
print('wall offset 5.0, log T =', np.log(T), ' bits tau/ln2 =', 5/np.log(2), ' log2(1/T)=', -np.log2(T))
for b in range(0,13):
    q = 2**b; z = np.exp(2j*np.pi*np.arange(q)/q)
    m = -2*np.log(np.abs(c*z+d)).mean(); pred = np.log(T) - (2/q)*np.log(abs(1-(-c/d)**q))
    print('q=2^%2d  mean log=%11.6f  formula log T-(2/q)log|1-r^q| =%11.6f  error to log T=%.3e' % (b, m, pred, m-np.log(T)))
