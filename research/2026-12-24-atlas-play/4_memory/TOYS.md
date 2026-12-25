# Toys from the land of memory
AI-assisted (Claude), 24 December 2026.
One object throughout: a chain of reflecting steps, step offset t, a hidden angle in every seam. Total offset tau, Smith Gamma = tanh(tau/2) (B97, B153), through-current T = 1/cosh^2(tau/2).

## 1. Clocks inside clocks: the size forgets each direction, the echo keeps every one
**Move.** Give each step a hidden sign, + or -. Build a word from a word: outer order u, inner order v, steps u1 v, u2 v, ... Reverse one level only.
**Map.** Block = [[al, be],[be*, al*]], be = |be| e^{i chi}. Reversal sends chi to -chi. The matrix diag(e^{i chi/2}, e^{-i chi/2}) commutes with every seam and every sign flip, so chi leaves the block and comes out as one turn of the whole echo.
**EXACT.** The offset is the same for every choice of reversals. The echo phase is a constant plus the signed sum of the level turns, one sign for each level. This is B203 in a new place: route in the size, signs in the phase.
**COMPUTED.** 243 steps, 5 levels, 32 words: offsets agree to 3e-14, 32 different echo phases, signed sum good to 2e-14, and one more step gives 32 different offsets. All 262144 words of length 18: 65770 sizes, exactly the nested classes, and the same for every length 2 to 18 (residues modulo three primes, the trick of B106).
**At the wall (COMPUTED, 60 digits).** Take a word whose two ends differ, and its reverse. Offsets equal to 60 digits at 138.016. Echoes exactly half a turn apart. One more step splits the offsets by 0.864162, the same at offset 24 (0.864175), 70 and 138. If the two ends agree, the split dies: 4e-6 at offset 23. This is B108 with a wall as thick as you like.
**Loss (EXACT, checked).** Loss in the seams never shows the order in the through-current, but it moves the order into the echo's size: 0.259 against 0.650 for a pair that was 0.614 and 0.614.
**KNOWN neighbours, from memory, not looked up.** Different sets with equal diffraction patterns.
**Scripts.** 04, 07, 09, 10, 11.

## 2. Can memory make electricity faster? One place: more, but late. Spread out: more, and on time
**Move.** Split a wall. The helper learns the hidden seam angles.
**EXACT.** Lateness at any seam = T x (cosh tau_left + cosh tau_right)/2, with an empty seam = 1. It is the average of the first part and the last part. 300 random chains agree by finite differences to 1.1e-9.
**One seam, walls A and A.** Current over lateness = sech A for every hidden angle. Eight bits at A = 8 lift the average current from 0.00067 to 0.160, 238 times, and the lateness by the same 238. About A/ln 2 bits open it fully. A band of colours sweeping one whole turn gets gain 1.00.
**Many seams.** With T = 1 the walk in the Smith disk is a closed polygon and the lateness is the sum of cosh(distance from start). Keep the walk near home. Same wall, total offset 20, always T = 1:

| pieces | 2 | 3 | 4 | 6 | 10 | 40 |
|---|---|---|---|---|---|---|
| lateness | 11013 | 786 | 149 | 35.9 | 18.3 | 40.4 |
| empty road | 1 | 2 | 3 | 5 | 9 | 39 |

The extra over the empty road falls towards L^2/8N. (COMPUTED minimum of a convex problem; T and lateness then measured on the rebuilt chain.)
**Reading, GUESS.** Memory does not push. It is a valve, and it is quick only when it sits all along the road. The cost, kT ln 2 for each erased bit, is KNOWN and was not simulated.
**Cards acting.** B158 (size paid in rarity), B182 (delay is not trapping), B98 (composition). KNOWN: resonant tunnelling and dwell time.
**Scripts.** 02, 08.

## 3. One bit holds the door, if the present keeps one number
**Move.** Fresh random angle at every seam. Three helpers.
**COMPUTED, step offset 1, 4000 seams, 4000 chains.** No memory: mean offset 961. Six bits a seam and a perfect plan but no record: mean T 0.9986 at 10 seams, 0.745 at 4000, still falling. One bit a seam and one kept complex number, the running Gamma: mean T 0.80 at 10, 100, 1000 and 4000 seams.
**Threshold, EXACT for the drift.** One bit holds steps up to the root of 2 log cosh(a/2) = (4/pi) Ti2(tanh(a/2)), a* = 2.0904. Two bits: 3.6915. Each extra bit adds close to 2 ln 2. Above it (a = 3, one bit) the offset runs away: 2571 at 4000 seams.
**Map.** Gamma is the predictive state of dirac-time-lean: the smallest present that decides the next step. KNOWN neighbour: the data-rate rule of control theory.
**Limit.** The kept number is taken as exact.
**Script.** 05.

## 4. The current is the memory
**Move.** Hide an angle in a mirror at the far end and listen at the front.
**EXACT.** The average over the circle of log(how much of the angle's motion survives) = log|t t'|, in times out. For a lossless wall it is log T. One angle in the circle is stretched by e^{+tau}, one shrunk by e^{-tau}, and the plain average is always 1.
**COMPUTED.** Agrees to every printed digit for N = 1 to 14 and with loss. Weaken one direction and T changes while memory follows the round trip (B202). Amplify until the back echo passes 1 and it breaks: 0.630 against -0.642. A clock with q ticks misses by (2/q) log|1 - r^q|: averaging over q ticks leaves only the q-th power, the double cover of B187 with q sheets in place of two.
**Script.** 01.

## 5. What the middle can still say through two thick ends
**EXACT.** Twice the through phase = front echo + back echo + half a turn. So with the two echoes held, the middle has one sign left.
**COMPUTED.** 200 random middle sites, ends of 60: a coin, share 0.495. Turn one middle angle once: the back echo makes one whole turn, the front none, the through-wave one half. The turn goes to the thinner side and hides in a window of 2.2e-8 of the circle for walls 20 and 19. It stays a whole turn.
**KNOWN neighbours.** Quantised pumping.
**Scripts.** 03, 08.

What it makes me see: the size of a record can die to nothing while three things do not move at all: a whole turn, a sign between two ends that differ, and the split that the next step makes; they stay because they live on the rim of the Smith disk, where every further step only stretches the distance and has no way to undo an integer or a half turn. And a chain that keeps one honest number about where it stands, with enough bits for each step, stays open at any length because its walk is pulled home faster than chance pushes it out.
