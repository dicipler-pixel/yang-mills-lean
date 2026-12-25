# TOYS, lane c_piece_to_whole. 25 December 2026. AI-assisted (Claude). Nothing here is claimed as new; no web search was allowed, so prior art is from memory.

The move, taken from his own files: price-of-a-direction Lemma 2.1 (two directions overlap cos^2, are separated by sin^2), Prop. B.2 (PQP and QPQ share their nonzero spectrum), GapLaw.lean (tip held by its gap, free at a tie), cards B16, B77, B133, B144, B206. Do not measure the whole. Take a piece whose inside the resting state cancels exactly, measure the piece with its edges cut, read the whole.

## Toy 1. The criterion for chains (EXACT derivation; KNOWN as Knabe 1988)
Setup. Each step i has a dropped-projector P_i (kept = 1 - P_i). H = sum of P_i. Steps that do not touch commute. One resting state is killed by every P_i (the inside cancels). Tick = lowest nonzero level of H.
Derivation. Let h_k = sum of m consecutive P. On a ring: sum_k h_k^2 = m H + sum over pairs at distance d < m of (m - d) P_i P_j <= m H + (m - 1)(H^2 - H), because far pairs commute and are >= 0. If the cut piece has tick eps_m then h_k^2 >= eps_m h_k. So
  **H^2 >= [m/(m-1)] (eps_m - 1/m) H.  The piece of m steps must beat 1/m.**
Two steps (m = 2): eps_2 = 1 - c, c = cos of the angle between neighbouring dropped directions (his overlap, script part A: 0.826352, 0.5, 0.292893, 0.060307 at 80, 60, 45, 20 degrees). So **tick >= 1 - 2c: neighbouring dropped directions must stand more than 60 degrees apart, price sin^2 > 3/4.** That is the number on card B77 (where it is the kissing threshold). At c = 1/2 exactly the test gives 0: his tie.
Sharper number (KNOWN, Gosset and Mozgunov 2016, from memory): the piece of m steps must beat 6/((m+1)(m+2)). No valid number can go below pi^2/(2 m^2), because the plain ladder has exactly that and is gapless.
Script s1_piece_chain.py, output s1.out.

