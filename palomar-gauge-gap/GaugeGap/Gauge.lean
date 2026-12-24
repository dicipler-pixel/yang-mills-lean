module

public import Mathlib
public import GaugeGap.Projections
public import GaugeGap.Averaging

/-!
# The gauge-invariant Efron–Stein inequality

The leaf lemma: a gauge-invariant component supported on a set `S` of links vanishes as soon as
some vertex meets `S` exactly once. No representation theory is used.
-/

@[expose] public section

open MeasureTheory Function

namespace GaugeGap

variable {G V E F : Type*} [Group G]

/-- The gauge action: `(g • U) e = g (src e) * U e * (g (tgt e))⁻¹`. -/
def gaugeAct (src tgt : E → V) (g : V → G) (U : E → G) : E → G :=
  fun e => g (src e) * U e * (g (tgt e))⁻¹

/-- `ψ` is unchanged by every gauge transformation. -/
def IsGaugeInvariant (src tgt : E → V) (ψ : (E → G) → F) : Prop :=
  ∀ (g : V → G) (U : E → G), ψ (gaugeAct src tgt g U) = ψ U

/-- No vertex meets `S` exactly once; a loop counts twice. -/
def Leafless [DecidableEq V] (src tgt : E → V) (S : Finset E) : Prop :=
  ∀ v, (S.filter fun e => src e = v).card + (S.filter fun e => tgt e = v).card ≠ 1

