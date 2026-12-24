# Reading notes: five of Jeromie Beasley's papers, and what they give the gauge-gap work

> Later the same day: the ceiling left open in section 1 is now a number for every box, in [CEILING.md](CEILING.md).

24 December 2026. AI-assisted (Claude).

## What was read

| Paper | Zenodo record | Text read |
|---|---|---|
| Count Me as One, with the Dirac Anchor Recovered | 24403983 (v4, 20 Nov) | the later v5.1 source on GitHub, all of the paper; the printed Lean and script appendices were not read. v4 itself: pages 1-2 only |
| The Offset Speed Limit ("rate is weight") | 23689131 | all 7 pages, on Zenodo |
| The Weight Between | 23690415 | all 8 pages, on Zenodo |
| The Weight Between and the Exit Line (occupation disk) | 23969285 | LaTeX source of v4; the Zenodo PDF has the same md5 as the v4 PDF on GitHub; script appendix not read |
| The Volume of the Knot Potential (vacuum disk) | 24040319 | the v1 text on GitHub; not compared byte for byte with Zenodo |
| Flock of Balls on the Field: breakdown | 24282998 | the breakdown page (v2) from the matching GitHub folder; its helper reports not read |

## What each one holds

- **Count Me as One.** One recurrence t(k+1) = T t(k) - t(k-1). |T| < 2 turns, |T| = 2 is the band edge where the two rails merge, |T| > 2 stretches. Trefoil T = 1, figure-eight T = 3. Rule 2: keep the raw difference as a ruler.
- **The Offset Speed Limit.** (d tau/dt)^2 <= 4 g S, sharp. A record moves only as fast as the coupling across the cut allows. "Rate is weight" is marked there as a reading.
- **The Weight Between.** E_B = |PH(1-P)|^2 is speed, energy variance and zero-lag memory at once. Ladder S_k = sum |K|^2 gap^k is log-convex. Rung +1 is listed as "not yet identified".
- **The Exit Line.** Levels sit on Gamma = tanh(eps/2). One shared phase theta; all levels cross the rim together, exactly at a quarter turn, theta = pi/2.
- **Vacuum disk.** Centre is the regular tetrahedron, rim is flat. A different disk coordinate from the one above.
- **Flock.** Faces return Gamma^2 and pass 1 - Gamma^2; wall at Gamma^2 = 1/2. No locking found; one face-sign convention is left open.

## 1. Rung +1, for the vacuum

Setting: H = C + V on a finite lattice, C the sum over links of the group Casimirs, V a real multiplication operator, psi the vacuum, K a real multiplication operator (a Wilson loop, say). Ground-level ladder: S_k = sum over n > 0 of |<n|K|0>|^2 (E_n - E_0)^k.

**Statement.** S_1 = <psi, |grad K|^2 psi>, where |grad K|^2 = (1/2)(2 K CK - C(K^2)) is the squared gradient over all links.

Proof. S_1 = <psi, K (H - E_0) K psi>. V commutes with K, so S_1 = (1/2)<psi, [K,[H,K]] psi> = (1/2)<psi, [K,[C,K]] psi>, and [K,[C,K]] is multiplication by 2|grad K|^2.

So rung +1 is read from the vacuum alone, with no excited level. This is the standard energy-weighted sum rule (Thomas-Reiche-Kuhn, Feynman-Bijl); only its place on this ladder is recorded here. In the moment-ladder card's units it is that card's rung S(0), up to the factor 2.

Consequences, for every lattice size:

- Ceiling: gap <= S_1/S_0.
- With the floor gap >= 4 s C_F of THEOREM.md: Var(K) <= <|grad K|^2> / (4 s C_F).
- S_0^2 <= S_-1 S_1, his ladder inequality.

The ceiling becomes a number once <|grad K|^2>/Var(K) is bounded in the vacuum; that is not done here.

Check (checks/rung_plus_one.py), one SU(2) square, H = 4C + lam(2 - tr U), K = tr U:

| lam | gap | S_1/S_0 | S_0/S_-1 |
|---|---|---|---|
| 0.05 | 3.00117 | 3.00139 | 3.00125 |
| 0.5 | 3.11386 | 3.13507 | 3.12204 |
| 2 | 4.39297 | 4.57593 | 4.48021 |
| 10 | 11.27058 | 11.39615 | 11.33693 |
| 50 | 26.98449 | 27.03310 | 27.00929 |

S_1 summed over levels and S_1 from the vacuum alone agree to 6e-15. A wrong weight misses by 13 % or more.

## 2. The quarter turn

Exit paper: apex radius tan(theta/2), rim at theta = pi/2. Gauge floor: s = cos phi with sin^2 phi = lam/lam_c, and |Gamma(s)| = tan^2(phi/2), rim at phi = pi/2. Both reach the rim at a quarter turn (identity checked to 3e-15).

This is a shared form only. In the exit paper real levels cross the rim. In the gauge work lam_c is where the proof stops; nothing is known to happen to the levels there.

## 3. Not a bridge

- T = 2 (rails merge) and s = 0 are both square-root branch points. No map between them is claimed.
- The offset speed limit bounds how fast a record moves, not the size of a gap.
- The vacuum disk uses G = (z - w)/(z - conj w), w = e^{i pi/3}, not Gamma = (z-1)/(z+1).
