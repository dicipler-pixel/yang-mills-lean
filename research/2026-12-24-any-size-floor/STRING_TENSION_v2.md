# The string tension: referee report, repaired proof and a new limit

**Jeromie Beasley** — 24 December 2026. AI-assisted; a second agent tried to break it and found four lines to add, given here.

**Lines to add.** (1) In Lemma R, write f_ij = sum_n P^n_ij Q^n_ij and take k = (n,i0,j0), so that A is free of j and B free of i; then average A over gauge changes at the left sites. (2) If x lies on the mirror, g_A is in the sector (x,x), which contains the constant, so its lowest energy is 0. (3) For a mirror that cuts links, averaging slice by slice adds one time line at x and one at y, each on its own side. (4) In Theorem 4 of CONSEQUENCES.md, 'kappa any number >= 0' holds only for sectors without a constant block; (x,x) needs kappa > 0.


**Verdict.** The four statements (a)-(d) survive. No false final statement was found. Four steps of the proof are not written down or rest on an unread citation; each is filled below. The same argument, done with general states in place of the straight line, also **closes the item listed as open**: V_infinity(R e_1)/R has a limit. All of this rests on THEOREM.md and Theorem 4 of CONSEQUENCES.md, which I used and did not re-referee.

Notation: V_inf(x,y) = bottom of the spectrum of H_inf in the sector with charge F at x and F-bar at y. rate(f) = -lim (1/t) log <f, e^{-tH_inf} f>.

## 1. Attack list

| Point attacked | Outcome | Grade |
|---|---|---|
| Limit defining V_W exists | Not argued in the text. True: G_R(t) = integral of e^{-tE} dmu_R(E), mu_R a probability measure, so the limit is the bottom of the support of mu_R | PROVED (add the line) |
| Normalisation, G_R(0) = 1 | Holds only with the 1/N and the sum over both indices: sum_ij abs(W_ij)^2 = N | PROVED |
| (a) floor in infinite volume | Theorem 4(d) with charges, c >= C_F R. No box limit is even needed | PROVED given Thm 4 |
| (a) ceiling | W is one block (label F on R links), so it lies in the core. omega(grad W-bar . grad W)/N = C_F R exactly; Jensen on mu_R | PROVED given Thm 4 |
| Exchange t -> infinity, box -> infinity | Never happens. The boxes go first at fixed t; every inequality is for fixed t; then t -> infinity | no gap |
| Site planes | No positivity of characters needed: no face crosses the plane. See 2 | PROVED |
| Link-cutting planes | Need positive type of heat kernel and of exp(c Re tr U), c > 0, and gauge fixing of the cut links | PROVED, see 2 |
| Colour contraction | Right one: the reflected form is a sum of squares over the pair of indices at the plane | PROVED, see 2 |
| "p, q of equal parity" gives every integer R | Yes. p = R-1, q = R+1: site plane for R odd, link plane for R even. R = 1 uses p = 0, G_0 = 1 | PROVED |
| Sign | G_mid^2 <= G_p G_q gives 2V_mid >= V_p + V_q: concave | correct |
| "In a symmetric box ... G_{(p+q)/2}" | **Missing hypothesis.** The p- and q-lines are centred on the plane, the middle line is off centre by (q-p)/4. In a finite box these are three different positions; one function of R appears only after translation invariance of omega (Theorem 4(b)) | GAP, filled |
| V/R non-increasing | Uses V_W(0) = 0, true since W_0 = 1. Non-negativity is needed only for the limit | PROVED |
| (d) | gap >= 4 s C_F and sigma <= C_F. Correct, and strict, see 3 | PROVED |
| d = 2, N = 2 | Nothing special; lambda_c(d=2) = (N^2-1)/(2N(N+2)). F = F-bar for SU(2) is harmless | PROVED |
| lambda = lambda_c | Rightly excluded: s = 0, and Theorem 4 is not available | - |
| Citation of Theorem 23(b), Lemma 57 | Could not be compared: no saved text of that paper is on this machine | NOT CHECKED; the proof below makes it unnecessary |

The gap in the finite box is real, not pedantic. In the Z_2 box of 4 x 1 squares at lambda = 2, lines starting at the left edge have V = 0.5310, 0.9389, 1.3225, 1.7714: the last step 0.4489 is larger than the one before, 0.3836. So V is *not* concave there. Only the centred statement holds.

