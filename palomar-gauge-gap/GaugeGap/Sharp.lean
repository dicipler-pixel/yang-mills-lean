module

public import Mathlib
public import GaugeGap.Trails

/-!
# Sharpness: holonomies of closed trails

A mean-zero class function of the holonomy around a closed trail turns the inequality into an
equality, so the admissible constants are exactly the lower bounds for the weights of closed
trails.
-/

@[expose] public section

open MeasureTheory Function

namespace GaugeGap

variable {G V E : Type*} [Group G]

/-- Parallel transport along one dart. -/
def dartVal (U : E → G) (d : E × Bool) : G := if d.2 then U d.1 else (U d.1)⁻¹

/-- Holonomy along a list of darts. -/
def hol (U : E → G) (l : List (E × Bool)) : G := (l.map (dartVal U)).prod

theorem hol_gaugeAct (src tgt : E → V) (g : V → G) (U : E → G) :
    ∀ (l : List (E × Bool)) (u v : V), IsWalk src tgt u l v →
      hol (gaugeAct src tgt g U) l = g u * hol U l * (g v)⁻¹
  | [], u, v, h => by
      have : u = v := h
      subst this; simp [hol]
  | (e, b) :: l, u, v, h => by
      have ih := hol_gaugeAct src tgt g U l _ v h.2
      have hu : dartStart src tgt (e, b) = u := h.1
      simp only [hol, List.map_cons, List.prod_cons] at ih ⊢
      rw [ih, ← hu]
      cases b <;> simp [dartVal, gaugeAct, dartStart, dartEnd, mul_assoc]

theorem hol_update_of_notMem [DecidableEq E] {l : List (E × Bool)} {e : E}
    (h : e ∉ l.map Prod.fst) (U : E → G) (x : G) : hol (update U e x) l = hol U l := by
  unfold hol
  congr 1
  refine List.map_congr_left fun d hd => ?_
  have : d.1 ≠ e := fun h' => h (h' ▸ List.mem_map_of_mem hd)
  simp [dartVal, this]

variable [TopologicalSpace G] [IsTopologicalGroup G]

theorem continuous_hol (l : List (E × Bool)) : Continuous fun U : E → G => hol U l := by
  induction l with
  | nil => simpa [hol] using continuous_const
  | cons d l ih =>
    have hd : Continuous fun U : E → G => dartVal U d := by
      obtain ⟨e, b⟩ := d
      have he : Continuous fun U : E → G => U e := continuous_apply e
      cases b
      · simpa [dartVal] using he.inv
      · simpa [dartVal] using he
    have h2 : (fun U : E → G => hol U (d :: l)) = fun U => dartVal U d * hol U l := by
      funext U; simp [hol]
    rw [h2]
    exact hd.mul ih

variable [CompactSpace G] [SecondCountableTopology G] [MeasurableSpace G] [BorelSpace G]
  (ν : Measure G) [IsProbabilityMeasure ν]

/-- Haar probability measure on a compact group is invariant under inversion. -/
theorem isInvInvariant_of_compact [ν.IsHaarMeasure] : ν.IsInvInvariant := by
  have := isMulRightInvariant_of_compact ν
  refine ⟨?_⟩
  have h1 : IsProbabilityMeasure ν.inv := by
    constructor
    simp [Measure.inv_apply]
  have h2 : ν.inv.IsHaarMeasure :=
    { lt_top_of_isCompact := fun _ _ => measure_lt_top _ _
      open_pos := fun U hU hne => by
        rw [Measure.inv_apply]
        exact hU.inv.measure_ne_zero ν hne.inv }
  exact Measure.isHaarMeasure_eq_of_isProbabilityMeasure _ _

