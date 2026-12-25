# BUILD, side A, first half. Swap 1: the trembling
25 December 2026. AI-assisted (Claude). No search made. KNOWN = from memory. Errors in brackets are one standard error.
**Bold form (stays):** the swings' own shaking holds the slowest tick up even when they can turn together, and that same shaking is what pushes flat space off the 60 degree line.
Cards used: B22, B31 (block between kept and left out), B72 (gap as stiffness), B19 (wall rises with the drive), B63 (a length seen only as a running).

**Where it stands.** H1: every run agrees, row and sheet. H2: the wall is real and the tick lives on the 2D sheet at fixed coupling, but the "other swings" do not build the wall. They push the other way. The constant swings shake EACH OTHER, which is H1 with two rooms.

## H1. Rooms that can turn together
### Few rooms (COMPUTED, upper bounds on levels, s1, s1b)
Tick above the lowest state. "Odd" = one room changes sign when flipped (kept for good, cannot move). "Turning" = L=2, all rooms even. "Unturned" = L=0, all even.

| open row | end room odd (L=1) | turning L=2 | unturned L=0 | basis |
|---|---|---|---|---|
| 2 | 1.6066 | 2.7260 | 2.4890 | K=14; K=10 gives 1.6077, 2.7301, 2.4943 |
| 3 | 1.4536 | 2.662 | 2.446 | first K=6, others K=8; K=6 gives 2.725, 2.533 |
| 4 | 1.571 (not settled) | 2.985 (not settled) | 2.834 (not settled) | K=4 only |

- Lowest level of all, 2 rooms: 4.22142. For 3 rooms with all pairs tied: 8.23350, half of it 4.11675; KNOWN value for the constant swings of SU(2) in 3 directions 4.11672; first unturned scalar 6.389 against KNOWN 6.386. Good check of the code.
- In every case run, (i) all states: slowest is one odd END room. (ii) unturned only: slowest is even, higher.
- More odd rooms cost more: 2 rooms 2.489 (both odd) against 1.607; 3 rooms, K=4: 2.92 to 5.24 against 1.54.

### Long rows (COMPUTED, world lines, s3)
| rooms | ring: one odd | ring: turning | open: end odd | open: turning |
|---|---|---|---|---|
| 4 | 2.210(19) | 3.82(11) | 1.473(58) | 2.81(9) |
| 8 | 2.231(30) | 3.85(16) | 1.528(52) | 2.97(20) |
| 16 | 2.241(34) | 3.87(18) | 1.334(75) | 3.93(46) |
| 32 | 2.269(47) | 3.47(19) | 1.485(124) | 3.74(60) |
| 64 | 2.243(34) | 3.84(28) | not run | not run |

### Sheet (COMPUTED, periodic, four neighbours, s2)
| side | one odd | whole-sheet turning | turning, longest wave | V Q^2/size^2 (order would grow with V) |
|---|---|---|---|---|
| 3 | 2.951(23) | 5.15(10) | 5.86(13) | 1.313(6) |
| 4 | 3.018(30) | 5.02(14) | 5.41(14) | 1.313(6) |
| 6 | 2.959(37) | 5.10(21) | 5.69(18) | 1.309(11) |
| 8 | 3.027(46) | 5.17(27) | 5.88(23) | 1.320(12) |
| 12 | 3.020(70) | 4.86(46) | 5.76(34) | 1.292(15) |

Open 8 by 8 sheet, a corner odd: 1.77(21), noisy: the slowest place is a corner.
Check: 1 by 2 periodic sheet counts its link twice, so ticks must be 2^(1/3) x the two-room ones: 2.034(23) and 3.41(5) against 2.024 and 3.435.
Time step 0.04 or 0.05, one value each, not taken to zero.

### The run that could have killed it: the same code sees a turning tick die
Hold the size of each swing stiff by hand, + 3(|x|^2 - 3)^2. Turning tick (latest times) at side 3, 4, 6, 8: 0.694(37), 0.521(38), 0.309(39), 0.247(23). Order V Q^2/size^2: 4.2, 7.0, 14.5, 24.9. It lines up and the tick dies. Take the stiffness away and none of that is seen.

