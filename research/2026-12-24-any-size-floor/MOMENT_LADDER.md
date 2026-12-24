# The moment ladder of the vacuum: better ceilings, rung by rung

**Jeromie Beasley** — 24 December 2026. AI-assisted; section 2 checked by a second agent, sections 3 and 4 not.

Notation: THEOREM.md and CONSEQUENCES.md. x = lambda/lambda_c, s = sqrt(1-x). K is a real gauge-invariant function of finitely many links (for example Re tr U round a face), not constant.
S_k = sum over n>0 of |<n|K|0>|^2 (E_n-E_0)^k. "The gap K sees", D_K, is the lowest E_n-E_0 with non-zero weight. r_k = S_{k+1}/S_k.
Script: ladder_checks.py (kill conditions K1-K5 written at its top before the run). None fired.

## 1. Monotone ratios (PROVED; the mathematics is KNOWN: Stieltjes moments)
S_k is finite for every integer k: K psi is smooth, and E_n-E_0 >= the gap > 0.
(a) r_k is nondecreasing in k: Cauchy-Schwarz gives S_{k+1}^2 <= S_k S_{k+2}.
(b) r_k = average of D_n under weights w_n D_n^k, so r_k >= D_K >= gap.
(c) Let D_2 be the next energy K sees, w_1 the total weight at D_K, W = sum w_n. For m >= 1:
    0 <= r_{-m} - D_K <= (W/w_1) D_2 (D_K/D_2)^m.
    Proof: r_{-m}-D_K <= sum_{n>=2} w_n D_n^{-m}(D_n-D_K) / (w_1 D_K^{-m}), and D_n^{-m}(D_n-D_K) <= D_2^{1-m}.
    Hence r_k decreases to D_K as k -> -infinity. Constant in k only if K sees one energy.
(d) Same in infinite volume with H_infinity (Theorem 4(c)) and D_K = bottom of the support of the spectral measure.
So lower rungs give better ceilings on D_K, hence on the gap. They are ceilings on D_K, not estimates of the gap unless K sees the lowest state.

## 2. Computing the negative rungs box-independently
L = L_T = C - 2 grad T . grad. u solves L u = K - <K> with zero Haar average.

**Iteration (PROVED, from Theorem 3 of CONSEQUENCES.md).** u = C^{-1}P(K + 2 grad T . grad u). Expand in lambda:
u_0 = C^{-1}PK, u_k = C^{-1}P sum_{j=1..k} 2 grad T_j . grad u_{k-j}.
Also <K> = (Haar average of K) + sum_{k>=1} a_k, with a_k = Haar average of sum_j 2 grad T_j . grad u_{k-j}. No integral against psi^2 is needed.

**Lemma, explicit remainder (PROVED).** Let |K|_* be the sum of block norms of K without the constant block, and c_k = binom(2k,k)/4^k. Then
M(u_k lambda^k) <= |K|_* c_k x^k and |a_k lambda^k| <= |K|_* c_k x^k.
(Below u_k, a_k include their lambda^k.)
Proof. By (F1) applied order by order, M(u_k) <= sum_{j=1..k} 2b theta_j M(u_{k-j}), M(u_0) <= |K|_*. theta_j lambda^j is at most the j-th coefficient of (1-sqrt(1-x))/(2b). The majorant series is then 1/(1-(1-sqrt(1-x))) = (1-x)^{-1/2}. The bound on a_k is the same sum. QED
So the tail after order N is at most |K|_* R_N, R_N = sum_{k>N} c_k x^k <= c_{N+1} x^{N+1}/(1-x). This holds for every box, and the computed terms are the same in every box containing the faces within N links of supp K.

**Rungs.**
* S_0 = <|K-<K>|^2>, S_1 = <|grad K|^2>: apply the Lemma to these local functions.
* S_{-1} = <(K-<K>) u> = <G>, G = f u, f = K - <K>. Let f_N = K - (series for <K> to order N), u_N = u to order N, G_N = f_N u_N, and compute <G_N> by a second iteration to order M. With c = least block energy (4C_F):
  |S_{-1} - result| <= |K|_* R_N * |K|_*/(s c) + sup|f_N| * |K|_* R_N/c + |G_N|_* R_M.
  Here |G_N|_* is a finite computable number (block norms are submultiplicative).
