# Toys from 8_flow

## 1. The half piece that will not leave
**Object.** L x M rooms, a rank-one projector in each, doors sigma_z one way round and sigma_x the other.
**Move.** Stretch the B194 bow tie and the misfit dies. Fill the loops in with rooms and it stops dying.
**Map.** B137 misfit -> twice the trace of the quantum metric. B1 gives trace g >= |curvature|, so E- >= 2 |total loop phase|. sz sx = -sx sz makes that phase a half turn plus whole turns. So the smooth floor is 2 pi. B94: the same misfit per room dies.
**Numbers.** 4.0000, 5.8687, 6.1829, 6.2581, 6.2721 at L = 2, 4, 8, 16, 24. L^2(2 pi - E) = 6.408 at L = 24; 6.406 predicted from the exact field. Floor 5.9519, 5.9523, 5.9523 at 4x8, 4x16, 4x32.
**Mark.** EXACT for smooth fields, from B1 and the door sign. EXACT on rooms, weaker: E- >= L^2(1 - cos(pi/L)) >= 4 for L >= 2, since every component flips sign one way round. That the rooms' own floor climbs to 2 pi: COMPUTED. KNOWN in physics as a fractional instanton with twisted ends.
**Script.** doors.py, t1_sheet.py

## 2. A floor that measures distance to a whole number
**Object.** Fibre C^r, doors clock and shift^d, rank k in each room.
**Map.** B8: floor = distance to the lattice. Here E- floor = 4 pi x (distance from kd/r to the nearest whole number).
**Numbers.** 20 cases for r = 2 to 8, run at L = 5 and 8 and carried on in 1/L^2. All within 0.0013. For r = 8, d = 3: ranks 1, 2, 3, 4 give 4.712, 3.142, 1.571, 6.284. Rank 3 almost fits, since 9/8 is near 1.
**Mark.** Lower bound EXACT (smooth). Reached: COMPUTED. GUESS: the ranks that nearly fit are the denominators of the continued fraction of d/r, the same chains as in the seiberg-witten harmonic chain file.
**Script.** t3_table.py

## 3. The event is a straight line in the offset
**Object.** The exact best field, w = sqrt(k) sn(u), on a strip a rooms wide.
**Map.** w's two parts are the weights in the two halves of the room. tau = ln|w|^2 is their log-odds (B151). Gamma = tanh(tau/2) is the Smith coordinate (B97, B189). Doors: sz sends w to -w, sx sends w to 1/w, which is tau -> -tau.
**Numbers.** tau climbs 0.19635 = 2 pi/32 a row, the same at 40 rows before and 40 after. Gamma matches to five places. 99.5 per cent of the misfit sits within 32 rows. Only odd powers of w fit, with 1, 3, 5 times 2 pi.
**Mark.** EXACT field, COMPUTED check.
**Script.** t2_exact.py

## 4. Tilt the doors: one floor climbs, one waits
**Object.** Same sheet, the two half-turn axes set at angle beta.
**Numbers.** Climbing road: each doubling of L adds pi x^2 ln2, x = 2 beta/pi. Seen 0.0269, 0.1076, 0.2421, 0.4303 at 10, 20, 30, 40 degrees; predicted 0.0269, 0.1075, 0.2420, 0.4301. Waiting road: 5.5849, 4.8857, 4.1827 at 80, 70, 60 degrees against 4 beta = 5.5851, 4.8869, 4.1888. 4 beta is the leftover turn at the corner.
**Mark.** COMPUTED. GUESS: the true floor of an endless sheet is 4 beta for every tilt, since a logarithm must pass it. At 40 and 45 degrees the roads cross by L = 64. At 10 degrees they would cross only near L = 10^7.
**Script.** t5_tilt.py, t7_tilt_log.py, t8_branches.py

## 5. Swapping the books asks about odd and even
**Object.** The opposite book E+ on the same sheet (B183, B187).
**Numbers.** Excess over a perfect mirror. Turning doors: 6.1829 on 8x8, exactly 0 on 9x9, 4x5, 8x9, 5x8. Plain doors: 0 on 8x8, 9.770 on 9x9.
**Map.** An odd side multiplies its door by -1. -Rz and -Rx both keep the sigma_y direction, so sigma_y fields sit mirrored everywhere for free. What frustrates one book frees the other.
**Mark.** The zeros are EXACT. The rest COMPUTED.
**Script.** t1_sheet.py

**What it makes me see.** The total loop phase stays put as the sheet grows, because the two doors fix it to a half turn whatever the rooms do, and in two dimensions the misfit needed to carry a phase does not depend on size. This is a floor on the misfit of a still field, nothing more.
