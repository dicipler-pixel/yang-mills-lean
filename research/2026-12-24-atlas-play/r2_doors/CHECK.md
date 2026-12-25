# CHECK: breaking 8_flow toys 1, 2, 4 and 7_shapes toys 1, 2, 4
AI-assisted (Claude), 24 December 2026. Own engine (d0), makers' scripts not opened. Runs in fresh recorded kernels on a shared machine.
Read: both briefs, all eight TOYS.md, and the NOTES.md of all eight folders. Cards read: B1, B8, B16, B27, B32, B92 to B94, B97, B115, B137, B151 to B153, B183 to B188, B193, B194, B201 to B205. The other cards were not reread.

## One line each
| claim | verdict |
|---|---|
| 8.1 misfit stops dying, floor climbs to 2 pi | HOLDS, and now EXACT (proof below; was COMPUTED) |
| 8.1 rooms' own bound L^2(1 - cos(pi/L)) >= 4 | HOLDS. Equal to the floor at L = 2 |
| 8.2 floor = 4 pi x distance from kd/r to a whole number | HOLDS. "Reached" is EXACT given one KNOWN theorem |
| 8.2 guess: ranks that nearly fit are continued fraction denominators | HOLDS, REWORDED: true of the record-low ranks, and it is a KNOWN theorem, not news |
| 8.4 waiting road is 4 beta | HOLDS, and now EXACT for every tilt, with the field written down |
| 8.4 climbing road pi x^2 ln 2 a doubling | HOLDS: 0.0269 at 10 degrees, 0.1076 at 20 |
| 8_flow diary 18, solid, three doors, L = 5: 10.842 a layer | BROKEN THIS WAY: a false resting place. The lowest found is 10.4143 |
| 7.1 formula for abs(z) | HOLDS, REWORDED: the formula as written is for ONE corner. The loop needs its Nth power |
| 7.1 the curve bounds every N-corner loop | HOLDS, and now EXACT in every dimension (four-line proof) |
| 7.1 cutting sides, price limit | HOLDS. Limit for a triangle is (3/2) sum of side^2 |
| 7.2 dropped forward = kept backward | HOLDS, EXACT. Worst miss 7.6e-15 |
| 7.4 table | HOLDS, all five rows |
| 7.4 fine mesh keeps a price per face shape | HOLDS, REWORDED: it stays only while the corners are pinned. Let go, it falls to 0 |
| 7.4 "nothing shares the bill" | BROKEN THIS WAY: every edge is shared by two faces, half each. The bill is half the misfit E- |
| 7.4 hexagon number that goes down then up | EXPLAINED |

## 8.1 The half piece
**What would make it empty.** The 2 pi could be a smooth-field statement that rooms escape by dropping the turn between rooms.
**Rebuilt.** 4.000000, 5.868676, 6.182865, 6.258149 at L = 2, 4, 8, 16, all wild starts agreeing. L^2(2 pi - E) = 6.4092 at 16 (maker: 6.408 at 24). (d1)
**Proof that the rooms' floor goes to 2 pi.**
1. With n the Bloch arrow, a door costs (1/2)|n - R m|^2. Cut each square in two triangles and interpolate linearly. The misfit is exactly (1/2) integral |grad n|^2 of that surface.
2. Upper side: sample the exact field. So limsup <= 2 pi.
3. Lower side: energies are bounded, so some subsequence settles weakly. The doors pass to the limit. Lengths go to 1, because the interpolated arrow differs from its corners by an amount whose square sums to order 1/L^2.
4. Energy can only be lost in the limit, never gained. The limit field still meets both doors, so B1 gives it at least 2 pi. (KNOWN tool: smooth fields are dense among finite-energy fields on a surface. Smoothing commutes with the doors.)
So the floor tends to 2 pi. A turn may fall between rooms, but only in whole pieces, and a half is left. EXACT.

