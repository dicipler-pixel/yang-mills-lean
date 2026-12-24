module

public import Mathlib
public import GaugeGap.Sharp

/-!
# Proofs of the statements in `Challenge`
-/

@[expose] public section

open MeasureTheory Function

namespace GaugeGap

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
    ↔ ∀ l : List (E × Bool), IsClosedTrail src tgt l → m ≤ (l.map fun d => w d.1).sum :=
  optimal_constant_iff ν src tgt w hw m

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
  have h := optimal_constant_iff ν src tgt (fun _ => 1) (fun _ => zero_le_one) (k : ℝ)
  simp only [one_mul] at h
  rw [h]
  refine forall₂_congr fun l _ => ?_
  simp

end GaugeGap

end