/-- A nontrivial compact Hausdorff group carries a nonzero continuous class function of mean
zero. -/
theorem exists_classFunction [ν.IsHaarMeasure] [T2Space G] [Nontrivial G] :
    ∃ f : G → ℝ, Continuous f ∧ (∀ g x, f (g * x * g⁻¹) = f x) ∧ ∫ x, f x ∂ν = 0 ∧
      ∃ x, f x ≠ 0 := by
  have := isMulRightInvariant_of_compact ν
  obtain ⟨a, ha⟩ := exists_ne (1 : G)
  have hcc : Continuous fun k : G => k * a * k⁻¹ := by fun_prop
  have hK : IsClosed (Set.range fun k : G => k * a * k⁻¹) := (isCompact_range hcc).isClosed
  have hdisj : Disjoint (Set.range fun k : G => k * a * k⁻¹) {(1 : G)} := by
    rw [Set.disjoint_singleton_right]
    rintro ⟨k, hk⟩
    apply ha
    have : k * a * k⁻¹ = 1 := hk
    simpa using this
  obtain ⟨h, h0, h1, -⟩ := exists_continuous_zero_one_of_isClosed hK isClosed_singleton hdisj
  let H : G → ℝ := fun x => ∫ k, h (k * x * k⁻¹) ∂ν
  have hHc : Continuous H := by
    have hu : Continuous (uncurry fun (x k : G) => h (k * x * k⁻¹)) := by
      refine h.continuous.comp ?_
      fun_prop
    have h2 := continuous_parametric_integral_of_continuous (μ := ν) hu isCompact_univ
    simp only [Measure.restrict_univ] at h2
    exact h2
  have hHcl : ∀ g x, H (g * x * g⁻¹) = H x := by
    intro g x
    refine Eq.trans ?_ (integral_mul_right_eq_self (μ := ν) (fun k => h (k * x * k⁻¹)) g)
    refine integral_congr_ae (Filter.Eventually.of_forall fun k => ?_)
    simp [mul_assoc]
  have hH1 : H 1 = 1 := by
    have : ∀ k : G, h (k * 1 * k⁻¹) = 1 := fun k => by
      simpa using h1 (Set.mem_singleton (1 : G))
    change ∫ k, h (k * 1 * k⁻¹) ∂ν = 1
    rw [integral_congr_ae (Filter.Eventually.of_forall this)]
    simp
  have hHa : H a = 0 := by
    have : ∀ k : G, h (k * a * k⁻¹) = 0 := fun k => by
      simpa using h0 (Set.mem_range_self (f := fun k : G => k * a * k⁻¹) k)
    change ∫ k, h (k * a * k⁻¹) ∂ν = 0
    rw [integral_congr_ae (Filter.Eventually.of_forall this)]
    simp
  refine ⟨fun x => H x - ∫ y, H y ∂ν, hHc.sub continuous_const, fun g x => by simp only [hHcl], ?_, ?_⟩
  · rw [integral_sub (integrable_of_continuous hHc) (integrable_const _)]
    simp
  · by_contra hcon
    push Not at hcon
    have e1 := hcon 1
    have e2 := hcon a
    rw [hH1] at e1
    rw [hHa] at e2
    linarith

variable [Fintype E] [DecidableEq E]

