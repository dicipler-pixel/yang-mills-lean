# 2_walls: best things

Chain, letters and reading list are in NOTES.md. "Formula" means the paper's ladder with i u replaced by M = m + i gamma. The formula itself is COMPUTED, not proved; statements marked EXACT are exact about the formula.

## 1. With a mass the ladder leans, and that is why the exit moved
- **Move:** give the opened chain a mass.
- **Map:** level j goes to Gamma_j = tanh(eps_j/2), eps_j = j Delta + omega, Delta now complex. Each step up also turns by Im Delta. One shared phase becomes a screw thread. The other end of an odd block carries (j + 1/2) Delta - omega.
- **Numbers (COMPUTED, W06):** 60 random complex masses, odd block of 121 sites, both ends: worst level miss 3.3e-11.
- **The open massive exit (COMPUTED, W02, W06), v = 0.5, w = 1, m = 0.4:**

| endpoint filter | formula | matter-disk record |
|---|---|---|
| 1e-6, 1e-8 | 0.271637 | 0.271637 |
| 1e-9, 1e-10 | 0.169170 | 0.169170 |
| 1e-12 | 0.122792 | 0.122722 here, 0.122791 in the GPT edition |

- Each drop is the next level of the leaning ladder reaching a quarter turn. Taking the filter delta to zero, gamma_exit x ln(1/delta) tends to 3.930 (measured 3.921 at 1e-640). So for m not zero there is no exit without a filter: far enough out, some level is always past the rim. Only m = 0 crosses all at once.

## 2. The offset is the product of the whole ladder
- **Move:** multiply every Smith coordinate, both ends (B97), and set it beside the offset (B151, B153).
- **Map:** product of all Gamma_j = M / sqrt(E0 Epi) = tanh(tau/2), tau the odd block's offset; signs alternate with block size.
- **EXACT (W07):** with sn = u w/(w^2 - v'^2), cn^2 = r^2/(w^2 - v'^2) and dn^2 = w^2 r^2/(w'^2 (w^2 - v'^2)); the two end products are i sqrt(k') sn/cn and sqrt(k')/dn, and multiply to M/r.
- **COMPUTED:** formula product 1.2e-15, block determinant 5.8e-14, 60 points. Offset itself: 0.4011989303882 at 13 sites against 0.4011989303884. The value 2 artanh form for real mass is KNOWN (B153).
- **What it buys:** at m = 0 the average Petermann factor is 1 + (product of all |Gamma|)^2. With one shared phase, all are inside, on, or outside together, so the product is 1 exactly at the rim. That is the exit line <K> = 2 in one line, given the ladder.

## 3. Just past the wall the ladder sits at a quarter step
- **Move:** the wall is a segment, m = 0, w - v < gamma < w + v, with an exceptional point at each end. Stand just beside it.
- **EXACT about the formula, Delta taken on the right 2 pi i sheet; checked at 300 points, worst 1.3e-23 (W05):**
  - Im(2 pi/Delta) = -1/2, so Delta lies on the circle |Delta - 2 pi i| = 2 pi.
  - Re(omega/Delta) = 1/4. Other side of the wall: -1/4 and +1/2. Before the wall: 0.
  - |sn| = 1 and |k| = 1. Reason for the first: K(sqrt(1+s^2)) has imaginary part -/+ K(is). Reason for the second: on |k| = 1, |sn| = 1 is the half-period line.
  - arg of M/r is 90 degrees before the wall, 45 on it, 0 beyond it.
- **Reading (GUESS):** 0 is the ladder of a cut through the strong bond, 1/2 of a cut through the weak one. A quarter is the point where both ends stand on the same rungs. The wall is where the chain cannot say which end is which.
- **Average of the two sides (EXACT, as above):** 2 pi/Delta averages to K(k')/2K(k) with k = |Epi|/sqrt(4vw): a closed chain's real ladder.
- **Raw levels:** at m = 0.02 the levels fit the formula to 1.4e-6 or better, with 2 pi/Delta = 0.684 - 0.485i and omega/Delta real part 0.246 at gamma = 0.8.

## 4. Three memories round one exceptional point
- **Move:** carry M round the end of the wall, following the formula (B13, B92, B178).
- **COMPUTED (W05), the formula continued, not the filled band, which jumps when the loop crosses the wall:**

| record | comes home after |
|---|---|
| E(pi) | 2 loops |
| offset coordinate M/r | 4 loops (times -i each loop) |
| 2 pi/Delta | never: -i every loop |

- The jump across the wall in toy 3 is exactly one such loop.

## 5. A flop worth keeping: longer hopping breaks it
With a second-neighbour hop 0.3 the product is 0.47197, not 0.44049, the 45 degrees becomes about 39, and product and offset part company. COMPUTED (W04, W05). What replaces them is open.

What it makes me see: just past the wall the gap goes to zero but the level spacing does not (Re Delta stays finite and never exceeds 2 pi), so the count at each end stops caring how big the block is; it stays because the two exceptional points on the momentum circle keep a fixed distance from each other, and the ladder reads that distance, not the gap.
