# CHECK, r2_count. 24 December 2026. AI-assisted (Claude)
Makers' scripts were not opened. Read: both briefs, all eight TOYS.md and most of the NOTES.md (4_memory and 8_flow have short stretches unread), the cards named, matter-disk README, exit-line paper v4 sections 5 and 6. No web.

## Verdicts
| toy | claim | ruling |
|---|---|---|
| rulers 1 | N/D - k/3 = sum(C_x - D)/3D, parity rule at even k | HOLDS, EXACT |
| rulers 1 | S3 ruler change at k=4 | HOLDS, own exhaustive run: 3/2, 3/2, 7/5, 34/25, then 4/3 from cost 1 up |
| rulers 2 | odd = triangle holds the centre | HOLDS, EXACT |
| rulers 2 | GUESS: the best cut is always the best re-signing | **TRUE. Now PROVED (A below)**, also with weights |
| rulers 3 | 204/38 on 16 points | HOLDS. N=204, D=38 over all 32768 gauges, stars twelve 38 and four 39 |
| rulers 3 | 27/5 best on a circle at 16 | HOLDS, all circle patterns run |
| rulers 3 | two copies give 4/57 at k=32 | true but BEATEN: 1346/126, excess 1/63 (B below) |
| rulers 3 | 16/3 not reached | search only. The 49 degree classes were not rerun |
| rulers 4 | phase gauge 4/3, 2, 2.268, 2.412 for k=3..6; icosahedron | HOLDS (k=7 not rerun). REWORD: with flips the excess is zero only when k is not a power of two |
| walls 1 | leaning ladder | HOLDS. The formula was COMPUTED; now DERIVED (C below) |
| walls 1 | massive exits | HOLD: 0.271637, 0.169170, 0.122792. The record's 0.122722 is a double-precision error |
| walls 1 | constant 3.930 | HOLDS, closed form found: (pi/2) Delta/abs(d Delta/dm) = 3.930162 |
| walls 2 | product of the ladder = M/r | HOLDS, 30 points, 9e-31. That the ladder is ALL of the levels is still not proved |
| walls 3 | quarter step | HOLDS, one-line reason (D below). Raw levels only checked at m=0.2 |
| walls 4 | three memories | HOLDS, and the third is EXACT, not only COMPUTED (D) |

## A. On a circle the best cut is the best re-signing. EXACT
Setup. Marks u with weight w_u, no two opposite. A gauge is a sign t_u. Go round the circle twice and let t change sign after one turn. Let M be the running sum of w t, centred so that M(x + 2pi) = -M(x).
1. Each mark agrees with the marks within half a turn ahead and behind. So twice the score of t is Q = 2 sum_u w_u t_u M(u + pi) - sum w_u^2.
2. In one turn t has an odd number m of blocks of equal sign (a cut is m = 1). M goes straight up or down on each block, so it has m peaks e_j with |e_(j-1)| + |e_j| >= b_j, the weight of block j.
3. Flipping block j lowers Q only if the average of t_u M(u + pi) over that block is above b_j/2.
4. Suppose m >= 3 and every block flip lowers Q. Then M takes m values of alternating sign in one turn, one opposite each block, each larger than b_j/2 in size. M has only m peaks, so each value sits under its own peak, all peaks alternate, and b_j = |e_(j-1)| + |e_j|. Hence |e_s(j)| > (|e_(j-1)| + |e_j|)/2 with s a relabelling. Add over j: sum|e| > sum|e|. Impossible.
5. So some block can be flipped at no cost. That removes two sign changes. Repeat down to m = 1, a cut. QED
Checks: every pattern and gauge k = 3..13, no failure; step 5 itself for k <= 11, no failure; 1500 weighted patterns, no failure. `c2`, `c7`.
Use: D on a circle now costs k looks, not 2^(k-1).

