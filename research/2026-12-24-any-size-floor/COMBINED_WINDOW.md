# The combined window: one floor for the whole extended range, and ceilings with every rounding on the safe side

**Jeromie Beasley** — 24 December 2026. AI-assisted: the combination and the bound between grid points were proposed in the author's ChatGPT session; Claude rederived both and wrote the interval-arithmetic check. Conditional on THEOREM.md and THEOREM_EXTENDED.md. Prior art not searched.

**In plain words.** Two improvements of the floor were found separately. One computes the first orders of the vacuum exactly, which lengthens the range. The other notices that a single loop of four links cannot be pulled down at first order. They use the same bookkeeping, so they can be used together. The result is better than either one alone.

Three dimensions, SU(2) and SU(3). Fixed lattice spacing, strong coupling. Not the continuum. The end of the range does not move.

## Constants
- SU(3): beta = 3 lambda/16, A = 20 beta, D(lambda) from THEOREM_EXTENDED.md, lambda <= 0.1435416.
- SU(2): beta = lambda/3, A = 16 beta, D(lambda) from CEILING.md ("By-product"), lambda <= 0.099747.
- c = 4C_F, kappa = 2/3 (first neutral energy over the second, at lambda = 0), s = sqrt(D).
- e as in STRONGER_FLOOR.md: 0 for SU(2); -lambda/2 for SU(3) states that are even under U -> conj(U), and for the gap.

## Theorem (combined floor)
Put sigma = s + A + e/c and

y* = [1 + kappa sigma - sqrt((1 - kappa sigma)^2 + 4 kappa A (1-s))]/(2 kappa).

Every neutral level g > 0 above the vacuum satisfies **g >= c max(s, min(y*, s/kappa))**.

*Proof.* Write T = T_1 + T', with T_1 the first order. THEOREM_EXTENDED.md, step 5, gives for every f, with M(f) = sum of C(X)||f_X||:

- output of 2 grad T_1 . grad f: norm sum at most A M(f), since 2 x 10 beta = 20 beta (SU(2): 16 beta);
- output of 2 grad T' . grad f: at most (2E_2 beta^2 + 2b rho) M(f) = (1 - s - A) M(f);
- together: at most (1 - s) M(f), because 1 - L - 2b rho = s.

These are the only facts the proof of STRONGER_FLOOR.md takes from the vacuum. There the three numbers were x/2, 1-s-x/2 and 1-s. The first is the same number here: x/2 = 3.75 lambda = 20 beta for SU(3), and x/2 = (16/3) lambda = 16 beta for SU(2). The first-order shift e also comes from T_1 = beta S alone, so it is unchanged. Step by step, with f_1 the part on single 4-link loops, f_h the rest, a = M(f_1), h = M(f_h), g = cy and G = 1 - kappa y >= 1-s:

- low part: (1 + e/c - y)a <= u a + p h, with u <= 1-s-A, since T_1 sends f_1 back to a low block only through the shift e;
- high part: G h <= v a + p' h, with u + v <= 1-s and p + p' <= 1-s;
- so 1 + e/c - y <= u + (1-s-u)(1-s)/G, which grows with u; put u = 1-s-A.

This is (sigma - y)(1 - kappa y) <= A(1-s), whose smaller root is y*. QED

**The formula cannot be improved from these inputs alone.** Take u = 1-s-A, v = A, p = 1-s, p' = 0. This 2 x 2 matrix respects every bound above, and its lower eigenvalue is exactly y*. A better floor needs a new fact. The natural one is how much of the *second* order sends a single loop back to a single loop; here all of it is assumed to.

## Ceiling for SU(2): nothing left between the grid points
CEILING.md, Theorem 2: gap <= 4 max over chi_0 of R(chi_0), with R = E(1 - K^2/4)/Var K under the density sin^2(chi) exp(-4t|chi - chi_0|).

**Lemma.** R(chi_0) <= R(chi_1) exp(8t|chi_0 - chi_1|).
*Proof.* Without normalising, the two densities have ratio between exp(-4t delta) and exp(4t delta), delta = |chi_0 - chi_1|. Var K is the least value over m of the integral of (K-m)^2 p, divided by the integral of p. The integral of p cancels in R. The top changes by at most one factor exp(4t delta), the bottom by at most one. QED

With grid spacing h the nearest grid point is within h/2, so the true maximum is at most the grid maximum times exp(4th). The integrals have closed forms, because sin^2, sin^2 cos and sin^2 cos^2 are sums of cosines. Cells are halved until each lies under the target. It is not assumed that the worst place is the middle.

## Numbers
Floors rounded down, ceilings rounded up, all by interval arithmetic.

| SU(2) lambda | floor, STRONGER_FLOOR | floor, extended only | **combined floor** | **ceiling** |
|---|---|---|---|---|
| 0.01 | 2.969 | 2.836 | **2.970** | 3.073 |
| 0.03 | 2.738 | 2.484 | **2.751** | 3.255 |
| 0.05 | 2.324 | 2.084 | **2.368** | 3.511 |
| 0.07 | 1.727 | 1.601 | **1.838** | 3.909 |
| 0.09375 | 0 | 0.713 | **0.816** | 4.991 |

| SU(3) lambda | floor, STRONGER_FLOOR | floor, extended only | **combined floor** | **ceiling** |
|---|---|---|---|---|
| 0.01 | 5.301 | 5.130 | **5.302** | 5.412 |
| 0.05 | 4.685 | 4.241 | **4.717** | 5.921 |
| 0.08 | 3.810 | 3.459 | **3.917** | 6.646 |
| 0.1 | 3.012 | 2.841 | **3.225** | 7.465 |
| 0.12 | 1.881 | 2.072 | **2.338** | 8.903 |
| 0.13 | 0.908 | 1.564 | **1.748** | 10.191 |
| 0.14 | outside its range | 0.796 | **0.858** | 12.844 |

The SU(3) ceilings are Theorem 1 of CEILING.md, with 1.033 for the squared gradient of one face.

## Checks
`python3 checks/combined_window.py`, about 2 seconds. Kill lines are at the top of the file; none fired.
- No floor lies above the exact gap of one square. This is a weak test: that gap stays near its value at lambda = 0.
- 200000 random budget matrices: no eigenvalue below the formula. The extreme one reaches it.
- Control: lowering any SU(2) ceiling by 1 percent makes the certificate fail.

## Limits
Neutral states. The straight charge pair of STRONGER_FLOOR.md combines in the same way, with kappa = L/(L+2) for a pair L links apart, but the string tension does not improve. The exact constants of THEOREM_EXTENDED.md are used as given.
