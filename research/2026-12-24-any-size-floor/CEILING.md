# A ceiling on the mass gap that does not depend on the box

> The one-parameter maximum of Theorem 2 is now bounded at every point, not only on a grid, for every printed SU(2) value: [COMBINED_WINDOW.md](COMBINED_WINDOW.md).

**Jeromie Beasley** — 24 December 2026. AI-assisted: proof and referee check by Claude agents. An independent derivation prepared with ChatGPT (in the author's research continuation of the same day) uses the same step, integration by parts on one link, and gives the weaker form 4C_F(a + sqrt(1+a^2))^2 with a = theta/C_F. Everything here is conditional on THEOREM.md. Prior art was not searched.

**In plain words.** THEOREM.md gives a floor under the first neutral energy. Here is a ceiling over it, for every box, on the whole range of the floor, including its end point. A second, much weaker ceiling holds at every coupling. Fixed lattice spacing; not the continuum.

Notation of THEOREM.md: m = 2(d-1), b = (N+2)/(N(N^2-1)), C_F = (N^2-1)/(2N), x = lambda/lambda_c, s = sqrt(1-x), 2b theta = 1-s, psi = e^T the vacuum. The box must contain one closed path of 4 links. K = trace of the product of the links round that path. V = <|K-<K>|^2> in the measure psi^2.

## Final statements

**Theorem 1 (PROVED).** Let t bound |grad_e T| for every link e of the path. Then
gap <= 4 ( t + sqrt(C_F + t^2) )^2.
For 0 < lambda <= lambda_c, any N >= 2, any d >= 2, every box, one may take
t = m lambda sqrt(N/2)/(4 C_F) + kappa_N (theta - m N^2 lambda/4),
kappa_2 = 2 sqrt2/3, kappa_3 = 3 sqrt2/8, kappa_N = 2/N for N >= 4.
The bound tends to 4C_F as lambda -> 0. At lambda = lambda_c it is finite and does not depend on d.
(First term: sqrt(N/2) may be replaced by the largest value of |grad_e Re tr U_f|: 1 for N = 2. For N = 3 its square is at most 1.033: step 2, and a grid with a second-derivative bound puts it in [1.032736, 1.032751].)

**Theorem 2 (SU(2), sharper; reduction PROVED, one-parameter maximum CHECKED on a grid).** gap <= 4 R_2(t), with
R_2(t) = max over chi_0 of (1 - E K^2/4)/Var K, K = 2cos chi, density sin^2(chi) exp(-4t|chi - chi_0|) on [0,pi].
In all runs the maximum sits at chi_0 = pi/2. Under |grad_e T| <= t this is the best possible constant for one link.

**Theorem 3 (PROVED; every lambda > 0).** Let p_tau be the heat kernel of e^{-tau C} on SU(N) and v_N = max(N - Re tr U) <= 2N. For every tau > 0 and every box
gap <= 2N Q^2, Q = exp(m lambda v_N tau) * max p_tau / min p_tau.
So the gap has a finite, box-independent ceiling at every coupling, beyond lambda_c too. It is very weak at large lambda.

**By-product (exact fractions; replayed a second time from the spins, fraction by fraction).** SU(2), d = 3: the floor extends from lambda_c = 0.09375 to lambda = 0.099747. For every sector E - E_0 >= c sqrt(D), beta = lambda/3,
L = 16 beta + 2 E_2 beta^2, D = (1-L)^2 - (8/3)(S_3 beta^3 + S_4 beta^4), E_2 = 644/13, S_3 = 15456/13, S_4 = 1241685/338.

All ceilings pass to the infinite lattice for lambda < lambda_c (Theorem 4 of CONSEQUENCES.md: K is a finite sum of blocks, and both averages converge).

## Numbers, d = 3
"Best t" uses exact second order and the remainder rho of THEOREM_EXTENDED (SU(3)) or of the by-product (SU(2)). SU(2) uses Theorem 2, SU(3) Theorem 1. Ceilings rounded up, floors down.

| SU(2) lambda | floor | new ceiling | 4C_F(2-s), Corollary 1 | first try (Haar comparison) | one square, exact |
|---|---|---|---|---|---|
| 0.01 | 2.836 | **3.073** | 3.165 | 4.98 | 3.00005 |
| 0.02 | 2.665 | **3.157** | 3.340 | 6.29 | 3.0002 |
| 0.03 | 2.484 | **3.255** | 3.527 | 8.07 | 3.0004 |
| 0.05 | 2.084 | **3.511** | not proved there | 14.3 | 3.0012 |
| 0.07 | 1.601 | **3.909** | not proved there | 29.2 | 3.0023 |
| 0.09375 = lambda_c | 0.713 | **4.991** | not proved there | 218.4 | 3.0041 |
| 0.099747 | 0.006 | **6.325** | – | – | 3.0047 |

| SU(3) lambda | floor | new ceiling | 4C_F(2-s), Corollary 1 | first try | one square, exact |
|---|---|---|---|---|---|
| 0.01 | 5.130 | **5.412** | 5.538 | 7.9 | 5.3283 |
| 0.025 | 4.812 | **5.561** | 5.860 | 12.2 | 5.3209 |
| 0.05 | 4.241 | **5.921** | not proved there | 27.1 | 5.3085 |
| 0.08 | 3.459 | **6.646** | not proved there | 84.6 | 5.2939 |
| 0.1 | 2.841 | **7.465** | not proved there | 219.6 | 5.2842 |
| 0.12 | 2.072 | **8.903** | not proved there | 825 | 5.2745 |
| 2/15 = lambda_c | 1.356 | **10.817** | not proved there | 8037 | 5.2682 |
| 0.1435416 | 0.016 | **16.719** | – | – | 5.2633 |

Against c_1/theta of LEVELS_ONE_BY_ONE: SU(2), 0.04: 17.7 there, below 3.384 here. SU(3), 0.1: 44.8 there, 7.465 here. SU(3), 0.01: 5.69 there, 5.412 here.

**Any dimension, function of x = lambda/lambda_c only** (Theorem 1's t; SU(2) with Theorem 2)

| N | 4C_F | x=0.1 | 0.25 | 0.36 | 0.5 | 0.75 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3 | 3.070 | 3.198 | 3.316 | 3.509 | 4.070 | 4.755 | 6.511 |
| 3 | 5.333 | 5.444 | 5.685 | 5.939 | 6.401 | 7.995 | 10.337 | 17.783 |
| 4 | 7.5 | 7.667 | 8.091 | 8.584 | 9.555 | 13.362 | 19.786 | 43.648 |
| 5 | 9.6 | 9.798 | 10.360 | 11.053 | 12.476 | 18.409 | 29.082 | 71.328 |
| 8 | 15.75 | 16.044 | 17.099 | 18.541 | 21.720 | 36.631 | 66.866 | 199.256 |

For large N at lambda_c the ceiling grows like 4N^2 while 4C_F grows like 2N. Where Corollary 1 holds, take the smaller of the two.

**Theorem 3, d = 3** (SU(2) 4Q^2, sharper "best set" version in brackets; SU(3) 6Q^2): lambda = 0.001: 5.4 (3.54); 7.6. 0.01: 29 (9.5); 33. 0.09375: 9.2e4 (1.9e3); 1.3e5. 0.3: 5.2e9; 3.2e10. Useful only as "finite".

## Proofs

**Step 0. Trial state.** (6) of THEOREM.md with f = K - <K>: gap <= <|grad K|^2>/V. The path has 4 different links, so |grad K|^2 is a sum of four D_e, D_e = <sum_a|X_e^a K|^2>. K depends on U_e through tr(U_e W) with W in SU(N) (or its inverse), hence sum_a|X_e^aK|^2 = (N - |K|^2/N)/2, by completeness of the t^a. This holds for N = 2 too (it is 1 - K^2/4); no separate case is needed.

**Step 1. One link.** C_e K = C_F K. Integrate by parts in U_e only, weight psi^2, m_0 = <K>:
D_e = <conj(K-m_0)(C_e K - 2 grad_eT.grad_eK)> = C_F V - 2<conj(K-m_0) grad_eT.grad_eK>,
because <conj(K-m_0) K> = V. Cauchy-Schwarz: D_e <= C_F V + 2t sqrt(V D_e). Solve for sqrt(D_e/V): D_e/V <= (t + sqrt(C_F+t^2))^2. Sum over 4 links. V > 0 since psi^2 > 0. This is Theorem 1's inequality. No lower bound on V from Haar measure is used; that is where the exponential of the first try disappears.

**Step 2. The number t.** Block X with label r at e: grad_eF_X is built from p_a = <w|t^a (x) 1|v>, |v| = |w| = 1. Let g_r be the largest sum_a|p_a|^2. Tracing out the rest gives an operator of trace norm <= 1, a convex mixture of rank-one operators, so the environment does not raise g_r. Hence |grad_eT| <= sum_X sqrt(g_r)||T_X|| <= kappa sum_{X∋e}C_e(X)||T_X||, kappa = max_r sqrt(g_r)/C(r).
- F: g = (1 - |<w,v>|^2/N)/2 <= 1/2, ratio sqrt2 N/(N^2-1).
- Any r: g_r <= C(r). Also g_r <= (r,r): after a phase, the real and the imaginary part of p each have length at most the largest eigenvalue of a unit generator, which is sqrt((r,r)/2).
- N = 2, spin >= 1: 1/sqrt(C) <= 0.708 < 0.943.
- r not F, N >= 3: C(r)/|r| = |r|/2 + (r,rho)/|r|. On the dominant cone (r,rho)/|r| >= min_k (omega_k,rho)/|omega_k| = sqrt(N(N-1))/2. N = 3: |r|^2 >= 2, so the quotient is >= 1.93 > 1.886 = 1/kappa_3. N >= 4: |r| >= 1, so it is >= (sqrt(N(N-1))+1)/2 >= N/2. The F ratio is <= 2/N as well.
So t <= kappa theta by (5). To sharpen, take order one exactly: T_1 = (lambda/4C_F) S, at most m faces on e, and |grad_e Re tr U_f|^2 = half the squared length of the traceless anti-Hermitian part <= N/2. Orders >= 2 have norm sum <= theta - theta_1 lambda (majorant minus its first term). That is the t of Theorem 1.
- SU(3) value: angles u+v, u-v, -2u; z = cos u, y = cos v, w = z^2. Twice the squared gradient is 2(1-w)y^2 + 2w(1-y^2) + 4w(1-w) - (4/3)(1-w)(y-z)^2, quadratic in y. Its interior maximum is 14w/3 - 8w^2/3 + 8(1-w)^2w/(3(4w-1)); otherwise y = 1 or -1. Both one-variable maxima come out as 2 x 1.032736.

**Step 3. Best t in d = 3.** Order two by labels, with n_s the norm sums per link:
SU(3), beta = 3 lambda/16: t = 4 beta sqrt(1.033) + beta^2( n_3/sqrt2 + n_6 sqrt(8/3) + n_8 ) + kappa_3 rho. g_8 <= 1 is the Boettcher–Wenzel commutator inequality (KNOWN); g_6 <= 8/3.
SU(2), beta = lambda/3: t = 4 beta + beta^2( n_half/sqrt2 + n_one ) + kappa_2 rho, n_half = 1056/13, n_one = 261/26.
Derivation of the SU(2) numbers: a neighbour pair gives 2 grad K_f.grad K_g with norm 6 at spin 0 on the shared link (C = 9/2) and 6 at spin 1 (C = 13/2); 6 pairs per face. One face: grad K.grad K = 3 - chi_1, norm 9, C = 8. So n_half = 36(6/4.5 + 6/6.5), n_one = 6*6/6.5 + 4*9/8. q(half,half) = 3/8, q(half,one) = 2/3, q(one,one) = 10/9; c*(half) = 1/2, c*(one) = 8/9 (for r >= 1 the second-moment bound gives at most 0.578). S_3 = 32(3/8 n_half + 2/3 n_one), S_4 = 3/8 n_half^2 + 4/3 n_half n_one + 10/9 n_one^2. Then steps 4 and 5 of THEOREM_EXTENDED word for word: rho = (1-L-sqrt D)/(2b), b = 2/3. That gives the by-product.

**Step 4. Theorem 2.** Fix the other links; U_e W has angle chi, K = 2cos chi. Average e^{2T} over the sphere at fixed chi: the result e^h has |h'| <= 4t, since chi moves at half speed. For fixed R and c let q = 1 - K^2/4 - R(K-c)^2, a concave quadratic in K. Let mu = E_p q; {q > mu} is an interval (a,b) in chi. Take the tent h* = -4t|chi - chi_0|. The ratio p*/p rises before chi_0 and falls after. By continuity choose chi_0 in [a,b] with equal ratio at a and b (if the interval touches an end of [0,pi], put chi_0 at that end). The ratio is then at least that value inside and at most it outside, so E_{p*}(q - mu) >= 0. With c = E_pK and E_{p*}(K-c)^2 >= Var_{p*}K: if every tent has E|grad K|^2 <= R Var K, so has p. Finally V >= <Var(K | other links)>.

**Step 5. Theorem 3.** Write lambda sum_f(N - Re tr U_f) = V' + V_e, V_e the faces through e, 0 <= V_e <= m lambda v_N. By Feynman–Kac over time tau, link e and the rest move independently and V' does not see e. So psi(U_e, rest) lies between e^{-m lambda v_N tau} min p_tau and max p_tau times one common number that does not depend on U_e. Hence max/min of psi in U_e is <= Q, the conditional density of psi^2 is >= Q^{-2} against Haar, and V >= Q^{-2} because Haar gives Var K = 1. The numerator is <= 2N.

## Checks (kill conditions written in the scripts first)
- One square, exact diagonalisation, SU(2) and SU(3), all lambda in the tables: floor <= gap <= ceiling. No violation. Weak test: the true gap barely moves.
- 12000 random SU(2) laws with |grad T| <= t: largest ratio found / R_2(t) = 1.000002, equal to the bound within grid error (Theorem 2 is sharp). Control: the tent for t breaks R_2(t/2) at all four t.
- 1200 random SU(3) laws: never above Theorem 1. At t = 0.415: found 1.95, bound 2.70, so up to about a quarter may be left to gain. Control R(t/2) was broken for t = 0.05 and 0.415, not for 1.27 and 3: the test has teeth only at small t.
- g_r by alternating maximisation: F 0.5000, sextet 1.3333 (<= 8/3 used), octet 1.0000.
- Theorem 3, one square, lambda = 0.01 to 10: vacuum oscillation <= Q. With lambda/40 in place of lambda it fails, as it should.
- No box larger than one square was diagonalised here.

## Set aside
- **Haar comparison (the starting route).** Correct, but 2N exp(4 theta/C_F) = 218 for SU(2) and 8037 for SU(3) at lambda_c.
- **4C_F(2-s) on the whole range by the norm argument alone.** Does not follow. Counterexample with the same column bounds, not shown to come from a gauge theory: C = diag(4,6), 1-s = 0.5, matrix ((5.8, 1.95), (-0.2, 7.05)): each column differs from C by at most 0.5 c_j in summed size, yet both eigenvalues are real and the lower one is 6.4 > 4(2-s) = 6. For SU(2) and SU(3), d = 3, on 0 < lambda <= 0.12 the new ceiling is below that number at every tabulated point anyway.

## Open
- The true shift at small lambda is probably of order lambda^2; these ceilings give order lambda.
- Ceiling growing like N at lambda_c for large N.
- Theorem 2's analogue for N >= 3.
- Proof that chi_0 = pi/2 is always the worst tent for SU(2).

Scripts: checks/ceiling_numbers.py, checks/ceiling_every_coupling.py, checks/ceiling_any_dimension.py, checks/ceiling_recheck.py (second, independent code). Prior art was not checked.
