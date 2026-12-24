module

public import Mathlib

/-!
# Commuting symmetric idempotents and a weighted counting bound

Abstract linear algebra behind the gauge-invariant Efron–Stein inequality. A finite list of
commuting idempotents `P e`, symmetric for a positive semidefinite bilinear form `B`, splits a
vector `v` into components `comp P S l v` indexed by subsets `S`: apply `1 - P e` for `e ∈ S` and
`P e` for `e ∉ S`. If every component with weight below `m` vanishes, then
`m * B v v ≤ ∑ e, w e * B (v - P e v) (v - P e v)`.
-/

@[expose] public section

namespace GaugeGap

variable {E H : Type*} [DecidableEq E] [AddCommGroup H] [Module ℝ H]

/-- The `S`-component of `v`: apply `1 - P e` for `e ∈ S` and `P e` for `e ∉ S`, for `e` in the
list. -/
def comp (P : E → H →ₗ[ℝ] H) (S : Finset E) : List E → H → H
  | [], v => v
  | a :: l, v => comp P S l (if a ∈ S then v - P a v else P a v)

variable {P : E → H →ₗ[ℝ] H}

theorem comp_congr {S T : Finset E} :
    ∀ (l : List E) (v : H), (∀ e ∈ l, (e ∈ S ↔ e ∈ T)) → comp P S l v = comp P T l v
  | [], _, _ => rfl
  | a :: l, v, h => by
      have ha : (a ∈ S ↔ a ∈ T) := h a List.mem_cons_self
      have hl : ∀ e ∈ l, (e ∈ S ↔ e ∈ T) := fun e he => h e (List.mem_cons_of_mem a he)
      simp only [comp, ha]
      exact comp_congr l _ hl

theorem comp_zero (S : Finset E) : ∀ l : List E, comp P S l 0 = 0
  | [] => rfl
  | a :: l => by
      have : (if a ∈ S then (0 : H) - P a 0 else P a 0) = 0 := by split_ifs <;> simp
      simp only [comp, this]
      exact comp_zero S l

/-- Each `P e` commutes with taking components. -/
theorem apply_comp (hc : ∀ e f x, P e (P f x) = P f (P e x)) (S : Finset E) (e : E) :
    ∀ (l : List E) (v : H), P e (comp P S l v) = comp P S l (P e v)
  | [], _ => rfl
  | a :: l, v => by
      have : P e (if a ∈ S then v - P a v else P a v)
          = if a ∈ S then P e v - P a (P e v) else P a (P e v) := by
        split_ifs
        · rw [map_sub, hc e a]
        · rw [hc e a]
      simp only [comp]
      rw [apply_comp hc S e l, this]

/-- The `S`-component is killed by `P e` for `e ∈ S`. -/
theorem apply_comp_of_mem (hc : ∀ e f x, P e (P f x) = P f (P e x)) (hi : ∀ e x, P e (P e x) = P e x)
    {S : Finset E} {e : E} (heS : e ∈ S) :
    ∀ (l : List E) (v : H), e ∈ l → P e (comp P S l v) = 0
  | a :: l, v, h => by
      simp only [comp]
      by_cases hae : a = e
      · subst hae
        rw [apply_comp hc, ite_eq_left heS, map_sub, hi, sub_self, comp_zero]
      · exact apply_comp_of_mem hc hi heS l _ ((List.mem_cons.1 h).resolve_left (Ne.symm hae))

/-- The `S`-component is fixed by `P e` for `e ∉ S`. -/
theorem apply_comp_of_notMem (hc : ∀ e f x, P e (P f x) = P f (P e x))
    (hi : ∀ e x, P e (P e x) = P e x) {S : Finset E} {e : E} (heS : e ∉ S) :
    ∀ (l : List E) (v : H), e ∈ l → P e (comp P S l v) = comp P S l v
  | a :: l, v, h => by
      simp only [comp]
      by_cases hae : a = e
      · subst hae
        rw [apply_comp hc, ite_eq_right heS, hi]
      · exact apply_comp_of_notMem hc hi heS l _ ((List.mem_cons.1 h).resolve_left (Ne.symm hae))

/-- A submodule stable under every `P e` contains the components of its elements. -/
theorem comp_mem (K : Submodule ℝ H) (hK : ∀ e, ∀ x ∈ K, P e x ∈ K) (S : Finset E) :
    ∀ (l : List E) (v : H), v ∈ K → comp P S l v ∈ K
  | [], _, h => h
  | a :: l, v, h => by
      simp only [comp]
      apply comp_mem K hK S l
      split_ifs
      · exact K.sub_mem h (hK a v h)
      · exact hK a v h

