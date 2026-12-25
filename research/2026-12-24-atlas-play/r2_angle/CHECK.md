# CHECK, r2_angle: knots toys 1 to 4, light toys 2 and 3
24 December 2026. AI-assisted (Claude). The makers' scripts were not opened; all numbers below are from my own scripts (a1 to a8). I did read the makers' printed outputs k3, k4, k8, k9 before writing mine.

## Verdicts, one line each
| claim | ruling |
|---|---|
| knots 1: angle = 90/(1+H) at the merge | HOLDS, REWORDED. Now proved in full for independent kicks of any tail index. With memory: proof given up to one standard limit step. H alone is not enough: the ledger must look the same at every scale, not only at some |
| knots 1: "e does not move the angle" | BROKEN THIS WAY for a row that repeats only at steps of 4 in length: angle swings 50.6 to 74.8, only its mean is 60 |
| knots 1: the 0.45 degree miss at H = 0.9 | NOT REPRODUCED. My runs land within 0.7 error bar at the same e |
| knots 2: lopsided kicks, [90a - arctan(beta tan 90a)]/(1+a) | HOLDS, proof finished, and the size now has a closed form too. Leave out a = 1 with beta not 0 (a logarithm comes in) |
| knots 3: ruler T - 2 | HOLDS |
| knots 3: merge moves to 2 + Var(ledger) | HOLDS, REWORDED: e must be small against the length of the period |
| knots 3: ruler T - 3, 19 classes at trace 34, Catalan hand 0 | HOLDS |
| knots 3: "T = 3 is the ladder with zero hand" | HOLDS, REWORDED: the only constant ladder that stretches with zero hand. (2,4) and (2,2,5) have zero hand too |
| knots 4: flips exactly 1/6 at the fair coin | HOLDS, NOW PROVED |
| knots 4: letters left (sqrt 13 - 1)/4 | HOLDS, NOW PROVED |
| knots 4: T of 4 or more, p q^2/(1 - q^3) | HOLDS |
| knots 4: sqrt 13 is tied to x^2 = 3x + 1 | no support found. It stays a guess |
| light 2: ledger blind to order, sign, direction | HOLDS, and also for layers of unequal whole-number thickness |
| light 2: out and back, T(0) = 1, half width 2g z^-n | HOLDS |
| light 3: ledger 2 ln(2 cosh(pi/2)/pi), needle T M^2 | HOLDS. The 102 real ladders were not rechecked |

## A. The fair coin: proof of 1/6 and (sqrt 13 - 1)/4. EXACT (a1)
p = chance of a trefoil step (T = 1), 1 - p = chance of a figure-eight step (T = 3).

**Letters.** M(1) = U, M(3) = USUSU, S^2 = U^3 = 1 up to sign. Between two figure-eight steps, k trefoil steps join up with the end letters. The row becomes blocks S U S U^m with m = k + 2 mod 3. Chances: m = 2, 0, 1 in the proportions 1 : p : p^2. Every other letter is a plain U.
So there are two interleaved rows of independent letters, row E (always U at the start) and row M.

**The peel.** Where a letter of E is U^0, the S on each side cancel and the neighbours in M merge. Then the zeros of M do the same to E, and so on. Each stage leaves both rows independent.

**The map that makes it easy.** For a row with chances m0, m1, m2, take the reading M = m0 + m1 w + m2 w^2, w = a third of a turn. Put X = M/(1 - M), Y = E/(1 - E). Let e0 be the zero chance of E. One stage does

    X -> (1 - e0) X        Y + 1 -> (1 - e0)(Y + 1)        pairs per step -> (1 - e0) x pairs per step

Check: E loses its zeros, E' = (E - e0)/(1 - e0). M is summed over a run, M' = (1 - e0)M/(1 - e0 M). Put these in. The next stage is the same with the rows exchanged.

**So three things keep their ratio through the whole peel:** Im X, Im Y, and Re X + Re Y + 1. The count of pairs shrinks in step with them.

**Start values.** Im Y = sqrt3/6. Im X = -(sqrt3/6)(1 - p^2)/(1 - p + p^2). Hence

    Im X + Im Y = (sqrt3/6) p (2p - 1)/(1 - p + p^2),   zero only at p = 1/2 (for 0 < p < 1).

**The peel does not eat everything.** If the pairs went to nothing, Im Y, Im X and Re X + Re Y + 1 would too. A row E without zeros has Re Y between -1/2 and -1/3, and Im Y -> 0 forces -1/3. Then Re X -> -2/3, so M = X/(1 + X) -> -2. But |M| is at most 1. So a share of pairs stays, and the zero chances die out.

**End.** No zeros left: M = -1/2 + i(sqrt3/2)(m1 - m2), same for E. Im is a one-to-one function of (m1 - m2) there. So Im X + Im Y = 0 means m1 - m2 = -(e1 - e2): the two rows carry opposite hands. The mean hand is zero.
Ruler T - 3 then gives 6 x flips = mean of (3 - T) = 2p = 1. **Flips = 1/6.**

**Letters.** (Re X + Re Y + 1)/Im Y = 2/sqrt3 is kept. At the end this reads d^2 + (2/sqrt3) d - 3/4 = 0, so e1 - e2 = (sqrt13 - 2)/3. Pairs left over pairs at start = Im Y end / Im Y start = (sqrt13 - 1)/4. Start: one half pair per step, two letters in a pair. **Letters left = (sqrt13 - 1)/4.**

