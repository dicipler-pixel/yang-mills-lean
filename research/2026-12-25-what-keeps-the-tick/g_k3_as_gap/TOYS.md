# TOYS, lane g: k/3 read as a floor and as a tick
25 December 2026. AI-assisted (Claude). No prior art was searched. Names marked KNOWN are from memory.
Words: k points, a door is an edge, q triangles at each door. Misfit N, distance from the vacuum D. A swing's tick is a frequency, tick^2 = (motion) x (floor of the squared misfit per squared distance).

## 1. A web of fixed size at every door whose small swings never slow down
**Source.** B146 star count; B137, B72; `coboundary-k3-lean` `star_gauge_sum`. **Move.** Do not ask every point of the web for a reading. Ask only the neighbours of one point, then add up over points.
**Map.** At point v read the swing A on the doors leaving v. That is one number per neighbour. For a triangle with a, b, c on its doors: (a+b)^2 + (b+c)^2 + (c+a)^2 = (a+b+c)^2 + a^2 + b^2 + c^2. Let mu be the second-largest eigenvalue of the walk on the neighbours of v (largest = 1). For A at right angles to the gauge directions, summing over v gives

    squared misfit >= q (1 - 2 mu) |A|^2.        EXACT (KNOWN idea: Garland)

It keeps: everything about small swings round a flat vacuum, with any unitary turns. It loses: large swings.
- Complete web: q = k-2, mu = -1/(k-2). The bound gives exactly k, which is the true value. So the star count and this count meet there.
- **Flat meshes built on shortest vectors sit exactly on mu = 1/2 = cos 60.** EXACT: the neighbours of a point meet at 60 degrees, and "component along a fixed direction" has reading 1/2. Bound: zero. A flat mesh has a real zero swing (a constant field), so it cannot do better.
- **The wall is 60 degrees.** Neighbours tied tighter than cos 60: the tick is forced to live. Looser: no promise.

**The tight web.** Points, doors and triangles are cosets of the group made by 1 + a e_i s over the field of q numbers, cut at degree c (KNOWN family: Kaufman-Oppenheim type). Every door has q triangles at every size. Neighbour reading mu = 1/sqrt q. EXACT: B B^T has eigenvalues q^2, q, 0.

| web | doors | triangles at a door | floor of squared misfit | forced floor |
|---|---|---|---|---|
| q=5, c=2 | 9,375 | 5 | 0.52786405 | 5 - 2 sqrt5 = 0.52786405 |
| q=5, c=3 | 234,375 | 5 | 0.52786405 | same |
| q=7, c=2 | 50,421 | 7 | 2.07428 | 7 - 2 sqrt7 = 1.70850 |
| q=3, c=2 | 729 | 3 | 24 free flat swings: tick 0 | no promise |
| q=2, c=3, 4 | 384, 3072 | 2 | 34, 258 free flat swings: tick 0 | no promise |
| flat triangle mesh, L = 6, 12, 24, 48 | up to 6,912 | 2 | 0.35425, 0.09069, 0.02280, 0.00571 | 0 |
| flat 3D (12 neighbours), L = 4, 6, 8, 12 | up to 10,368 | 4 | 0.8377, 0.3945, 0.2261, 0.1018 | 0 |

- Flat triangle: L^2 x floor = 12.753, 13.059, 13.134, 13.153, heading to 4 pi^2/3 = 13.159. There are also 2 (or 3) constant swings with tick 0.
- For q = 5 the floor is 5 - 2 sqrt5 at EVERY c >= 2. EXACT given the c = 2 number: the larger web covers the smaller, so its slowest swing lifts, and the bound stops it going lower.
- In the same way the 24 free swings at q = 3 lift to every c. Tightness is needed, not just a fixed count at each door.

**Tick.** Price beta shared over the q triangles, motion g: tick >= g sqrt(beta (1 - 2/sqrt q)). For q = 5 that is 0.3249 g sqrt beta, at every size.
**Traps.** (a) no mass, field or box put in. (b) neighbours fixed: 50 a point, 5 triangles a door. (c) the bound holds at all sizes.
**What it does NOT give.** These webs are not flat space: the number of points grows exponentially with the distance across. Only small swings are covered; the quantum web was not run. And there are other vacua, counted in toy 4.
Scripts: `w1_tight_webs.py`, `w1_run.py` (`w1_run2.out`), `w1_flat.py`, `w1_dense_check.py`.

## 2. One count, two ends: k/3 on the complete web, 2/n on the flat box
**Source.** `star_gauge_sum`, `gaugeDist_mul_le`; B146; `6_rulers` toy 1. **Move.** Keep his averaging over stars, and count how often one triangle is used.
**Map.** Every point x spreads a fan of paths and reads a gauge. The leftover on a door is the loop x -> u -> v -> x, filled by faces. Let M be the most times one face is used, over all points. Then for any group and any fair length

    N/D >= (number of points) / M.        EXACT

