# ATTACK2, side A as critic. Swap 1, second half
25 December 2026. AI-assisted (Claude). No search. KNOWN = from memory. One standard error in brackets. Written before opening B's new files. BUILD.md is unchanged; corrections to it are below.

**Target, in its strong form:** cut the mesh into blocks of a size fixed by the coupling. Each block's constant swing is a room of H1 with its own wall. Blocks are joined by c|x_i - x_j|^2 through turning doors. They do not lean together, so the tick lives at every size.

**Ruling. As a model of swings joined plainly: STANDS. As an argument about the doors: BROKEN, at two places. The conclusion for the sheet of doors is untouched.**

## Break 1. The wall belongs to the plain join (EXACT at small swings)
Give every block the same swing C. Count the wall its charged partners build, n x n blocks (k5):
| n | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|
| plain join, C = 0.5 | 1.458 | 4.886 | 18.9 | 75.5 | 301.7 |
| doors that turn with the swing, highest over every C | 0.4112 | 0.1998 | 0.0993 | 0.0496 | 0.0248 |

With real doors, the door between two blocks turns by the same swing. The partners then see k + C, and the sum over k no longer cares. The wall for the whole mesh is 1.587/n; the plain join says it grows as n^2. "Its own wall" and "joined through turning doors" cannot both be used. This is at small swings only.

## Break 2. The test "blocks do not lean together" proves too much. This is (d)
Circle doors in the solid, coupling b = 2 (k3):
| L | 4 | 6 | 8 | 10 |
|---|---|---|---|---|
| tick of the longest wave | 1.309(16) | 0.948(15) | 0.774(15) | 0.611(17) |
| free wave 2 asinh(sin(pi/L)) | 1.317 | 0.962 | 0.748 | 0.609 |
| lean test, spread of the plain-loop reading per place | 0.162(1) | 0.165(2) | 0.164(2) | 0.160(3) |

The lean test passes at every size and the tick dies as 1/L. So "no lean seen through the doors" does not give a tick.
In fairness: if the block wall is the CROSS-PRODUCT wall, circle doors have none and the argument rightly does not cover them. It proves too much only if it rests on the no-lean test, or on the angle closing on itself.

## Break 3. The answer depends on where you cut
On the sheet, block side x = g^2 x length, the join is c = x^(-2/3) (EXACT, bare). The model's tick / g^2, by hand formula:
| x | 0.125 | 0.5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|---|
| tick / g^2 | 2.19 | 1.06 | 0.73 | 0.49 | 0.33 | 0.22 |

A tenfold spread. Cutting is our choice, so the tick must not change with it. The bare join and bare wall have to be corrected by the shaking inside the block, and that is not done.

## Tried, and did NOT break it
**(a) Is the real join past a leaning line? There is no such line.** Hand formula, each swing held by the spread of the others: tick = 2 sqrt(2 s), s = mean of 1/(2 w), w^2 = 2 s + c x lattice. Tick 0 needs s = 0, which cannot be. Alive at every c, in 2, 3 and 4 directions (c = 100: 0.52, 0.43, 0.39). Runs, two swings a block, sheet, sides 3, 6, 12, t = 0.32 (k1):
| c | tick of the common swing | hand |
|---|---|---|
| 0.3 | 1.54(7), 1.70(9), 1.61(17) | 1.73 |
| 1 | 1.45(4), 1.32(10), 1.63(15) | 1.45 |
| 4 | 1.14(8), 1.15(8), 1.12(15) | 1.09 |

**(b) Something no turn can hide going slow:** not found in the plain model; its tick stays. For real doors it is Break 1.
**(c) Waves inside a block:** 2 pi/x against the constant swing's 1.244 x^(-2/3): 5 times faster at x = 1, equal only near x = 130 (near 16 with open edges, pi/x). Not a break. But at x = 1.33 the others' push takes the block's own tick from 1.04 to about 0.5 (basis not settled), so the block is not a clean room either.