**No mirror symmetry was needed.** The hand is zero because of one balance, p = 2p^2. The sign of the hand is fixed before the first peel and never changes after it.
**Away from fair** the same three ratios give the maker's cubics: flips 0.067958, 0.101198, 0.227402, 0.255772 at p = 1/4, 1/3, 2/3, 3/4. Direct runs agree: 0.067937, 0.101177, 0.227397, 0.255777, each +- 0.00002. (The makers' p is the figure-eight chance.) Fair: 0.166624 +- 0.000025, which is 1.7 error bars low.

## B. The angle at the merge
**B1. Independent kicks, any tail index a and hand beta. EXACT in the small-e limit (a2 part A).**
Near the merge write r = 1 + z. Then z' = -z^2 + kicks, with E exp(is x ledger) = exp(-c s^a (1 - i beta t)) per step, t = tan(90a degrees), c = e^a in my units.
Let phi(s) = E exp(isz) in the steady state, s > 0. Balance gives phi'' = K s^(a-1) phi with K = -i c (1 - i beta t).
The solution that dies out is phi = F(K^(1/(1+a)) s), F(x) = sqrt(x) x BesselK_nu(2 nu x^(1/(2 nu))), nu = 1/(1+a).
At s = 0+, phi' = i (stretch) - (turn): the kink is the traffic through infinity, the rest is the mean of z. Hence

    turn - i stretch = [nu^(2 nu) Gamma(1-nu)/Gamma(1+nu)] K^nu

Its direction gives toy 1's 90a/(1+a) and toy 2's [90a - arctan(beta t)]/(1+a). Its length is new here.
Ten runs, no fitted number: all angles within 1.4 error bars, sizes within 1 percent. Example, a = 1.5: 0.014680 and 0.014673 for the two hands, exact 0.014681. The method is KNOWN for such equations (Kotani; Comtet, Texier, Tourigny; from memory, not looked up).

**B2. The step the maker left bare: why nothing flips once e leaves the real line. EXACT, for every row of real f, at any size of e.**
Take e = |e| exp(i psi), 0 < psi < 180. Let P be the half plane to the right of the line through r = 1 in the direction of e. The step at T = 2 sends 1/z to 1/z + 1, which keeps P inside P. The kick e f slides along the edge line. So r never leaves P and never reaches 0: no flip, and the rate is analytic in e. With f and -f equally likely it is real at psi = 90.
Checked: rate phase -(90 - psi)/(1+H) at psi = 90, 60, 30, 10 for normal, coin and Cauchy kicks, worst miss 0.27 degrees.

**B3. Kicks with memory.** On the imaginary axis the ladder only settles, never flips, and depends smoothly on the ledger. If the rescaled ledger tends to a self-similar one, the rate goes as e^(1/(1+H)) there, and B2 carries it to the real line as 90/(1+H). Two steps I name and do not write out: the limit may be taken inside the mean, and the real-line value is the limit from above. So: derivation, not a finished proof.
Exponents measured on the imaginary axis: 0.527 to 0.535 at H = 0.9 (need 0.526), 0.905 to 0.908 at H = 0.1 (need 0.909). H = 0.97 too noisy to use.

**B4. The old miss.** H = 0.9, e = 0.0001: 47.313 +- 0.082, 47.306 +- 0.131, 47.311 +- 0.167 at three lengths, need 47.368. With strong memory each copy has its own drift, so few copies give error bars that are too small. I saw it too: 8 pairs gave 47.590 +- 0.026 at e = 0.01, 512 pairs 47.315 +- 0.040. H = 0.10 at e = 0.01 really is 0.14 to 0.28 low: finite e.

**B5. Broken this way.** Rudin-Shapiro signs: no chance in them, ledger about sqrt(n), so H = 1/2. Over one full period of e (a factor 8) the angle runs from 50.63 to 74.77. Mean 60.11. COMPUTED.
**The better wording.** Phase against size is a slope law: angle = 90 degrees x local slope of ln(size) in ln(e), smoothed. (KNOWN in circuits as Bode's gain and phase.) The angle is still only when the slope is still.

## C. The two rulers (a5, a7)
T - 2: 300 random ladders, relative miss 1.3e-14. The proof is one line: T_k - 2 = t(k+1)/t(k) + t(k-1)/t(k) - 2, summed round a closed ratio.
T - 3: the hand read off the word in S and U, no Dedekind sums. 3258 ladders, 0 failures.
Trace 34: 19 classes, one with hand 0, RLLRRLLR, the Catalan block. T = 6 at its second rung has hand 6. Trace 123: 14 classes, 10 with hand 0.
Moved merge over Var: at e = 0.01, 1.0011, 0.9965, 0.9545 for periods 5, 16, 64. At e = 0.001, 0.9952 at period 64. Long periods need smaller e.

## D. Light (a5)
Ledger: M11, stripped of its square roots, is a polynomial in the colour with constant term 1 and no zero in the circle, because every face keeps |a| > |b|. So the mean of its log is 0 and only the face ledgers are left. EXACT. 40 random stacks: 4e-15. Unequal whole-number thicknesses: 1e-8, limited by the grid.
Shells: 0.936745389881398 both ways. Product formulas for cosh and cos give it. EXACT.
Needle: s = 0.5, 2, 7 at M = 4000: 4.229162, 10.093955, 225.9886 against 4.229163, 10.093958, 225.9904.
Out and back at n = 10: 1.00003 (g = 0.5), 1.60000 (g = 0.8) against 2g.