- Complete web: each triangle is used 3 times. k/3.
- Open flat box, n points a side, any dimension 2 or more: on a grid a fan's loop is a strip of up to n faces. M/points = n/2 for n even. So N/D >= 2/n.
- **Attained.** One turned face in the middle of the sheet has n/2 rings round it, no two sharing a door, and each ring must pay. In more dimensions stack the same sheet. So **the constant of the flat box is exactly 2/n, for every group, every dimension, n even.** EXACT. For n odd it lies between 2n/(n^2-1) and 2/(n-1).
- COMPUTED: M/points = 1, 2, 3, 4 at n = 2, 4, 6, 8 (2D), 1, 2 at n = 2, 4 (3D). Signs, every pattern tried: n = 2, 3, 4, 5 gives 1, 1, 1/2, 1/2.

**Which piece breaks.** Not the group and not the averaging. On the complete web one triangle spans every door for every point. On the grid a point must reach a far door through a strip, so each face is charged n/2 times per point instead of 3/k.
**Floor against tick on the box.** Slowest swing x n = 4.3296, 4.4144, 4.4357, 4.4411, 4.4424 at n = 4 to 64, to pi sqrt2. Both die like 1/n. (4.4144, 4.4357, 4.4411 are the "half z, half z" row of `r2_doors`: half-turned doors and a held rim give the same swing.)
Scripts: `c1_cone.py`, `c2_box_tick.py`.

## 3. Motion on the complete web: alive on both sides, dying at the crossing
**Move.** H = - sum of flips + (j/(k-2)) x (odd triangles), gauge-invariant states only. Names of points are quotiented out, so k = 10 needs 33,120 states. For k <= 7 all gauge-invariant states were run too: the same first tick.

| k | j=2 | j=4 | j=5 | j=6 | j=8 | j=12 | smallest, at j |
|---|---|---|---|---|---|---|---|
| 6 | 5.157 | 3.267 | 2.548 | 2.623 | 4.688 | 9.788 | 2.462 at 5.42 |
| 8 | 5.307 | 2.984 | 1.465 | 2.409 | 6.000 | 10.979 | 1.385 at 5.20 |
| 10 | 5.439 | 3.201 | 0.751 | 3.479 | 6.657 | 11.229 | 0.747 at 5.02 |
| large k, mean field, written before the run | 6 | 6 | 3.464 | 4.839 | 7.191 | 11.484 | 0 at 8/sqrt3 = 4.619 |

- Away from the crossing the tick turns round and rises toward the large-k value (COMPUTED to k = 10). At j = 4 it is still far from it.
- At the crossing it falls by about 0.73 a point: 4.72, 3.36, 2.46, 1.84, 1.39, 1.03, 0.75. Two vacua trade places. The gap there dies.
- At the crossing the mean-field door leans exactly 60 degrees. EXACT within mean field.
- Circle turns, small swings: tick^2 = g^2 beta k/(k-2), the same for all C(k-1,2) swings. EXACT. k = 4 quantum, x = beta/g^2 = 1, 4, 16: 1.360, 2.406, 5.256, against small-swing 1.414, 2.828, 5.657 and strong-side 3/2. No zero in the range run. For k = 5 only x <= 4 is converged.
**Trap.** (b) in part: the total at a door is fixed, but the neighbours still grow. With a fixed price per triangle: 5.32, 4.40, 3.27, 1.94, 2.41, 4.94, 6.66 at k = 4 to 10. That rise is trap (b) in full.
Scripts: `q1_classes.cpp`, `q2_sign_tick.py`, `u1_circle_web.py`.

## 4. The extra vacua of the tight web
**Move.** Ask for patterns where every triangle closes but the web is not the plain vacuum.
**COMPUTED, rank mod p.** q=5, c=2: half turns 0, fifth turns 10 free. So 5^10 separate vacua for circle doors. q=3: 24 free half turns and 25 free third turns at c=2, then 24 and 49 at c=3.
- Around every one of these vacua the floor of toy 1 is the same. EXACT: near one point a flat pattern can be undone.
- But hopping between vacua could make a much slower tick, and nothing here stops that dying with size. GUESS. A tight web with one vacuum would remove it.
Scripts: `v1_vacua.cpp`, `v1_vacua.py`.

## 5. Sixteen points: 102/19 stands, and few places are left
**EXACT.** Write S = 3N - 16D. S is even (the star costs have an even number of odd ones), and D <= 56 (add points one at a time; every second one gains). Beating 102/19 then needs one of:
S = 0 with D a multiple of 3; S = 2 with D = 22, 25, 28, ...; S = 4 with D = 41, 44, ...
**COMPUTED.** 1.2 million moves from the pentagon heaps and the 38-edge pattern: best again 204/38, reached 7 times. Nothing below. A search, not a proof. Script: `h1_hunt.cpp`.