## 8.2 The distance floor
**Rebuilt** with my own minimiser on complex frames, 13 cases, five not in the maker's table: (4,2,3), (6,3,2), (6,4,2), (7,3,2), (7,3,3). I opened that table only after my runs. Carried on in 1/L^2 from L = 4, 5, 6: within 0.009, most within 0.0002. (d5)
**Break attempt.** Three starts were not enough: (r,d,k) = (5,2,1) landed on 0.6 x 4 pi in place of 0.4. That is the next whole number. The rooms have resting places at the farther whole numbers too: 0.2/0.8, 0.286/0.714, 0.333/0.667. Anyone quoting a floor here needs many starts.
**Reached, why.** A field that meets the bound is a holomorphic rank k piece of the bundle that the doors glue. On a torus such a piece exists whenever its slope is lower: a generic extension is semistable (KNOWN, genus one case of Lange's question; from memory, no web). If r and d share a factor the bundle splits into equal blocks and the count goes block by block. The step from smooth to rooms is the proof in 8.1.
**On rooms, new and weak.** The face phases still multiply to e^(2 pi i kd/r). With 7.1's bound, for every L: total price >= 4 log[cos((pi - phi)/4)/cos(pi/4)], phi = 2 pi x distance. EXACT, never zero, but below the true value (1.386 against pi for the half piece).
**Continued fractions.** Record-low ranks = convergent denominators for all 12151 pairs with r < 200. This is the KNOWN best-approximation theorem.

## 8.4 The tilt
**The exact field.** Put the third axis along the normal of both door axes. The doors are w -> 1/w and w -> e^(2 i beta)/w. At 90 degrees the field is w1 = (1 - cn u)/sn u, which stays in one quarter: 0 <= arg w1 <= 90 degrees. Then **w = w1^x, x = 2 beta/pi, fits the tilted doors.** Raising to x closes the quarter to the slice between the two door axes.
**Why 4 beta.** The slice of sphere of angle beta has area 2 beta. The field covers it exactly twice. EXACT.
**Why nothing smooth is lower.** Finite misfit forces the corner room to one of the two poles, else the logarithm. The loop phase round the corner is then 2 beta plus whole turns, so B1 gives 4 beta for beta <= 90. Rooms: same argument as 8.1. So the maker's guess is EXACT: the endless floor is 4 beta for every tilt.
**How slowly.** The field meets the corner like r^x, so rooms should miss 4 beta by about L^(-2x). Seen powers of the sampled field: 1.999, 1.69, 1.41, 1.03, 0.65, 0.39, 0.16 at 90, 70, 60, 45, 30, 20, 10 degrees, against 2.00, 1.56, 1.33, 1.00, 0.67, 0.44, 0.22. Still drifting at the ends; at 80 degrees 1.93 against 1.78. The shape is COMPUTED, the power argued. (d2)
Crossing of the two roads at 10 degrees: my numbers give L about 1.3e7, the maker says 1e7.

## 8_flow diary 18: the solid
12 starts. L = 5: one start of 12 reached 10.4143, eleven stopped at 10.8416. L = 6: one of 12 reached 10.5552. So the puzzle of L = 5 is gone. See GLUE 2 for why. (d3)

## 7.1 Price of a phase
**The slip.** N = 3, theta = 1: size of W = 0.321131; formula without the power 0.684796, with the Nth power 0.321131. The limits quoted in the toy use the right version.
**Proof of the bound.** Spread the phase evenly so each neighbour overlap is r_j e^(i gamma/N). Average the Gram matrix over the N shifts round the ring: still positive, now circulant, neighbour entry r e^(i gamma/N) with r the mean. A circulant Gram has its neighbour entry in the hull of the N-th roots of unity. The edge of that N-gon in direction gamma/N is cos(pi/N)/cos((pi - gamma)/N). The product of the r_j is at most r^N. Done, any dimension; equality at the regular N-gon in C^2. 48000 random polygons agree. (d6)
**Unit.** In price >= L^2/(2N) the length is the angle between state vectors, half the angle on the sphere.

## 7.2 Kept and dropped
Proof is one line per step: the complementary minor of M is det M times the kept minor of M inverse, and the det M multiply to 1 round the loop. For rank one, forward x backward = product of Tr(P_i P_{i+1}): the "price" product is only the edge books of B185, straight or oblique. The two loop numbers 3.349 - 1.315i and -1.1308 belong to the maker's own loops. I did not rebuild them.

## 7.4 Solids and meshes
- Edge form: price total = - sum over edges of log(1 - e/2), e the edge's share of E-. Fine mesh: exactly E-/2.
- "Nothing goes lower" is true only in the flat limit. Coarse faces do go lower (cube 0.7744 under 1), because the exact bound bends down with phase.
- **Down then up.** Rebuilt 0.59177, 0.58304, 0.58228, 0.58274, 0.58318, 0.58345, and 0.58360 one level further. Two parts: the bound for the faces' own phases falls to 0.57735 (the 12 pentagons add 0.0282, 0.0074, 0.0019, 0.0005), while uneven sides grow 0.0005, 0.0024, 0.0041, 0.0052, 0.0058, 0.0061. They cross at level 3. So the pentagons explain the fall, not the rise. COMPUTED.
- **Pinned or free.** Same sphere mesh, corners let go: E- goes to 0 at 42, 162, 642 corners. Three softest squared ticks are negative. The kept price was put there by hand. (d8)

What I could not break: the numbers of 8.1, 8.2, 8.4, 7.2. All came out the same by another road.
