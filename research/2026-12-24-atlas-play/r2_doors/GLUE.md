# GLUE: doors on meshes, clocks, the solid, the ladder
AI-assisted (Claude), 24 December 2026. Nothing here is claimed as new. No prior art was searched.

## 1. Phase part and mesh part
**Map.** 7_shapes price of a face <-> 8_flow misfit: price total = E-/2 on a fine mesh, since each edge sits on two faces. B1 is the shared step.
**Law.** endless floor of E- = 2 |phase| x mesh part. The doors fix |phase| = pi. The mesh part never sees the doors.

| mesh | mesh part | floor predicted | L = 8 | L = 16 | L^2 x miss |
|---|---|---|---|---|---|
| hexagon | tan 30 = 0.57735 | 3.627599 | 3.606763 | 3.622394 | 1.332 |
| square | tan 45 = 1 | 6.283185 | 6.182865 | 6.258149 | 6.409 |
| triangle | tan 60 = 1.73205 | 10.882796 | 10.697205 | 10.836078 | 11.960 |

Price total over pi at L = 16: 0.57735, 1.00001, 1.73206. Limit EXACT (8.1's proof with a constant factor), rows COMPUTED. (d1)
**Any mesh.** The mesh part is sqrt(det M), M the pull of the bare graph (the resistor-net number, from one linear solve). It is not the look of the faces. Swap corners and faces: the two mesh parts multiply to 1 (KNOWN duality of plane networks; COMPUTED to ten places on random meshes). That is why triangle x hexagon = 1, and why the square is its own partner.
Random triangle meshes, floor over (2 pi x mesh part): 0.9623, 0.9903, 0.9955 at 100, 400, 1600 corners; their duals 0.9687, 0.9933, 0.9964. Mesh parts near 1.889 and 0.529. Stretching the scatter 3 to 1 left the mesh part at 1.889, though the floor lagged more (0.9796 at 400). COMPUTED, heading to 1. (d7)
So 7_shapes' guess "an eye for face shape" becomes: with free corners it is an eye for how the graph conducts.

## 2. The solid with three doors is a triangle sheet
**Map.** Walk (L, L, L): the doors met multiply to sz sx sy, which acts as 1. So a field may be constant along the long diagonal. Look down the diagonal: the three edge directions become the three of a triangle mesh. An L^3 solid is then L copies of the L x L triangle sheet. EXACT.
**Numbers.** Triangle sheet 10.159698, 10.414281, 10.555168, 10.641064, 10.697205 at L = 4 to 8. Free minimum of the solid, per layer: 10.1597, 10.4143, 10.5552, 10.6411, 10.6972. The change along one of the four long diagonals reads 0.00000. (d3)
**Smooth floor, EXACT.** Misfit density >= length of the phase vector >= its share along (1,1,1)/sqrt3 with signs, and each of the three phases is at least a half turn. That gives 2 pi sqrt3 a layer. The sqrt3 of the solid and tan 60 are the same number for one reason.
**Flop.** At L = 3 the solid goes under its sheet: 9.4983 against 9.6181. The sheet is only an upper bound there.

## 3. Let the still field move
Clock rule: n'' = - slope of E- on each room's sphere, unit weight. Ticks are small swings round the best field. (d4)

| doors | E- floor | slowest tick x L, L = 8, 16, 32 |
|---|---|---|
| plain, plain | 0 | two at 0 exactly, then 6.1229, 6.2429, 6.2731 (to 2 pi) |
| plain, half z | 0 | 3.1214, 3.1365, 3.1403 (to pi) |
| half z, half z (agree) | 0 | 4.4144, 4.4357, 4.4411 (to pi sqrt2) |
| half z, half x (disagree) | 2 pi | two sliding ticks near 0, then 3.8116, 3.9176, 3.9438 |

**Said plainly: disagreeing doors do not hold the tick up.** They leave the slowest one of all.
- The two slow ones are the half piece sliding sideways. Squared tick on the square: 1.9e-2, 1.1e-3, 6.0e-5, 3.2e-6, 1.6e-7 at L = 4 to 8, about 19 times less for each extra room. Triangle and hexagon the same way. COMPUTED; below 1e-8 my digits end. GUESS: the rate heads for e^(-pi L) on the square. Reason, argued: the sum over rooms of a very smooth repeating field hardly knows where the rooms are.
- In the endless limit they are exactly 0: a small move of the field is an odd function with at most one simple pole, and there is exactly one. It has two real parts, the two slides. EXACT.
- Every other tick dies like 1/L, for agreeing and disagreeing doors alike.
- With the spinning-top rule n' = n x slope, ticks go like 1/L^2 (plain 38.58, agreeing 19.63, disagreeing 15.26 over L^2 at L = 12, after one near 0).

**Tilt pins the slide.** With x < 1 the pole is not allowed at the corner, so no zero tick is left. EXACT. Tick x L at L = 32: 1.4987, 2.3695, 3.0584 at 80, 70, 60 degrees. It opens as the doors move toward agreeing, while the floor 4 beta comes down. Even so, all of these are over L and die.
**One reason, two faces.** On a sheet the misfit has no length of its own. So the floor cannot shrink with L, and for the same reason the tick has nothing but 1/L to be made of. What keeps the one kills the other.
Not done: quantum rooms, sums over many fields, noise. These are small classical swings.

## 4. Third toy: the ladder of 3_knots, toy 3
**Map.** Doors clock and shift^d on C^r <-> the ladder r/d = [T1, ..., Tn] with rung(j+1) = T_j rung(j) - rung(j-1).
- The rungs count ranks k_j, and rank k_j has forced phase r_j/r of a turn, r_j the falling remainders. EXACT.
- Give each rank its SIGNED phase and weight it by rank: 12 sum_k saw(k/r) saw(kd/r) - (d + d')/r = sum(T_j - 3), the hand. d' is the inverse of d. KNOWN (Dedekind sums, Hirzebruch, Rademacher). Checked: 2455 door pairs, 0 misses. (d9)
- The floor alone cannot see the hand: (8,3) and (8,5) have identical floors at every rank, weighted phases +3/4 and -3/4. Size forgets the direction, phase keeps it, as in 4_memory toy 1.
- The weighted phase is 0 exactly for the pairs with d^2 = -1 mod r, among them (5,2), the figure-eight's own fraction. The trefoil's (3,1) gives 2/3. That is the mirror symmetry of 3_knots' "figure-eight has zero hand", read off doors.
**Backwards.** Start from a ladder, build the doors: any ladder of whole numbers 2 or more gives r and d, so any hand can be put into a sheet. The floor will not show it.

## 5. What stays, sorted by reason
| what stays | reason | where |
|---|---|---|
| total phase, half turn or kd/r | a count: doors fix it mod whole turns | 8.1, 8.2, 8.4 |
| phase of a triangle, sign of the needle | geometry of the path or a sign, not of how fine you walk. No doors | 7.1, 7.3 |
| E- floor 2 pi, 4 beta, 4 pi x distance | the count PLUS two dimensions PLUS B1. On a loop the same count costs 1/N and dies; in the solid it grows like L | 8.1, 8.2, 8.4 |
| tan(pi/p), sqrt(det M) | shape of the graph, no phase in it | 7.4 |
| price of a sphere mesh | only looks like the doors' floor. Same B1 step, but the phase is held by pinned corners. Let go: 0 | 7.4 |
| kept against dropped | an identity at every size. It keeps nothing up | 7.2 |
| tick x L | no length in the problem. The tick itself dies | glue 3 |

So 8.1, 8.2 and 8.4 are one reason. 7.4 shares the price step with them and lacks the lock. 7.1's phase and 7.2 stay for other reasons. The numbers sqrt3 in the solid and in the triangle mesh are one number for one reason.

Strangest thing left: at L = 3 the solid finds something 1.2 per cent cheaper than its own sheet, and at L = 4 it no longer does.