/-- Averaging a mean-zero function of the holonomy over a link used once gives zero. -/
theorem integral_hol_update [ν.IsHaarMeasure] {f : G → ℂ} (h0 : ∫ x, f x ∂ν = 0)
    {l : List (E × Bool)} (hl : (l.map Prod.fst).Nodup) {e : E} (he : e ∈ l.map Prod.fst)
    (U : E → G) : ∫ x, f (hol (update U e x) l) ∂ν = 0 := by
  have := isMulRightInvariant_of_compact ν
  have := isInvInvariant_of_compact ν
  obtain ⟨d, hd, rfl⟩ := List.mem_map.1 he
  obtain ⟨a, b, rfl⟩ := List.append_of_mem hd
  have hnd : d.1 ∉ a.map Prod.fst ∧ d.1 ∉ b.map Prod.fst := by
    simp only [List.map_append, List.map_cons] at hl
    have h1 := List.nodup_middle.1 hl
    have h2 := (List.nodup_cons.1 h1).1
    simp only [List.mem_append, not_or] at h2
    exact h2
  have hsplit : ∀ x, hol (update U d.1 x) (a ++ d :: b)
      = hol U a * (if d.2 then x else x⁻¹) * hol U b := by
    intro x
    have e1 := hol_update_of_notMem hnd.1 U x
    have e2 := hol_update_of_notMem hnd.2 U x
    unfold hol at e1 e2 ⊢
    rw [List.map_append, List.prod_append, List.map_cons, List.prod_cons, e1, e2, ← mul_assoc]
    simp [dartVal]
  simp only [hsplit]
  have base : ∫ x, f (hol U a * x * hol U b) ∂ν = 0 := by
    rw [integral_mul_right_eq_self (μ := ν) (fun x => f (hol U a * x * hol U b)) 1 |>.symm]
    have h1 := integral_mul_left_eq_self (μ := ν) (fun x => f (x * hol U b)) (hol U a)
    have h2 := integral_mul_right_eq_self (μ := ν) f (hol U b)
    simp only [mul_one]
    rw [h1, h2, h0]
  cases hb : d.2 with
  | true => simpa using base
  | false =>
    have := integral_inv_eq_self (fun x => f (hol U a * x * hol U b)) ν
    simpa using this.trans base

