# What survives the cut

Jeromie Beasley's Yang–Mills project, 23 December 2026. Developed with the help of GPT, Grok, SAIR Open
Math and Claude, who are credited equally. Status: a written proof plus numerical checks. **Not in Lean and
not reviewed.** Separate from the submitted `gauge-gap-lean` package, which is unchanged.

## The move

Atlas, Plate XII: *when a descriptor breaks, lift to the object that contains it.* The gap is one number and
the interaction moves it. Lift it to the whole record: for every set K of links that is kept, how much of an
observable is still known.

S(K) = Var( E[ψ | links in K] ) / Var(ψ)

## Loop-core rule (derived)

Let μ be **any** gauge-invariant probability measure on the links of a finite graph, interacting or not, and
let ψ be gauge invariant and square integrable. Strip loose ends from K until none are left; call the rest
core(K). Then E[ψ | K] = E[ψ | core(K)], so S(K) = S(core K). If K contains no closed loop, S(K) = 0.

Proof.
1. μ and ψ are unchanged by gauge transformations, so f = E[ψ | K] is too.
2. Let e be a link of K with a loose end v: no other link of K touches v. Transforming at v moves the value
   on e to anything and moves nothing else in K.
3. So f does not depend on e. Hence f = E[ψ | K without e]. Repeat until no loose end is left.
4. If nothing is left, f is constant and its variance is 0.

Independence of the links is never used. The squared vacuum wave function of the lattice Hamiltonian on a
finite graph also gives a gauge-invariant measure, so the rule covers its equal-time records.

The ingredients are standard: gauge fixing on a tree, and Elitzur's theorem. No claim of novelty is made.

## The gap, read backwards

Keep each link with probability p and let P(p) be the average of S(K).
- P vanishes at p = 0 to order at least the length of the shortest loop. This holds **with the interaction on**.
- With no interaction, P(p) = Σ p^|S| ‖ψ_S‖² / Var ψ, and P'(1)/P(1) is the ratio in the submitted theorem.
  Triangle plus square with weights 1 and 4: P is proportional to p³ + 4p⁴, and the ratio is 19/5.
- So the shortest loop is the order of a zero. The interaction can change the coefficients and the energies,
  but cannot lower that order.

This resembles the "hidden zeros" of amplitudes (Arkani-Hamed, Cao, Dong, Figueiredo, He, arXiv:2312.16282),
which also survive a deformation. It is a likeness only. No map between the two has been built.

## Order of cuts in SU(3)

Two squares A and B share a link, with the Wilson weight on each; H is the outer six-link loop. There are 128
cuts but only five cores: nothing, A, B, H, everything.
- A and B are independent on this open patch, so keeping A or B commutes.
- B and H overlap. The size of their disagreement depends on the denominator.

| beta | raw overlap | overlap as an angle | order disagreement | kept by one square |
|---|---|---|---|---|
| 1 | 0.0600 | 0.0645 | 0.0643 | 0.0036 |
| 4 | 0.2474 | 0.3010 | 0.2871 | 0.0700 |
| 6 | 0.2921 | 0.4065 | 0.3714 | 0.1336 |
| 9 | 0.2384 | 0.4710 | 0.4155 | 0.1910 |
| 25 | 0.0489 | 0.4966 | 0.4311 | 0.2367 |

"Raw overlap" is the covariance of the traces around B and H. "Overlap as an angle" is the largest correlation
between any class function of B and any class function of H, that is, the cosine of the smallest principal
angle between the two kept subspaces (characters up to p+q = 10; unchanged to 4 digits from 8). "Order disagreement" is the operator norm of the commutator, ρ√(1−ρ²).

The raw overlap rises and then falls because the fluctuations themselves shrink. At every value computed the
angle only rises, toward 1/2. The limit is a Gaussian argument, not a proof: at large beta the loops are X, Y
and X + Y in the Lie algebra. X and X + Y have correlation 1/√2, but class functions start at second order,
which gives (1/√2)² = 1/2. The commutator then tends to √3/4 ≈ 0.433.

For Z2 with m = tanh(beta): raw overlap m(1 − m²), which falls; ρ² = m²/(1 + m²), which only rises.

## Not shown

- Nothing here bounds an interacting energy gap or a mass gap.
- The angle levels off, so it separates weak from strong coupling but not strong from stronger.
- Two squares only. On a closed cube the six faces are not independent and A and B will not decouple.
- No link has been proved to connection energy, (1/8)‖[H, H*]‖². The shared form is a principal angle.

Run: `python3 cuts_and_loops.py` (NumPy only).