### Why (EXACT within product states; ticks from small shaking about them)
Give each room its own state, z neighbours. The room then feels a pure spring, M = z(tr S - S), S = spread of a neighbour. Lining up along one line needs s_long, s_side with s = 1/(2 omega): dividing the two conditions gives 2 r^2 = r + 1, r = s_long/s_side. Only r = 1 (or -1/2, not allowed). For n directions: (n-1) r^2 = r + (n-2), again only r = 1. With three spreads all different: s_i^2 (T - s_i) equal for all i allows at most two values, so that is covered.
**So they never line up, at any z.** z can be scaled out: omega^3 = z. Lining up costs too much side shaking.
Ticks this gives: one odd 2 z^(1/3); turning sqrt(12) z^(1/3), against 4 z^(1/3) with no ties between rooms.

| | one odd, hand | run | turning, hand | run |
|---|---|---|---|---|
| ring z=2 | 2.52 | 2.24 | 4.36 | 3.8 |
| sheet z=4 | 3.17 | 3.00 | 5.50 | 5.1 |

The hand value gets closer as z grows. Softening needs 16 to fall to 0; the ties take only 4 of it.
**Traps.** (a) no mass, box or field. (b) strength 1, 2 or 4 neighbours. (c) flat from 4 to 64 in a ring, 3 to 12 on a sheet, about one room of memory. Not a proof.
**What H1 does not have:** a knob. Strength g only rescales every tick by g^(1/3), so there is no gentle limit to test. The flips are per room, which real doors do not have.

## H2. The wall for the constant swing
Constant swing C/L on every door. The two charged parts of each other swing then see wave number k + C/L. W(C) = sum of their frequencies. L x W, C along one side (s4):

| mesh | L | C=0.5 | C=1 | C=pi | C=2pi | others only, C=1 |
|---|---|---|---|---|---|---|
| square sheet | 8, 64, 256 | 0.4620, 0.4612, 0.4612 | 0.8475, 0.8445, 0.8445 | 1.598, 1.587, 1.587 | 0 | -0.1519, -0.1555, -0.1555 |
| triangle sheet | 8, 64, 256 | 0.2646, 0.2645, 0.2645 | 0.4812, 0.4810, 0.4809 | 0.888, 0.887, 0.887 | 0 | -0.0960, -0.0964, -0.0964 |
| cube | 8, 32, 64 | 0.9275, 0.9248, 0.9247 | 1.708, 1.698, 1.698 | 3.254, 3.213, 3.211 | 0 | -0.291, -0.302, -0.302 |

- **There is a wall, its height goes as 1/L, and it comes back to zero at 2 pi:** a second resting place, 2^d in all.
- **BROKEN AS WORDED: "the other swings tremble harder the larger it is".** Leave out the constant swings themselves (k=0) and the rest tremble LESS: L x W = -0.1553 |C|^2 (square), -0.0969 (triangle), -0.3009 (cube; KNOWN -0.30105). They push it out. The whole wall, +|C| near zero, is the constant swings holding each other: H = p^2 + |C1 x C2|^2, the two-room problem of H1.
- **Circle turns:** C drops out of every frequency. Wall 0 at every C and L. EXACT for small swings.

### Tick of the constant swing alone (EXACT scaling, two-room and three-room numbers from H1)
Sheet: tick = (1/2) t (g/L)^(2/3), t = 2.489 (unturned). Cube: tick = 1.899 g^(2/3)/L. Both die at fixed g. On the triangle sheet: 0.2752 t (g/L)^(2/3); the reading is cos = 1/2 - tick^2/4, so off the line by 0.117 (g/L)^(4/3).
On the sheet g^2 L grows by itself, so the constant swing alone stops being the right picture near g^2 L = 1. With the others' push (first order in 1/x, x = g^2 L) the tick is lower: x = 0.2: 3.67 down to about 2.7; x = 0.4: 2.31 to about 1.5 (basis not settled there).

### All swings kept: SU(2) doors on a square sheet, coupling FIXED, L grows (COMPUTED, s5)
Tick / g^2. "Even" = what plain small loops can reach. "Flux" = odd under a flip once round the sheet. Values at 3 to 4 steps in time where the errors allow, 2 steps for the four largest L of the second run; these read high if not settled.

