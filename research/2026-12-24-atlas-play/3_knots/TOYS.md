# TOYS, land 3: knots and the one ladder
Object throughout: t(k+1) = T_k t(k) - t(k-1), with T allowed to change from step to step. Step matrix M(T) = [[T,-1],[1,0]].
Marks: EXACT, COMPUTED, GUESS, KNOWN. Nothing here is claimed as new.

## 1. At the merge, size dies but the angle stays, and the angle reads the wobble
**Object.** The ladder held at T = 2, where the rails merge, with a small wobble: T_k = 2 + e f_k.
**Move.** Read two numbers together: stretch per step (mean log of the rung ratio) and turn per step (pi times the share of sign flips). Angle = arctan(turn / stretch).
**Map.** Rung ratio r_k = t(k+1)/t(k) obeys r -> T - 1/r. Let H be the roughness of the running ledger S = f_1 + ... + f_k (S grows like k^H). Then

    stretch + i turn = C e^(1/(1+H)) exp(i angle),   angle = 90 degrees / (1 + H)

**Derivation (EXACT for the small-e limit, for a self-similar wobble with f and -f equally likely; written as a derivation, not a full proof).**
Stretching lengths by L turns e into e L^(1+H), so the complex rate is homogeneous in e of degree p = 1/(1+H). For e in the upper half plane the ladder never flips, so the rate is analytic there; analytic and homogeneous means a pure power e^p. At imaginary e the f, -f symmetry makes the rate real. Turning e from imaginary back to real turns the rate by 90p degrees.
**Numbers (COMPUTED, prediction written first).**

| wobble | angle run | predicted |
|---|---|---|
| ledger roughness H = 0.10 | 81.67 +- 0.02 (e=0.01) | 81.82 |
| H = 0.25 | 71.89 +- 0.03 (e=0.01) | 72.00 |
| H = 0.50, independent kicks | 59.99 +- 0.02 | 60 |
| H = 0.60 | 56.27 +- 0.04 | 56.25 |
| H = 0.75 | 51.49 +- 0.03 | 51.43 |
| H = 0.90 | 47.59 +- 0.04; at smaller e 47.82 +- 0.06 | 47.37 |
| H = 0.97 | 45.86 +- 0.06 | 45.69 |
| heavy kicks, index 1 (H = 1) | 44.94 +- 0.04 | 45 |
| heavy kicks, index 1/2 (H = 2) | 30.03 +- 0.03 | 30 |

For independent kicks, e from 0.1 to 0.001 moves the stretch from 0.0626 to 0.0029 and the angle not at all (59.90, 60.01, 59.94).
Same parts, tossed as (2-e, 2+e) pairs instead of singly: the ledger stays bounded (H = 0) and the angle goes 79.5, 88.0 at e = 0.5, 0.1, heading to 90. The order kept in the ledger, not the parts, sets the angle.
**Cards from other lands acting on it.** B90 (clock exponent), B97/B189 (log ratio as Smith rapidity), B35 (phase crosses what amplitude cannot).
**KNOWN pieces.** The 60 degree case is the band-edge law of a random chain (Airy; Halperin, Derrida-Gardner); H = 1 heavy kicks is the Lloyd model. Off the merge the Airy formula matched nine points, worst difference 0.07 degrees.
**GUESS.** The 60 degrees is the cube root in Airy's function. Airy's function belongs to the cusp x^3 = y^2, whose link is the trefoil. So the trefoil's own 60 degree turn and this one may be one cusp. No map built.
Scripts: k3_angle.c, k3_run.py, k4_rough.py, k6_antithetic.py.

## 2. One handed wobble glued to the unhanded merge
**Move.** Make the kicks lopsided: hand beta from -1 to +1, tail index a.
**Map (EXACT, same limit).** angle = [ 90a - arctan(beta tan(90a deg)) ] / (1 + a) degrees. The size of the rate is even in beta. Only the angle keeps the hand.
**Numbers (COMPUTED).** a = 1.5: beta +1, +0.5, -1 gave 72.04, 64.69, 35.99 against 72, 64.63, 36. a = 0.5: beta +1, +0.5, -0.5, -1 gave 0, 12.29, 47.74, 59.99 against 0, 12.29, 47.71, 60. Sizes at a = 1.5: 0.01470 and 0.01469 for the two opposite hands.
The average of the first and last angle (36 and 72, or 0 and 60) is exactly the unhanded angle (54, 30).
Script: k3_angle.c, k3_run.py.