## B. What that buys: signs come within 16/(k^2-16) of k/3. EXACT upper bound
Regular (2t+1)-gon, k = 8t marks. Heaps of 4, but heap 0 has 2 and the two heaps opposite it (t and t+1) have 3. For t >= 2:
- walking the cut round, the cost only rises inside heaps and returns, so D = 8t^2 - 2 = k^2/8 - 2;
- counting out-degrees, 3N - kD = 6 at every size.
So h <= k/3 + 16/(k^2 - 16). k = 16: 162/30. k = 32: 1346/126. k = 64: 10882/510.
At k = 32 every circle pattern was run (2^31 words): 1346/126 is the circle's best. At k=16 the off-circle witness (2/57) still beats it (1/15). k = 8 has a better pattern, 20/7. Heap searches at 256 and 512 missed the family: FLOP of the search. Prior art not searched; the older bound I recall is k/3 + O(1/k). `c3`, `c5`, `c6`.

## C. The ladder, derived. EXACT for explicit vectors, any complex M off the wall, 0 < v < w
This answers the paper's "open step" for these vectors. Please have it read by someone else before it is used.
Write z = e^{ik}, h = [[M, v+w/z],[v+wz, -M]], h^2 = E^2, D = z d/dz. The cut operator T has T r = lam r, that is h Dr + (Dh)r/2 + hr/2 = lam r.
1. Multiply by h and put r = (zE)^(-1/2) y, n = h/E. Then Dy = -(1/2) n(Dn) y + (lam/E) n y. The first term is parallel transport of the band projector. The second commutes with it.
2. So the two solutions are (z(v+wz))^(-1/2) E^(-1) e^{W} (v+wz, E-M) and the same with E -> -E, W -> -W, where dW = [lam/z - Mw/(2(v+wz))] dz/E.
3. E = 0 at z1 (inside) and z2 = 1/z1. Regular at z1: take the difference, with W(z1) = 0. Regular at z = 0: e^{2W(0)} = -1. This sets lam: equal spacing.
4. n r - Gamma r must live outside. It is regular at z2 only if (1+Gamma)/(1-Gamma) = -e^{2W(z2)}. The left side is e^eps.
5. W is linear in lam, so eps_j = j Delta + omega, with Delta = 2 pi i U(z1 to z2)/U(z1 to 0), dU = dz/(zE), and omega = +- pi i U(z1 to z0)/U(z1 to 0), z0 = -v/w. The end cut through v moves z0 by half a period: (j+1/2) Delta - omega.
Checks: ten explicit vectors, leak outside the half chain 1e-27, C r - nu r at 1e-30, off the ladder by at most 1e-22. Loop integrals give five levels at each of four points to 1e-28, after choosing sheet integers by fit. Raw 50-digit blocks: 92 levels at 12 random masses, worst 1.1e-6 (block of 35 sites, narrow gap), best 2e-27. `w1`, `w3`, `w4`.
Step 5's omega follows from the third-kind integral in step 2 by the usual reciprocity of periods; I checked it by number, not line by line.
Still open: that no other level lies strictly between 0 and 1.

## D. The wall in two lines. EXACT given the ladder
- Just past the wall z1 and z2 are mirror images on the circle. So U(z1 to z2) = U0 - conj(U0), and U0/U2 has real part 1/2: Im(2pi/Delta) = -1/2. The same mirror gives omega/Delta real part 1/4. Computed: 0.6845401466 - 0.5i and 0.25 at gamma = 0.8.
- A loop round the end of the wall sends E(pi) to -E(pi), so the modulus k -> 1/k, and K/K' -> K/K' -+ i. That is the "never".
- Raw, m = 0.2, gamma = 0.8: 10 levels in the window at 10 cells and at 20 cells. Miss 0.84 then 0.001. At m = 0.1, 20 cells are too few (0.44).

## My own flops
First chain had the w bond joined the wrong way (miss about 3), fixed. First loop bookkeeping had the third-kind turn twice over, fixed. The raw exit at filter 1e-16 was not bracketed by the 32-site block, so it is not quoted as a check.
