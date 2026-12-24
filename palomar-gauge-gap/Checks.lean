module

public import Mathlib
public import Solution

/-!
# Checks: the hypotheses hold for `SU(3)`

These instances show that the main theorem applies to the special unitary group. They are not
compared statements.
-/

@[expose] public section

open MeasureTheory GaugeGap

/-- The group `SU(3)`. -/
abbrev SU3 := Matrix.specialUnitaryGroup (Fin 3) ℂ

instance : SecondCountableTopology (Matrix (Fin 3) (Fin 3) ℂ) :=
  inferInstanceAs (SecondCountableTopology (Fin 3 → Fin 3 → ℂ))

instance : SecondCountableTopology SU3 := TopologicalSpace.Subtype.secondCountableTopology _

instance : IsTopologicalGroup SU3 where
  continuous_inv := by
    refine Continuous.subtype_mk (p := fun A => A ∈ Matrix.specialUnitaryGroup (Fin 3) ℂ)
      (f := fun A : SU3 => star (A : Matrix (Fin 3) (Fin 3) ℂ)) ?_ _
    exact continuous_subtype_val.star

instance : Nontrivial SU3 := by
  have h : (Matrix.diagonal ![(-1 : ℂ), -1, 1]) ∈ Matrix.specialUnitaryGroup (Fin 3) ℂ := by
    rw [Matrix.mem_specialUnitaryGroup_iff, Matrix.mem_unitaryGroup_iff]
    constructor
    · rw [Matrix.star_eq_conjTranspose, Matrix.diagonal_conjTranspose, Matrix.diagonal_mul_diagonal,
        ← Matrix.diagonal_one]
      congr 1
      funext i
      fin_cases i <;> simp
    · rw [Matrix.det_diagonal, Fin.prod_univ_three]; simp
  refine ⟨⟨⟨_, h⟩, 1, fun h1 => ?_⟩⟩
  have h2 := congrFun (congrFun (congrArg Subtype.val h1) 0) 0
  have h3 : (-1 : ℂ) = 1 := by simpa using h2
  norm_num at h3

/-- The main theorem for `SU(3)` lattice gauge theory on any finite graph. -/
theorem su3_gauge_gap_length_iff {V E : Type*} [Fintype E] [DecidableEq E]
    [MeasurableSpace SU3] [BorelSpace SU3] (ν : Measure SU3) [IsProbabilityMeasure ν]
    [ν.IsHaarMeasure] (src tgt : E → V) (k : ℕ) :
    (∀ ψ : (E → SU3) → ℂ, Continuous ψ → IsGaugeInvariant src tgt ψ →
      k * ∫ U, ‖ψ U - ∫ W, ψ W ∂(Measure.pi fun _ : E => ν)‖ ^ 2 ∂(Measure.pi fun _ : E => ν)
        ≤ ∑ e, ∫ U, ‖ψ U - ∫ x, ψ (Function.update U e x) ∂ν‖ ^ 2 ∂(Measure.pi fun _ : E => ν))
    ↔ ∀ l : List (E × Bool), IsClosedTrail src tgt l → k ≤ l.length :=
  gauge_gap_length_iff ν src tgt k

/-- `SU(3)` carries a Haar probability measure for its Borel sets, so the measure hypotheses can be
met. -/
theorem exists_haar_su3 : ∃ (_ : MeasurableSpace SU3) (_ : BorelSpace SU3) (ν : Measure SU3),
    IsProbabilityMeasure ν ∧ ν.IsHaarMeasure := by
  letI : MeasurableSpace SU3 := borel SU3
  haveI : BorelSpace SU3 := ⟨rfl⟩
  refine ⟨inferInstance, inferInstance, Measure.haarMeasure ⊤, ⟨?_⟩, inferInstance⟩
  exact Measure.haarMeasure_self

/-- The boundary of a square is a closed trail of length four. -/
theorem square_isClosedTrail : IsClosedTrail (fun e : Fin 4 => e) (fun e : Fin 4 => e + 1)
    [(0, true), (1, true), (2, true), (3, true)] := by
  refine ⟨by simp, by decide, 0, ?_⟩
  simp only [IsWalk, dartStart, dartEnd]
  decide

end

#print axioms GaugeGap.gauge_gap_iff
#print axioms GaugeGap.gauge_gap_length_iff
#print axioms su3_gauge_gap_length_iff
