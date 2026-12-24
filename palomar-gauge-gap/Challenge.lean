module

public import Mathlib

/-!
# The optimal gauge-invariant Efron–Stein inequality on a finite graph

For independent variables, the Efron–Stein inequality bounds the variance of a function by the sum
of its mean squared changes under resampling one variable, with constant `1`. Put independent Haar
distributed elements of a compact group `G` on the links of a finite graph, as in lattice gauge
theory, and consider only functions invariant under gauge transformations at the vertices. Then the
constant improves, and `gauge_gap_iff` determines it exactly: it is the least total weight of a
closed trail. For unit weights on a simple graph it is the girth.

Finite groups and compact Lie groups, connected or not, are covered, for example `SU(3)`; the group
must be nontrivial, Hausdorff and second countable. The graph has finitely many links, may have loops
and multiple links, and need not be connected. If there is no closed trail, every real
`m` is admissible, so gauge-invariant continuous functions are constant.

The operator here resamples a link; it is not the Laplacian. For compact connected Lie groups and
finite connected simple graphs, the first nonzero eigenvalue of the electric (Laplace) operator on
gauge-invariant functions is stated in arXiv:2503.15539v3, Theorem 2.1, in terms of the same
weighted cycles.
-/

@[expose] public section

open MeasureTheory Function

namespace GaugeGap

section Definitions

variable {G V E F : Type*} [Group G]

/-- The gauge action of `g : V → G` on link variables `U : E → G`. The link `e` runs from `src e`
to `tgt e`, and `U e` becomes `g (src e) * U e * (g (tgt e))⁻¹`. -/
def gaugeAct (src tgt : E → V) (g : V → G) (U : E → G) : E → G :=
  fun e => g (src e) * U e * (g (tgt e))⁻¹

/-- A function of the link variables is gauge invariant if no gauge transformation changes it. -/
def IsGaugeInvariant (src tgt : E → V) (ψ : (E → G) → F) : Prop :=
  ∀ (g : V → G) (U : E → G), ψ (gaugeAct src tgt g U) = ψ U

/-- A dart is a link with a direction of travel; `(e, true)` starts at `src e` and `(e, false)`
starts at `tgt e`. -/
def dartStart (src tgt : E → V) (d : E × Bool) : V := if d.2 then src d.1 else tgt d.1

/-- The vertex at which a dart ends. -/
def dartEnd (src tgt : E → V) (d : E × Bool) : V := if d.2 then tgt d.1 else src d.1

/-- `IsWalk src tgt u l v`: the darts of `l`, taken in order, lead from `u` to `v`. -/
def IsWalk (src tgt : E → V) : V → List (E × Bool) → V → Prop
  | u, [], v => u = v
  | u, d :: l, v => dartStart src tgt d = u ∧ IsWalk src tgt (dartEnd src tgt d) l v

/-- A closed trail: a nonempty closed walk that uses each link at most once. A loop is a closed
trail of length one, and two links with the same ends form one of length two. -/
def IsClosedTrail (src tgt : E → V) (l : List (E × Bool)) : Prop :=
  l ≠ [] ∧ (l.map Prod.fst).Nodup ∧ ∃ u, IsWalk src tgt u l u

end Definitions

/-- **Optimal constants in the gauge-invariant Efron–Stein inequality.** Let `G` be a nontrivial
compact Hausdorff second countable group with Haar probability measure `ν`, let `E` be a finite set
of links with end maps `src, tgt : E → V`, and let `w ≥ 0` be link weights. A real number `m`
satisfies

`m * Var ψ ≤ ∑ e, w e * 𝔼 ‖ψ - 𝔼_e ψ‖²`

for every continuous gauge-invariant `ψ : (E → G) → ℂ`, where `𝔼_e` averages over the variable on
link `e` alone, if and only if `m` is at most the total weight of every closed trail. -/
theorem gauge_gap_iff {G V E : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [CompactSpace G] [T2Space G] [SecondCountableTopology G] [Nontrivial G]
    [MeasurableSpace G] [BorelSpace G] (ν : Measure G) [IsProbabilityMeasure ν]
    [ν.IsHaarMeasure] [Fintype E] [DecidableEq E]
    (src tgt : E → V) (w : E → ℝ) (hw : ∀ e, 0 ≤ w e) (m : ℝ) :
    (∀ ψ : (E → G) → ℂ, Continuous ψ → IsGaugeInvariant src tgt ψ →
      m * ∫ U, ‖ψ U - ∫ W, ψ W ∂(Measure.pi fun _ : E => ν)‖ ^ 2 ∂(Measure.pi fun _ : E => ν)
        ≤ ∑ e, w e * ∫ U, ‖ψ U - ∫ x, ψ (update U e x) ∂ν‖ ^ 2 ∂(Measure.pi fun _ : E => ν))
    ↔ ∀ l : List (E × Bool), IsClosedTrail src tgt l → m ≤ (l.map fun d => w d.1).sum := by
  sorry

/-- **Unweighted form.** With all weights equal to one, a natural number `k` is an admissible
constant if and only if every closed trail has at least `k` links. For a simple graph with a cycle
the largest such `k` is the girth. -/
theorem gauge_gap_length_iff {G V E : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    [CompactSpace G] [T2Space G] [SecondCountableTopology G] [Nontrivial G]
    [MeasurableSpace G] [BorelSpace G] (ν : Measure G) [IsProbabilityMeasure ν]
    [ν.IsHaarMeasure] [Fintype E] [DecidableEq E] (src tgt : E → V) (k : ℕ) :
    (∀ ψ : (E → G) → ℂ, Continuous ψ → IsGaugeInvariant src tgt ψ →
      k * ∫ U, ‖ψ U - ∫ W, ψ W ∂(Measure.pi fun _ : E => ν)‖ ^ 2 ∂(Measure.pi fun _ : E => ν)
        ≤ ∑ e, ∫ U, ‖ψ U - ∫ x, ψ (update U e x) ∂ν‖ ^ 2 ∂(Measure.pi fun _ : E => ν))
    ↔ ∀ l : List (E × Bool), IsClosedTrail src tgt l → k ≤ l.length := by
  sorry

end GaugeGap

end