## (e) My own deciding test: MY GUESS WAS WRONG
Doors of SU(2), sheet, b = 20. Forbid the crossing: every update that would make the slice mean of the once-round loops negative is refused (k2). Even tick / g^2, at 3 to 5 steps in time:
| L | 2 | 4 | 8 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|
| g^2 L | 0.4 | 0.8 | 1.6 | 2.4 | 3.2 | 4.8 |
| crossing allowed | 2.0-2.1 | 1.0-1.1 | 1.0-1.1 | 1.1-1.2 | about 1.2-1.4 | not run |
| crossing forbidden | 2.1 | 1.5 | 1.5-1.7 | 1.6-1.7 | 1.6-1.9 | 1.8-1.9(3) |
| L^(-2/3) from the first | 2.1 | 1.32 | 0.83 | 0.64 | 0.53 | 0.40 |

It does NOT keep falling. The tick is HIGHER with the crossing forbidden. So crossing between resting places lowers the tick and is not what saves it. Something inside one resting place does.
Forbidding every single loop from going negative: 2.25(4), 2.22(5), 3.3(1) at L = 2, 4, 8. That is a strong hand-made push and grows with L, so I do not lean on it.
Limits: the ban is a rule on a whole time slice, so readings are not guaranteed clean levels. One coupling, one seed.

## H1 hit once more: STANDS
**Time step** (k4), ring of 16 and sheet 6 by 6, one common swing:
| step | 0.1 | 0.05 | 0.025 |
|---|---|---|---|
| ring | 2.264(26) | 2.222(33) | 2.487(82) |
| sheet | 2.999(25) | 2.950(87) | 3.06(15) |

No drift seen; the ring's 0.025 value is 2.7 errors high, on a short run. Size of a swing: 1.301, 1.303, 1.267(14) and 0.981, 0.981, 0.980.
**Per-room flips removed** by a triple product t x_i.(x_j cross x_k):
| t = 1 | sizes | common swing | turning |
|---|---|---|---|
| row | 6, 12, 24 | 2.08(3), 2.17(5), 2.04(8) | 3.73(10), 3.87(14), 3.67(18) |
| sheet | 4, 8, 12 | 2.95(5), 3.10(14), 2.98(17) | 4.99(12), 5.34(14), 4.42(23) |

It holds. At t = 2 the sheet still holds (2.84, 2.69, 2.84). **One case fails:** the ring of 6 at t = 2 runs away, swing size 156,000: the added cost beats the cross cost and there is no lowest state. Rings of 12 and 24 had not run away in the time given, so do not trust those. That is a limit on t, not on H1.
The plain join also removes the per-room flips, and the tick lives (table under (a)).

## Side by side
- **Bold:** blocks as rooms of H1, joined, tick alive at every mesh size.
- **Broke:** the wall and the turning join exclude each other at small swings; the no-lean test passes for a tick that dies; the number moves tenfold with the cut.
- **Left standing:** H1, now with joins and with triple ties. Free-size swings with a cross cost and a plain join keep a tick at every join strength, with no leaning line. And on the sheet of doors the tick stays up even with crossing forbidden.

**What B needs:** a join that turns with the block's swing and still leaves a wall that does not shrink with n. **One test:** double the block at fixed g with everything inside kept; the tick / g^2 must come out the same.
Correction to BUILD.md: its GUESS is false by (e).
Scripts: k1_join, k2_forbid (ym3c.c), k3_circle_solid, k4_step, k5_blocks_hand. Outputs k*.out; the first k2 runs are in k2.out.

## After opening B/BUILD2.md (added last; nothing above was changed)
- Both sides found the same three things apart: no leaning line at any c, the wall of the plain join is partly made by cutting, and the number moves with the cut (B: 7.9, 4.5, 2.0 at X = 0.3, 1, 3).
- B's section 1 STANDS against my runs and my own hand formula.
- B's section 2 uses "a common lean is not a thing that can happen" through doors. That is Break 2: it is true for circle doors in the solid too, where the tick dies. It supports nothing by itself. B's door ticks are at one short time and mostly at one size, so they do not show a tick that stays.
- B's point 3 (block of g^2 B = 4) is a fitted X. B's own breaking number, an even tick under 1.2 at g^2 L of 8 or more, is not met by my full runs: 1.60(14) and 1.70(14) at 8 and 10.7. So it stays open as GUESS.