## Toy 2. The leaning ladder passes with nothing to spare; the plain ladder sits on the tie (EXACT + COMPUTED)
Source: the tree row of r2_open (bonds v = 1/(q+1), w = q/(q+1), a = sqrt(vw)), the leaning ladder of the matter disk, B95 (the swap block [[1,-1],[-1,1]]), B97/B189 (Smith step).
Map: step i drops the direction (e_i - q e_{i+1})/sqrt(1+q^2). Overlap of neighbours c = q/(1+q^2) = 1/(2 cosh t), t = ln q the step offset. H is a row with 1 on the diagonal and -c beside it, so the whole has tick exactly 1 - 2c = 1 - sech t.
| q | c | piece law 1 - 2c | whole, open L = 8, 32, 128, 512 | ring 512 |
|---|---|---|---|---|
| 1.0 | 0.50000 | 0 | 0.060307, 0.004528, 0.000297, 0.000019 | 0 then 0.000075 |
| 1.1 | 0.49774 | 0.004525 | 0.064559, 0.009032, 0.004820, 0.004544 | 0.004525 |
| 1.5 | 0.46154 | 0.076923 | 0.132591, 0.081103, 0.077197, 0.076940 | 0.076923 |
| 2.0 | 0.40000 | 0.200000 | 0.248246, 0.203622, 0.200237, 0.200015 | 0.200000 |
| 3.0 | 0.30000 | 0.400000 | 0.436184, 0.402717, 0.400178, 0.400011 | 0.400000 |
The two-step piece gives the exact tick of the whole at every lean. A piece of two already knows everything.
The tie, q = 1 (plain ladder, swaps, k/3 pieces, the free door): c = 1/2 exactly. Piece tick against what it must beat: ratio eps_m / (6/((m+1)(m+2))) = 1.000, 0.976, 0.938, 0.891, 0.860, 0.838, 0.827, 0.823 at m = 2, 3, 5, 10, 20, 50, 200, 1000, limit pi^2/12 = 0.822467. **It misses by 18 per cent at every size, for ever.** A system with no length of its own (last night's sheet: tick x L constant) can never pass a piece test, by exactly this.
Trap check: (a) the lean is put in by hand unless the row is a tree, where q is the branching; (b) nothing grows; (c) not an issue: the law holds at every size.

## Toy 3. AKLT sits on the same 60 degrees as the plain ladder, and still lives (COMPUTED; the AKLT gap is KNOWN)
Spin 1 on each site, drop total spin 2 on each neighbour pair. Overlap of neighbouring dropped spaces: c = 0.5000000 (60.000 degrees). Pieces: eps_m = 0.500000, 0.448956, 0.413240, 0.398451, 0.386595 at m = 2..6, against 1/m. Ring bounds 0, 0.173434, 0.217653, 0.248064, 0.263914. Rings N = 4..9: 0.333333, 0.453957, 0.347866, 0.401725, 0.349849, 0.381219.
So two systems with the same pair overlap 1/2: one dead (plain ladder, eps_3 = 0.292893 < 1/3), one alive (AKLT, eps_3 = 0.448956 > 1/3). **Pairs cannot tell them apart; the three-step piece can.** Same shape as cards B206 and B197: pairwise overlaps miss what the triple keeps. Trap: none of the three (no mass, nothing grows, bound holds at all sizes).

## Toy 4. Sheets: the same test fails on a sheet that is alive (EXACT + COMPUTED)
Sheet law (EXACT, same derivation): with pairs, tick >= 1 - (sum over touching neighbours of c). With vertex stars h_v (each edge in two stars): sum h_v^2 <= H + H^2, so tick >= 2 eps_star - 1: **a star must beat 1/2.**
Leaning sheet (square mesh, every edge drops e_i - q e_j): the whole has tick 2(1 - 2c): 0, 0.032787, 0.4, 0.8 at q = 1, 1.2, 2, 3 (torus 24 x 24, matches). Pair test: 1 - (1 + 4c) = -2.0, -1.97, -1.6, -1.2. Star tick: 0.5, 0.409836, 0.2, 0.1, bounds 0, -0.18, -0.6, -0.8. **The lean that opens the tick makes the star test worse** (star tick = 1/(1+q^2)). The sheet needs pieces wider than its own length 1/ln q; small rooms miss by a growing amount. Not built: block pieces on the sheet (KNOWN to exist with thresholds of order 1/n^2, Lemm and Mozgunov, Anshu, from memory).
Script s2_sheet_noise.py part A.

## Toy 5. Noise makes every swinging system a kept/dropped system (EXACT map; numbers COMPUTED; the pair law is KNOWN as Dobrushin's condition)
Map. A heat-bath step on one room (re-draw it given its neighbours) is a projector: kept = functions that do not look at the room, dropped = the rest. The resting distribution is killed by every dropped-projector, always. So every classical system with noise passes the entry condition of Toy 1 for free. Overlap of two neighbouring steps = the largest correlation of the two rooms given the rest. For Z2 rooms it is at most tanh(beta) (checked on a field grid: 0.197375, 0.462117, 0.761594 at beta 0.2, 0.5, 1).
Pair law: tick >= 1 - g c', g = number of steps that overlap one step, c' the overlap with the surroundings the room can really have (s3_overlap_env.py).
| system | g | pair law alive for | where order really sets in |
|---|---|---|---|
| Ising chain | 2 | all beta (c' climbs to 0.5000 from below and never reaches it) | never; true tick 1 - tanh 2 beta |
| Ising square sheet | 4 | beta < 0.270 | 0.4407 |
| Ising cubic | 6 | beta < 0.170 | 0.2217 |
| Z2 gauge sheet, links sharing a face | 6 | beta < 0.170 | never |
| Z2 gauge, three dimensions | 12 | beta < 0.080 | 0.7613 |
| Z2 gauge, four dimensions | 18 | beta < 0.055 | 0.4407 |
Small gauge rooms miss by a factor 8 to 9 in beta in three and four dimensions. The Ising chain is caught at every beta by a piece of two, and again its overlap ends on the 60 degree tie.
Bigger pieces on the Ising chain (ends frozen the worst way): the m-step piece passes up to beta = 0.8814, 0.8185, 0.8111, 0.8335, 0.8606 at m = 3, 4, 6, 8, 10; m x (true tick) there is 0.17, 0.29, 0.45, 0.55, 0.62. So the piece has to be about as long as 1/tick, and the reach in beta grows only like the logarithm of the piece.
Z2 gauge sheet, real tick in the face sector, open L x L (s4_gauge_sheet.py): L = 1, 2, 3, 4 gives 4, 3.941824, 3.912673, 3.900603 at beta 0.1; 4, 3.125418, 2.670091, 2.478027 at 0.5; 4, 2.409313, 1.581948, 1.222767 at 1.0; 4, 2.145848, 1.201183, 0.798187 at 1.5. Still falling at L = 4. GUESS that it levels off above zero at every beta (faces are independent, defects are made and destroyed locally). **Trap (c) is not cleared for this one.**
Trap check for the pair law itself: (a) the noise level beta is a local setting, not a mass or a box; (b) nothing grows; (c) cleared, it is a statement for all sizes.

## What the test can and cannot reach
Can: anything whose resting state is cancelled by every local piece at once. That is (i) his kept/dropped projector rows where one state is dropped by nobody (leaning ladder, tree row, AKLT-type chains), (ii) every system with noise (heat bath), at any noise level where a finite piece beats its number.
Cannot: (i) anything with no length of its own (plain ladder, swaps, k/3 pieces, the classical door sheets of last night): stuck on the tie, 18 per cent short for ever. (ii) Systems whose resting state is a compromise between local pieces that disagree (frustrated quantum rooms; the Kogut and Susskind gauge Hamiltonian, where the electric and the face terms share no resting state). The test does not start there. (iii) A tick smaller than about 6/m^2 with pieces of m steps: the piece must be wider than the system's own length. (iv) Sheets with small rooms: Toy 4.

# Second leg (25 December 2026, later)

## Toy 6. Doubling cost on a closed torus (derivation EXACT where marked; sheet numbers COMPUTED; the outside preprint was not read, only the coordinator's one-line description of it)
Source for the shape: his gluing sign (upg-lean UPGObstruction, cards B58 and B48): log det of two glued blocks = sum of the two + sum of log(1 - mu_k), anomaly <= 0, zero only when nothing is shared. Here the same shape on a partition sum.
Map. T = one row-to-row step of a ring of L rooms, levels lambda_i. Z(L,T) = sum lambda_i^T. Shares p_i = lambda_i^T / Z. Glue two copies end to end:
  x = -ln[ Z(L,2T) / Z(L,T)^2 ] = -ln(sum p_i^2) >= 0.
So the doubling cost is minus his gluing anomaly, and e^(-x) is the chance that two copies sit in the same level. It keeps the shape of what is dropped: one number for the whole tail of levels, no level picked out.
Why it can force a tick (EXACT, one size): sum p_i^2 <= p_0, so p_0 >= e^(-x) and the next level has p_1 <= 1 - e^(-x). Hence, when x < ln 2,
  **tick(L) >= (1/T) ln[ e^(-x) / (1 - e^(-x)) ].**
Why one size could force all sizes: only if doubling SQUARES a small cost, x(2L) <= K x(L)^2. Then below 1/K the cost falls doubly fast, e^(-x) goes to 1 like 1 - e^(-mL), and the bound above stays up. A cost that merely stays below a number gives only tick >= const/L, which dies.
Row (EXACT): cost x = 2 ln(1+a) - ln(1+a^2), a = tanh(beta)^N, and doubling sends a to a^2. Two fixed points, 0 and ln 2 = 0.69315. Any cost below ln 2 at any one size forces the tick -ln tanh(beta) at all sizes. (beta 2: x = 0.688, 0.672, 0.615, 0.448, 0.174, 0.018 at N = 4..128.)
Ising sheet, square torus, x(L) = -ln[Z(L,2L)/Z(L,L)^2] (s5_doubling.py, exact row-step levels to L = 12):
| beta | L=2 | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|
| 0.30 | 0.34700 | 0.14294 | 0.04668 | 0.01420 | 0.00424 | 0.00126 |
| 0.38 | 0.48412 | 0.38883 | 0.28919 | 0.20290 | 0.13604 | 0.08830 |
| 0.42 | 0.53845 | 0.51485 | 0.48551 | 0.45428 | 0.42171 | 0.38842 |
| 0.44069 (critical) | 0.56212 | 0.56617 | 0.56669 | 0.56695 | 0.56709 | 0.56717 |
| 0.46 | 0.58155 | 0.60367 | 0.61984 | 0.63342 | 0.64482 | 0.65431 |
| 0.60 | 0.66156 | 0.68879 | 0.69261 | 0.69309 | 0.69314 | 0.69315 |
The dividing cost is 0.567355 = 2 ln Z(1) - ln Z(2) from the KNOWN critical torus sum of the Ising sheet; the lattice reaches 0.56717 at L = 12. Below it the cost falls at every size shown, above it climbs to ln 2 (two resting states). Squaring ratio x(2L)/x(L)^2 never exceeded 1.7918 in the table (GUESS: K near 1.8, safe line near 0.558).
**Catch:** at the critical point the small tori sit just BELOW the dividing cost (0.56212 at L = 2), so "below 0.5674 at one size" is not safe; the safe number has to be lower. That is consistent with a preprint quoting a number well below a dividing cost, but I cannot check their 0.2239.
One-size bound against truth: beta 0.30, L = 12: 0.556 against the row-step tick 0.633; beta 0.38: 0.199 against 0.260.
Trap check: (a) none, no mass, ends joined; (b) nothing grows; (c) NOT cleared by me: the squaring step is a guess, sizes stop at 12.
Reach against the 1/m test. Sheet: cut-piece pairs pass only for beta < 0.270; the doubling cost at the 2 x 2 torus is already under 0.558 up to about beta 0.42. It does not need a resting state cancelled piece by piece, only positive weights and a row-to-row step, so frustrated and gauge systems are inside its reach. Price: mine is a theorem at every size; this one is a theorem only once the squaring inequality is proved for the system. Both go blind in the same place: no length of its own, cost stuck at a fixed number (0.5674 here), as the plain ladder is stuck 18 per cent short.

## Toy 7. The overlap of exactly 1/2 is not chance (EXACT + COMPUTED)
Three neighbouring rooms 1, 2, 3; drop the top pair spin on (1,2) and on (2,3). Cosines between the two dropped spaces, by spin s (s6_half.py): s = 1/2: 0.5 (x2); s = 1: 0.5 (x5), 0.166667 (x3); s = 3/2: 0.5 (x8), 0.2, 0.05; s = 2: 0.5 (x11), 0.214286, 0.071429, 0.014286. Always 0.5 with multiplicity 6s - 1, the size of total spin 3s - 1.
Reason. In that sector the three rooms can be swapped, and the swaps act on a plane (the two-dimensional picture of swapping three things). Each dropped space is one line in that plane, the line kept fixed by its own swap. The three mirror lines of a triangle stand 60 degrees apart. So cos = 1/2, for every spin. The plain ladder is the same plane (e_1 - e_2, e_2 - e_3, e_3 - e_1 sum to zero). The Ising row at low noise is a single wall hopping over three places, which is the plain ladder again.
So the pair overlap 1/2 is forced by the swap of three and carries no news about life or death. The news starts at four rooms, where AKLT (0.448956) and the ladder (0.292893) part.