| coupling | L | g^2 L | even | flux |
|---|---|---|---|---|
| b=20 | 2 | 0.4 | 2.09(5) | below 0.11 |
| | 4 | 0.8 | 1.06(7) | below 0.17 |
| | 8 | 1.6 | 0.94(4) | 0.27(1) |
| | 12 | 2.4 | 1.07(8) | 0.33(2) |
| | 16 | 3.2 | 1.23(11) | 0.42(2) |
| b=6 | 2 | 1.33 | 0.86(6) | 0.155(3) |
| | 4 | 2.67 | 1.32(8) | 0.310(8) |
| | 6 | 4.0 | 1.63(6) | 0.459(12) |
| | 8 | 5.33 | 1.61(14) | 0.686(26) |
| | 12 | 8.0 | 1.60(14) | 1.13(3) |
| | 16 | 10.7 | 1.70(14) | 1.43(7) |
| | 24 | 16 | 2.0(4) | 2.4(4) |

**Before and after:** the even tick falls as the constant-swing law says, turns round near g^2 L = 1 to 1.6 at about 0.9 g^2, climbs, and levels near 1.6 to 1.7 g^2. KNOWN endless value about 1.58. The two couplings fall on one curve. The flux tick grows with L, about 0.13 g^2 per unit of g^2 L at the large end (KNOWN 0.112).
**So on the sheet the tick does not die at fixed coupling.** Trap (b): g is fixed, though g^2 L grows because lengths are measured in 1/g^2. Trap (c): flat from 6 to 16 within 10 per cent. This is KNOWN behaviour, seen again here, not proved.
**Circle doors, same code, b=3 (s7), L = 4, 6, 8, 12, 16:** pair of waves 2.57(40), 1.95(13), 1.60(7), 1.04(4), 1.00(6): sinking, on this b and these sizes. Flux tick flat, 0.18 to 0.20, against the free-turner value 1/(2b) = 0.167: no wall is needed for that, only that the circle closes. A closed circle on a sheet is KNOWN to keep a tiny tick at every coupling; far below what this run can see.

### Three directions, coupling running (hand formula, s8)
1/g^2 = (11/(12 pi^2)) ln(1/(Lam L)). Tick x L rises: 2.00, 2.20, 2.52, 3.18, 4.32 at Lam L = 0.0001, 0.001, 0.01, 0.1, 0.4 (frozen g: 2.00 throughout). The tick itself still falls through all sizes where the formula can be trusted. It turns round only at ln(1/(Lam L)) = 1/3, where g^2 = 32: outside the formula. **NOT shown: that the tick lives in three directions.** The running slows the death; in this formula alone it does not stop it.

## Strongest form left standing
1. Swings that shake freely in size never line up, so turning together brings back no slow tick, on a row or a sheet. (COMPUTED; EXACT in product states at any number of neighbours.)
2. What holds the constant swing is the constant swings' own mutual shaking, two rooms of H1. The rest of the mesh pushes it outward. The two together make a wall of height 1/L with 2^d resting places.
3. On a sheet of doors that do not commute, at fixed coupling, the tick dips and comes back.

## GUESS
The turn-round is where the shaking lets C cross from one resting place to the next, so the misfit fills the sheet instead of sitting still. Test: hold the flux tick at zero by hand (forbid the crossing) and see whether the even tick then keeps falling as L^(-2/3).

## Best places for B to hit
Time step in H1 (one value). Late-time readings on the b=20 even tick, still drifting down. The sheet beyond 12. Triangle doors were not run in full; the cos 60 reading there is the hand formula only. H1's per-room flips: replace |x_i cross x_j|^2 by something without them.

Scripts: s1_few_rooms.py, s1_run.py, s1b_run.py; sheet_mc.c, sheet_mc2.c, s2_sheet.py, s2_sheet2.py, s2_run.py; s3_rows.py; s4_wall.py; ym3.c, ym3b.c, s5_doors.py, s7_circle_doors.py; s6_effective.py; s8_running.py. Door outputs: s5_b20a.out, s5_b20b.out, s5_b6a.out, s5_b6.out, s7.out.