## 3. Two raw differences, two rulers: T - 2 is the books, T - 3 is the hand
**Ruler T - 2 (EXACT, checked to 3e-14).** On any ladder whose ratios close up,

    sum(T_k - 2) = sum over edges that keep sign of E-/|t t'|  -  sum over edges that flip of E+/|t t'|

with E- = (|t|-|t'|)^2 and E+ = (|t|+|t'|)^2, the two books of B189. A flip swaps the book: the sign-twisted edge of B187. In Smith coordinates an unflipped edge pays 4 G^2/(1-G^2).
Consequence: a ladder that never flips has mean T at least 2, equal only if T is 2 all along. (KNOWN shape: Hopf's theorem.)
For a small periodic wobble the merge moves from T = 2 to mean T = 2 + Var(running ledger). COMPUTED: ratio 0.9995 to 1.0000 for periods 2 to 64. Below that wall it turns at speed sqrt(2 + Var - mean T).
**Ruler T - 3 (KNOWN parts: Rademacher, Conway-Coxeter, Ghys; joined here).** For whole-number T,

    sum(T_k - 3) = Psi - 6 (flips per period)

Psi is the hand of the product, computed separately from Dedekind sums; it is 0 on turning ladders. COMPUTED: 1396 random ladders, 0 failures. By Ghys, Psi is the linking number of that loop with the trefoil. So **T = 3, the figure-eight, is the ladder with zero hand**, as its mirror symmetry asks, and each trefoil step costs -2.
**What it separates.** Trace 34 has 19 classes. The Catalan block [[17,24],[12,17]] has hand 0. The T = 6 ladder at its second rung also has trace 34 and has hand 6. Same number, different loop. The paper's K22 to K24 share the trace; this says they do not share the hand.
**Mirror.** The mirror of the one-step ladder T is the longer ladder 3,2,...,2 with T-3 twos: same trace, opposite hand (checked T = 4 to 12). Running backwards keeps the hand; only the mirror flips it.
Scripts: k1_two_rulers.py, k2_wobble.py.

## 4. Trefoil steps and figure-eight steps tossed by a coin
**Alternating.** 1 x 3 - 2 = 1: a trefoil step glued to a figure-eight step is a trefoil again (EXACT).
**Coin toss.** The mix stretches 0.274 per step, yet flips exactly 1/6 of the time.
**Map.** M(1) = U, M(3) = USUSU with S^2 = U^3 = 1. Peel: when a letter cancels, its neighbours merge. Peeling repeats without end and gives an exact recursion. COMPUTED: flips = 1/6 to about 80 digits; direct run 0.1666646 +- 0.0000024. Letters left per step = (sqrt 13 - 1)/4 (recognised, not proved). Away from a fair coin the flip rate satisfies a cubic (p = 1/3, 2/3, 1/4, 3/4). So at the fair coin the hand averages zero and I have no symmetry that says why.
**Replace the 3 by any whole number 4 or more (EXACT).** Flips = p q^2/(1 - q^3), q = chance of a trefoil step: 1/7 at a fair coin, and it does not depend on how strong the stretching step is. Run: T = 7 gave 0.142856.
Scripts: k5_trefoil_fig8.py, k7_sixth.c, k8_peel_exact.py, k9_closed_forms.py.

## 5. The polygon road: trefoil, merge, figure-eight
Whole-number ladders that close with exactly one half turn are triangulated n-gons (KNOWN, Conway-Coxeter; B138-style counting). Mean T = 3 - 6/n: the triangle is the trefoil (1), the hexagon sits at the merge (2), and the endless polygon is the figure-eight (3). COMPUTED to n = 5000: largest rung about 10^5, then it comes back to exactly -1, and sum(3 - T) = 6 every time.
Script: k1_two_rulers.py part E.

What it makes me see: per step everything can fade as the system grows, but the 6 per half turn (a count) and the angle at the merge (set by how the running ledger grows, not by e or by length) do not move. They stay because one is a whole number and the other is an exponent, and neither has a size to lose.
