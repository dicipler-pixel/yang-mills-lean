# GLUE, r2_count. 24 December 2026. AI-assisted (Claude)

## 1. Leaving the disk is the first triangle that holds the centre (walls 1 + rulers 2)
**Map.** Level j -> a mark on a circle at the angle Im eps_j. Choice of log branch at 2 pi -> the cut. Moving the branch past a level -> flipping its gauge. Best gauge D -> fewest pairs of levels more than half a turn apart, over all branches (proved in CHECK A).
**EXACT.** In a whole-cell block levels come in pairs eps, -eps, so the marks are mirror symmetric.
- All levels inside the rim: all marks in the right half circle, no odd triangle, N = D = 0.
- A pair at +-a past the rim, and some level nearer to 0 than pi - a: those three hold the centre. N > 0.
**COMPUTED, raw 45-digit levels, 14 cells, filter 1e-9, v=.5, w=1.**
| m | gamma | past the rim | N | D |
|---|---|---|---|---|
| 0.4 | 0.1690 | 0 | 0 | 0 |
| 0.4 | 0.1693 | 2 | 8 | 1 |
| 0.4 | 0.2718 | 4 | 36 | 8 |
| 0 | 0.4740 | 0 | 0 | 0 |
| 0 | 0.4745 | 14 of 14 | 0 | 0 |

**Backwards.** No odd triangle does not mean inside. With no mass every level crosses together, the marks sit at two points only, and the count sees nothing. So the massive exit is a disagreement between levels; the massless exit is an agreement that moves. The filter-dependence of the first is that disagreement.

## 2. Which readings along the ladder agree, and what is left over
- m = 0: every level at one end reads the same angle. Leftover zero. One exit, no filter needed.
- m not 0: level j reads omega + j Delta. The spacing still agrees everywhere; the angle does not. Leftover = j Im Delta, and the exit is where the last kept level's leftover reaches a quarter turn. That is the closed constant 3.930162.
- In k/3 the leftover is sum(C_x - D)/3D, an average of disagreements. In the ladder the exit is set by the WORST disagreement. Same question, different rule: average against extreme.

## 3. The ladder is a kept-over-dropped walk (walls 1 + 7_shapes toy 2)
**Map.** Band projector P(z), z allowed off the unit circle. Walk an ordered product of P round a loop, kept over dropped (= backward over forward).
- Loop a, the unit circle: turn A. Loop b, a tube round the two points where E = 0: turn B.
- eps_j = i pi + lam b1 + B/2, with lam a1 + A/2 = 2 pi i j, and a1, b1 the integrals of dz/(zE) on the loops (sheet integers aside).
**COMPUTED.** Polygon products against the integrals, four masses: error 1.3e-4, 3.2e-5, 7.9e-6 at 500, 1000, 2000 corners (tube, first mass). It falls as 1/corners squared.
**Reading.** omega is what the two turns leave once the spacing is taken out. The level spacing is the clock (integral of 1/E); the shared phase is geometry (the projector's turn). No eigenvalue solve is needed.

## 4. What stays put, sorted by reason
| what stays | reason |
|---|---|
| ladder spacing Delta, omega, quarter step | GEOMETRY OF TWO POINTS: ratios of loop integrals. The block is past its correlation length and drops out |
| product of the ladder = M/r | same, read at k = 0 and pi |
| 3N - kD = 6 in the new family | A LOCAL DEFECT: one spot in the ring of heaps is wrong, however long the ring |
| N/D at k/3 under copying | COUNTING: every star agrees, N as q^3, D as q^2 |
| 3.930162 | FIRST-ORDER LEAN of the spacing, meeting a depth that grows |
| an odd number of sign changes | A WHOLE NUMBER; it is why the proof of the cut works |

**Are they the same reason?** No. Delta and k/3 only look alike. k/3 grows with k and holds by agreement of readings. Delta holds because the far end is not heard. The defect 6 is nearest to Delta in spirit: both are local spots that do not feel the length. I built no map between those two.
The one real joint is part 1: the rim and the centre-holding triangle.

## Not done
Backward from a chosen polygon to a mass M that gives it. Second hopping. Four_memory's word twins against the heaps.
