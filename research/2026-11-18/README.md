# 18 November 2026: the vacuum between plaquettes, and two items closed

Jeromie Beasley's Yang–Mills research record. AI-assisted (Claude), on his certified-cutoff method.
These are finite-graph statements only. No continuum, volume-uniform or mass-gap claim is made.

## 1. The vacuum between plaquettes (new): `vacuum_between_plaquettes/`

**Question.** Does the vacuum (ground) energy of the SU(3) gauge field depend on how two cells are joined? This is the
lattice form of the Casimir question, which asks how the vacuum energy depends on the geometry of its boundaries.

**Setup.**
- Apart: two squares with 8 links. Each one, gauge-fixed on a tree, is one holonomy with κ = 4, so the vacuum is 2g(4, λ).
- Shared: two squares sharing one link, the theta graph with 7 links: H = E_el + λ(6 − Re Tr U − Re Tr V).
- Both use α = 1.

**Quantity.** Δ(λ) = E₀(shared) − 2g(4, λ).

**Certified bracket.** Every acceptance decision is made in exact integers or Fractions. The method is in `vacuum_share.py`.

| λ | E₀(shared) | 2g(4) | Δ | sign |
|---:|---|---|---|---|
| 1 | [5.794723200, 5.794723422] | [5.794768582, 5.794768592] | [−4.5392e−5, −4.5160e−5] | negative |
| 2 | [11.112739400, 11.112757120] | [11.113690430, 11.113690440] | [−9.5104e−4, −9.3331e−4] | negative |
| 3 | [15.891177300, 15.891177794] | [15.896360882, 15.896360892] | [−0.0051836, −0.0051831] | negative |
| 4 | [20.143912300, 20.143922445] | [20.158836940, 20.158836950] | [−0.014925, −0.014914] | negative |
| 6 | [27.390807800, 27.390878551] | [27.437636654, 27.437636664] | [−0.046829, −0.046758] | negative |
| 8 | [33.488232900, 33.489784845] | [33.572641208, 33.572641218] | [−0.084408, −0.082856] | negative |

**What the bounds use.**
- **Upper bound on E₀(shared):** the exact Rayleigh quotient of an integer trial vector, taken in the complete electric cutoff.
- **Lower bound on E₀(shared):** the Schur matrix K(z₀) = A − z₀G − M/(d − z₀) has no negative eigenvalue (certified integer congruence), with z₀ below the certified hidden floor d. By Schur inertia (the paper's Theorem 3, count 0), H has no spectrum below z₀.
- **g(4) from both sides:** the repository's one-plaquette interval inertia. The lower side uses the Schur form; the upper side is Rayleigh–Ritz on the finite truncation.
- **Control:** a false lower bound g(4, 3) ≥ ĝ + 10⁻³ is refused.

**Reading.**
- At every coupling tested, sharing a link lowers the vacuum energy, so the two cells pull together.
- The pull grows quickly with λ. From λ = 1 to λ = 2 it grows by a factor of about 21, roughly λ^4.4 there.
- The reason for that power has not been derived here (untested).
- A crude, allocation-only lower bound 2g(7/2) − 2g(4) is also recorded in the JSON. It is much looser.

**Prior art.** Chernodub, Goy, Molochkov and Nguyen, *Casimir effect in Yang–Mills theory*, Phys. Rev. Lett. 121, 191601 (2018), arXiv:1805.11887. Their first-principles simulations in two spatial dimensions put perfect chromoelectric conductors between the plates. They find attraction, and at large separation a fall-off set by a "Casimir mass" different from the lowest glueball mass. Their results are numerical estimates. What is new here is a certified two-sided bracket on a finite graph, from the certified-cutoff method. These graphs have no plates and no separation scale, so the result is not compared with their Casimir mass.

**Imported, not re-proved:**
- Theorem 3 and the operator-domain statement (paper, Section 4);
- the spin-network description and the allocation bound (`TWO_PLAQUETTES.md`, `LOCAL_ENERGY_FLOORS.md`);
- the harness build (`certify_twosquare_extended.py`) with its step-4 coefficient formula. See open item (a) below.

## 2. Closed: the uniform 20/11 split on two adjacent cubes is a real allocation: `uniform_allocation_two_cubes/`

**The 12 Nov audit remark.** The uniform κ = 20/11 on all eleven faces is not the even split of `LOCAL_ENERGY_FLOORS.md` and needs its own feasibility statement.

**Result: it is feasible.** There are weights a_pe > 0 on all 44 face–link incidences satisfying both conditions, and the smallest weight is 3/11:
- every face sum is exactly 20/11;
- every link sum is exactly 1.

The weights were proposed by an LP and accepted only after the exact rational check. The exact Hall condition was also checked over all 2047 sets of faces; the smallest slack is 0, reached only by the full set, as the totals force. Every bound that used 20/11 per face is therefore covered by the allocation theorem as written.

## 3. λ = 8 at a larger cutoff: `lambda8_larger_cutoff/`

**The 12 Nov strengthener's weak point 3.** At λ = 8 and ECUT 60 the certified gap 7.792135 lost 0.011 to the boundary.

**This run.** The same unchanged certificate, at ECUT 75, with 2916 retained states.

**Result: CERTIFIED.** The gap is at least 312119773/40000000 = 7.802994, against the ECUT 250 reference of 7.803420. The loss to the boundary falls from 0.011 to 0.00043.

| quantity | value |
|---|---|
| upper bound on E₀ | r = 33.489195675 |
| test point | z = 41.29219 |
| hidden floor | d = 70.488 (s = 26/40) |
| negative eigenvalues of K(z) | exactly 1 |
| control above E₁ | 2 negative eigenvalues, rejected |
| run time | 699 s |

The result is in `lambda8_ecut75.out` and `.json`.

## Still open after today

- (a) **The step-4 coefficient formula.** The multiplication by Tr U in the multiplicity ≥ 2 blocks is a hand derivation, checked by exact identities and by 12-digit agreement with the independent float build, but not derived a second way.
- (b) **The named Lean items in the top README.** These are irreducibility of V(p,q) in general, the classification of SU(3) irreps, and the singlet converse beyond level 17.
- (c) **Everything in `LIMITATIONS.md`.**