* S_{-2} = variance of u in the vacuum. |sqrt(Var u) - sqrt(Var u_N)| <= sup|u-u_N| <= |K|_* R_N/c, and Var u_N is computed by the Lemma.
* Lower rungs: L u_{m+1} = u_m - <u_m> gives S_{-2m} and S_{-2m-1} in the same way.

**Answer to "explicit two-sided bracket": yes (PROVED), for every x<1:**
4 C_F s <= gap <= D_K <= S_{-1}/S_{-2} <= S_0/S_{-1} <= S_1/S_0,
each ratio computable to any accuracy with a box-independent error. Its width does not close: it is D_K-4C_F s plus the errors. The error bounds are loose near x=1.
Checked on one square: series to order 6 agrees with exact diagonalisation inside the bound (SU(2) x=0.36: S_{-1} = 0.332701676 both ways, bound 3.2e-3; SU(3): 0.096293206, bound 8.8e-3). At x=0.6 the bounds are 0.21 and 0.58, the latter useless although the values agree.

**A written-out case: SU(2), d=3, any box of THEOREM.md containing the face p, K = tr U_p, lambda = 3x/32 (PROVED).**
|grad K|^2 summed over 4 links is 4-K^2. With <K> = 2 lambda/3 + remainder, K^2 = 1 + chi_1(U_p), block norms 4 (for K) and 9 (for chi_1), e = (1-x)^{-1/2} - 1 - x/2:
For x < 0.4 (beyond 0.404 the denominator is negative and this is false):
3 s <= gap <= (3+9e) / (1 - 9e - (2 lambda/3 + 4e)^2).

| x | floor | ceiling | band ceiling 3(2-s) |
|---|---|---|---|
| 0.001 | 2.998499 | 3.000014 | 3.001500 |
| 0.01 | 2.984962 | 3.001364 | 3.015038 |
| 0.05 | 2.924038 | 3.035686 | 3.075962 |
| 0.1 | 2.846049 | 3.154642 | 3.153950 |
| 0.2 | 2.683281 | 3.807572 | 3.316718 |

With first order only it beats the band ceiling (Corollary 1) for x below about 0.1. Higher orders are needed beyond.

## 3. Lower bound (Temple type; KNOWN inequality, applied here)
**Statement (PROVED).** Hypotheses: (H1) K real, gauge invariant, not constant. (H2) a number a>0 such that K sees at most one distinct energy in (0,a), call it D_1. (H3) r_k < a. Then
D_1 >= tau_k = (a S_{k+1} - S_{k+2}) / (a S_k - S_{k+1}) = r_k (a - r_{k+1})/(a - r_k).
Proof: (D-D_1)(D-a) >= 0 on every energy K sees. Multiply by w D^k and sum. H3 gives a S_k - S_{k+1} > 0 and existence of D_1. QED
k = -1 is the case asked (S_1,S_0,S_{-1}).
**Lower rungs give better floors too (PROVED):** tau_{k-1} >= tau_k. Put t = D_n/D_1 > 1 for the higher energies, q = w_n(D_n - a) >= 0, p = w_1(a - D_1). Then D_1 - tau_k = D_1 sum q t^k (t-1) / (p - sum q t^k) (sums over the higher energies; the denominator is positive exactly when r_k < a). As k falls the numerator falls and the denominator rises. QED

**Where H2 is proved by the floor.**
* One square: C-even levels, a = 8s (SU(2)), 12s (SU(3)); window open for x below about 0.70 and 0.62.
* Two squares, K = L+R (swap-even): a = 6C_F s = 4.5 s, x < 9/25.
* A periodic cube with side >= 6, K = sum over ALL faces of Re tr U: in the sector invariant under translations, axis permutations, reflections and charge conjugation the first band has exactly one state (Q = F faces, one orbit). So a = 6C_F s (N=4: 10 s) for x as in Corollary 1. This bounds the zero-momentum, fully symmetric level uniformly in the box. It is not a new bound on the gap. Ratios are per-face quantities; their explicit error constants are not written out here (OPEN).

