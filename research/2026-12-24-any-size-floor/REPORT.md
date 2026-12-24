# A floor under every energy, for a lattice box of any size

> Best floor and ceiling so far, three dimensions: [COMBINED_WINDOW.md](COMBINED_WINDOW.md).

> Added 24 December, evening: [STRONGER_FLOOR.md](STRONGER_FLOOR.md), [CEILING.md](CEILING.md), [ODD_AND_EVEN.md](ODD_AND_EVEN.md), [STRING_TENSION_v2.md](STRING_TENSION_v2.md), [MOMENT_LADDER.md](MOMENT_LADDER.md), [PRIOR_ART_v3.md](PRIOR_ART_v3.md).

**Jeromie Beasley** — 24 December 2026

**In plain words.** Take the lattice version of the strong force, with a fixed lattice spacing. Its vacuum is the state of lowest energy. This report proves that the next energy stays a definite amount above the vacuum, and that the amount does not shrink when the box is made larger. The same formula covers a quark and an antiquark held apart: their energy grows in proportion to the distance. The proof works when the magnetic coupling λ is small, which is strong coupling. It says nothing about the continuum limit, so it is not the mass gap of the Clay problem.

## The result
H = C + λ Σ_faces (N − Re tr U_face). C is the electric energy: each link carries the Casimir of its flux, 4/3 for one unit in SU(3). d is the number of space dimensions.

> **For every SU(N), every d ≥ 2, every open box and every arrangement of static charges, each energy E above the vacuum energy E₀ satisfies**
>
> **E − E₀ ≥ c · √(1 − λ/λ_c),  λ_c = (N² − 1) / (2(d − 1)N(N + 2)),  0 < λ ≤ λ_c,**
>
> **where c is the lowest energy the same sector has at λ = 0.**

For SU(3) in three dimensions λ_c = 2/15:

- **Gap:** at least (16/3)√(1 − 7.5λ).
- **Quark and antiquark L links apart:** between (4/3)L√(1 − 7.5λ) and (4/3)L. The upper value holds at every coupling.
- With the second and third orders computed exactly, the range extends to λ = 0.1435416 ([THEOREM_EXTENDED.md](THEOREM_EXTENDED.md)).

The full proof is in [THEOREM.md](THEOREM.md).

![Floor and range compared](any_size_floor_comparison.png)

Panel a: the proved floor for SU(3). The curves that start at 16/3 are for gauge-invariant states. The flat orange line at 0.412 is for all states, so it must not be set against them; for all states ours is a quarter of the blue curve, 0.666 at λ = 0.1. The picture predates the higher floor of [STRONGER_FLOOR.md](STRONGER_FLOOR.md). Panel b: how far in λ a gap is proved, for each N.

## Why it works
1. The vacuum is written as ψ = e^T. The total energy, which grows with the box, drops out of the equation for T.
2. T is a sum over trees whose leaves are faces. A tree term depends only on its own faces, never on the box. So a sum over a box is part of the sum over the infinite lattice.
3. On the infinite lattice all links are alike. One can add up over all links instead of looking at the worst one, and then no piece is counted twice.
4. At a corner the colour flux on a link is evenly mixed. This turns the interaction between two faces into an exact number, 10/27 for two quark fluxes.
5. What remains is one quadratic equation, θ = θ₁λ + bθ². Its solution gives the square root in the theorem.

## What follows
Proofs in [CONSEQUENCES.md](CONSEQUENCES.md).

- **Bands.** Levels lie within s and 2 − s times their values at λ = 0, with s = √(1 − λ/λ_c).
- **Locality.** The influence of distant faces on the logarithm of the vacuum falls like (λ/λ_c)^distance.
- **Independence at a distance.** Correlations fall at every rate below ln(λ_c/λ) per link.
- **All levels together.** For every n, the product of the lowest n energies is at least sⁿ times the product of the lowest n energies at λ = 0. So the n-th energy is at least s times the geometric mean of the first n electric energies. Proof in [LEVELS.md](LEVELS.md). This bound does not depend on the box and holds on the whole range.
- **Infinite lattice.** The vacuum has a limit that does not depend on how the box grows, and the limit keeps the same gap.

## What is checked, and how
| Part | Status |
|---|---|
| Main theorem | proved on paper; read against the proof by three separate AI readers, one of them hostile by instruction |
| Label Lemma for every N | proved; checked in exact fractions by three separate programs |
| Extended range for SU(3) | proved with exact fractions from one program |
| Consequences; all levels together | proved on paper; infinite-lattice part and the levels theorem read by a second AI reader |
| Small lattices, U(1), SU(2), SU(3) | no floor or ceiling violated; the true energies lie well above the floor, so this test is weak |
| Lean 4.33.0 | the counting and arithmetic inside the proof, including the step that nothing is counted twice; **not** the whole theorem |

No person has refereed this yet.

## Related work
A gap and confinement at strong coupling, uniform in the volume, were already proved by others. The equation for the logarithm of the vacuum, its trace norm and the quadratic majorant were published by Umeno on 6 November 2026 for SU(3); this work reached them later, without having seen that paper, and credits him. Daugherty, Ward and Ryan (19 December 2026) have the closest results by a different method. The range and the floor here are larger for SU(2), SU(3) and SU(4); theirs reaches further from SU(5) on and at large N. Details and sources: [PRIOR_ART_v2.md](PRIOR_ART_v2.md).

Two later additions build on Daugherty, Ward and Ryan: every single level for SU(2) and SU(3) ([LEVELS_ONE_BY_ONE.md](LEVELS_ONE_BY_ONE.md)), and the existence of a string tension for all λ < λ_c ([STRING_TENSION.md](STRING_TENSION.md)).

## Limits
Fixed lattice spacing and strong coupling only: for SU(3), g² ≥ 5.48, or 5.28 in the extended version. The continuum limit is at g² → 0, far outside this range. Periodic boxes are covered when all sides are the same even number, at least 4. A ceiling for flux wound round a periodic box is not proved for SU(N).

## Files
- `THEOREM.md`, `THEOREM_EXTENDED.md`, `CONSEQUENCES.md`, `LEVELS.md` — statements and proofs
- `PRIOR_ART_v2.md` — comparison with published work (`PRIOR_ART.md` is the superseded first version)
- `LEVELS_ONE_BY_ONE.md`, `STRING_TENSION.md` — two additions
- `READING_DAUGHERTY_WARD_RYAN.md` — reading notes
- `LEDGER.md` — what failed on the way, and what was changed
- `checks/` — programs in exact fractions and small-lattice tests
- `lean/` — `FloorCore.lean`, `MasterCore.lean`, false controls, `check.sh`

## AI use
Claude, GPT, Open Math and Grok assisted this work and are credited equally. The ideas and direction are Jeromie Beasley's.
