# b_leak, session three. What leaks is what moves
25 December 2026. AI-assisted (Claude). No outside search was made. KNOWN marks from memory say so.
Tick = lowest nonzero level spacing or decay rate, everything local held fixed.

## Toy 1. The wall made of trembling (the one to bet on)
**Source.** Cards B22, B31 (what crosses is the block between kept and left out), B72 (the gap is a stiffness), B19 (the wall stiffens as fast as it is stressed), B17 (overflow builds the wall it overflows).
**Move.** Keep one swing x. Leave out its neighbour y. H = p_x^2 + p_y^2 + x^2 y^2. No mass, no box, and two endless valleys where the pull is zero.
**Map.** The left-out part's lowest level with x held is |x|. So the neighbour's trembling is a wall for x, and it is higher the further x goes. EXACT; the two-swing case is KNOWN (Simon, 1983, from memory).

| two swings, box half-width | 3 | 5 | 8 | 12 |
|---|---|---|---|---|
| tick | 1.4052 | 1.2712 | 1.2704 | 1.2704 |
| partner version, trembling cancelled (p^2 + x^2y^2 + x sz + y sx) | 1.0224 | 0.3539 | 0.1294 | 0.0537 |

The cancelled one dies about as 1/R^2. The wall alone, p^2 + |x|, predicts tick 1.319: 4 per cent off.

**A growing row.** H = sum p_i^2 + sum x_i^2 x_{i+1}^2, at most two neighbours each. Flipping any one swing is a symmetry, so each room is even or odd for good.

| rooms | 4 | 8 | 16 | 32 |
|---|---|---|---|---|
| tick, end room odd (lowest found) | 1.1525 | 1.1455 | 1.1455 | 1.1455 |
| tick, middle room odd | 1.8484 | 1.7605 | 1.7556 | 1.7555 |
| tick, all rooms even | 1.991 | 2.009 | 2.009 | not run |

COMPUTED (matrix product states, basis 9, bond 7). Basis 16, bond 16 at 4 rooms gives 1.1511, 1.8484 and 1.972: digits are good to about 0.002, and to 0.02 for the all-even level. In the row only the end, middle and all-even ticks were computed.
**Small sheets,** corner odd: 1.749 (2 by 2), 1.716 (2 by 3), 1.669 (3 by 3, basis 4 only). Still sinking; far too small to call.
**EXACT, any size, inner rooms:** H >= sum of [ p_i^2/2 + |x_i|/sqrt2 ]. Proof: halve each bond term and use (1/4)p_y^2 + (1/2)x^2y^2 >= |x|/(2 sqrt2) both ways. So every room is held at every size. This gives a floor per room of 0.6417 (measured 0.721). It is NOT a proof that the tick stays.
**EXACT:** put strength g on the bonds and every tick is g^(1/3) times the one at g = 1. No threshold in g for a given row.
**Take away a share c of the wall** (minus c(|x|+|y|), two swings): tick 1.270, 0.910, 0.634, 0.509 at c = 0, 0.5, 0.8, 0.9, settled in R. At c = 1: 0.503, 0.348, 0.304 at R = 5, 8, 12, not settled. At c = 1.05: 0.459, 0.248, 0.093, dying.
**Traps.** (a) None by hand: there is no quadratic term, and the box only serves the computing. (b) None: strength 1, two neighbours. (c) Flat to five digits from 8 to 32 rooms in the row. Open for the sheet.
**What it does not cover.** The only symmetries are flips. With swings that can also TURN together, a slow turning tick may come back.
Scripts: l4_wall_by_trembling.py, l4b_run.py, l5_row_of_swings.py, l5b_run.py, l6_sheet_and_check.py.

