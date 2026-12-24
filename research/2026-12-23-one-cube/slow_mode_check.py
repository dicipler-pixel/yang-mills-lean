# SCRIPT: SLOW_MODE_CHECK
# A one-step loss can miss a slow hidden mode. Here the cube is actually resampled, one random link at a time,
# and the memory of loop functions is followed: C(k) = Cov(f(0), f(k)). A slower hidden mode would make the late rate drop.
# rate(k1,k2) = 12 (1 - (C(k2)/C(k1))^(1/(k2-k1))) ; one random link of 12 is resampled per step.
import multiprocessing as mp, numpy as np, su3_cube_gap as s
def job(a):
    beta, M, T, seed = a; rng = np.random.default_rng(seed); U = np.broadcast_to(s.I3, (M, 12, 3, 3)).copy()
    for _ in range(60):
        for e in range(12): U[:, e] = s.heatbath(rng, U[:, e], s.staple(U, e), beta, 2)
    N = 36; hist = []; C = np.zeros((2, N + 1)); n = 0; mean = np.zeros(2)
    for t in range(T):
        e = rng.integers(12); U[:, e] = s.heatbath(rng, np.broadcast_to(s.I3, (M, 3, 3)).copy(), s.staple(U, e), beta, 8)
        tr = np.stack([np.trace(s.prod(U, l), axis1=1, axis2=2).real for l in s.faces], 1)
        hist.append(np.stack([tr.sum(1), tr[:, 0]])); mean += hist[-1].mean(1)
        if len(hist) > N + 1: hist.pop(0)
        if len(hist) == N + 1: n += 1; C += np.stack([(hist[0] * h).mean(1) for h in hist], 1)
    mean /= T; return C / n - (mean ** 2)[:, None]
if __name__ == '__main__':
    with mp.Pool(2) as P:
        for beta in (8, 150):
            R = P.map(job, [(beta, 2500, 1300, 7 * k + int(beta)) for k in range(6)], chunksize=1)
            r = lambda C, a, b: 12 * (1 - (C[b] / C[a]) ** (1 / (b - a)))
            for c, name in ((0, 'sum of faces'), (1, 'one face')):
                print(f'beta={beta} {name}: ' + '  '.join(f'steps {a}-{b}: {np.mean(v):.3f}+-{np.std(v, ddof=1)/6**.5:.3f}' for a, b in ((0, 6), (6, 12), (12, 20), (18, 30)) for v in [[r(x[c], a, b) for x in R]]), flush=True)
