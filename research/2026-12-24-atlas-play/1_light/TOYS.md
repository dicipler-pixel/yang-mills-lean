# TOYS, lane 1 light. 24 December 2026. AI-assisted (Claude).

Common object: faces with Smith step g = tanh(tau/2), z = (1+g)/(1-g), one equal turn phi between faces, no loss. T is the pass, r the return. "Colour average" means over one full turn of phi. This is a model stack, not a measurement.

## Toy 1. The endless glass stack still passes 1 - g
- Move: repeat one face N times, then let N grow.
- Numbers, g = 1/2: N = 1, 2, 3, 10, 30 give 0.75, 0.6, 0.535714, 0.500017, 0.500000. Rays without phase would give 0.0099 at N = 300.
- Why, step by step: a colour passes when sin^2 phi > g^2. There T = 1/(1 + A sin^2(N theta)), A = g^2/(sin^2 phi - g^2). For large N the inner turn N theta averages out, leaving sqrt(1 - g^2/sin^2 phi). Its average over phi is 1 - g.
- EXACT in the limit. COMPUTED at g = 0.2, 0.5, 0.7071, 0.9.
- At the wall g^2 = 1/2 (z = 3 + 2 sqrt 2): exactly half the colours pass; light entering a half-endless stack gets in at 1 - 2/pi = 0.363380, and 2/pi returns. EXACT, matched to 6 digits.
- In the dark band |r| = 1, but its phase makes half a turn across the band, after removing the layer's own turn. COMPUTED at four g.
- Script: toy1_endless.py, toy4_follow.py part A.

## Toy 2. The ledger does not care about order; order decides who pays
- Map: peel ledger -ln(1 - Gamma^2) on each face -> colour average of ln(1/T) of the whole stack = the sum of the face ledgers.
- EXACT for every N, any sizes, signs, order, forwards or backwards. The tool is KNOWN (Jensen's formula; Szego's theorem is the same family).
- Numbers, g = 1/2: 0.287682 per face for like, alternating, random and mirror-glued stacks. Like faces pay all of it inside the dark band. Random signs spread it over the colours, and the pass dies.
- Alive in the middle: n faces +g then n faces -g give T(0) = 1 at every n, with half-width -> 2g z^-n. EXACT for T(0); width COMPUTED to 6 digits at three g.
- Cards acting: B187/B195 (sign twist = colour moved a quarter turn), B203 (at phi = 0 only the signed endpoint counts), B182 (loss and length limits do not commute).
- Script: toy2_disorder.py, toy4_follow.py parts B and E.

## Toy 3. The endless atom has a finite ledger
- Move: stack the pure shell walls of B99, Gamma_n = (2n-1)/(n^2 + (n-1)^2), to infinity.
- Numbers: the route is 2 ln M and never stops. The ledger stops at 2 ln(2 cosh(pi/2)/pi) = 0.936745. At M = 10000 it is 0.936645.
- Why: each wall costs 2 ln(1 + 1/(2n(n-1))), and that product has a closed form. EXACT.
- One colour, phi = 0, goes fully dark, T ~ 4/M^2. Close to it, with s = M phi: T M^2 = 4 s^2/(1 - 2 sin s cos s/s + sin^2 s/s^2). Derived in the continuum limit; matches to 5 or more digits for s from 0.5 to 7.
- Real thresholds, 102 complete ladders: from neon to xenon the endpoint doubles (4.15 to 8.13), the ledger goes 0.839 to 1.025. Ar 1.022, Kr 1.012, Xe 1.025, Rn 0.981. Li, Na, K, Rb, Cs sit high, 1.45 to 1.77. COMPUTED.
- Caution: a long smooth ladder has a small ledger anyway, so part of the flatness comes from taking many small steps. A uniform xenon ladder gives 0.312; the walls supply the rest. The phase between steps is a device (B97), not atomic optics.
- Script: toy3_shells.py, toy4_follow.py parts D and F.

## Toy 4. A ring of glass is a cycle of a permutation
- Map: ring of L layers, colour k -> phi = pi k/L; pass rule sin^2 phi >= g^2 -> B95's rule sin^2(pi k/L) >= eps, with eps = g^2.
- Numbers: passing colours = B95 count at L = 3, 4, 7, 12, 60, 601, for g = 0.5 and 0.7071 (400 and 300 of 601).
- EXACT: the two rules are one inequality. So B95's long-cycle share 1 - (2/pi) arcsin sqrt(eps) is the bright share of an endless stack.
- Script: toy4_follow.py part C.

## What it makes me see
The pass 1 - g stays put when the stack grows because a fixed share of colours turns instead of decaying, and turning costs nothing per layer. The atom's ledger stays put for a different reason: each new wall costs about 1/(n^2), so the sum closes although the route does not.