/-- **Weighted counting bound.** -/
theorem weighted_bound (B : H →ₗ[ℝ] H →ₗ[ℝ] ℝ) (hpos : ∀ x, 0 ≤ B x x)
    (hc : ∀ e f x, P e (P f x) = P f (P e x)) (hi : ∀ e x, P e (P e x) = P e x)
    (hs : ∀ e x y, B (P e x) y = B x (P e y)) (w : E → ℝ) :
    ∀ (l : List E), l.Nodup → ∀ (v : H) (m : ℝ),
      (∀ S : Finset E, comp P S l v = 0 ∨ m ≤ (l.map fun e => if e ∈ S then w e else 0).sum) →
      m * B v v ≤ (l.map fun e => w e * B (v - P e v) (v - P e v)).sum
  | [], _, v, m, h => by
      rcases h ∅ with h | h
      · simp only [comp] at h
        simp [h]
      · simp only [List.map_nil, List.sum_nil] at h ⊢
        exact mul_nonpos_of_nonpos_of_nonneg h (hpos v)
  | a :: l, hl, v, m, h => by
      have hal : a ∉ l := (List.nodup_cons.1 hl).1
      have hl' : l.Nodup := (List.nodup_cons.1 hl).2
      set x := P a v with hx
      set y := v - P a v with hy
      have hv : v = x + y := by simp [hx, hy]
      have hPx : P a x = x := by rw [hx, hi]
      have hPy : P a y = 0 := by rw [hy, map_sub, hi, sub_self]
      -- orthogonality of the two halves
      have orth : ∀ p q : H, P a p = p → P a q = 0 → B p q = 0 := by
        intro p q hp hq
        rw [← hp, hs, hq, map_zero]
      have orth' : ∀ p q : H, P a p = p → P a q = 0 → B q p = 0 := by
        intro p q hp hq
        rw [← hp, ← hs, hq, map_zero, LinearMap.zero_apply]
      have split : ∀ p q : H, P a p = p → P a q = 0 → B (p + q) (p + q) = B p p + B q q := by
        intro p q hp hq
        simp only [map_add, LinearMap.add_apply, orth p q hp hq, orth' p q hp hq]
        ring
      -- the induction hypothesis on each half
      have h0 : m * B x x ≤ (l.map fun e => w e * B (x - P e x) (x - P e x)).sum := by
        refine weighted_bound B hpos hc hi hs w l hl' x m fun S => ?_
        have key := h (S.erase a)
        have e1 : comp P (S.erase a) (a :: l) v = comp P S l x := by
          simp only [comp, Finset.notMem_erase, ite_false]
          refine comp_congr l _ fun e he => ?_
          have : e ≠ a := fun h => hal (h ▸ he)
          simp [this]
        have e2 : ((a :: l).map fun e => if e ∈ S.erase a then w e else 0).sum
            = (l.map fun e => if e ∈ S then w e else 0).sum := by
          simp only [List.map_cons, List.sum_cons, Finset.notMem_erase, ite_false, zero_add]
          congr 1
          refine List.map_congr_left fun e he => ?_
          have : e ≠ a := fun h => hal (h ▸ he)
          simp [this]
        rwa [e1, e2] at key
      have h1 : (m - w a) * B y y ≤ (l.map fun e => w e * B (y - P e y) (y - P e y)).sum := by
        refine weighted_bound B hpos hc hi hs w l hl' y (m - w a) fun S => ?_
        have key := h (insert a S)
        have e1 : comp P (insert a S) (a :: l) v = comp P S l y := by
          simp only [comp, Finset.mem_insert_self, ite_true]
          refine comp_congr l _ fun e he => ?_
          have : e ≠ a := fun h => hal (h ▸ he)
          simp [this]
        have e2 : ((a :: l).map fun e => if e ∈ insert a S then w e else 0).sum
            = w a + (l.map fun e => if e ∈ S then w e else 0).sum := by
          simp only [List.map_cons, List.sum_cons, Finset.mem_insert_self, ite_true]
          congr 2
          refine List.map_congr_left fun e he => ?_
          have : e ≠ a := fun h => hal (h ▸ he)
          simp [this]
        rw [e1, e2] at key
        exact key.imp_right fun h => by linarith
      -- the energies split
      have hE : ∀ e, B (v - P e v) (v - P e v)
          = B (x - P e x) (x - P e x) + B (y - P e y) (y - P e y) := by
        intro e
        have : v - P e v = (x - P e x) + (y - P e y) := by
          rw [hv, map_add]; abel
        rw [this]
        refine split _ _ ?_ ?_
        · rw [map_sub, hc a e, hPx]
        · rw [map_sub, hc a e, hPy, map_zero, sub_zero]
      have hsum : (l.map fun e => w e * B (v - P e v) (v - P e v)).sum
          = (l.map fun e => w e * B (x - P e x) (x - P e x)).sum
            + (l.map fun e => w e * B (y - P e y) (y - P e y)).sum := by
        rw [← List.sum_map_add]
        congr 1
        refine List.map_congr_left fun e _ => ?_
        rw [hE e]; ring
      have hB : B v v = B x x + B y y := by
        conv_lhs => rw [hv]
        exact split x y hPx hPy
      simp only [List.map_cons, List.sum_cons]
      rw [hsum, hB]
      have : B (v - P a v) (v - P a v) = B y y := by rw [hy]
      rw [this]
      nlinarith [h0, h1]

end GaugeGap

end
