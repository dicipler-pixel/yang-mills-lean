# GLUE, r2_angle
24 December 2026. AI-assisted (Claude). Scripts a2, a3, a6, a8.

## The common part
A row of glass faces, steps tau_k, colour phi between faces. Stretch = growth of the field per face. Turn = pi x share of sign flips.
Let phi go into the upper half plane. The turn and every face keep a half plane inside itself, so nothing flips there: the same fact as B2 in CHECK.md, and the same fact as "no zero in the circle" behind the ledger. One reason, two readings. Averaged over all colours it gives light's ledger. Read near one colour it gives the knots' angle:

    angle = 90 degrees x (how fast the size grows with the knob, on a log scale)

## 1. The biased row (balls toy 3) with the angle. The best one
Steps up by z = q with chance p, down with chance 1 - p. At phi = 0 the row rests at stretch (2p - 1) ln q / 2, no turn. A small colour adds a little stretch and a little turn.
**Map.** The slope b between the two fields obeys b -> (b + phi) q^(-+1). It has a power tail with exponent theta, where p q^(-theta) + (1 - p) q^theta = 1, so **theta = ln(p/(1-p)) / ln q**. A flip needs phi^2 x (tail variable) > 1. So the added part goes as phi^(2 theta), and

    angle of what the colour adds = 180 x theta degrees   (0 < theta < 1, averaged over one period in phi)

EXACT for the exponent (KNOWN tail law, Kesten). Angle: derivation as in CHECK B2.
| theta | p at q = 5 | angle run | need |
|---|---|---|---|
| 0.2 | 0.5798 | 35.98 | 36 |
| 1/3 | 0.6310 | 60.12 | 60 |
| 1/2 | 0.6910 | 89.87 | 90 |
| 0.7 | 0.7552 | 124.16 | 126 |

COMPUTED, prediction written into the script first. No error bars on these; the scatter over the period grows to about 4 degrees at theta 0.7. At theta = 1/2 the colour adds pure turn and no stretch.
**Back to balls.** One slow swing per row means N phi^(2 theta) = 1, so the slowest swing falls as N^(-ln q/(2 ln(p/(1-p)))). That is the balls' law. They argued it from the longest downhill run; here it comes from the tail equation.
**One clean check.** Lower the colour by sqrt q and the turns thin out by exactly p/(1-p). p = 0.65: 1.864 +- 0.005 and 1.865 +- 0.007, need 1.857. p = 0.8: 3.923 +- 0.009, then 3.978 +- 0.022, need 4. p = 0.9: 7.31, 9.55 +- 0.09, 9.07 +- 0.24, 7.88 +- 0.77 going down in colour, need 9: large colours are off, small ones are noisy.

## 2. Fair random signs (light toy 2): the 90/(1+H) law does NOT carry over
Here theta = 0. The wobble sits in the step, not in the turn, and the ledger enters through an exponential. Matching the ledger's reach to ln(1/phi) gives turn-free size (ln 1/phi)^(1 - 1/H), so

    angle = 90 degrees x (1/H - 1) / ln(1/phi)

The angle dies, slowly, as a logarithm. Random signs, H = 1/2: 10.04, 4.74, 2.32, 1.13 degrees at ln(1/phi) = 10, 20, 40, 80. Growth of cot(angle): H = 0.3: 0.2645 +- 0.0083, need 0.2728. H = 0.5: 0.6438 +- 0.0063, need 0.6366. H = 0.7: 1.4807 +- 0.0113, need 1.4854.
Scaling argument plus COMPUTED, not a proof. H = 1/2 is a KNOWN kind of law (Dyson).
Flop: at H = 0.3 and ln(1/phi) = 120 the row was too short and the number is rubbish.
Ledger check: colour mean 0.28810 against 0.287682.

## 3. Backwards: the knots' wobble put into light
Like faces, colour on the wall sin(phi) = g, layer thickness wobbling by e. The wobble now sits in the turn.
| thickness wobble | g = 0.5 | g = 0.707 | need |
|---|---|---|---|
| independent, e = 0.01 | 60.02 +- 0.03 | 60.01 +- 0.02 | 60 |
| memory H = 0.75 | 51.55 +- 0.03 | 51.55 +- 0.02 | 51.43 |
| memory H = 0.25 | 71.94 +- 0.03 | 71.87 +- 0.04 | 72 |
| pairs (+, -) | 89.76 | 89.60 | 90 |

The angle does not see g. COMPUTED. At e = 0.0001 the first three agree within 1.5 error bars; the pairs there are limited by the row ends.
So the same wobble gives a standing angle in the thickness and a vanishing one in the step. **Where the wobble sits decides, not only how rough it is.**

## 4. What stays put, sorted by reason
1. **No zero in a half plane (or circle).** The ledger per face, the angle at the merge, 180 theta on the biased row. This is one reason. The number itself comes from an exponent: H, a, or theta.
2. **A balance kept by the peel, plus a whole number.** The 1/6. The 6 per half turn is a count. The zero hand is the balance p = 2p^2, kept because each stage scales everything alike.
3. **A sum that closes.** The shell ledger 0.936745.
4. **Two ends that meet.** T(0) = 1 out and back: the signed total is zero.

These are four different reasons. They are not the same.
**Only look alike:** the angle 62.3 at the fair coin of 1 and 3 (the maker's run) is not the 60; there e = 1, and nothing says the small-e law should hold. The 60 at theta = 1/3 and the 60 at H = 1/2 are both a size growing with power 2/3, so they share the slope law, but the 2/3 comes from two different places. The (sqrt13 - 1)/4 is reason 2 and has nothing to do with angles that I could find.

## Not explained
- The size of the 50.6 to 74.8 swing for Rudin-Shapiro signs.
- p = 0.9 overshooting to 9.55 before coming down.
- Whether the three kept ratios of the peel have a picture in the knot itself. First try, a flop: Im X + Im Y is not the hand of the unreduced letters. That is p(2p + 1)/(1 + p + p^2) per pair, which is not zero at the fair coin.