**Where it fails.** A local K in a large box sees many first-band states (momentum band); H2 is false for a = 6C_F s. Two squares, K = L: levels 3.00169 and 3.002 (x=0.36) both lie below a. The inequality can then fail: energies 1 and 1.1 with equal weight and a = 2 give tau = 1.09 > 1. (The computed two-square numbers happen to stay below the gap; that is not a proof.) No lower bound on the box gap follows from the moments of a local K alone: an arbitrarily small weight at a low energy moves no moment appreciably.

**Does it beat 4C_F s?** In every computed case satisfying H1-H3, yes, by a wide margin (CHECKED). Not proved in general: as a approaches r_k the value tau_k can drop. max(tau_k, 4C_F s) is always a floor. Since D_1 - tau_k involves only the weight above a, one expects tau_k = D_1 - O(lambda^2) against 4C_F s = D_1 - O(lambda) (not proved).

## 4. Exact diagonalisation (CHECKED; truncated bases, floating point)
One square H = 4C_loop + lambda(N - Re tr U), lambda_c (d=2) = 3/16 (SU(2)), 4/15 (SU(3)). Two squares sharing a link, SU(2): 932 spin-network states, plaquette commutator 8e-16. Floor = 4C_F s.

| model | x | gap | S1/S0 | S0/S-1 | S-1/S-2 | floor | tau_-1 | tau_-2 |
|---|---|---|---|---|---|---|---|---|
| SU2 one | 0.05 | 3.00004 | 3.00005 | 3.00004 | 3.00004 | 2.92404 | 3.00004 | 3.00004 |
| SU2 one | 0.36 | 3.00213 | 3.00253 | 3.00228 | 3.00218 | 2.40000 | 3.00205 | 3.00210 |
| SU2 one | 0.6 | 3.00590 | 3.00702 | 3.00632 | 3.00606 | 1.89737 | 3.00529 | 3.00567 |
| SU2 one | lambda=2 | 4.39297 | 4.57593 | 4.48021 | 4.43427 | none | - | - |
| SU2 one | lambda=10 | 11.27058 | 11.39615 | 11.33693 | 11.30567 | none | - | - |
| SU3 one | 0.05 | 5.32668 | 5.32668 | 5.32668 | 5.32668 | 5.19829 | 5.32668 | 5.32668 |
| SU3 one | 0.36 | 5.28610 | 5.28621 | 5.28615 | 5.28612 | 4.26667 | 5.28606 | 5.28608 |
| SU3 one | 0.6 | 5.25548 | 5.25581 | 5.25562 | 5.25554 | 3.37310 | 5.25518 | 5.25535 |
| SU3 one | lambda=10 | 9.61923 | 9.95171 | 9.79793 | 9.71528 | none | - | - |
| SU2 two, K=L+R | 0.05 | 3.00003 | 3.00005 | 3.00004 | 3.00004 | 2.92404 | 3.00002 | 3.00003 |
| SU2 two, K=L+R | 0.36 | 3.00169 | 3.00253 | 3.00212 | 3.00193 | 2.40000 | 3.00007 | 3.00096 |
| SU2 two, K=L+R | lambda=5 | 6.96531 | 7.83013 | 7.61090 | 7.45015 | none | - | - |

SU(3), K = Im tr U (charge-conjugation odd) sees 5.38192 at x=0.36, not the gap 5.28610: its ratios are ceilings on the odd level.
Also checked: coefficient bounds of the Lemma to order 12 (largest a_k/bound 0.06 for SU(2), 0.011 for SU(3)).

## Set aside / open
* A lower bound on the gap of a large box from moments of a local operator: not available (reason above).
* Cross moments as a ladder of bounds: not valid.
* Explicit higher-order d=3 brackets (needs neighbouring faces in T_j and u_k): not computed.
* Nothing here is a continuum statement. Strong coupling, fixed spacing. All rests on the master theorem and its Label Lemma.