## Toy 2. The row that is its own drain
**Source.** B175 (what is not returned is interior loss), B104 (hidden block), B133 (off-diagonal block counts what leaks out).
**Move.** An endless kicked row of two-level rooms. No loss anywhere. P = readings at most r rooms wide, Q = wider ones. M = PUP. EXACT: 1 - M*M = (QUP)*(QUP) on P, so M shrinks only by what crosses into wider readings. Tick = -ln|largest eigenvalue of M|. The row is endless from the start; only r is cut.
Kick: exp(-0.7i ZZ), then exp(-i(0.9 X + 0.8 Z)). KNOWN in kind (Prosen's resonances of a cut-off propagator, from memory).

| r | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| tick, no turn (k = 0) | 0.690 | 0.564 | 0.576 | 0.510 | 0.485 | 0.450 |
| tick, k = pi/2 | 0.547 | 0.587 | 0.572 | 0.565 | 0.554 | not run |

COMPUTED. **Not settled at k = 0.** Trap (c) is open. A closed row of 16 fades at roughly 0.43 a kick (noisy, one reading), so it is not obviously zero.
- **Tilt off** (a countable, solvable row): tick 0.000 at every r.
- **Gentler kicks** at r = 6: 0.51, 0.017, 0.00001, 0.00000 at 1, 0.7, 0.5, 0.3 of the kick. Energy is then nearly kept, and the tick goes with it.
- **A leak g put in by hand** in every room, r = 6: 0.510, 0.514, 0.549, 0.624, 0.843 at g = 0, 0.001, 0.01, 0.03, 0.1. Taking g to 0 does not take the tick to 0. What remains is the row's own.
**Lesson.** Whatever is counted cannot leak, and it is the slowest tick. A self-made drain works only where nothing is conserved.
**Traps.** (a) none at g = 0. (b) none. (c) OPEN.
Scripts: l2_echo.py, l2c_echo.py with echo.c, l2d_run.py.

## Toy 3. Leak at the leaves, then close the tree again
**Source.** B196 (graph zeta and 2 sqrt q), B182 (slow return against no return), last session's open swing. Tick = lowest nonzero eigenvalue of the graph Laplacian. Endless binary tree: 3 - 2 sqrt2 = 0.171573 (KNOWN).
**Ends only, on a line:** 3.8e-3, 2.4e-4, 1.5e-5 at 50, 200, 800 rooms. Dies. A leak 0.1 in every room gives 0.1, by hand.
**Ends only, on a tree** (leak s at each leaf): **E = 1 + s - 2/(2 - s) for s < 2 - sqrt2, then the endless floor.** EXACT as the endless value, from a surface wave x = 2/(2 - s) per level. At 32,767 rooms: 0.004975, 0.047374, 0.123768 for s = 0.01, 0.1, 0.3, against 0.004975, 0.047368, 0.123529. It lives because half the rooms are at the wall. A leaf leak IS trap (a).
**Closed again, no leak at all, every inner room with three links:**

| leaves joined | 127 | 511 | 2047 | 8191 | 32767 rooms |
|---|---|---|---|---|---|
| in one ring, in order | 0.0215 | 0.0038 | 0.00081 | 0.00018 | 0.000043 |
| in one ring, digits reversed | 0.196 | 0.063 | 0.023 | 0.0091 | 0.0032 |
| in one ring, random | 0.248 | 0.182 | 0.181 | 0.1746 | 0.1725 |
| to a mirror copy | 0.0116 | 0.0027 | 0.00066 | 0.00016 | not run |

So: does the memory of the leak leave a tick behind? **Only if what went out comes back to a stranger.** Then the closed system keeps the open system's own floor. COMPUTED.
**A trap found.** Shuffle only half the leaves: 0.090, 0.067, 0.063, 0.062 from 511 to 32,767 rooms looks alive. It is not. Somewhere a run of about ln(n) leaves was left in order. A whole branch with m such leaves has only 3 links out, so the tick is at most about 3/(2m - 1), which falls like 1/ln(n). Derived bound.
**Traps for the random closure.** (a) none, (b) links per room stay at 3, but they run far across the drawing. On a flat sheet that is not allowed.
Script: l1_tree_close.py.

## Toy 4. One budget shared by all swings
**Source.** B17 (overflow), B184 (one budget, only shared out), B37 (finite count). KNOWN model (spherical, large number of components).
**Map.** Fix the total size of all swings. Each swing takes a share. The number mu that makes the shares add up is found, not chosen. Tick = sqrt(mu). If the tick died, the slow swings would overspend the budget, wherever that sum has no limit.
- Still sheet, two directions, T = 1.2: 0.10499, 0.04087, 0.03011, 0.030087, 0.030087 at 16, 64, 256, 1024, 2048. Lives, at every T.
- Moving row, g = 2: 0.3404 at 4096. EXACT for small tick: tick = 8 exp(-2 pi/g).
- Moving row, g = 0.5: 0.0203, 0.0059, 0.0018, 0.00019, still falling at 4096. The formula says it stops at 0.000028. **A live tick that looks dead**, trap (c) backwards.
- Still solid, T = 3: 0.133 down to 0.0024. Dies. At T = 5 it lives, 0.6331.
**Traps.** (a) the budget is a rule of the model, the tick is not put in. (b) none. (c) see above.
Script: l3_budget.py.
