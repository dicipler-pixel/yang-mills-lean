# One SU(3) cube: the resampling gap as the interaction is turned up

Jeromie Beasley's Yang–Mills project, 23 December 2026. Developed with the help of GPT, Grok, SAIR Open Math
and Claude, who are credited equally. Status: numerical, with both ends checked against exact values. Not a
proof, not in Lean, not reviewed. The submitted `gauge-gap-lean` package is unchanged.

## Question and check

gap(beta) = min over gauge-invariant ψ of Σ_e E|ψ − E_e ψ|² / Var ψ, on the 12 links of one open cube, with the
Wilson weight exp(beta/3 Re tr U_f) on all six faces.

- beta = 0 must give 4, the shortest loop (the submitted theorem).
- beta → ∞ must give 2.313859, from an exact finite linear-algebra problem (`box_limit.py`).
- The middle is a minimum over 87 loop functions, so it is an **upper estimate** of the gap.

## Result

| beta | mean face | gap | error |
|---|---|---|---|
| 0 | 0.000 | 4.022 | 0.023 |
| 2 | 0.129 | 3.740 | 0.013 |
| 4.5 | 0.322 | 2.489 | 0.009 |
| 6 | 0.437 | 1.949 | 0.001 |
| 8 | 0.566 | **1.745** | 0.007 |
| 11 | 0.687 | 1.878 | 0.006 |
| 25 | 0.865 | 2.180 | 0.007 |
| 150 | 0.978 | 2.309 | 0.004 |

The gap falls, reaches a lowest value near beta = 8 on this grid, and climbs back to its limit. It does not
approach zero. The lowest function is even under charge conjugation. The error at beta = 6 comes from four folds
and is probably too small.

Hidden slow mode check. One-step loss can miss a slow mode with a tiny weight. At beta = 8 the cube was actually
resampled and its memory followed: the sum of the faces decays at 1.947(8), then 1.769(18), then 1.773(27). No
slower mode appeared in that sector. The same check at beta = 150 was too noisy to use, and a mode with very small
overlap, or in a sector not probed, is not excluded.

## What makes it shrink: size

Large-beta limit for an open box of side n:

| side n | 3D gap | n² × gap | 4D gap |
|---|---|---|---|
| 1 | 2.314 | 2.31 | 1.759 |
| 2 | 1.496 | 5.98 | 1.036 |
| 3 | 0.851 | 7.66 | 0.553 |
| 4 | 0.520 | 8.31 | |
| 6 | 0.247 | 8.89 | |

At strong interaction the loss is about 1/n². Keeping the physical side fixed while the spacing goes to zero sends
n to infinity, so one-link resampling must slow down for a plain geometric reason. A useful criterion has to
resample blocks of fixed physical size, or compare whole boxes.

## Where other work stops (read from abstracts and partial text; no proof checked)

| Work | Reaches | Stops at |
|---|---|---|
| OpenAI construction, Gross committee release, Nov 2026 | existence of the pure 4D theory | mass gap not included |
| Bhattacharjee et al., hexagon 2610.00341 | gap in every nontrivial limit, if one cube of fixed physical size obeys a uniform bound | that bound at large beta |
| same group, preprints 202611.1282 | 4D SU(2) gap from one inequality between two finite boxes | that inequality along the tuning |
| Francescato, hexagon 2612.00919 and 2612.01028 | 3D SU(2), beta up to 1.80, computer assisted | beta = 1.85 already exceeds the threshold |
| Umeno, Zenodo 23641690 | SU(3) Hamiltonian gap bounds, one to three cubes | bounds loosen with each cube |
| Mitchell, Zenodo 24585250 | claims a 4D SU(2) lattice gap at every beta | record not opened; a pull request in its own repository listed the weak-coupling step as open |

The step they share: a bound that stays uniform while the spacing goes to zero at fixed physical size.

## Next

Repeat the full curve on boxes of side 2 and 3, and see whether the dip deepens faster than the 1/n² limit does.

Run: `python3 su3_cube_gap.py`, `python3 slow_mode_check.py`, `python3 box_limit.py` (NumPy, SciPy).