## 2. Reflection lemma, self-contained
**Lemma R.** Lambda = a finite box symmetric under the reflection T in a site plane or a plane that cuts links in half; any lambda > 0, N >= 2, d >= 2. Let x lie on the left or on the plane and y on the right or on the plane. Let f be covariant for F at x and F-bar at y, with finitely many blocks. There are covariant g_A, for the pair (x,Tx), and g_B, for the pair (Ty,y), with finitely many blocks and *not depending on the box*, such that for all t >= 0

  <f, e^{-tL} f>^2 <= <g_A, e^{-tL} g_A> <g_B, e^{-tL} g_B>.

For f = a straight line across the plane, g_A and g_B are the lines from x to Tx and from Ty to y (up to a constant).

*Proof, site plane.* By the Trotter formula the left side is a limit of averages over link variables on time slices. The weight is a product of heat kernels, one link at a time, and of exp(c Re tr U_f), c > 0. No face crosses the plane. So the weight is (left)(T left)(plane), all factors positive.
f is a polynomial in matrix entries, so f_ij = sum_k A_ik conj(T B_jk), where A, B use links on the left and in the plane. Averaging over gauge changes g at the plane sites replaces k by (k,g) and changes nothing on the left side. Put a_kk' = sum_i conj(A_ik(0)) A_ik'(t), and b_kk' in the same way. The integrand sum_ij conj(f_ij(0)) f_ij(t) equals **sum_kk' a_kk' conj(T b_kk')**. For fixed plane links the left and right integrals factorise. Cauchy-Schwarz gives the product of the (a, Ta) and (b, Tb) averages. The first is the correlation of (g_A)_ij = sum_k A_ik conj(T A_jk), which the average over g makes gauge covariant.
For the line, k is the colour index at the plane. A = the left half-line, a_kk' = sum_i conj(A_ik(0)) A_ik'(t) is an N x N matrix, and the form is sum_kk' abs(a_kk')^2 >= 0. Any other contraction of the two colour indices would not be this square.

*Cutting plane.* Put back the time links (this only averages over gauge changes of each slice). The cut links are disjoint, so a gauge change sets them all to 1. A cut link then enters the weight only through
- heat kernel K(V_R V_L^{-1}) = sum_r d_r e^{-dt C_r} tr r(V_R) r(V_L)^dagger;
- faces: exp(c Re tr(L R^dagger)), whose power series has positive coefficients.

Both are sums, with positive coefficients, of (left function) conj(T same function). This is where lambda > 0 is used. At cut links 1, f is again sum_k A_ik conj(T B_jk); average over the common gauge change of the two ends of each cut link; g_A extends back to general cut links by covariance. The rest is as before. With 2l and 2m odd, the shortest half-line, l = 1/2, has no link and leaves only the time line. QED

*Infinite volume (lambda < lambda_c).* f, g_A, g_B are fixed local functions, so Theorem 4(c) with charges passes the inequality to H_inf.

## 3. Final statements
0 < lambda < lambda_c, s = sqrt(1 - lambda/lambda_c), graded PROVED given THEOREM.md and Theorem 4.

**C1 (Wilson lines).** (a)-(d) of STRING_TENSION.md as stated. In addition V_W(R+1) - V_W(R) decreases to sigma, so V_W is strictly increasing and **sigma <= V_W(R)/R for every R**: each finite R gives a ceiling.

**C2 (closes the open item).** For x on the left, y on the right (or on the plane) of a mirror T:

  **2 V_inf(x,y) >= V_inf(x,Tx) + V_inf(Ty,y).**

*Proof.* Finite-block functions are dense, so V_inf(x,y) is the infimum of rate(f) over them. Lemma R gives 2 rate(f) >= rate(g_A) + rate(g_B) >= the right side. QED
Consequences:
- V_inf(R e_1) is concave in R, with value 0 at R = 0. Hence **sigma_inf = lim V_inf(R e_1)/R exists**, with s C_F <= sigma_inf <= sigma <= C_F.
- V_inf(a e_1 + b) >= V_inf(a e_1) for every b perpendicular to e_1.
- The same for any charge R_x and its conjugate. For Lambda^k put C_k for C_F.

