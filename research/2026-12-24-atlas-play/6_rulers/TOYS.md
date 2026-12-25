# Player 6 toys. Object: the k/3 constant (B146)

Words: N = cost of the broken triangles (the defect). D = cost of the best gauge. h = smallest N/D. A "star gauge" is the gauge read from one point.

## 1. What holds k/3 up: k readings of one gauge distance
**Move.** Average the k star gauges; keep the leftover instead of dropping it.
**Map.** Edge value -> transport on an edge (B137). D -> least connection energy (B183). N -> sum over shortest loops. Star cost C_x -> broken triangles through point x.
**EXACT.** For any group and any conjugation-invariant cost, sum_x C_x = 3N, so
 N/D - k/3 = sum_x (C_x - D) / (3D).
k/3 is reached when all k points read the same number and that number is the best one. The lower bound is Chapman-Lubotzky (known); this is their count with the remainder kept.
**EXACT, for signs (F2) at even k.** All C_x equal forces every edge to lie in an even number of odd triangles. (C_x = e + deg x mod 2 when k is even.) At k=4 and k=8 this kills equality by hand: k=8 leaves only cycle graphs on 7 points, and none has N = 8D/3.
**Changing the ruler** (COMPUTED, exhaustive, k=4, S3): transposition cost 1, 3-cycle cost t. h = 4/3 at every sampled t >= 1. h = 34/25 at t = 8/9, which is squared-angle length (B117's ruler); 1.4 at t = 0.75; 1.5 at t <= 0.5. So k/3 at k=4 leans on the 3-cycle costing at least as much as a swap.
Script: `k3_ruler_change.py`.

## 2. Round and out: the seed is a ruler on a circle
**Move.** Put k marks on a circle (odd length, no two opposite). On each pair record +1 if going out is the short way, -1 if long. Move the cut.
**Map.** Pair -> edge. Long way -> negative edge. Moving the cut past a mark -> flipping the gauge at that point. Invariant of the cut -> the two-graph.
**EXACT.** A triple is odd exactly when no gap between its three marks exceeds half the circle, that is, the triangle holds the centre. (Check the four cases by which gap is over half.)
**COMPUTED.** The regular (2t+1)-gon is Kozlov's staircase seed, relabelled (checked k = 3,5,7,9). So the staircase behind k/3 is "triangles that hold the centre".
**COMPUTED.** In 4000 random mark sets the best cut already gives D; no other re-signing did better. GUESS: moving the cut is always enough on a circle.
**FLOP kept.** Planar difference sets (every round difference once) as written give ratios 2, 3, 3, 5, 5, 6, 6.5 at 4..12 marks, far above k/3.
Scripts: `round_and_out.py`, `staircase_is_polygon.py`.

## 3. Sixteen points with signs only: 102/19
**Move.** Power of two, where the staircase cannot be copied. Give the pentagon unequal heaps, then walk off it.
**COMPUTED.** Exhaustive minima k=4..8: 2, 5/3, 2, 7/3, 20/7. Pentagon heaps reproduce 2 (k=4) and 20/7 (k=8). At k=16, heaps (2,3,3,4,4) give 27/5 (the best of all 1087 circle two-graphs). A walk off it gives **N=204, D=38, h <= 102/19 = 16/3 + 2/57**, rechecked in plain Python over all 32768 gauges. Star costs: twelve 38s and four 39s. Two copies give k=32 with excess 4/57.
**Not reached:** 16/3. Equality would need a 15-point graph with degrees 0,2,4,6, D = its edge count = 3j, N = 16j. All 49 degree classes were walked (2.1 million swaps): closest miss 1, never 0. j=15 is ruled out by the regular two-graph on 16 having D=40 (GUESS grade: rests on its uniqueness, cited from memory). This is a search, not a proof. Card B146 lists this as open; I have not searched the literature.
Witness: `f2_k16_witness.txt`. Scripts: `f2_complete_search.py`, `f2_blowup_k16.py`, `f2_k16_from_pentagon.py`, `f2_k16_hunt.cpp`, `f2_k16_degree_classes.cpp`, `check_witness_and_phase.py`.

## 4. Phase instead of flip: the icosahedron takes over
**Move.** Same signs on edges; the gauge may now be a unit vector, not just +1 or -1.
**Map.** Gauge value -> direction. Edge cost -> |v_i - S_ij v_j|^2 / 4. D -> maximum of a Gram form.
**COMPUTED.** h(3) = 4/3 (not 1: one broken triangle spreads 60 degrees on each edge). k=4: 2. k=5: 2.268. k=6: 2.412, k=7: 3.008 (numerical ascent, several starts).
**EXACT at the seed (upper bound).** For a conference two-graph on k points, D_phase = k(k-1-sqrt(k-1))/4 and N = C(k,3)/2, so N/D_phase = (k-1)(k-2) / (3(k-1-sqrt(k-1))). At k=6 this is (5+sqrt5)/3 = 2.41202, equal to the computed minimum, and the best gauge is the six icosahedron diagonals in three dimensions (B188: third dimension, root five).
**What it shows.** The ratio still tends to k/3 along conference graphs, but the excess now grows like sqrt(k)/3. Flips: staircase wins and the excess is zero. Phases: equiangular lines win at k=6 and the pentagon heaps (0.45 k) lose to them at large k.
Scripts: `relax_the_gauge.py`, `check_witness_and_phase.py`.

What it makes me see: N/D sits at k/3 as the complex grows because every new point brings one more star reading and, after copying each point q times, all stars still agree (N grows q^3, D grows q^2); where the points cannot be shared out evenly, the little that is left over is exactly how much the stars disagree.