variable [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  [Fintype E] [DecidableEq E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]
  (ν : Measure G) [IsProbabilityMeasure ν]

/-- Haar probability measure on a compact group is right invariant. -/
theorem isMulRightInvariant_of_compact [ν.IsHaarMeasure] : ν.IsMulRightInvariant := by
  refine ⟨fun g => ?_⟩
  have : IsProbabilityMeasure (Measure.map (· * g) ν) :=
    Measure.isProbabilityMeasure_map (measurable_mul_const g).aemeasurable
  have : (Measure.map (· * g) ν).IsHaarMeasure :=
    { lt_top_of_isCompact := fun _ _ => measure_lt_top _ _
      open_pos := fun U hU hne => by
        rw [Measure.map_apply (measurable_mul_const g) hU.measurableSet]
        refine (hU.preimage (continuous_mul_const g)).measure_ne_zero ν ?_
        obtain ⟨x, hx⟩ := hne
        exact ⟨x * g⁻¹, by simpa using hx⟩ }
  exact Measure.isHaarMeasure_eq_of_isProbabilityMeasure _ _

/-- Averaging over a link preserves gauge invariance. -/
theorem IsGaugeInvariant.avgC [ν.IsHaarMeasure] {src tgt : E → V} {ψ : C(E → G, F)}
    (h : IsGaugeInvariant src tgt ψ) (e : E) :
    IsGaugeInvariant src tgt (GaugeGap.avgC ν e ψ) := by
  have := isMulRightInvariant_of_compact ν
  intro g U
  have hsub : ∀ x, update (gaugeAct src tgt g U) e (g (src e) * x * (g (tgt e))⁻¹)
      = gaugeAct src tgt g (update U e x) := by
    intro x
    funext f
    by_cases hf : f = e
    · subst hf; simp [gaugeAct]
    · simp [gaugeAct, hf]
  rw [avgC_apply, avgC_apply]
  calc ∫ x, ψ (update (gaugeAct src tgt g U) e x) ∂ν
      = ∫ x, ψ (update (gaugeAct src tgt g U) e (x * (g (tgt e))⁻¹)) ∂ν :=
        (integral_mul_right_eq_self (μ := ν)
          (fun x => ψ (update (gaugeAct src tgt g U) e x)) (g (tgt e))⁻¹).symm
    _ = ∫ x, ψ (update (gaugeAct src tgt g U) e (g (src e) * x * (g (tgt e))⁻¹)) ∂ν :=
        (integral_mul_left_eq_self (μ := ν)
          (fun x => ψ (update (gaugeAct src tgt g U) e (x * (g (tgt e))⁻¹))) (g (src e))).symm
    _ = ∫ x, ψ (update U e x) ∂ν := by simp only [hsub, h g]

/-- The gauge-invariant continuous functions as a submodule. -/
def invariantSubmodule (G F : Type*) [Group G] [TopologicalSpace G] [NormedAddCommGroup F]
    [InnerProductSpace ℝ F] (src tgt : E → V) : Submodule ℝ C(E → G, F) where
  carrier := {ψ | IsGaugeInvariant src tgt ψ}
  add_mem' ha hb g U := by simp only [ContinuousMap.add_apply, ha g U, hb g U]
  zero_mem' _ _ := rfl
  smul_mem' c _ ha g U := by simp only [ContinuousMap.smul_apply, ha g U]

/-- **Leaf lemma.** A gauge-invariant function killed by averaging over each link of `S` and fixed
by averaging over each other link vanishes when some vertex meets `S` exactly once. -/
theorem eq_zero_of_leaf [DecidableEq V] {src tgt : E → V} {S : Finset E} {ψ : C(E → G, F)}
    (hψ : IsGaugeInvariant src tgt ψ) (hin : ∀ e ∈ S, avgC ν e ψ = 0)
    (hout : ∀ e ∉ S, avgC ν e ψ = ψ) (hS : ¬ Leafless src tgt S) : ψ = 0 := by
  simp only [Leafless, not_forall, not_not] at hS
  obtain ⟨v, hv⟩ := hS
  -- it is enough that `ψ` does not depend on one link of `S`
  have finish : ∀ e ∈ S, (∀ U x, ψ (update U e x) = ψ U) → ψ = 0 := by
    intro e he hind
    rw [← hin e he]
    ext U
    simp [hind]
  rcases Nat.add_eq_one_iff.1 hv with ⟨h0, h1⟩ | ⟨h1, h0⟩
  · -- the link ends at `v`
    obtain ⟨e, he⟩ := Finset.card_eq_one.1 h1
    have hmem : e ∈ S ∧ tgt e = v := by
      have : e ∈ S.filter fun e => tgt e = v := by rw [he]; exact Finset.mem_singleton_self e
      simpa using this
    have hs : ∀ f ∈ S, src f ≠ v := fun f hf hfv => by
      have : f ∈ S.filter fun e => src e = v := by simp [hf, hfv]
      rw [Finset.card_eq_zero.1 h0] at this
      simp at this
    have ht : ∀ f ∈ S, tgt f = v → f = e := fun f hf hfv => by
      have : f ∈ S.filter fun e => tgt e = v := by simp [hf, hfv]
      rw [he] at this
      simpa using this
    refine finish e hmem.1 fun U x => ?_
    rw [← hψ (update 1 v (x⁻¹ * U e)) U]
    refine eq_of_eqOn ν hout fun f hf => ?_
    by_cases hfe : f = e
    · subst hfe
      simp [gaugeAct, hs f hf, hmem.2]
    · have : tgt f ≠ v := fun h => hfe (ht f hf h)
      simp [gaugeAct, hs f hf, this, hfe]
  · -- the link starts at `v`
    obtain ⟨e, he⟩ := Finset.card_eq_one.1 h1
    have hmem : e ∈ S ∧ src e = v := by
      have : e ∈ S.filter fun e => src e = v := by rw [he]; exact Finset.mem_singleton_self e
      simpa using this
    have hs : ∀ f ∈ S, tgt f ≠ v := fun f hf hfv => by
      have : f ∈ S.filter fun e => tgt e = v := by simp [hf, hfv]
      rw [Finset.card_eq_zero.1 h0] at this
      simp at this
    have ht : ∀ f ∈ S, src f = v → f = e := fun f hf hfv => by
      have : f ∈ S.filter fun e => src e = v := by simp [hf, hfv]
      rw [he] at this
      simpa using this
    refine finish e hmem.1 fun U x => ?_
    rw [← hψ (update 1 v (x * (U e)⁻¹)) U]
    refine eq_of_eqOn ν hout fun f hf => ?_
    by_cases hfe : f = e
    · subst hfe
      simp [gaugeAct, hs f hf, hmem.2]
    · have : src f ≠ v := fun h => hfe (ht f hf h)
      simp [gaugeAct, hs f hf, this, hfe]

/-- Mean-zero form of the inequality. -/
theorem meanZero_bound [DecidableEq V] [ν.IsHaarMeasure] (src tgt : E → V) (w : E → ℝ) (m : ℝ)
    (hm : ∀ S : Finset E, S.Nonempty → Leafless src tgt S → m ≤ ∑ e ∈ S, w e)
    (ψ : C(E → G, F)) (hψ : IsGaugeInvariant src tgt ψ)
    (h0 : ∫ U, ψ U ∂(Measure.pi fun _ : E => ν) = 0) :
    m * ip ν ψ ψ ≤ ∑ e, w e * ip ν (ψ - avgC ν e ψ) (ψ - avgC ν e ψ) := by
  have key := weighted_bound (P := fun e => avgC (F := F) ν e) (ip ν) (ip_self_nonneg ν)
    (fun e f x => avgC_comm ν e f x) (fun e x => avgC_idem ν e x)
    (fun e x y => ip_avg_symm ν e x y) w (Finset.univ : Finset E).toList
    (Finset.nodup_toList _) ψ m
  rw [Finset.sum_toList] at key
  refine key fun S => ?_
  rw [Finset.sum_toList, Finset.sum_ite_mem, Finset.univ_inter]
  set φ := comp (fun e => avgC (F := F) ν e) S (Finset.univ : Finset E).toList ψ with hφ
  have hin : ∀ e ∈ S, avgC ν e φ = 0 := fun e he =>
    apply_comp_of_mem (P := fun e => avgC (F := F) ν e) (fun e f x => avgC_comm ν e f x)
      (fun e x => avgC_idem ν e x) he _ ψ (by simp)
  have hout : ∀ e ∉ S, avgC ν e φ = φ := fun e he =>
    apply_comp_of_notMem (P := fun e => avgC (F := F) ν e) (fun e f x => avgC_comm ν e f x)
      (fun e x => avgC_idem ν e x) he _ ψ (by simp)
  have hinv : IsGaugeInvariant src tgt φ :=
    comp_mem (P := fun e => avgC (F := F) ν e) (invariantSubmodule G F src tgt)
      (fun e x hx => IsGaugeInvariant.avgC ν hx e) S _ ψ hψ
  by_cases hS : S.Nonempty
  · by_cases hl : Leafless src tgt S
    · exact Or.inr (hm S hS hl)
    · exact Or.inl (eq_zero_of_leaf ν hinv hin hout hl)
  · -- the empty component is the mean
    left
    rw [Finset.not_nonempty_iff_eq_empty] at hS
    let K : Submodule ℝ C(E → G, F) :=
      { carrier := {χ | ∫ U, χ U ∂(Measure.pi fun _ : E => ν) = 0}
        add_mem' := fun {a b} ha hb => by
          simp only [Set.mem_setOf_eq, ContinuousMap.add_apply] at *
          rw [integral_add (integrable_of_continuous a.continuous)
            (integrable_of_continuous b.continuous), ha, hb, add_zero]
        zero_mem' := by simp
        smul_mem' := fun c a ha => by
          simp only [Set.mem_setOf_eq, ContinuousMap.smul_apply] at *
          rw [integral_smul, ha, smul_zero] }
    have hmean : ∫ U, φ U ∂(Measure.pi fun _ : E => ν) = 0 :=
      comp_mem (P := fun e => avgC (F := F) ν e) K
        (fun e x hx => (integral_linkAvg ν e x.continuous).trans hx) S _ ψ h0
    ext U
    have hconst : ∀ W, φ W = φ U := fun W =>
      eq_of_eqOn ν hout (by simp [hS])
    simpa [hconst] using hmean

/-- **Gauge-invariant Efron–Stein inequality.** -/
theorem gauge_variance_le [DecidableEq V] [ν.IsHaarMeasure] (src tgt : E → V) (w : E → ℝ) (m : ℝ)
    (hm : ∀ S : Finset E, S.Nonempty → Leafless src tgt S → m ≤ ∑ e ∈ S, w e)
    (ψ : (E → G) → F) (hc : Continuous ψ) (hψ : IsGaugeInvariant src tgt ψ) :
    m * ∫ U, ‖ψ U - ∫ W, ψ W ∂(Measure.pi fun _ : E => ν)‖ ^ 2 ∂(Measure.pi fun _ : E => ν)
      ≤ ∑ e, w e * ∫ U, ‖ψ U - ∫ x, ψ (update U e x) ∂ν‖ ^ 2 ∂(Measure.pi fun _ : E => ν) := by
  set c := ∫ W, ψ W ∂(Measure.pi fun _ : E => ν) with hcdef
  let φ : C(E → G, F) := ⟨fun U => ψ U - c, hc.sub continuous_const⟩
  have hφ : IsGaugeInvariant src tgt φ := fun g U => by
    change ψ _ - c = ψ _ - c
    rw [hψ g U]
  have h0 : ∫ U, φ U ∂(Measure.pi fun _ : E => ν) = 0 := by
    change ∫ U, (ψ U - c) ∂(Measure.pi fun _ : E => ν) = 0
    rw [integral_sub (integrable_of_continuous hc) (integrable_const c)]
    simp [hcdef]
  have key := meanZero_bound ν src tgt w m hm φ hφ h0
  rw [ip_self] at key
  refine key.trans_eq (Finset.sum_congr rfl fun e _ => ?_)
  rw [ip_self]
  congr 2
  funext U
  congr 2
  change (ψ U - c) - ∫ x, (ψ (update U e x) - c) ∂ν = _
  have hi : Integrable (fun x => ψ (update U e x)) ν :=
    integrable_of_continuous (hc.comp (continuous_const.update e continuous_id))
  rw [integral_sub hi (integrable_const c)]
  simp

end GaugeGap

end
