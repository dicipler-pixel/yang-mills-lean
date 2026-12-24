# The optimal gauge-invariant Efron–Stein inequality on a finite graph

A Lean 4 / Mathlib formalization, by Jeromie Beasley.

## The result

Let `G` be a nontrivial compact Hausdorff second countable group, for example `SU(3)` or a finite
group. Put an independent Haar distributed element `U e` of `G` on every link `e` of a finite graph.
Loops, multiple links and disconnected graphs are allowed. A gauge transformation `g : V → G` changes
`U e` to `g(src e) · U e · g(tgt e)⁻¹`.

Write `𝔼_e ψ` for the average of `ψ` over the variable on link `e` alone, and let `w e ≥ 0` be weights.

**Theorem (`gauge_gap_iff`).** A real number `m` satisfies

    m · Var ψ ≤ Σ_e w e · 𝔼 |ψ − 𝔼_e ψ|²

for every continuous gauge-invariant `ψ : G^E → ℂ` **if and only if** `m` is at most the total weight
of every closed trail (a nonempty closed walk that uses no link twice).

**Unweighted form (`gauge_gap_length_iff`).** With unit weights, the natural number `k` is admissible
if and only if every closed trail has at least `k` links. For a simple graph with a cycle the best
constant is the girth.

Without gauge invariance and with unit weights this is the Efron–Stein inequality, with constant 1.
Gauge invariance raises the constant from 1 to the length of the shortest closed trail, and no
further. In other words, the best constant is the spectral gap, on gauge-invariant functions, of the
heat-bath dynamics that resamples link `e` at rate `w e`. It is an exact case of a symmetry improving
the Efron–Stein constant, which concerns probabilists working on product spaces and mathematicians
working on lattice gauge theory.

## Why it holds

1. The operators `𝔼_e` commute, are idempotent, and are symmetric in `L²`. They split `ψ` into
   orthogonal components `ψ_S`, indexed by sets `S` of links: `ψ_S` is fixed by `𝔼_e` for `e ∉ S` and
   killed by `𝔼_e` for `e ∈ S`. The right side of the inequality counts `ψ_S` with weight `w(S)`.
2. **Leaf lemma.** Count the ends of links of `S` at each vertex, a loop counting twice. If some
   vertex has exactly one such end, then `ψ_S = 0`. A gauge transformation at
   that vertex moves the one link of `S` there to any chosen value. It changes other links only outside
   `S`, on which `ψ_S` does not depend. So `ψ_S` does not depend on that link either, and averaging over
   the link both fixes it and kills it.
3. A nonempty set of links with no vertex of this kind contains a closed trail, so `w(S) ≥ m`.
4. **Sharpness.** For a closed trail, take a continuous class function with mean zero that is not
   identically zero, which exists because `G` is nontrivial and Hausdorff, and evaluate it on the
   holonomy around the trail. Resampling a link of the trail averages it to zero, and resampling any
   other link leaves it unchanged. Its variance is positive, so this gives equality with both sides
   nonzero.

No representation theory is used: neither Peter–Weyl nor Casimir operators.

## Relation to earlier work

- The inequality with constant 1 goes back to B. Efron and C. Stein, *The Jackknife Estimate of
  Variance*, Ann. Statist. 9 (1981), 586–596, whose ANOVA-type decomposition is the one in step 1, and
  J. M. Steele, *An Efron-Stein Inequality for Nonsymmetric Statistics*, Ann. Statist. 14 (1986),
  753–758.
- In representation-theoretic language, step 2 is the familiar fact that a spin network has no vertex
  with exactly one nontrivially labelled edge; see J. C. Baez, *Spin Network States in Gauge Theory*,
  Adv. Math. 117 (1996), 253–272.
- S. Gauvin, arXiv:2503.15539v3, Theorem 2.1, states that for compact connected Lie groups and finite
  connected simple graphs containing a cycle, the first nonzero eigenvalue of the electric operator on
  gauge-invariant functions is the least Casimir eigenvalue times the least weight of a simple cycle.
  The dependence on cycle weight is therefore not claimed as new here. The present statement concerns
  link resampling instead of the Laplacian, covers finite and disconnected groups, loops, multiple
  links and disconnected graphs, and is proved in Lean.

No claim of priority is made beyond this account.

## What is not claimed

- The functions are continuous. An `L²` version is not formalized.
- The operator is link resampling, not the electric Laplacian. No energy value is stated.
- The measure is the product of Haar measures. Nothing is said about an interacting (Wilson)
  measure, a thermodynamic or continuum limit, or the Yang–Mills mass gap.

## Files

| File | Content |
|---|---|
| `Challenge.lean` | The two statements, importing only Mathlib |
| `Solution.lean` | Their proofs |
| `GaugeGap/Defs.lean` | The definitions, identical to those in `Challenge.lean` |
| `GaugeGap/Projections.lean` | Commuting idempotents and the weighted bound |
| `GaugeGap/Averaging.lean` | Averaging over one link |
| `GaugeGap/Gauge.lean` | Leaf lemma and the inequality |
| `GaugeGap/Trails.lean` | Closed trails in leafless link sets |
| `GaugeGap/Sharp.lean` | Holonomies, class functions and optimality |
| `Checks.lean` | The hypotheses hold for `SU(3)`, and its Haar probability measure exists; a square is a closed trail of length 4 |

## Checking it

    lake exe cache get
    lake build
    bash scripts/compare.sh

The last command needs `python3` and `bubblewrap`. It runs `lake comparator`, which confirms that `Solution` proves exactly the statements
in `Challenge` from the axioms `propext`, `Quot.sound` and `Classical.choice`, and replays the proofs in
Lean's kernel and in two independent kernels.

## How it was made

The question comes from Jeromie Beasley's lattice gauge theory project, where the rule that no vertex
meets the excited links exactly once had been formalized for finite groups by way of representation
theory. The formulation above, the proof and the Lean code were produced by Claude (Anthropic), working
at his direction, with separate Claude agents used to look for counterexamples and to review the text.
See `formalization.yaml`.
