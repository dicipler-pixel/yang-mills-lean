# GLUE.md, round two, folder r2_open (24 Dec 2026). AI-assisted (Claude).
Scripts: g1_helper.py, g2_price_curve.py, g3_followups.py (outputs *.out beside them). Also b1, b2, m1, l1 for the parts that are rebuilds.

## 1. The map: four toys are one row
The object is the 5_balls row of faces (q lines out per node, unit edges), at frequency k.
- **To 4_memory (EXACT, checked).** With A, B the right- and left-going amplitudes times sqrt(Z), one node is the boost B(s ln q) and one edge is the seam diag(e^{ik}, e^{-ik}). So the row is the 4_memory chain with step offset t = ln q (Smith Gamma = tanh(t/2) = (q-1)/(q+1)), every seam angle fixed at 2k, and the hidden signs = the face signs. Clamped ends: the solution keeps the form (A, -conj A), so the condition is Im(v0 + v1) = 0. One turned-over face: chain root 0.3313289922, Jacobi row 0.3313289922.
- **To 1_light (EXACT).** The cell is B(t) R(2k), which is 1_light's like-face cell with phi = k and g = Gamma. Their pass rule sin^2 phi > g^2 is the 5_balls band k > arcsin Gamma. So:
  - 5_balls's kept share (2/pi) arcsin Gamma and 1_light's (and B95's) bright share 1 - (2/pi) arcsin g are complements, one number.
  - The endless tree row passes 1 - Gamma = 2/(q+1) on colour average (1_light's proof above, read with g = Gamma).
  - Alternating faces move the dark band to the quarter turn in both lands.
- **To 2_walls (EXACT).** Eliminating the edges gives bonds v = 1/(q+1) (valley), w = q/(q+1) (hill) and a = sqrt(q)/(q+1) (sign kept), with v + w = 1, w - v = Gamma, a = sqrt(v w) and ln(w/v) = ln q = t. So the alternating row is the 2_walls v, w chain. Its offset per cell is one face's offset. Its gap around the quarter turn has half-width pi/2 - arccos Gamma = arcsin Gamma = the wall (0.729728 both ways). A slip in it holds a swing exactly at k = pi/2 (|lambda| 6e-16 to 2e-15 at 41, 81, 161 faces). The wall of one land is the gap of the other.

## 2. The helper on the tree row (the asked gluing)
**Helper.** It keeps one number, the pivot d_n = cos k0 - a_{n-1}^2/d_{n-1}. That is the running ratio of the row at level k0 (B97's ratio, 4_memory's predictive state, 3_knots's rung ratio). Nature proposes a random sign. The helper may flip it. By Sylvester's law, the slowest swing stays at or above k0 exactly when every pivot stays positive (EXACT). The rule: accept nature's sign unless the new pivot falls below the least pivot from which some future stays safe (thresholds by value iteration; all lower than the constant-continuation root). Every helped row was checked by eigenvalue: all held.

**Price, flips per step, N = 3000 to 4000, COMPUTED:**

| level held / wall | p = 0.5 | p = 0.8 | p = 0.95 |
|---|---|---|---|
| 0.05 | 0.110 | 0.0025 | 0.0000 |
| 0.20 | 0.210 | 0.035 | 0.0027 |
| 0.30 | 0.255 | 0.058 | 0.0042 |
| 0.40 | 0.323 | 0.076 | 0.0074 |
| 0.45 | 0.391 | 0.116 | 0.0126 |
| 0.46 and up, the wall itself | 0.50 | 0.20 | 0.05 |

- The price per step does not fall as the row grows: 0.507, 0.491, 0.4998, 0.4994 at 250, 1000, 4000 and 16000 faces.
- The jump sits at 0.4540 wall, the level of one turned-over face (0.3313). Above it no hill can be let through. The row may have one valley and nothing else, and the kept number buys nothing: a counter that goes down until ups lead by 10 and then goes up for good holds the wall (to 1/N^2) at min(p, 1-p) both ways (0.0529, 0.4997, 0.0529 forward; 0.0524, 0.5046, 0.0497 backward).
- **Answer: yes, the wall can be held against random signs at any length. The price is min(p, 1-p) flips per step, and it needs no real kept number, only a counter.** Below 0.454 wall the kept real number pays. Holding a fifth of the wall at p = 0.5 costs 0.21 instead of 0.5. A plain counter ("a down only after m ups") does the same jobs at 10 to 50 percent more: 0.251 for 0.263 wall, 0.166 for 0.058 wall.
- Not proven: that the lazy rule is the least price below 0.454 wall.

## 3. Backwards
- **Read from the far end.** Holding the ends makes the spectrum symmetric under the mirror (EXACT), so the least price is the same both ways. But the lazy pivot helper at p = 0.95 paid 0.94 backward against 0.05 forward. It accepts the first harmless valley, and that commits it to climbing against nature. Failed this way. Repaired with the counter: 0.0497 backward.
- **The opposite goal.** A breaker with the same kept number pulls the slowest swing under k0 with a fixed total number of flips, whatever the length: 1 flip for half the wall, 2 for a fifth, 3 for a tenth, 6 for a hundredth. Each further turned-over face divides the level by a number tending to sqrt q (2.4071 down to 2.2363). Holding costs a rate; breaking costs a count.
- **4_memory's goal on this row** (open the door at k0 below the wall, greedy one step, kept ratio gamma = beta/alpha). After 2000 faces, ln(1/T) is 0.40, 0.087 and 1.05 at 0.3, 0.5 and 1.2 wall, flat, at price about 0.5 whatever p is. At 0.9 wall it fails (1397, about the same as no helper at 1540) although the pattern +- passes there (|trace| < 2). A one-step plan cannot see a two-step door. Pushing the door shut is cheap (0.0006 to 0.05 at p = 0.95). The same helper machinery serves both goals with opposite prices.

## 4. What stays put, sorted by reason
1. **One transfer trace, a band edge.** The wall arcsin Gamma, 1_light's 1 - g, the kept share (2/pi) arcsin Gamma, B95's long-cycle share, and the alternating row's gap of half-width arcsin Gamma all come from the same reason: every cell is the same B(t) R(2k), and a fixed share of colours turns instead of growing. **These are one reason seen four times (EXACT maps above).**
2. **A symmetry that makes an exact twin.** 4_memory's nested twins (a diagonal gauge commuting with every seam), the quarter-turn twin (the Jacobi chain has zero diagonal, so it is bipartite), and the zero mode at the quarter turn in a slipped alternating row. They stay because they are equalities, not sizes.
3. **A convergent cost.** The still part (tree resistance 1/(q-1)), 1_light's finite atom ledger (each wall costs about 1/n^2), and the lateness floor L^2/(8(N-1)). Each new piece costs less than the last.
4. **A stationary controller.** 4_memory's T = 0.80 and the tree helper's price per step. These stay because the kept number has a steady law. That is the same reason in both, and different from 1 to 3.
5. **Depth law times extreme value.** The random-sign exponent ln q/(2 ln(p/(1-p))) is sqrt q per unit of hill depth composed with the Gumbel growth of the deepest drop.

**Look-alikes.**
- 4_memory's 0.80 and the helper prices are values at one setting, not constants of the geometry.
- The clocks' (d/pi) artanh kappa really is the offset 2 artanh of B153, through the same Cayley map, in a different system.
- The 0.564009 of the half-endless stack and 1_light's lossy 0.5640 are one number by two roads.
- The 2 ln 2 per bit is only the large-step limit.

What it makes me see: a wall that stays as the row grows is held by a count (no hill, at most one valley), not by memory. Memory only buys a discount on the levels a single defect already spoils. Holding costs a share of every step; breaking costs a handful of flips in all.
