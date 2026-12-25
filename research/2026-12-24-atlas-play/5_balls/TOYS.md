# Toys, lane 5_balls (24 Dec 2026). AI-assisted (Claude)

## 1. The swing that is open and still never empties
**Object.** His swing (L cells, mirror at one end), its other end opened onto a tree with q new lines at every node, all branches equal.
**Move.** Take away the end instead of choosing one. Nothing returns from an end, because there is none.
**Map.** One node, q lines out -> one of his faces, step z = q, Gamma = (q-1)/(q+1), returns Gamma^2, passes 1 - Gamma^2. Tree -> an endless row of faces all stepping the same way. EXACT (slopes balance at the node), checked: 4/9 and 5/9 at q = 5.
**What comes out.**
- Wall: the endless tree returns everything slower than k = arcsin Gamma (sin^2 k = Gamma^2, the shape of B39's critical angle; cos k = sqrt(1 - Gamma^2) = 2 sqrt q/(q+1) is the known walk value of the tree). 41.81 deg at q = 5, exactly 30 deg at q = 3. EXACT; the spectrum itself is KNOWN.
- Held for ever = still part + ringing rungs. Still part L/(L + 1/(q-1))^2. EXACT; COMPUTED: q = 5, L = 1, 2: 0.640000, 0.395062 = 16/25, 32/81. All 18 runs match to about 1e-4 or better.
- Long swing, light put in one cell: keeps (2/pi) arcsin Gamma. 1/3 at q = 3, 0.4646 at q = 5 (L = 40: 0.4630). EXACT as a limit.
- One face, then a plain matched line (his T2): 0. Three nodes, then a plain line: 0.00004 late in a 6000-step run. Each further node slows the last leak 5 times. COMPUTED. Finite depth = delay, endless = kept (B182). 
**Why.** A steady flow out into the tree costs finite energy: the whole outside resists only 1/(q-1). KNOWN for walks and resistor trees.
**Scripts.** node_is_a_face_01.py, swing_on_a_tree_02.py, what_the_swing_keeps_07.py

## 2. At the wall, size and phase trade places
**Object.** The tree's return, read at its mouth, reference 1/sqrt q.
**Map (B196, B199, B90 acting on it).** Going out one generation is a 2 by 2 step with trace c = 2 cos k / sqrt(1 - Gamma^2). |c| > 2: one solution dies outward, all light returns. |c| = 2: Jordan block. |c| < 2: it turns.
**Numbers.** Below: phase of the admittance frozen at -90 deg, size runs. Above: size frozen at 1/sqrt q for every k, phase runs. On the Smith chart: round the rim, then straight down the imaginary diameter through the centre. EXACT; COMPUTED |Y| sqrt5 = 1.0002 to 1.00001 over k = 0.732 to 1.5. The delay of the return grows as distance^(-1/2), constant 1.003 (COMPUTED).
**Twins (EXACT).** c^2 is the tr^2/det of Two Trees: 36/5 for his boosts is the tree at rate zero, 4/5 for the turns is the tree at cos k = 1/3. The line 4 between them is this wall.
**Scripts.** node_is_a_face_01.py, what_the_swing_keeps_07.py

## 3. The wall is not an average
**Object.** The same row of faces; only the signs of the steps are changed.
| row | slowest swing |
|---|---|
| all up, 10 / 40 / 160 / 640 faces | 0.7739, 0.7330, 0.72994, 0.72974 (wall 0.72973) |
| one face taken out | 0.5880 from 40 to 640 faces |
| one face turned over | 0.3313 from 40 to 640 faces |
| 95 percent up at random, 50 to 1600 | 0.331 falling to 0.112 |
| up then down | dies exponentially |
| up, down, up, down | 0.0036 at 640, wall moved to the quarter turn |

COMPUTED. Fall of the random rows about N^(-ln q / (2 ln(p/(1-p)))): argued from the longest downhill run, fits within 3 percent at p = .95 and .65, 10 to 21 percent off at .8 and .9.
**Quarter turn (B186), EXACT.** Multiply cell n by i^n: all-up becomes up-down-up-down. The held light agrees at every one of 2000 steps, difference 0.0e+00 (even swings same mirror, odd swings opposite mirror).
**Leaf spring, EXACT.** On a cut tree the wall survives if the leaves are stiffer than s* = sqrt q arcsin Gamma. Free leaves let the slowest swing die as 2 sinh(ln q / 2) q^(-n/2).
**Scripts.** steps_signs_03.py, uneven_branching_08.py, node_is_a_face_01.py

## 4. A row of clocks on one beam: loss is an offset, and past the match every clock moves half a tooth
**Object.** Clocks with rates n d, all hung from one lossy beam of strength g. kappa = pi g / d.
**Map (B97, B153).** The whole row is one line of light with one load at its end, returning (1 - kappa)/(1 + kappa). EXACT for an endless even row: tan(pi E / d) = -i kappa.
- kappa < 1: rates stay, each loses (d/pi) artanh kappa = (d/2pi) tau, tau his offset 2 artanh a with a = kappa.
- kappa > 1: loss (d/pi) artanh(1/kappa), and every rate sits half a tooth over. Harder grip, less loss. The sign of the return is the half tooth.
- springy beam: shift (d/pi) arctan kappa. Same dial, an angle in place of an offset.

**Numbers, COMPUTED, 401 clocks.** kappa 2/3: loss 0.25594, exact 0.25615, shift 0. kappa 3/2: 0.25662, same exact value, shift 0.5009. Fixed band, fixed g: match expected at 31.8 clocks; one clock breaks away between 32 and 34, and at 64 it carries 79 percent of the loss. Uneven rates smear the match out. The general effect is KNOWN (superradiant and trapped states).
**Script.** row_on_a_beam_06.py

## 5. The escapement buys exactly 1/Gamma, and the turns of one ball
**Object.** A walker on the tree. Escapement = a passed tooth cannot come straight back.
- Plain speed per step = Gamma, spread = 1 - Gamma^2. EXACT; COMPUTED at q = 5: 0.66678, 0.5512.
- The ratio plain/escapement stays Gamma after the tree is put in the ball, whatever the crowding: 0.66671 +- 0.00021 (three axes), 0.49970 +- 0.00024 (two). EXACT reason: both walkers run out along the same endless branches.
- Same tree as turns of one ball: the walk value of a frame that turns stays under 2 sqrt5 for all 120 frames j = 1/2 to 60 (largest 4.46868, limit 4.47214), while a cut tree with free leaves falls from 0.146 to 0.0002 between 37 and 23437 nodes. The bound is KNOWN (Lubotzky, Phillips, Sarnak).
- Odd one: 143.13 deg, quaternion 1 + 3u, norm 10, also keeps all 90 frames tried under 2 sqrt5; 143.6 deg does not. COMPUTED. GUESS: it is the norm-5 step wearing an extra quarter turn, (1+u)(2+u) = 1+3u.

**Scripts.** walker_escapement_05.py, turns_in_a_ball_04.py, second_good_turn_09.py

What it makes me see: the wall arcsin Gamma stays put as the tree grows because every single step opens outward and the ends are held, so there is no flat or downhill stretch for a slow swing to live on; one bad stretch moves it to a lower place that also stays put, and bad stretches whose length grows with the size take it to zero.