**C3 (strict ceiling).** sigma < C_F, so m_inf/sigma > 4s.
*Proof.* sigma <= V_W(1) <= C_F. If V_W(1) = C_F, the measure mu_1 has its mean at the bottom of its support, so W_1 is an eigenvector. Then grad T_inf . grad W_1 = 0, that is X_e^a T_inf = 0 for that link and all a (omega has full support: density bound in the proof of Theorem 5(c)). By symmetry this holds at every link, so T_inf has no nonconstant block, and the vacuum equation (3) gives lambda S_X = 0 on a face block. False. QED

**C4 (area law, order of limits).** G_R(t) <= e^{-sigma R t} for all R and t, and (1/(Rt)) (-log G_R(t)) -> sigma when R and t both go to infinity, in any order or together.
*Proof.* F = -log G_R(t) is concave in t (spectral formula) and in R (Lemma R). It is 0 at t = 0 and at R = 0. So F/(Rt) is non-increasing in each variable; its limit is its infimum, sigma. QED

**C5 (every lambda > 0, weaker).** Take cubes with periodic sides, all sides even. Along a suitable sequence of sizes the correlations of all W_R converge, and the resulting V_W is concave with a limit sigma in [0, C_F]. No positivity of sigma and no uniqueness is claimed. *Proof.* Lemma R holds on the torus (two mirrors) for lines up to half the side. The measures mu_R live on [0, infinity) and have mean C_F R, so they are tight; choose a diagonal sequence. QED

**Open.** (i) sigma = sigma_inf, i.e. whether the straight line sees the bottom of the sector. For U(1) in a *finite* full box it does: in the flux basis H has off-diagonal entries <= 0, so the sector's ground state and W psi both have positive coefficients. The step to infinite volume is not done. (ii) lim V_inf/D along directions off the axes.

## 4. Numerical test
Scripts reflection_test.py, reflection_test_2.py. Exact diagonalisation, no truncation, open boxes in the plane (d = 2), finite gauge groups Z_2, Z_3, the quaternion group Q_8 and the binary tetrahedral group 2T; the last two use their 2 x 2 matrices in SU(2), so colour is really tested. lambda from 0.1 to 2.
**Kill condition, fixed before the run:** a violation of Lemma R at t = 0.05 ... 30 or of C2 beyond rounding; or mean energy of W different from C_F R.

| Group, squares, mirror | lambda | least 2F - F - F | least 2V - V - V |
|---|---|---|---|
| Z_2, 4x2, site | 0.5 / 2 | 8.8e-10 / 1.6e-6 | 1.1e-3 / 9.5e-4 |
| Z_2, 3x2, link | 0.5 / 2 | 3.9e-8 / 9.8e-6 | 3.1e-3 / 5.2e-3 |
| Z_3, 4x1, site | 0.5 / 2 | 2.1e-11 / 5.9e-7 | 2.5e-5 / 7.0e-3 |
| Q_8, 2x1, site | 0.5 / 2 | 5.7e-7 / 4.0e-5 | 2.4e-3 / 2.2e-2 |
| Q_8, 3x1, link | 1 | 1.3e-6 | 1.7e-2 |
| 2T, 2x1, site | 1 | 2.4e-6 | 1.0e-2 |

(Pairs that are their own mirror image, where the value is 0, are left out.) No violation; at lambda = 0.1 the smallest values are rounding, about -4e-15. In all cases the line saw the sector bottom: V_W = V. CHECKED on finite groups, not on SU(N).

*What went wrong in the test.*
- The mean-energy clause fired (errors up to 2.5). It was a wrong clause: a finite group has no product rule for its electric term, so the mean is C_F R only for a continuous group. It is not evidence against (a), and (a)'s ceiling is therefore untested here, only proved.
- The control with a repulsive potential, where the link-plane proof breaks, did *not* violate the inequality. So this control has no teeth. The control that does fail is the off-centre line of section 1.

## 5. Changes needed in STRING_TENSION.md
1. Say why the limit defining V_W exists.
2. In (b), replace "the space-time path measure ... (Theorem 23(b) and Lemma 57 ...)" by Lemma R, or at least add: the lines are perpendicular to the plane; the middle line is off centre; the inequality becomes a statement on one function V_W(R) only through translation invariance of omega.
3. In (c), "vanishes at 0": say W_0 = 1.
4. In Limits, "so is the limit of V_inf/D": now closed along the axes by C2. Same for the last "Open" of CONSEQUENCES.md section 5 and the LEDGER line.
5. (a), "carries both": the floor needs only Theorem 4(d), the ceiling only Theorem 4(c) for symmetry on the core.