/-- **The optimal constants.** For nonnegative link weights, `m` is admissible in the
gauge-invariant Efron–Stein inequality exactly when `m` is at most the weight of every closed
trail. -/
theorem optimal_constant_iff [ν.IsHaarMeasure] [T2Space G] [Nontrivial G] (src tgt : E → V) (w : E → ℝ)
    (hw : ∀ e, 0 ≤ w e) (m : ℝ) :
    (∀ ψ : (E → G) → ℂ, Continuous ψ → IsGaugeInvariant src tgt ψ →
      m * ∫ U, ‖ψ U - ∫ W, ψ W ∂(Measure.pi fun _ : E => ν)‖ ^ 2 ∂(Measure.pi fun _ : E => ν)
        ≤ ∑ e, w e * ∫ U, ‖ψ U - ∫ x, ψ (update U e x) ∂ν‖ ^ 2 ∂(Measure.pi fun _ : E => ν))
    ↔ ∀ l : List (E × Bool), IsClosedTrail src tgt l → m ≤ (l.map fun d => w d.1).sum := by
  classical
  constructor
  · rintro H l ⟨hne, hnd, u, hwalk⟩
    obtain ⟨f, hfc, hfcl, hf0, x₀, hx₀⟩ := exists_classFunction ν
    let F : G → ℂ := fun x => (f x : ℂ)
    have hF0 : ∫ x, F x ∂ν = 0 := by
      change ∫ x, ((f x : ℝ) : ℂ) ∂ν = 0
      rw [integral_complex_ofReal, hf0]; simp
    have hFc : Continuous F := Complex.continuous_ofReal.comp hfc
    let ψ : (E → G) → ℂ := fun U => F (hol U l)
    have hψc : Continuous ψ := hFc.comp (continuous_hol l)
    have hψg : IsGaugeInvariant src tgt ψ := fun g U => by
      change F _ = F _
      rw [hol_gaugeAct src tgt g U l u u hwalk]
      change ((f _ : ℝ) : ℂ) = ((f _ : ℝ) : ℂ)
      rw [hfcl]
    have hin : ∀ e ∈ l.map Prod.fst, ∀ U, ∫ x, ψ (update U e x) ∂ν = 0 := fun e he U =>
      integral_hol_update ν hF0 hnd he U
    have hout : ∀ e ∉ l.map Prod.fst, ∀ U, ∫ x, ψ (update U e x) ∂ν = ψ U := fun e he U => by
      have : ∀ x, ψ (update U e x) = ψ U := fun x => by
        change F _ = F _
        rw [hol_update_of_notMem he]
      simp [this]
    obtain ⟨d, l', rfl⟩ := List.exists_cons_of_ne_nil hne
    have hmean : ∫ W, ψ W ∂(Measure.pi fun _ : E => ν) = 0 := by
      rw [← integral_linkAvg ν d.1 hψc]
      have : ∀ U, linkAvg ν d.1 ψ U = 0 := hin d.1 (by simp)
      simp [this]
    have key := H ψ hψc hψg
    rw [hmean] at key
    set I := ∫ U, ‖ψ U‖ ^ 2 ∂(Measure.pi fun _ : E => ν) with hI
    have hterm : ∀ e, w e * ∫ U, ‖ψ U - ∫ x, ψ (update U e x) ∂ν‖ ^ 2
        ∂(Measure.pi fun _ : E => ν) = if e ∈ (d :: l').map Prod.fst then w e * I else 0 := by
      intro e
      split_ifs with he
      · simp only [hin e he, sub_zero, hI]
      · simp only [hout e he, sub_self]; simp
    simp only [sub_zero, hterm] at key
    have hsum : (∑ e, if e ∈ (d :: l').map Prod.fst then w e * I else 0)
        = ((d :: l').map fun d => w d.1).sum * I := by
      have h1 : (∑ e, if e ∈ (d :: l').map Prod.fst then w e * I else 0)
          = ∑ e ∈ ((d :: l').map Prod.fst).toFinset, w e * I := by
        rw [← Finset.sum_filter]
        refine Finset.sum_congr ?_ fun _ _ => rfl
        ext e; simp
      rw [h1, List.sum_toFinset _ hnd, List.map_map, ← List.sum_map_mul_right]
      rfl
    rw [hsum] at key
    have hpos : 0 < I := by
      -- the holonomy takes every value
      let U₀ : E → G := update 1 d.1 (if d.2 then x₀ else x₀⁻¹)
      have hU₀ : hol U₀ (d :: l') = x₀ := by
        have hd : d.1 ∉ l'.map Prod.fst := (List.nodup_cons.1 (by simpa using hnd)).1
        have h2 : hol U₀ l' = 1 := by
          rw [hol_update_of_notMem hd]
          unfold hol
          refine List.prod_eq_one fun y hy => ?_
          obtain ⟨z, -, rfl⟩ := List.mem_map.1 hy
          simp [dartVal]
        have h3 : dartVal U₀ d = x₀ := by
          simp only [dartVal, U₀, update_self]
          split_ifs <;> simp
        unfold hol at h2 ⊢
        rw [List.map_cons, List.prod_cons, h2, h3, mul_one]
      have hc2 : Continuous fun U => ‖ψ U‖ ^ 2 := by fun_prop
      refine hc2.integral_pos_of_hasCompactSupport_nonneg_ne_zero
        (HasCompactSupport.of_compactSpace _) (fun U => by positivity) (x := U₀) ?_
      have : ψ U₀ ≠ 0 := by
        change ((f (hol U₀ (d :: l')) : ℝ) : ℂ) ≠ 0
        rw [hU₀]; exact_mod_cast hx₀
      positivity
    exact le_of_mul_le_mul_right key hpos
  · intro H ψ hψc hψg
    refine gauge_variance_le ν src tgt w m (fun S hne hS => ?_) ψ hψc hψg
    obtain ⟨l, hl, hlS⟩ := exists_closedTrail_of_leafless hne hS
    refine (H l hl).trans ?_
    have : (l.map fun d => w d.1).sum = ∑ e ∈ (l.map Prod.fst).toFinset, w e := by
      rw [List.sum_toFinset _ hl.2.1, List.map_map]; rfl
    rw [this]
    refine Finset.sum_le_sum_of_subset_of_nonneg (fun e he => ?_) fun e _ _ => hw e
    obtain ⟨d, hd, rfl⟩ := List.mem_map.1 (List.mem_toFinset.1 he)
    exact hlS d hd

end GaugeGap

end
