module

public import Mathlib

/-!
# Averaging over one link

For a compact group `G` with probability Haar measure `ν` and a finite set `E` of links,
`linkAvg ν e ψ` replaces the variable on link `e` by its Haar average. These operators are
commuting, idempotent and symmetric for the `L²` inner product, and preserve the mean.
-/

@[expose] public section

open MeasureTheory Function

namespace GaugeGap

variable {G E F : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [CompactSpace G]
  [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  [Fintype E] [DecidableEq E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]
  (ν : Measure G) [IsProbabilityMeasure ν]

theorem integrable_of_continuous {X : Type*} [TopologicalSpace X] [CompactSpace X]
    [SecondCountableTopology X] [MeasurableSpace X] [BorelSpace X] {F' : Type*}
    [NormedAddCommGroup F'] {μ : Measure X} [IsFiniteMeasure μ] {f : X → F'} (hf : Continuous f) :
    Integrable f μ := by
  obtain ⟨C, hC⟩ := (isCompact_range hf).isBounded.exists_norm_le
  exact Integrable.of_bound hf.aestronglyMeasurable C
    (Filter.Eventually.of_forall fun x => hC _ (Set.mem_range_self x))

/-- Resampling one coordinate from `ν` preserves the product measure. -/
theorem measurePreserving_update (e : E) :
    MeasurePreserving (fun p : (E → G) × G => update p.1 e p.2)
      ((Measure.pi fun _ : E => ν).prod ν) (Measure.pi fun _ : E => ν) := by
  have hm : Measurable (fun p : (E → G) × G => update p.1 e p.2) := measurable_update'
  refine ⟨hm, (Measure.pi_eq fun s hs => ?_).symm⟩
  have hpre : (fun p : (E → G) × G => update p.1 e p.2) ⁻¹' (Set.univ.pi s)
      = (Set.univ.pi (update s e Set.univ)) ×ˢ (s e) := by
    ext ⟨U, x⟩
    simp only [Set.mem_preimage, Set.mem_pi, Set.mem_univ, true_implies, Set.mem_prod]
    constructor
    · intro h
      refine ⟨fun i => ?_, by simpa using h e⟩
      by_cases hi : i = e
      · subst hi; simp
      · simpa [hi] using h i
    · rintro ⟨h, hx⟩ i
      by_cases hi : i = e
      · subst hi; simpa using hx
      · simpa [hi] using h i
  rw [Measure.map_apply hm (MeasurableSet.univ_pi hs), hpre, Measure.prod_prod, Measure.pi_pi,
    ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ e),
    ← Finset.mul_prod_erase Finset.univ (fun i => ν (s i)) (Finset.mem_univ e)]
  have : ∏ i ∈ Finset.univ.erase e, ν (update s e Set.univ i)
      = ∏ i ∈ Finset.univ.erase e, ν (s i) :=
    Finset.prod_congr rfl fun i hi => by rw [update_of_ne (Finset.ne_of_mem_erase hi)]
  rw [this]
  simp [mul_comm]

/-- The Haar average of `ψ` over the variable on link `e`. -/
noncomputable def linkAvg (e : E) (ψ : (E → G) → F) : (E → G) → F :=
  fun U => ∫ x, ψ (update U e x) ∂ν

theorem continuous_linkAvg (e : E) {ψ : (E → G) → F} (hψ : Continuous ψ) :
    Continuous (linkAvg ν e ψ) := by
  have h : Continuous (uncurry fun (U : E → G) (x : G) => ψ (update U e x)) :=
    hψ.comp (continuous_fst.update e continuous_snd)
  have h2 := continuous_parametric_integral_of_continuous (μ := ν) h isCompact_univ
  simp only [Measure.restrict_univ] at h2
  exact h2

theorem linkAvg_update (e : E) (ψ : (E → G) → F) (U : E → G) (y : G) :
    linkAvg ν e ψ (update U e y) = linkAvg ν e ψ U := by
  simp [linkAvg]

theorem linkAvg_idem [CompleteSpace F] (e : E) (ψ : (E → G) → F) :
    linkAvg ν e (linkAvg ν e ψ) = linkAvg ν e ψ := by
  funext U
  change ∫ x, linkAvg ν e ψ (update U e x) ∂ν = _
  simp [linkAvg_update]

theorem linkAvg_comm (e f : E) {ψ : (E → G) → F} (hψ : Continuous ψ) :
    linkAvg ν e (linkAvg ν f ψ) = linkAvg ν f (linkAvg ν e ψ) := by
  by_cases hef : e = f
  · subst hef; rfl
  funext U
  change ∫ x, ∫ y, ψ (update (update U e x) f y) ∂ν ∂ν
    = ∫ y, ∫ x, ψ (update (update U f y) e x) ∂ν ∂ν
  have hu : Continuous fun p : G × G => update U e p.1 := continuous_const.update e continuous_fst
  have hu2 : Continuous fun p : G × G => update (update U e p.1) f p.2 :=
    hu.update f continuous_snd
  have hc : Continuous (uncurry fun (x y : G) => ψ (update (update U e x) f y)) := hψ.comp hu2
  rw [integral_integral_swap (integrable_of_continuous hc)]
  refine integral_congr_ae (Filter.Eventually.of_forall fun y => ?_)
  refine integral_congr_ae (Filter.Eventually.of_forall fun x => ?_)
  change ψ _ = ψ _
  rw [update_comm hef]

theorem integral_linkAvg (e : E) {ψ : (E → G) → F} (hψ : Continuous ψ) :
    ∫ U, linkAvg ν e ψ U ∂(Measure.pi fun _ : E => ν) = ∫ U, ψ U ∂(Measure.pi fun _ : E => ν) := by
  have hmp := measurePreserving_update (E := E) ν e
  have hc : Continuous (fun p : (E → G) × G => ψ (update p.1 e p.2)) :=
    hψ.comp (continuous_fst.update e continuous_snd)
  calc ∫ U, linkAvg ν e ψ U ∂(Measure.pi fun _ : E => ν)
      = ∫ p, ψ (update p.1 e p.2) ∂((Measure.pi fun _ : E => ν).prod ν) :=
        (integral_prod _ (integrable_of_continuous hc)).symm
    _ = ∫ U, ψ U ∂(Measure.pi fun _ : E => ν) := by
        conv_rhs => rw [← hmp.map_eq]
        exact (integral_map hmp.measurable.aemeasurable hψ.aestronglyMeasurable).symm

/-- `linkAvg` as a linear map on continuous functions. -/
noncomputable def avgC (e : E) : C(E → G, F) →ₗ[ℝ] C(E → G, F) where
  toFun ψ := ⟨linkAvg ν e ψ, continuous_linkAvg ν e ψ.continuous⟩
  map_add' ψ φ := by
    ext U
    have h : ∀ χ : C(E → G, F), Integrable (fun x => χ (update U e x)) ν := fun χ =>
      integrable_of_continuous (χ.continuous.comp (continuous_const.update e continuous_id))
    exact integral_add (h ψ) (h φ)
  map_smul' c ψ := by
    ext U
    exact integral_smul c _

@[simp] theorem avgC_apply (e : E) (ψ : C(E → G, F)) (U : E → G) :
    avgC ν e ψ U = ∫ x, ψ (update U e x) ∂ν := rfl

/-- The real `L²` inner product on continuous functions of the links. -/
noncomputable def ip : C(E → G, F) →ₗ[ℝ] C(E → G, F) →ₗ[ℝ] ℝ :=
  have hI : ∀ ψ φ : C(E → G, F),
      Integrable (fun U => inner ℝ (ψ U) (φ U)) (Measure.pi fun _ : E => ν) := fun ψ φ =>
    integrable_of_continuous (ψ.continuous.inner φ.continuous)
  LinearMap.mk₂ ℝ (fun ψ φ => ∫ U, inner ℝ (ψ U) (φ U) ∂(Measure.pi fun _ : E => ν))
    (fun ψ₁ ψ₂ φ => by
      simp only [add_apply, inner_add_left]
      exact integral_add (hI _ _) (hI _ _))
    (fun c ψ φ => by
      simp only [smul_apply, real_inner_smul_left, smul_eq_mul]
      exact integral_const_mul c _)
    (fun ψ φ₁ φ₂ => by
      simp only [add_apply, inner_add_right]
      exact integral_add (hI _ _) (hI _ _))
    (fun c ψ φ => by
      simp only [smul_apply, real_inner_smul_right, smul_eq_mul]
      exact integral_const_mul c _)

theorem ip_apply (ψ φ : C(E → G, F)) :
    ip ν ψ φ = ∫ U, inner ℝ (ψ U) (φ U) ∂(Measure.pi fun _ : E => ν) := rfl

theorem ip_self (ψ : C(E → G, F)) :
    ip ν ψ ψ = ∫ U, ‖ψ U‖ ^ 2 ∂(Measure.pi fun _ : E => ν) := by
  simp only [ip_apply, real_inner_self_eq_norm_sq]

theorem ip_self_nonneg (ψ : C(E → G, F)) : 0 ≤ ip ν ψ ψ := by
  rw [ip_self]; exact integral_nonneg fun _ => by positivity

theorem ip_avg_left [CompleteSpace F] (e : E) (ψ φ : C(E → G, F)) :
    ip ν (avgC ν e ψ) φ = ip ν (avgC ν e ψ) (avgC ν e φ) := by
  rw [ip_apply, ip_apply,
    ← integral_linkAvg ν e ((avgC ν e ψ).continuous.inner φ.continuous)]
  refine integral_congr_ae (Filter.Eventually.of_forall fun U => ?_)
  change ∫ x, inner ℝ (linkAvg ν e ψ (update U e x)) (φ (update U e x)) ∂ν = _
  simp only [linkAvg_update]
  exact integral_inner
    (integrable_of_continuous (φ.continuous.comp (continuous_const.update e continuous_id))) _

theorem ip_comm (ψ φ : C(E → G, F)) : ip ν ψ φ = ip ν φ ψ := by
  simp only [ip_apply, real_inner_comm]

theorem ip_avg_symm [CompleteSpace F] (e : E) (ψ φ : C(E → G, F)) :
    ip ν (avgC ν e ψ) φ = ip ν ψ (avgC ν e φ) := by
  rw [ip_avg_left, ip_comm ν ψ, ip_avg_left ν e φ ψ, ip_comm]

theorem avgC_idem [CompleteSpace F] (e : E) (ψ : C(E → G, F)) :
    avgC ν e (avgC ν e ψ) = avgC ν e ψ :=
  ContinuousMap.ext fun U => congrFun (linkAvg_idem ν e ψ) U

theorem avgC_comm (e f : E) (ψ : C(E → G, F)) :
    avgC ν e (avgC ν f ψ) = avgC ν f (avgC ν e ψ) :=
  ContinuousMap.ext fun U => congrFun (linkAvg_comm ν e f ψ.continuous) U

/-- A function fixed by averaging over every link outside `S` depends only on the links in `S`. -/
theorem eq_of_eqOn {S : Finset E} {ψ : C(E → G, F)} (h : ∀ e ∉ S, avgC ν e ψ = ψ)
    {U U' : E → G} (hU : ∀ e ∈ S, U e = U' e) : ψ U = ψ U' := by
  have step : ∀ e ∉ S, ∀ (W : E → G) (y : G), ψ (update W e y) = ψ W := by
    intro e he W y
    have h1 := linkAvg_update ν e ψ W y
    have h2 : ∀ W, linkAvg ν e ψ W = ψ W := fun W => DFunLike.congr_fun (h e he) W
    rwa [h2, h2] at h1
  -- change the links outside `S` one at a time
  have key : ∀ T : Finset E, Disjoint T S → ψ (fun e => if e ∈ T then U' e else U e) = ψ U := by
    intro T
    induction T using Finset.induction_on with
    | empty => intro _; simp
    | insert a T ha ih =>
      intro hd
      rw [Finset.disjoint_insert_left] at hd
      rw [← ih hd.2, ← step a hd.1 (fun e => if e ∈ T then U' e else U e) (U' a)]
      congr 1
      funext e
      by_cases hea : e = a
      · subst hea; simp
      · simp [hea]
  rw [← key Sᶜ (Finset.disjoint_left.2 fun e he => by simpa using he)]
  congr 1
  funext e
  by_cases he : e ∈ S
  · simp [he, hU e he]
  · simp [he]

end GaugeGap

end
