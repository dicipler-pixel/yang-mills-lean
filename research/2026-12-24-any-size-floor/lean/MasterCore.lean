/-
# SCRIPT: MasterCore.lean
The arithmetic, counting and summation that carry the numbers in THEOREM.md
(floor c*sqrt(1 - lambda/lambda_c)) and in THEOREM.md, steps 3-6.
Core Lean 4.33.0 only: no imports, no Mathlib.
What is NOT here is listed in README.md.
-/
namespace MasterCore
open Lean.Grind Std
set_option linter.unusedSectionVars false

/-! ## Part 1. The SU(3) one-link inequality, for every irrep -/

/-- Casimir of the irrep (p,q): (p^2+q^2+pq)/3 + p + q. -/
def cas (p q : Nat) : Rat := ((p*p + q*q + p*q : Nat) : Rat) / 3 + (p : Rat) + (q : Rat)
/-- Three times the Casimir, as a natural number. -/
def c3 (p q : Nat) : Nat := p*p + q*q + p*q + 3*(p+q)

theorem cas_eq (p q : Nat) : cas p q = (c3 p q : Rat) / 3 := by
  simp only [cas, c3, Rat.natCast_add, Rat.natCast_mul]
  grind

theorem c3_ge_4 (p q : Nat) (h : ¬(p = 0 ∧ q = 0)) : 4 ≤ c3 p q := by
  have hp : p ≤ p*p := Nat.le_mul_self p
  have hq : q ≤ q*q := Nat.le_mul_self q
  unfold c3; omega

theorem c3_ge_9 (p q : Nat) (h : ¬(p = 0 ∧ q = 0)) (h1 : p + q ≠ 1) : 9 ≤ c3 p q := by
  have hp : p ≤ p*p := Nat.le_mul_self p
  have hq : q ≤ q*q := Nat.le_mul_self q
  unfold c3
  by_cases hk : 3 ≤ p+q
  · omega
  · have : (p = 1 ∧ q = 1) ∨ (p = 2 ∧ q = 0) ∨ (p = 0 ∧ q = 2) := by omega
    rcases this with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

/-- C C' ≥ 4 for nontrivial irreps that are not both fundamental (or conjugate). -/
theorem cas_prod_ge_4 (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0))
    (hnf : ¬(p + q = 1 ∧ p' + q' = 1)) : 4 ≤ cas p q * cas p' q' := by
  have h0 : 36 ≤ c3 p q * c3 p' q' := by
    by_cases hf : p + q = 1
    · exact Nat.mul_le_mul (c3_ge_4 p q h) (c3_ge_9 p' q' h' fun e => hnf ⟨hf, e⟩)
    · exact Nat.mul_le_mul (c3_ge_9 p q h hf) (c3_ge_4 p' q' h')
  have h2 : ((36 : Nat) : Rat) ≤ ((c3 p q * c3 p' q' : Nat) : Rat) := Rat.natCast_le_natCast.mpr h0
  rw [cas_eq, cas_eq]
  simp only [Rat.natCast_mul] at h2
  have h3 : ((36:Nat):Rat) = 36 := rfl
  grind

/-- Not both fundamental: C C'/8 ≤ ((5/24) C C')², i.e. √(C C'/8) ≤ (5/24) C C'. -/
theorem link_sq (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0))
    (hnf : ¬(p + q = 1 ∧ p' + q' = 1)) :
    cas p q * cas p' q' / 8 ≤
      ((5/24) * (cas p q * cas p' q')) * ((5/24) * (cas p q * cas p' q')) := by
  have h4 := cas_prod_ge_4 p q p' q' h h' hnf
  generalize cas p q * cas p' q' = x at *
  have h5 : 0 ≤ (x - 4) * x := Rat.mul_nonneg (by grind) (by grind)
  grind

/-- Both fundamental: exact equality 10/27 = (5/24) C C', and C C' = 16/9.
(10/27 is the average colour factor; it is computed from the channels in FloorCore.q_average.) -/
theorem link_fund (p q p' q' : Nat) (h : p + q = 1) (h' : p' + q' = 1) :
    cas p q * cas p' q' = 16/9 ∧ (10/27 : Rat) = (5/24) * (cas p q * cas p' q') := by
  have a : (p = 1 ∧ q = 0) ∨ (p = 0 ∧ q = 1) := by omega
  have b : (p' = 1 ∧ q' = 0) ∨ (p' = 0 ∧ q' = 1) := by omega
  rcases a with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> rcases b with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;>
    decide +kernel

/-- Both cases together. If x is a colour factor that is 10/27 for two fundamentals and has
x² ≤ C C'/8 otherwise (both are inputs here), then x ≤ (5/24) C C' for all nontrivial irreps. -/
theorem one_link (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0)) (x : Rat)
    (hf : p + q = 1 → p' + q' = 1 → x = 10/27)
    (hx : ¬(p + q = 1 ∧ p' + q' = 1) → x * x ≤ cas p q * cas p' q' / 8) :
    x ≤ (5/24) * (cas p q * cas p' q') := by
  by_cases hnf : p + q = 1 ∧ p' + q' = 1
  · have := link_fund p q p' q' hnf.1 hnf.2
    grind
  · have h1 := hx hnf
    have h2 := link_sq p q p' q' h h' hnf
    have h4 := cas_prod_ge_4 p q p' q' h h' hnf
    generalize cas p q * cas p' q' = y at *
    apply Classical.byContradiction
    intro hn
    have h5 : 0 < (x - 5/24*y) * (x + 5/24*y) := Rat.mul_pos (by grind) (by grind)
    grind

/-! ## Finite-support sums over arbitrary (possibly infinite) index types -/

section sums
variable {K : Type _} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]
variable {α β γ : Type _}
open Classical

theorem mul_nn {x y : K} (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x * y := OrderedRing.mul_nonneg hx hy
theorem mul_mono {b x y : K} (hb : 0 ≤ b) (h : x ≤ y) : b * x ≤ b * y := by
  have := mul_nn hb (show 0 ≤ y - x by grind)
  grind

/-- Sum of f over a list. -/
def lsum : List α → (α → K) → K
  | [], _ => 0
  | a :: l, f => f a + lsum l f

theorem lsum_zero (l : List α) (f : α → K) (h : ∀ a ∈ l, f a = 0) : lsum l f = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    have h1 := h a List.mem_cons_self
    have h2 := ih fun b hb => h b (List.mem_cons_of_mem _ hb)
    simp only [lsum]; grind
theorem lsum_congr (l : List α) (f g : α → K) (h : ∀ a ∈ l, f a = g a) : lsum l f = lsum l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [lsum, h a List.mem_cons_self, ih fun b hb => h b (List.mem_cons_of_mem _ hb)]
theorem lsum_add (l : List α) (f g : α → K) :
    lsum l (fun a => f a + g a) = lsum l f + lsum l g := by
  induction l with
  | nil => simp only [lsum]; grind
  | cons a l ih => simp only [lsum, ih]; grind
theorem lsum_mul (l : List α) (c : K) (f : α → K) :
    lsum l (fun a => c * f a) = c * lsum l f := by
  induction l with
  | nil => simp only [lsum]; grind
  | cons a l ih => simp only [lsum, ih]; grind
theorem lsum_le (l : List α) (f g : α → K) (h : ∀ a ∈ l, f a ≤ g a) : lsum l f ≤ lsum l g := by
  induction l with
  | nil => simp only [lsum]; grind
  | cons a l ih =>
    have h1 := h a List.mem_cons_self
    have h2 := ih fun b hb => h b (List.mem_cons_of_mem _ hb)
    simp only [lsum]; grind
theorem lsum_nn (l : List α) (f : α → K) (h : ∀ a ∈ l, 0 ≤ f a) : 0 ≤ lsum l f := by
  have h1 := lsum_le l (fun _ => 0) f h
  rw [lsum_zero l _ fun _ _ => rfl] at h1
  exact h1
theorem lsum_mem (l : List α) (f : α → K) (h : ∀ a ∈ l, 0 ≤ f a) (a : α) (ha : a ∈ l) :
    f a ≤ lsum l f := by
  induction l with
  | nil => cases ha
  | cons b l ih =>
    have h0 := h b List.mem_cons_self
    have h3 := fun c hc => h c (List.mem_cons_of_mem b hc)
    have h1 := lsum_nn l f h3
    simp only [lsum]
    rcases List.mem_cons.mp ha with rfl | ha
    · grind
    · have := ih h3 ha; grind
theorem lsum_swap (l : List α) (m : List β) (f : α → β → K) :
    lsum l (fun a => lsum m (f a)) = lsum m (fun b => lsum l (fun a => f a b)) := by
  induction l with
  | nil => exact (lsum_zero m _ fun _ _ => rfl).symm
  | cons a l ih => simp only [lsum, ih, lsum_add]
/-- A function living on one point x of a duplicate-free list. -/
theorem lsum_single (l : List α) (hn : l.Nodup) (f : α → K) (x : α)
    (h0 : ∀ a ∈ l, a ≠ x → f a = 0) (hx : x ∉ l → f x = 0) : lsum l f = f x := by
  induction l with
  | nil => exact (hx (by simp)).symm
  | cons a l ih =>
    obtain ⟨ha, hl⟩ := List.nodup_cons.mp hn
    simp only [lsum]
    by_cases hax : a = x
    · subst hax
      have := lsum_zero l f fun b hb => h0 b (List.mem_cons_of_mem _ hb) (fun e => ha (e ▸ hb))
      grind
    · have h1 := h0 a List.mem_cons_self hax
      have h2 := ih hl (fun b hb => h0 b (List.mem_cons_of_mem _ hb))
        (fun h => hx (by intro e; rcases List.mem_cons.mp e with e | e; exact hax e.symm; exact h e))
      grind

/-- Matching two duplicate-free lists through maps that are inverse where the values are not 0. -/
theorem lsum_match (U : List α) (V : List β) (hU : U.Nodup) (hV : V.Nodup)
    (f : α → K) (h : β → K) (φ : α → β) (ψ : β → α)
    (h1 : ∀ a, f a ≠ 0 → h (φ a) = f a ∧ ψ (φ a) = a)
    (h2 : ∀ b, h b ≠ 0 → f (ψ b) = h b ∧ φ (ψ b) = b)
    (cU : ∀ a, a ∉ U → f a = 0) (cV : ∀ b, b ∉ V → h b = 0) : lsum U f = lsum V h := by
  have e1 : lsum U f = lsum U (fun a => lsum V (fun b => if φ a = b ∧ ψ b = a then f a else 0)) := by
    apply lsum_congr
    intro a _
    rw [lsum_single V hV _ (φ a)]
    · by_cases hz : f a = 0
      · simp [hz]
      · simp [(h1 a hz).2]
    · intro b _ hb; exact if_neg fun e => hb e.1.symm
    · intro hb
      have := cV _ hb
      by_cases hz : f a = 0
      · simp [hz]
      · exact absurd ((h1 a hz).1.symm.trans this) hz
  have e2 : lsum V h = lsum V (fun b => lsum U (fun a => if φ a = b ∧ ψ b = a then f a else 0)) := by
    apply lsum_congr
    intro b _
    rw [lsum_single U hU _ (ψ b)]
    · by_cases hz : h b = 0
      · by_cases hc : φ (ψ b) = b
        · by_cases hf : f (ψ b) = 0
          · simp [hf, hz]
          · have := (h1 _ hf).1
            rw [hc] at this
            simp [hc, ← this]
        · simp [hc, hz]
      · simp [(h2 b hz).2, (h2 b hz).1]
    · intro a _ ha; exact if_neg fun e => ha e.2.symm
    · intro ha; simp [cU _ ha]
  rw [e1, e2, lsum_swap]

/-- f is 0 outside some finite list. -/
def FS (f : α → K) : Prop := ∃ W : List α, ∀ x, x ∉ W → f x = 0

theorem dedup (W : List α) : ∃ U : List α, U.Nodup ∧ ∀ x, x ∈ U ↔ x ∈ W := by
  induction W with
  | nil => exact ⟨[], List.nodup_nil, fun _ => Iff.rfl⟩
  | cons a W ih =>
    obtain ⟨U, hU, h⟩ := ih
    by_cases ha : a ∈ U
    · exact ⟨U, hU, fun x => by grind⟩
    · exact ⟨a :: U, List.nodup_cons.mpr ⟨ha, hU⟩, fun x => by grind⟩

theorem FS.nodup {f : α → K} (h : FS f) : ∃ U : List α, U.Nodup ∧ ∀ x, x ∉ U → f x = 0 := by
  obtain ⟨W, hW⟩ := h
  obtain ⟨U, hU, h⟩ := dedup W
  exact ⟨U, hU, fun x hx => hW x fun e => hx ((h x).mpr e)⟩

/-- The sum of a function of finite support over the whole type (0 if the support is infinite).
By `tot_eq` it is the sum over ANY duplicate-free list that covers the support. -/
noncomputable def tot (f : α → K) : K :=
  if h : ∃ U : List α, U.Nodup ∧ ∀ x, x ∉ U → f x = 0 then lsum (Classical.choose h) f else 0

theorem tot_eq (f : α → K) (U : List α) (hU : U.Nodup) (h : ∀ x, x ∉ U → f x = 0) :
    tot f = lsum U f := by
  have hex : ∃ U : List α, U.Nodup ∧ ∀ x, x ∉ U → f x = 0 := ⟨U, hU, h⟩
  have hc := Classical.choose_spec hex
  unfold tot
  rw [dif_pos hex]
  exact lsum_match _ _ hc.1 hU f f id id (fun _ _ => ⟨rfl, rfl⟩) (fun _ _ => ⟨rfl, rfl⟩) hc.2 h

theorem tot_reindex (f : α → K) (h : β → K) (φ : α → β) (ψ : β → α)
    (h1 : ∀ a, f a ≠ 0 → h (φ a) = f a ∧ ψ (φ a) = a)
    (h2 : ∀ b, h b ≠ 0 → f (ψ b) = h b ∧ φ (ψ b) = b) (hf : FS f) : FS h ∧ tot h = tot f := by
  obtain ⟨U, hU, cU⟩ := hf.nodup
  have hh : FS h := by
    refine ⟨U.map φ, fun b hb => ?_⟩
    apply Classical.byContradiction
    intro hz
    have h3 := h2 b hz
    apply hb
    rw [← h3.2]
    apply List.mem_map_of_mem
    apply Classical.byContradiction
    intro hu
    exact hz (h3.1.symm.trans (cU _ hu))
  refine ⟨hh, ?_⟩
  obtain ⟨V, hV, cV⟩ := hh.nodup
  rw [tot_eq f U hU cU, tot_eq h V hV cV]
  exact (lsum_match U V hU hV f h φ ψ h1 h2 cU cV).symm

theorem FS.zero : FS (fun _ : α => (0 : K)) := ⟨[], fun _ _ => rfl⟩
theorem tot_zero : tot (fun _ : α => (0 : K)) = 0 := tot_eq _ [] List.nodup_nil fun _ _ => rfl

theorem FS.of_imp {f : α → K} {g : α → K} (hg : FS g) (h : ∀ x, g x = 0 → f x = 0) : FS f := by
  obtain ⟨W, hW⟩ := hg
  exact ⟨W, fun x hx => h x (hW x hx)⟩

theorem FS.common {f g : α → K} (hf : FS f) (hg : FS g) :
    ∃ U : List α, U.Nodup ∧ (∀ x, x ∉ U → f x = 0) ∧ (∀ x, x ∉ U → g x = 0) := by
  obtain ⟨W, hW⟩ := hf
  obtain ⟨V, hV⟩ := hg
  obtain ⟨U, hU, h⟩ := dedup (W ++ V)
  refine ⟨U, hU, fun x hx => hW x fun e => hx ?_, fun x hx => hV x fun e => hx ?_⟩ <;>
    grind

theorem tot_add {f g : α → K} (hf : FS f) (hg : FS g) :
    FS (fun x => f x + g x) ∧ tot (fun x => f x + g x) = tot f + tot g := by
  obtain ⟨U, hU, h1, h2⟩ := hf.common hg
  have h3 : ∀ x, x ∉ U → f x + g x = 0 := fun x hx => by rw [h1 x hx, h2 x hx]; grind
  refine ⟨⟨U, h3⟩, ?_⟩
  rw [tot_eq f U hU h1, tot_eq g U hU h2, tot_eq _ U hU h3, lsum_add]

theorem tot_smul (c : K) {f : α → K} (hf : FS f) :
    FS (fun x => c * f x) ∧ tot (fun x => c * f x) = c * tot f := by
  obtain ⟨U, hU, h1⟩ := hf.nodup
  have h3 : ∀ x, x ∉ U → c * f x = 0 := fun x hx => by rw [h1 x hx]; grind
  refine ⟨⟨U, h3⟩, ?_⟩
  rw [tot_eq f U hU h1, tot_eq _ U hU h3, lsum_mul]

theorem tot_le {f g : α → K} (hf : FS f) (hg : FS g) (h : ∀ x, f x ≤ g x) : tot f ≤ tot g := by
  obtain ⟨U, hU, h1, h2⟩ := hf.common hg
  rw [tot_eq f U hU h1, tot_eq g U hU h2]
  exact lsum_le _ _ _ fun x _ => h x

theorem tot_nn {f : α → K} (hf : FS f) (h : ∀ x, 0 ≤ f x) : 0 ≤ tot f := by
  obtain ⟨U, hU, h1⟩ := hf.nodup
  rw [tot_eq f U hU h1]; exact lsum_nn _ _ fun x _ => h x

theorem tot_mem {f : α → K} (hf : FS f) (h : ∀ x, 0 ≤ f x) (a : α) : f a ≤ tot f := by
  obtain ⟨U, hU, h1⟩ := hf.nodup
  rw [tot_eq f U hU h1]
  by_cases ha : a ∈ U
  · exact lsum_mem U f (fun x _ => h x) a ha
  · rw [h1 a ha]; exact lsum_nn _ _ fun x _ => h x

theorem tot_lsum (I : List γ) (F : γ → α → K) (h : ∀ i ∈ I, FS (F i)) :
    FS (fun x => lsum I (fun i => F i x)) ∧
      tot (fun x => lsum I (fun i => F i x)) = lsum I (fun i => tot (F i)) := by
  induction I with
  | nil => exact ⟨FS.zero, tot_zero⟩
  | cons i I ih =>
    have h1 := ih fun j hj => h j (List.mem_cons_of_mem _ hj)
    have h2 := tot_add (h i List.mem_cons_self) h1.1
    simp only [lsum]
    exact ⟨h2.1, by rw [h2.2, h1.2]⟩

/-- All pairs. -/
def prod (U : List α) : List β → List (α × β)
  | [] => []
  | b :: V => U.map (fun a => (a, b)) ++ prod U V

theorem mem_prod (U : List α) (V : List β) (a : α) (b : β) :
    (a, b) ∈ prod U V ↔ a ∈ U ∧ b ∈ V := by
  induction V with
  | nil => simp [prod]
  | cons c V ih => simp only [prod, List.mem_append, ih, List.mem_map, List.mem_cons]; grind

theorem nodup_prod (U : List α) (V : List β) (hU : U.Nodup) (hV : V.Nodup) :
    (prod U V).Nodup := by
  induction V with
  | nil => exact List.nodup_nil
  | cons c V ih =>
    obtain ⟨hc, hV⟩ := List.nodup_cons.mp hV
    refine List.nodup_append.mpr ⟨?_, ih hV, ?_⟩
    · exact List.pairwise_map.mpr (hU.imp fun hne e => hne (Prod.mk.inj e).1)
    · intro x hx y hy e
      subst e
      obtain ⟨a, _, rfl⟩ := List.mem_map.mp hx
      exact hc ((mem_prod U V a c).mp hy).2

theorem lsum_append (l m : List α) (f : α → K) : lsum (l ++ m) f = lsum l f + lsum m f := by
  induction l with
  | nil => simp only [lsum, List.nil_append]; grind
  | cons a l ih => simp only [lsum, List.cons_append, ih]; grind
theorem lsum_map (l : List α) (g : α → β) (f : β → K) :
    lsum (l.map g) f = lsum l (fun a => f (g a)) := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [lsum, List.map_cons, ih]
theorem lsum_prod (U : List α) (V : List β) (F : α × β → K) :
    lsum (prod U V) F = lsum V (fun b => lsum U (fun a => F (a, b))) := by
  induction V with
  | nil => rfl
  | cons b V ih => simp only [prod, lsum, lsum_append, lsum_map, ih]

/-- Fubini: slices, marginal, and total. -/
theorem tot_prod (F : α × β → K) (hF : FS F) :
    (∀ b, FS (fun a => F (a, b))) ∧ FS (fun b => tot (fun a => F (a, b))) ∧
      tot F = tot (fun b => tot (fun a => F (a, b))) := by
  obtain ⟨W, hW⟩ := hF
  obtain ⟨U, hU, mU⟩ := dedup (W.map Prod.fst)
  obtain ⟨V, hV, mV⟩ := dedup (W.map Prod.snd)
  have c1 : ∀ b a, a ∉ U → F (a, b) = 0 := fun b a ha => hW _ fun e =>
    ha ((mU a).mpr (List.mem_map.mpr ⟨(a, b), e, rfl⟩))
  have c2 : ∀ b, b ∉ V → ∀ a, F (a, b) = 0 := fun b hb a => hW _ fun e =>
    hb ((mV b).mpr (List.mem_map.mpr ⟨(a, b), e, rfl⟩))
  have c3 : ∀ b, b ∉ V → tot (fun a => F (a, b)) = 0 := fun b hb => by
    rw [show (fun a => F (a, b)) = fun _ => 0 from funext (c2 b hb)]; exact tot_zero
  refine ⟨fun b => ⟨U, c1 b⟩, ⟨V, c3⟩, ?_⟩
  rw [tot_eq _ V hV c3, tot_eq F (prod U V) (nodup_prod U V hU hV), lsum_prod]
  · apply lsum_congr
    intro b _
    exact (tot_eq _ U hU (c1 b)).symm
  · rintro ⟨a, b⟩ h
    by_cases ha : a ∈ U
    · exact c2 b (fun hb => h ((mem_prod U V a b).mpr ⟨ha, hb⟩)) a
    · exact c1 b a ha

/-- Converse for nonnegative F: finite slices and a finite marginal give finite support. -/
theorem FS.of_marginals (F : α × β → K) (h0 : ∀ z, 0 ≤ F z) (h1 : ∀ b, FS (fun a => F (a, b)))
    (h2 : FS (fun b => tot (fun a => F (a, b)))) : FS F := by
  obtain ⟨V, hV⟩ := h2
  refine ⟨V.flatMap (fun b => (Classical.choose (h1 b)).map fun a => (a, b)), ?_⟩
  rintro ⟨a, b⟩ h
  by_cases hb : b ∈ V
  · refine Classical.choose_spec (h1 b) a fun ha => h ?_
    exact List.mem_flatMap.mpr ⟨b, hb, List.mem_map.mpr ⟨a, ha, rfl⟩⟩
  · have h3 := tot_mem (h1 b) (fun a => h0 (a, b)) a
    have h4 := h0 (a, b)
    have h5 := hV b hb
    grind

theorem tot_mul {f : α → K} {g : β → K} (hf : FS f) (hg : FS g) :
    FS (fun z : α × β => f z.1 * g z.2) ∧
      tot (fun z : α × β => f z.1 * g z.2) = tot f * tot g := by
  obtain ⟨U, hU, h1⟩ := hf.nodup
  obtain ⟨V, hV, h2⟩ := hg.nodup
  have c : ∀ z : α × β, z ∉ prod U V → f z.1 * g z.2 = 0 := by
    rintro ⟨a, b⟩ h
    by_cases ha : a ∈ U
    · have := h2 b fun hb => h ((mem_prod U V a b).mpr ⟨ha, hb⟩)
      simp only [this]; grind
    · simp only [h1 a ha]; grind
  refine ⟨⟨_, c⟩, ?_⟩
  rw [tot_eq _ _ (nodup_prod U V hU hV) c, lsum_prod, tot_eq f U hU h1, tot_eq g V hV h2,
    ← lsum_mul]
  apply lsum_congr
  intro b _
  rw [show (fun a => f a * g b) = fun a => g b * f a from funext fun a => by grind, lsum_mul]
  grind
end sums

/-! ## Part 2. Unfolding over a translation group -/

/-- A group, written multiplicatively (core has no bundled group class). Finite or infinite:
Z^d and every finite torus are instances. -/
class Grp (G : Type _) where
  mul : G → G → G
  one : G
  inv : G → G
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  one_mul : ∀ a, mul one a = a
  inv_mul : ∀ a, mul (inv a) a = one

/-- A free action, given with an equivariant position `pos : X → G` (for a link, its base site;
for a tree, the base site of its first face). The objects at position `one` represent each orbit
exactly once, so "sum modulo translation" means "sum over x with pos x = one". -/
class FreeAct (G : Type _) (X : Type _) [Grp G] where
  act : G → X → X
  pos : X → G
  act_one : ∀ x, act Grp.one x = x
  act_mul : ∀ a b x, act (Grp.mul a b) x = act a (act b x)
  pos_act : ∀ a x, pos (act a x) = Grp.mul a (pos x)

section action
variable {G : Type _} [Grp G] {X : Type _} [FreeAct G X]
open Grp FreeAct
theorem mul_inv (a : G) : mul a (inv a) = one := by
  have h : mul (mul (inv (inv a)) (inv a)) (mul a (inv a)) = mul (inv (inv a)) (inv a) := by
    rw [Grp.mul_assoc, ← Grp.mul_assoc (inv a) a, inv_mul, Grp.one_mul]
  rwa [inv_mul, Grp.one_mul] at h
theorem act_inv_act (a : G) (x : X) : act a (act (inv a) x) = x := by
  rw [← act_mul, mul_inv, act_one]
theorem act_act_inv (a : G) (x : X) : act (inv a) (act a x) = x := by
  rw [← act_mul, inv_mul, act_one]
/-- The action really is free. -/
theorem act_free (a : G) (x : X) (h : act a x = x) : a = one := by
  have h1 := pos_act a x
  rw [h] at h1
  have h2 : mul (pos x) (inv (pos x)) = mul (mul a (pos x)) (inv (pos x)) := by rw [← h1]
  rw [Grp.mul_assoc, mul_inv] at h2
  have h3 : mul a one = a := by rw [← inv_mul a, ← Grp.mul_assoc, mul_inv, Grp.one_mul]
  rw [h3] at h2; exact h2.symm
/-- Every orbit has exactly one representative at position `one`. -/
theorem orbit_rep (x : X) : (pos (act (inv (pos x : G)) x) : G) = one ∧
    ∀ a : G, (pos (act a x) : G) = one → act a x = act (inv (pos x : G)) x := by
  refine ⟨by rw [pos_act, inv_mul], fun a h => ?_⟩
  rw [pos_act] at h
  have h1 : act (mul a (pos x)) (act (inv (pos x : G)) x) = act a x := by
    rw [act_mul, act_inv_act]
  rw [← h1, h, act_one]
end action

section unfolding
variable {K : Type _} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]
variable {G : Type _} [Grp G] {X L : Type _} [FreeAct G X] [FreeAct G L]
open Classical Grp FreeAct

/-- Unfolding. For F invariant under translating x and l together,
Σ_{x mod translation} Σ_{all l} F = Σ_{l mod translation} Σ_{all x} F.
F may have either sign; the only finiteness needed is on the left. -/
theorem unfold (F : X → L → K) (hinv : ∀ (a : G) x l, F (act a x) (act a l) = F x l)
    (hfs : FS (fun z : X × L => if (pos z.1 : G) = one then F z.1 z.2 else 0)) :
    FS (fun z : X × L => if (pos z.2 : G) = one then F z.1 z.2 else 0) ∧
    tot (fun z : X × L => if (pos z.2 : G) = one then F z.1 z.2 else 0) =
      tot (fun z : X × L => if (pos z.1 : G) = one then F z.1 z.2 else 0) := by
  refine tot_reindex _ _
    (fun z => (act (inv (pos z.2 : G)) z.1, act (inv (pos z.2 : G)) z.2))
    (fun z => (act (inv (pos z.1 : G)) z.1, act (inv (pos z.1 : G)) z.2)) ?_ ?_ hfs
  · rintro ⟨x, l⟩ hz
    by_cases hx : (pos x : G) = one
    · have e : inv (mul (inv (pos l : G)) one) = pos l := by
        have h1 := mul_inv (mul (inv (pos l : G)) one)
        rw [Grp.mul_assoc, Grp.one_mul] at h1
        have h2 : mul (pos l : G) (mul (inv (pos l)) (inv (mul (inv (pos l)) one))) =
          mul (pos l) one := by rw [h1]
        rw [← Grp.mul_assoc, mul_inv, Grp.one_mul] at h2
        rw [h2, ← inv_mul (pos l : G), ← Grp.mul_assoc, mul_inv, Grp.one_mul]
      simp only [pos_act, inv_mul, hx, e, if_true, hinv, act_inv_act, and_self]
    · simp [hx] at hz
  · rintro ⟨x, l⟩ hz
    by_cases hx : (pos l : G) = one
    · have e : inv (mul (inv (pos x : G)) one) = pos x := by
        have h1 := mul_inv (mul (inv (pos x : G)) one)
        rw [Grp.mul_assoc, Grp.one_mul] at h1
        have h2 : mul (pos x : G) (mul (inv (pos x)) (inv (mul (inv (pos x)) one))) =
          mul (pos x) one := by rw [h1]
        rw [← Grp.mul_assoc, mul_inv, Grp.one_mul] at h2
        rw [h2, ← inv_mul (pos x : G), ← Grp.mul_assoc, mul_inv, Grp.one_mul]
      simp only [pos_act, inv_mul, hx, e, if_true, hinv, act_inv_act, and_self]
    · simp [hx] at hz

/-- E lists the links based at the origin, once each: the "links per site". -/
def SiteLinks (G : Type _) [Grp G] {L : Type _} [FreeAct G L] (E : List L) : Prop :=
  E.Nodup ∧ E ≠ [] ∧ ∀ l, l ∈ E ↔ (pos l : G) = one

/-- Σ over (x,l) with l at the origin = Σ_{l ∈ E} Σ_x, when each Σ_x is finite and F ≥ 0. -/
theorem tot_site (E : List L) (hE : SiteLinks G E) (F : X → L → K) (h0 : ∀ x l, 0 ≤ F x l)
    (hF : ∀ l ∈ E, FS (fun x => F x l)) :
    FS (fun z : X × L => if (pos z.2 : G) = one then F z.1 z.2 else 0) ∧
    tot (fun z : X × L => if (pos z.2 : G) = one then F z.1 z.2 else 0) =
      lsum E (fun l => tot (fun x => F x l)) := by
  have c : ∀ l, l ∉ E → tot (fun x => if (pos l : G) = one then F x l else 0) = 0 := by
    intro l hl
    have : ¬ (pos l : G) = one := fun e => hl ((hE.2.2 l).mpr e)
    simp only [this, if_false]; exact tot_zero
  have h1 : FS (fun z : X × L => if (pos z.2 : G) = one then F z.1 z.2 else 0) := by
    apply FS.of_marginals
    · intro z; split
      · exact h0 _ _
      · grind
    · intro l
      by_cases hl : l ∈ E
      · simp only [(hE.2.2 l).mp hl, if_true]; exact hF l hl
      · have : ¬ (pos l : G) = one := fun e => hl ((hE.2.2 l).mpr e)
        simp only [this, if_false]; exact FS.zero
    · exact ⟨E, c⟩
  refine ⟨h1, ?_⟩
  rw [(tot_prod _ h1).2.2, tot_eq _ E hE.1 c]
  apply lsum_congr
  intro l hl
  simp only [(hE.2.2 l).mp hl, if_true]

instance pairAct {Y : Type _} [FreeAct G Y] : FreeAct G (X × Y) where
  act a z := (act a z.1, act a z.2)
  pos z := pos z.1
  act_one z := by simp only [act_one]
  act_mul a b z := by simp only [act_mul]
  pos_act a z := pos_act a z.1

/-- Two invariant nonnegative families of weights:
Σ_{pairs mod translation} Σ_l u(x,l) v(y,l) = Σ_{l at one site} (Σ_x u(x,l)) (Σ_y v(y,l)).
The left side counts each pair of objects once up to translation; nothing is counted twice. -/
theorem unfold_pairs {Y : Type _} [FreeAct G Y] (E : List L) (hE : SiteLinks G E)
    (u : X → L → K) (v : Y → L → K) (hu : ∀ x l, 0 ≤ u x l) (hv : ∀ y l, 0 ≤ v y l)
    (iu : ∀ (a : G) x l, u (act a x) (act a l) = u x l)
    (iv : ∀ (a : G) y l, v (act a y) (act a l) = v y l)
    (fu : ∀ l, FS (fun x => u x l)) (fv : ∀ l, FS (fun y => v y l)) :
    FS (fun z : (X × Y) × L => if (pos z.1.1 : G) = one then u z.1.1 z.2 * v z.1.2 z.2 else 0) ∧
    tot (fun z : (X × Y) × L => if (pos z.1.1 : G) = one then u z.1.1 z.2 * v z.1.2 z.2 else 0) =
      lsum E (fun l => tot (fun x => u x l) * tot (fun y => v y l)) := by
  have h1 := tot_site (X := X × Y) E hE (fun z l => u z.1 l * v z.2 l)
    (fun z l => mul_nn (hu _ _) (hv _ _)) (fun l _ => (tot_mul (fu l) (fv l)).1)
  -- swap the roles of the two factors in `unfold`
  have h2 := tot_reindex
    (fun z : (X × Y) × L => if (pos z.2 : G) = one then u z.1.1 z.2 * v z.1.2 z.2 else 0)
    (fun z : L × (X × Y) => if (pos z.1 : G) = one then u z.2.1 z.1 * v z.2.2 z.1 else 0)
    (fun z => (z.2, z.1)) (fun z => (z.2, z.1)) (fun _ _ => ⟨rfl, rfl⟩) (fun _ _ => ⟨rfl, rfl⟩) h1.1
  have h3 := unfold (G := G) (X := L) (L := X × Y) (fun l z => u z.1 l * v z.2 l)
    (fun a l z => by
      show u (act a z.1) (act a l) * v (act a z.2) (act a l) = _
      rw [iu, iv]) h2.1
  have h4 := tot_reindex
    (fun z : L × (X × Y) => if (pos z.2 : G) = one then u z.2.1 z.1 * v z.2.2 z.1 else 0)
    (fun z : (X × Y) × L => if (pos z.1.1 : G) = one then u z.1.1 z.2 * v z.1.2 z.2 else 0)
    (fun z => (z.2, z.1)) (fun z => (z.2, z.1)) (fun _ _ => ⟨rfl, rfl⟩) (fun _ _ => ⟨rfl, rfl⟩) h3.1
  refine ⟨h4.1, ?_⟩
  rw [h4.2, h3.2, h2.2, h1.2]
  apply lsum_congr
  intro l _
  exact (tot_mul (fu l) (fv l)).2
end unfolding

/-! ### The trees of the proof: binary trees with a face on every leaf -/

inductive Tree (Φ : Type _) where
  | leaf : Φ → Tree Φ
  | node : Tree Φ → Tree Φ → Tree Φ

namespace Tree
variable {Φ : Type _}
/-- Number of leaves = order in λ. -/
def deg : Tree Φ → Nat
  | leaf _ => 1
  | node p q => deg p + deg q
def map (g : Φ → Φ) : Tree Φ → Tree Φ
  | leaf f => leaf (g f)
  | node p q => node (map g p) (map g q)
def first : Tree Φ → Φ
  | leaf f => f
  | node p _ => first p
theorem deg_pos (t : Tree Φ) : 1 ≤ deg t := by
  induction t with
  | leaf => exact Nat.le_refl _
  | node p q h _ => simp only [deg]; omega
theorem deg_map (g : Φ → Φ) (t : Tree Φ) : deg (map g t) = deg t := by
  induction t with
  | leaf => rfl
  | node p q h1 h2 => simp only [map, deg, h1, h2]
theorem map_inv (g h : Φ → Φ) (e : ∀ x, h (g x) = x) (t : Tree Φ) : map h (map g t) = t := by
  induction t with
  | leaf => simp only [map, e]
  | node p q h1 h2 => simp only [map, h1, h2]
theorem map_id (g : Φ → Φ) (e : ∀ x, g x = x) (t : Tree Φ) : map g t = t := by
  induction t with
  | leaf => simp only [map, e]
  | node p q h1 h2 => simp only [map, h1, h2]
theorem map_comp (g h k : Φ → Φ) (e : ∀ x, k x = g (h x)) (t : Tree Φ) :
    map k t = map g (map h t) := by
  induction t with
  | leaf => simp only [map, e]
  | node p q h1 h2 => simp only [map, h1, h2]
theorem first_map (g : Φ → Φ) (t : Tree Φ) : first (map g t) = g (first t) := by
  induction t with
  | leaf => rfl
  | node p q h1 _ => simp only [map, first, h1]
end Tree

instance treeAct {G Φ : Type _} [Grp G] [FreeAct G Φ] : FreeAct G (Tree Φ) where
  act a := Tree.map (FreeAct.act a)
  pos t := FreeAct.pos (Tree.first t)
  act_one t := Tree.map_id _ FreeAct.act_one t
  act_mul a b t := Tree.map_comp _ _ _ (FreeAct.act_mul a b) t
  pos_act a t := by rw [Tree.first_map, FreeAct.pos_act]

section trees
variable {K : Type _} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]
variable {G : Type _} [Grp G] {Φ L : Type _} [FreeAct G Φ] [FreeAct G L]
open Classical Grp FreeAct Tree

/-- What the analysis must supply. In the paper w t l = Σ_{X ∋ l} C_l(X) ‖(G_t)_X‖.
`bil` is steps 1, 2 and 4 of the proof: Σ_l w(node p q, l) = Σ_X C(X)‖(G_node)_X‖, the C(X)
cancels C⁻¹, and the one-link inequality bounds the rest by b Σ_l w(p,l) w(q,l). -/
structure Weights (G : Type _) [Grp G] [FreeAct G Φ] [FreeAct G L]
    (w : Tree Φ → L → K) (b s : K) : Prop where
  nonneg : ∀ t l, 0 ≤ w t l
  /-- invariance under translations -/
  inv : ∀ (a : G) t l, w (act a t) (act a l) = w t l
  /-- all links are alike: some relabelling of the faces carries l to l' -/
  alike : ∀ l l' : L, ∃ φ ψ : Φ → Φ, (∀ x, ψ (φ x) = x) ∧ (∀ x, φ (ψ x) = x) ∧
    ∀ t, w (Tree.map φ t) l' = w t l
  /-- a single face touches finitely many links -/
  face : ∀ f, FS (fun l => w (leaf f) l)
  /-- finitely many faces touch a link, with total weight s -/
  first_order : ∀ l, FS (fun f => w (leaf f) l) ∧ tot (fun f => w (leaf f) l) = s
  bil : ∀ p q, FS (fun l => w (node p q) l) ∧
    tot (fun l => w (node p q) l) ≤ b * tot (fun l => w p l * w q l)

/-- The degree-k part. -/
noncomputable def part (w : Tree Φ → L → K) (k : Nat) (l : L) (t : Tree Φ) : K :=
  if deg t = k then w t l else 0
/-- θ_k(l) = Σ over all trees with k leaves (faces anywhere in the lattice) of w t l. -/
noncomputable def theta (w : Tree Φ → L → K) (k : Nat) (l : L) : K := tot (part w k l)

/-- Σ_{i+j=k, i,j ≥ 1} θ_i θ_j. -/
def conv (θ : Nat → K) (k : Nat) : K := lsum (List.range (k-1)) (fun i => θ (i+1) * θ (k-1-i))

variable {w : Tree Φ → L → K} {b s : K}

theorem part_nn (W : Weights G w b s) (k : Nat) (l : L) (t : Tree Φ) : 0 ≤ part w k l t := by
  unfold part; split
  · exact W.nonneg _ _
  · grind

theorem part_inv (W : Weights G w b s) (k : Nat) (a : G) (t : Tree Φ) (l : L) :
    part w k (act a l) (act a t) = part w k l t := by
  unfold part
  have h1 : deg (act a t) = deg t := deg_map _ t
  rw [W.inv, h1]

theorem theta_alike (W : Weights G w b s) (k : Nat) (l l' : L) (h : FS (part w k l)) :
    FS (part w k l') ∧ theta w k l' = theta w k l := by
  obtain ⟨φ, ψ, h1, h2, h3⟩ := W.alike l l'
  refine tot_reindex _ _ (Tree.map φ) (Tree.map ψ) ?_ ?_ h
  · intro t _
    exact ⟨by simp only [part, deg_map, h3], map_inv _ _ h1 t⟩
  · intro t _
    refine ⟨?_, map_inv _ _ h2 t⟩
    simp only [part, deg_map]
    rw [← h3 (Tree.map ψ t), map_inv _ _ h2 t]

theorem w_fs (W : Weights G w b s) (t : Tree Φ) : FS (fun l => w t l) := by
  cases t with
  | leaf f => exact W.face f
  | node p q => exact (W.bil p q).1

theorem theta_one (W : Weights G w b s) (l : L) :
    FS (part w 1 l) ∧ theta w 1 l = s := by
  have h := W.first_order l
  rw [← h.2]
  refine tot_reindex _ _ leaf first ?_ ?_ h.1
  · intro f _; exact ⟨by simp [part, deg], rfl⟩
  · intro t ht
    cases t with
    | leaf f => exact ⟨by simp [part, deg, first], rfl⟩
    | node p q =>
      have h1 := deg_pos p
      have h2 := deg_pos q
      exact absurd (if_neg (by simp only [deg]; omega)) ht

/-- Degree split: at most one i contributes. -/
theorem split_deg (k : Nat) (p q : Tree Φ) (l : L) :
    lsum (List.range (k-1)) (fun i => part w (i+1) l p * part w (k-1-i) l q) =
      if deg p + deg q = k then w p l * w q l else 0 := by
  have h1 := deg_pos p
  have h2 := deg_pos q
  rw [lsum_single _ List.nodup_range _ (deg p - 1)]
  · by_cases h : deg p + deg q = k
    · have e1 : deg p = deg p - 1 + 1 := by omega
      have e2 : deg q = k - 1 - (deg p - 1) := by omega
      simp only [part, if_pos h, if_pos e1, if_pos e2]
    · have e2 : ¬ deg q = k - 1 - (deg p - 1) := by omega
      simp only [part, if_neg h, if_neg e2]; grind
  · intro i _ hi
    have : ¬ deg p = i + 1 := by omega
    simp only [part, if_neg this]; grind
  · intro hi
    have : ¬ deg q = k - 1 - (deg p - 1) := by
      simp only [List.mem_range] at hi; omega
    simp only [part, if_neg this]; grind

/-- One order of the recursion, per site: (Σ over links at a site) θ_k ≤ b (same Σ) Σ θ_iθ_j.
Finiteness of θ_k is a conclusion, not a hypothesis. -/
theorem site_step (W : Weights G w b s) (E : List L) (hE : SiteLinks G E) (k : Nat)
    (hk : 2 ≤ k) (ih : ∀ j, 1 ≤ j → j < k → ∀ l, FS (part w j l)) :
    (∀ l, FS (part w k l)) ∧
      lsum E (fun l => theta w k l) ≤ b * lsum E (fun l => conv (fun j => theta w j l) k) := by
  -- pairs modulo translation, all links: the product weights
  have hA : ∀ i ∈ List.range (k-1), _ := fun i hi =>
    unfold_pairs (G := G) E hE (fun t l => part w (i+1) l t) (fun t l => part w (k-1-i) l t)
      (fun t l => part_nn W _ l t) (fun t l => part_nn W _ l t)
      (fun a t l => part_inv W _ a t l) (fun a t l => part_inv W _ a t l)
      (ih (i+1) (by omega) (by simp only [List.mem_range] at hi; omega))
      (ih (k-1-i) (by simp only [List.mem_range] at hi; omega) (by omega))
  have hB := tot_lsum (List.range (k-1)) _ (fun i hi => (hA i hi).1)
  have eB : (fun z : (Tree Φ × Tree Φ) × L => lsum (List.range (k-1)) (fun i =>
      if (pos z.1.1 : G) = one then part w (i+1) z.2 z.1.1 * part w (k-1-i) z.2 z.1.2 else 0)) =
      fun z => if (pos z.1.1 : G) = one ∧ deg z.1.1 + deg z.1.2 = k
        then w z.1.1 z.2 * w z.1.2 z.2 else 0 := by
    funext z
    by_cases h : (pos z.1.1 : G) = one
    · simp only [h, if_true, true_and]; exact split_deg k _ _ _
    · simp only [h, if_false, false_and]; exact lsum_zero _ _ fun _ _ => rfl
  rw [eB] at hB
  have vB : lsum (List.range (k-1)) (fun i => tot (fun z : (Tree Φ × Tree Φ) × L =>
      if (pos z.1.1 : G) = one then part w (i+1) z.2 z.1.1 * part w (k-1-i) z.2 z.1.2 else 0)) =
      lsum E (fun l => conv (fun j => theta w j l) k) := by
    rw [lsum_congr _ _ _ fun i hi => (hA i hi).2, lsum_swap]
    rfl
  rw [vB] at hB
  -- put the pair variable last, take the marginal over links
  have hC := tot_reindex _
    (fun z : L × (Tree Φ × Tree Φ) => if (pos z.2.1 : G) = one ∧ deg z.2.1 + deg z.2.2 = k
        then w z.2.1 z.1 * w z.2.2 z.1 else 0)
    (fun z => (z.2, z.1)) (fun z => (z.2, z.1)) (fun _ _ => ⟨rfl, rfl⟩) (fun _ _ => ⟨rfl, rfl⟩) hB.1
  have hD := tot_prod _ hC.1
  have hD' := tot_smul b hD.2.1
  -- the output weights
  have hN : ∀ z : Tree Φ × Tree Φ,
      FS (fun l => if (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k then w (node z.1 z.2) l else 0) ∧
      0 ≤ tot (fun l =>
        if (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k then w (node z.1 z.2) l else 0) ∧
      tot (fun l =>
        if (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k then w (node z.1 z.2) l else 0) ≤
      b * tot (fun l =>
        if (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k then w z.1 l * w z.2 l else 0) := by
    intro z
    by_cases h : (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k
    · simp only [if_pos h]
      exact ⟨(W.bil _ _).1, tot_nn (W.bil _ _).1 fun l => W.nonneg _ _, (W.bil _ _).2⟩
    · simp only [if_neg h, tot_zero]
      exact ⟨FS.zero, by grind, by grind⟩
  have hM : FS (fun z : Tree Φ × Tree Φ => tot (fun l =>
      if (pos z.1 : G) = one ∧ deg z.1 + deg z.2 = k then w (node z.1 z.2) l else 0)) := by
    refine FS.of_imp hD'.1 fun z hz => ?_
    have := hN z
    grind
  have hR0 : FS (fun z : L × (Tree Φ × Tree Φ) =>
      if (pos z.2.1 : G) = one ∧ deg z.2.1 + deg z.2.2 = k then w (node z.2.1 z.2.2) z.1 else 0) := by
    refine FS.of_marginals _ ?_ (fun z => (hN z).1) hM
    intro z; split
    · exact W.nonneg _ _
    · grind
  have hle := tot_le hM hD'.1 fun z => (hN z).2.2
  rw [hD'.2, ← hD.2.2, hC.2, hB.2, ← (tot_prod _ hR0).2.2] at hle
  -- pairs become trees
  have hR := tot_reindex _
    (fun z : Tree Φ × L => if (pos z.1 : G) = one then part w k z.2 z.1 else 0)
    (fun z => (node z.2.1 z.2.2, z.1))
    (fun z => (z.2, match z.1 with | leaf f => (leaf f, leaf f) | node p q => (p, q)))
    (by
      rintro ⟨l, p, q⟩ hz
      refine ⟨?_, rfl⟩
      show (if (pos p : G) = one then (if deg p + deg q = k then _ else _) else _) = _
      by_cases h1 : (pos p : G) = one <;> by_cases h2 : deg p + deg q = k <;> simp [h1, h2])
    (by
      rintro ⟨t, l⟩ hz
      cases t with
      | leaf f =>
        have : ¬ deg (leaf f : Tree Φ) = k := by simp only [deg]; omega
        simp [part, this] at hz
      | node p q =>
        refine ⟨?_, rfl⟩
        show _ = (if (pos p : G) = one then (if deg p + deg q = k then _ else _) else _)
        by_cases h1 : (pos p : G) = one <;> by_cases h2 : deg p + deg q = k <;> simp [h1, h2])
    hR0
  -- unfold back to links at one site
  have hU := unfold (G := G) (fun t l => part w k l t) (fun a t l => part_inv W k a t l) hR.1
  rw [← hR.2, ← hU.2] at hle
  have hV := tot_prod _ hU.1
  have hFS : ∀ l ∈ E, FS (part w k l) := by
    intro l hl
    have h1 := hV.1 l
    simp only [(hE.2.2 l).mp hl, if_true] at h1
    exact h1
  refine ⟨?_, ?_⟩
  · intro l
    cases hEl : E with
    | nil => exact absurd hEl hE.2.1
    | cons l0 E' => exact (theta_alike W k l0 l (hFS l0 (by rw [hEl]; exact List.mem_cons_self))).1
  · rw [(tot_site E hE (fun t l => part w k l t) (fun t l => part_nn W k l t) hFS).2] at hle
    exact hle

theorem all_finite (W : Weights G w b s) (E : List L) (hE : SiteLinks G E) (k : Nat)
    (hk : 1 ≤ k) : ∀ l, FS (part w k l) := by
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases h : k = 1
    · subst h; exact fun l => (theta_one W l).1
    · exact (site_step W E hE k (by omega) fun j h1 h2 => ih j h2 h1).1

/-- The recursion of step 2 / step 4 of THEOREM.md, at any one link:
θ_1 = s and θ_k ≤ b Σ_{i+j=k} θ_iθ_j. -/
theorem tree_recursion (W : Weights G w b s) (E : List L) (hE : SiteLinks G E)
    (l : L) : theta w 1 l = s ∧ (∀ k, 1 ≤ k → 0 ≤ theta w k l) ∧
      ∀ k, 2 ≤ k → theta w k l ≤ b * conv (fun j => theta w j l) k := by
  refine ⟨(theta_one W l).2, fun k hk => tot_nn (all_finite W E hE k hk l)
    (part_nn W k l), fun k hk => ?_⟩
  have h1 := (site_step W E hE k hk fun j h1 _ => all_finite W E hE j h1).2
  have e1 : ∀ j, 1 ≤ j → ∀ l', theta w j l' = theta w j l := fun j hj l' =>
    (theta_alike W j l l' (all_finite W E hE j hj l)).2
  have e2 : ∀ l', conv (fun j => theta w j l') k = conv (fun j => theta w j l) k := by
    intro l'
    apply lsum_congr
    intro i hi
    simp only [List.mem_range] at hi
    show theta w _ l' * theta w _ l' = _
    rw [e1 (i+1) (by omega) l', e1 (k-1-i) (by omega) l']
  rw [lsum_congr E _ _ fun l' _ => e1 k (by omega) l', lsum_congr E _ _ fun l' _ => e2 l',
    ← lsum_mul] at h1
  -- cancel the number of links per site
  apply Classical.byContradiction
  intro hn
  have h2 := lsum_add E (fun _ => theta w k l - b * conv (fun j => theta w j l) k)
    (fun _ => b * conv (fun j => theta w j l) k)
  have h3 : (fun _ : L => theta w k l - b * conv (fun j => theta w j l) k +
    b * conv (fun j => theta w j l) k) = fun _ => theta w k l := funext fun _ => by grind
  rw [h3] at h2
  cases hEl : E with
  | nil => exact absurd hEl hE.2.1
  | cons l0 E' =>
    have h4 := lsum_mem E (fun _ => theta w k l - b * conv (fun j => theta w j l) k)
      (fun _ _ => by grind) l0 (by rw [hEl]; exact List.mem_cons_self)
    grind
end trees

/-! ## Part 3. The majorant induction -/

section majorant
variable {K : Type _} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]
open Classical

theorem pow_nn {l : K} (hl : 0 ≤ l) (k : Nat) : 0 ≤ l ^ k := by
  induction k with
  | zero => rw [Semiring.pow_zero]; grind
  | succ k ih => rw [Semiring.pow_succ]; exact mul_nn ih hl

/-- Σ_{k=1}^{n} θ_k l^k. -/
def psum (θ : Nat → K) (l : K) (n : Nat) : K := lsum (List.range n) (fun i => θ (i+1) * l^(i+1))

/-- A triangle of products is at most the full square. -/
theorem cauchy (c : Nat → K) (h : ∀ i, 0 ≤ c i) (n : Nat) :
    lsum (List.range n) (fun m => lsum (List.range (m+1)) (fun i => c i * c (m-i))) ≤
      lsum (List.range n) c * lsum (List.range n) c := by
  have e1 : ∀ m ∈ List.range n, lsum (List.range (m+1)) (fun i => c i * c (m-i)) =
      lsum (List.range n) (fun i => lsum (List.range n)
        (fun j => if i + j = m then c i * c j else 0)) := by
    intro m hm
    have hm := List.mem_range.mp hm
    have h1 : ∀ i ∈ List.range n, lsum (List.range n)
        (fun j => if i + j = m then c i * c j else 0) = if i ≤ m then c i * c (m-i) else 0 := by
      intro i _
      rw [lsum_single _ List.nodup_range _ (m-i)]
      · by_cases hi : i ≤ m
        · have : i + (m-i) = m := by omega
          simp only [if_pos hi, if_pos this]
        · have : ¬ i + (m-i) = m := by omega
          simp only [if_neg hi, if_neg this]
      · intro j _ hj; exact if_neg (by omega)
      · intro hj; simp only [List.mem_range] at hj; omega
    rw [lsum_congr _ _ _ h1, lsum_congr (List.range (m+1)) (fun i => c i * c (m-i))
      (fun i => if i ≤ m then c i * c (m-i) else 0) fun i hi => by
        rw [if_pos (by simp only [List.mem_range] at hi; omega)]]
    exact lsum_match _ _ List.nodup_range List.nodup_range _ _ id id
      (fun _ _ => ⟨rfl, rfl⟩) (fun _ _ => ⟨rfl, rfl⟩)
      (fun i hi => if_neg (by simp only [List.mem_range] at hi; omega))
      (fun i hi => if_neg (by simp only [List.mem_range] at hi; omega))
  rw [lsum_congr _ _ _ e1, lsum_swap, ← lsum_mul]
  apply lsum_le
  intro i _
  rw [lsum_swap, show lsum (List.range n) c * c i = c i * lsum (List.range n) c by grind, ← lsum_mul]
  apply lsum_le
  intro j _
  by_cases hm : i + j < n
  · rw [lsum_single _ List.nodup_range _ (i+j)]
    · simp only [if_true]; grind
    · intro m _ hm; exact if_neg fun e => hm e.symm
    · intro h; exact absurd (List.mem_range.mpr hm) h
  · rw [lsum_zero _ _ fun m h => if_neg (by simp only [List.mem_range] at h; omega)]
    exact mul_nn (h i) (h j)

/-- Majorant induction, for any t with s l + b t² ≤ t (either root, or any point between). -/
theorem majorant_le (θ : Nat → K) (b s l t : K) (hb : 0 ≤ b) (hl : 0 ≤ l) (ht : 0 ≤ t)
    (h0 : ∀ k, 1 ≤ k → 0 ≤ θ k) (h1 : θ 1 = s) (hk : ∀ k, 2 ≤ k → θ k ≤ b * conv θ k)
    (hroot : s*l + b*(t*t) ≤ t) (n : Nat) : 0 ≤ psum θ l n ∧ psum θ l n ≤ t := by
  have c0 : ∀ i, 0 ≤ θ (i+1) * l^(i+1) := fun i => mul_nn (h0 _ (by omega)) (pow_nn hl _)
  have hnn : ∀ n, 0 ≤ psum θ l n := fun n => lsum_nn _ _ fun i _ => c0 i
  refine ⟨hnn n, ?_⟩
  induction n with
  | zero => exact ht
  | succ n ih =>
    have step : ∀ m ∈ List.range n, θ (m+2) * l^(m+2) ≤ b * lsum (List.range (m+1))
        (fun i => (θ (i+1) * l^(i+1)) * (θ (m-i+1) * l^(m-i+1))) := by
      intro m _
      have e : lsum (List.range (m+1))
          (fun i => (θ (i+1) * l^(i+1)) * (θ (m-i+1) * l^(m-i+1))) = l^(m+2) * conv θ (m+2) := by
        unfold conv
        rw [← lsum_mul]
        apply lsum_congr
        intro i hi
        simp only [List.mem_range] at hi
        have e1 : m + 2 - 1 - i = m - i + 1 := by omega
        have e2 : m + 2 = (i+1) + (m-i+1) := by omega
        rw [e1, show l^(m+2) = l^(i+1) * l^(m-i+1) by rw [← Semiring.pow_add, ← e2]]
        grind
      have h2 := mul_nn (pow_nn hl (m+2))
        (show 0 ≤ b * conv θ (m+2) - θ (m+2) by have := hk (m+2) (by omega); grind)
      rw [e]; grind
    have h2 := lsum_le _ _ _ step
    rw [lsum_mul] at h2
    have h3 := mul_mono hb (cauchy (fun i => θ (i+1) * l^(i+1)) c0 n)
    have h4 : psum θ l (n+1) = θ 1 * l^1 + lsum (List.range n) (fun m => θ (m+2) * l^(m+2)) := by
      unfold psum
      rw [List.range_succ_eq_map]
      simp only [lsum, lsum_map]
    have h5 : 0 ≤ b * ((t - psum θ l n) * (t + psum θ l n)) :=
      mul_nn hb (mul_nn (by grind) (by have := hnn n; grind))
    have h6 : l^1 = l := Semiring.pow_one l
    have h7 : lsum (List.range n) (fun i => θ (i+1) * l^(i+1)) = psum θ l n := rfl
    rw [h7] at h3
    rw [h4, h1, h6]
    grind

/-- As asked: t ≥ 0 a root of t = s l + b t². Then every partial sum is ≤ t. -/
theorem majorant (θ : Nat → K) (b s l t : K) (hb : 0 ≤ b) (hl : 0 ≤ l) (ht : 0 ≤ t)
    (h0 : ∀ k, 1 ≤ k → 0 ≤ θ k) (h1 : θ 1 = s) (hk : ∀ k, 2 ≤ k → θ k ≤ b * conv θ k)
    (hroot : t = s*l + b*(t*t)) (n : Nat) : psum θ l n ≤ t :=
  (majorant_le θ b s l t hb hl ht h0 h1 hk (by grind) n).2

/-- Parts 2 and 3 joined: the tree sum at any link, cut at any order n, is at most t. -/
theorem tree_series {G : Type _} [Grp G] {Φ L : Type _} [FreeAct G Φ] [FreeAct G L]
    {w : Tree Φ → L → K} {b s : K} (W : Weights G w b s) (E : List L) (hE : SiteLinks G E)
    (hb : 0 ≤ b) (l t : K) (hl : 0 ≤ l) (ht : 0 ≤ t) (hroot : t = s*l + b*(t*t))
    (e : L) (n : Nat) : psum (fun k => theta w k e) l n ≤ t := by
  obtain ⟨h1, h0, hk⟩ := tree_recursion W E hE e
  exact majorant _ b s l t hb hl ht h0 h1 hk hroot n

/-! ## Part 4. The final step -/

/-- M ≤ g M/c + 2 b θ M with θ ≤ t gives g ≥ c (1 - 2 b t). -/
theorem gap_step (M g c b θ t : K) (hM : 0 < M) (hc : 0 < c) (hb : 0 ≤ b) (hθ : θ ≤ t)
    (h : M ≤ g*M/c + 2*b*θ*M) : c*(1 - 2*b*t) ≤ g := by
  apply Classical.byContradiction
  intro hn
  have h1 : 0 < M*(c*(1 - 2*b*t) - g) := OrderedRing.mul_pos hM (by grind)
  have h2 : 0 ≤ c*(g*M/c + 2*b*θ*M - M) := mul_nn (by grind) (by grind)
  have h4 : 0 ≤ (c*M)*(b*(t - θ)) := mul_nn (mul_nn (by grind) (by grind)) (mul_nn hb (by grind))
  have hc0 : c ≠ 0 := by grind
  have h3 : c*(g*M/c) = g*M := by grind
  grind

/-- r = 1 - 2bt satisfies r² = 1 - 4 b s l at either root. -/
theorem r_sq (b s l t : K) (hroot : t = s*l + b*(t*t)) :
    (1 - 2*b*t)*(1 - 2*b*t) = 1 - 4*b*s*l := by grind

/-- Squared form of the floor. It needs 0 ≤ 1 - 2bt, i.e. t is the SMALLER root.
The hypothesis 0 ≤ g would not be enough: see controls/Refuted.lean, `not4`. -/
theorem gap_sq (M g c b s l θ t : K) (hM : 0 < M) (hc : 0 < c) (hb : 0 ≤ b) (hθ : θ ≤ t)
    (hroot : t = s*l + b*(t*t)) (hr : 0 ≤ 1 - 2*b*t) (h : M ≤ g*M/c + 2*b*θ*M) :
    0 ≤ g ∧ 1 - 4*b*s*l ≤ (g/c)*(g/c) := by
  have h1 := gap_step M g c b θ t hM hc hb hθ h
  have h2 : 0 ≤ c*(1 - 2*b*t) := mul_nn (by grind) hr
  have hc0 : c ≠ 0 := by grind
  have hg : 0 ≤ g := by grind
  refine ⟨hg, ?_⟩
  have h3 : g/c = 1 - 2*b*t + (g - c*(1 - 2*b*t))/c := by grind
  have h4 : 0 ≤ (g - c*(1 - 2*b*t))/c := by
    apply Classical.byContradiction
    intro hn
    have h5 : 0 < c * (0 - (g - c*(1 - 2*b*t))/c) := OrderedRing.mul_pos hc (by grind)
    have h6 : c * ((g - c*(1 - 2*b*t))/c) = g - c*(1 - 2*b*t) := by grind
    grind
  have h5 := r_sq b s l t hroot
  have h6 := mul_nn hr h4
  have h7 := mul_nn h4 h4
  rw [h3]
  grind
end majorant

/-- SU(3), d = 3: b = 5/24, s = 9. -/
theorem gap_su3 (M g c l θ t : Rat) (hM : 0 < M) (hc : 0 < c) (hθ : θ ≤ t)
    (hroot : t = 9*l + 5/24*(t*t)) (hr : 0 ≤ 1 - 5/12*t) (h : M ≤ g*M/c + 5/12*θ*M) :
    0 ≤ g ∧ c*(1 - 5/12*t) ≤ g ∧ (1 - 5/12*t)*(1 - 5/12*t) = 1 - 15/2*l ∧
      1 - 15/2*l ≤ (g/c)*(g/c) := by
  have h1 := gap_step M g c (5/24) θ t hM hc (by grind) hθ (by grind)
  have h2 := gap_sq M g c (5/24) 9 l θ t hM hc (by grind) hθ hroot (by grind) (by grind)
  have h3 := r_sq (5/24) 9 l t hroot
  refine ⟨h2.1, by grind, by grind, ?_⟩
  have := h2.2
  generalize g/c*(g/c) = z at *
  grind

/-! ## Part 5. The constants for general N and d -/

/-- b = (N+2)/(N(N²-1)). -/
def bN (N : Rat) : Rat := (N+2)/(N*(N*N-1))
/-- m = 2(d-1), the number of faces on a link. -/
def mD (d : Rat) : Rat := 2*(d-1)
/-- s = θ_1 = m N²/4 = 2(d-1)N²/4. -/
def sN (d N : Rat) : Rat := 2*(d-1)*(N*N)/4
/-- λ_c = (N²-1)/(2(d-1)N(N+2)). -/
def lamc (d N : Rat) : Rat := (N*N-1)/(2*(d-1)*N*(N+2))
/-- C_F = (N²-1)/(2N). -/
def cF (N : Rat) : Rat := (N*N-1)/(2*N)

theorem div_pos' {x y : Rat} (hx : 0 < x) (hy : 0 < y) : 0 < x / y := by
  apply Classical.byContradiction
  intro hn
  have h1 := Rat.mul_nonneg (show 0 ≤ -(x/y) by grind) (Rat.le_of_lt hy)
  have h2 : y ≠ 0 := by grind
  have h3 : x/y*y = x := by grind
  grind

theorem sq_gt_one (N : Rat) (h : 2 ≤ N) : 0 < N*N - 1 := by
  have := Rat.mul_nonneg (show 0 ≤ N - 2 by grind) (show 0 ≤ N + 2 by grind)
  grind

/-- 4 b s = 2(d-1)N(N+2)/(N²-1). -/
theorem four_b_s (d N : Rat) (hN : 2 ≤ N) :
    4 * bN N * sN d N = 2*(d-1)*N*(N+2)/(N*N-1) := by
  have h1 := sq_gt_one N hN
  have h2 : N ≠ 0 := by grind
  have h3 : N*N - 1 ≠ 0 := by grind
  unfold bN sN
  grind

/-- 4 b s = 1/λ_c, and λ_c > 0. -/
theorem lamc_inv (d N : Rat) (hd : 2 ≤ d) (hN : 2 ≤ N) :
    0 < lamc d N ∧ 4 * bN N * sN d N * lamc d N = 1 := by
  have h1 := sq_gt_one N hN
  have h2 : N ≠ 0 := by grind
  have h3 : N*N - 1 ≠ 0 := by grind
  have h5 : 0 < 2*(d-1)*N*(N+2) :=
    Rat.mul_pos (Rat.mul_pos (by grind) (by grind)) (by grind)
  have h6 : 2*(d-1)*N*(N+2) ≠ 0 := by grind
  constructor
  · unfold lamc; exact div_pos' h1 h5
  · rw [four_b_s d N hN]; unfold lamc; grind

/-- s from its parts: m links-to-faces, C_F on the link, norm N², energy 4 C_F. -/
theorem s_parts (d N : Rat) (hN : 2 ≤ N) : mD d * cF N * (N*N) / (4 * cF N) = sN d N := by
  have h1 := sq_gt_one N hN
  have h2 : N ≠ 0 := by grind
  have h3 : N*N - 1 ≠ 0 := by grind
  have h4 : cF N ≠ 0 := by unfold cF; grind
  unfold mD sN
  generalize cF N = x at *
  grind

/-- The Label Lemma of THEOREM.md: from q ≤ K C (C' + 3μ) with K = (N+2)/(4N(N²-1)) and μ ≤ C'
to q ≤ b C C'. The first bound and μ ≤ C' are inputs. -/
theorem label_to_b (N C C' μ q : Rat) (hN : 2 ≤ N) (hC : 0 ≤ C) (hμ : μ ≤ C')
    (hq : q ≤ (N+2)/(4*N*(N*N-1)) * C * (C' + 3*μ)) : q ≤ bN N * C * C' := by
  have h1 := sq_gt_one N hN
  have h2 : N ≠ 0 := by grind
  have h3 : N*N - 1 ≠ 0 := by grind
  have hK : 0 ≤ (N+2)/(4*N*(N*N-1)) :=
    Rat.le_of_lt (div_pos' (by grind) (Rat.mul_pos (by grind) h1))
  have e : bN N = 4 * ((N+2)/(4*N*(N*N-1))) := by unfold bN; grind
  rw [e]
  generalize (N+2)/(4*N*(N*N-1)) = k at *
  have h4 := Rat.mul_nonneg (Rat.mul_nonneg hK hC) (show 0 ≤ 3*(C' - μ) by grind)
  grind

/-- With these constants r² = 1 - λ/λ_c. -/
theorem r_sq_lamc (d N l t : Rat) (hd : 2 ≤ d) (hN : 2 ≤ N)
    (hroot : t = sN d N*l + bN N*(t*t)) :
    (1 - 2*bN N*t)*(1 - 2*bN N*t) = 1 - l/lamc d N := by
  have h1 := lamc_inv d N hd hN
  rw [r_sq _ _ _ _ hroot]
  have h2 : lamc d N ≠ 0 := by have := h1.1; grind
  have h3 := h1.2
  generalize bN N * sN d N = y at *
  grind

/-- SU(3) in d = 3, SU(2) in d = 3, and the SU(3) coupling range. -/
theorem constants : bN 3 = 5/24 ∧ sN 3 3 = 9 ∧ 4 * bN 3 * sN 3 3 = 15/2 ∧ lamc 3 3 = 2/15 ∧
    bN 2 = 2/3 ∧ lamc 3 2 = 3/32 := by decide +kernel

/-! ## The hypotheses of Part 2 can be met: Z^d with its d links per site -/

/-- Z^d. -/
abbrev Zd (d : Nat) := Fin d → Int
instance (d : Nat) : Grp (Zd d) where
  mul a b i := a i + b i
  one _ := 0
  inv a i := - a i
  mul_assoc _ _ _ := funext fun _ => Int.add_assoc _ _ _
  one_mul _ := funext fun _ => Int.zero_add _
  inv_mul _ := funext fun _ => Int.add_left_neg _

/-- Any lattice object given by a site and a finite label (link: a direction; face: a plane). -/
instance siteAct {G D : Type _} [Grp G] : FreeAct G (G × D) where
  act a x := (Grp.mul a x.1, x.2)
  pos x := x.1
  act_one x := by simp only [Grp.one_mul]
  act_mul a b x := by simp only [Grp.mul_assoc]
  pos_act _ _ := rfl

/-- The d links at the origin of Z^d. -/
def zdLinks (d : Nat) : List (Zd d × Fin d) := (List.finRange d).map fun i => (Grp.one, i)
theorem zdLinks_ok (d : Nat) (hd : 0 < d) :
    SiteLinks (Zd d) (zdLinks d) ∧ (zdLinks d).length = d := by
  refine ⟨⟨?_, ?_, ?_⟩, by simp [zdLinks]⟩
  · exact List.pairwise_map.mpr ((List.nodup_finRange d).imp fun hne e => hne (Prod.mk.inj e).2)
  · intro h
    have := congrArg List.length h
    simp [zdLinks] at this; omega
  · rintro ⟨x, i⟩
    simp only [zdLinks, List.mem_map, List.mem_finRange, true_and]
    constructor
    · rintro ⟨j, h⟩; exact (Prod.mk.inj h).1.symm
    · intro h; exact ⟨i, by rw [show x = Grp.one from h]⟩

section toy
open Classical
/-- s on the diagonal, 0 elsewhere. -/
noncomputable def delta {L : Type _} (s : Rat) (f l : L) : Rat := if f = l then s else 0
theorem delta_same {L : Type _} (s : Rat) (l : L) : delta s l l = s := if_pos rfl
theorem delta_ne {L : Type _} (s : Rat) (f l : L) (h : f ≠ l) : delta s f l = 0 := if_neg h
theorem delta_inj {L : Type _} (s : Rat) (g h : L → L) (e : ∀ x, h (g x) = x) (f l : L) :
    delta s (g f) (g l) = delta s f l := by
  by_cases hf : f = l
  · rw [hf, delta_same, delta_same]
  · rw [delta_ne s f l hf, delta_ne]
    intro e'; exact hf (by rw [← e f, e', e])

/-- A toy family that meets every hypothesis, with equality in `bil`. -/
noncomputable def toy {L : Type _} (b s : Rat) : Tree L → L → Rat
  | .leaf f, l => delta s f l
  | .node p q, l => b * (toy b s p l * toy b s q l)

theorem toy_map {L : Type _} (b s : Rat) (g h : L → L) (e : ∀ x, h (g x) = x) (t : Tree L) (l : L) :
    toy b s (Tree.map g t) (g l) = toy b s t l := by
  induction t with
  | leaf f => exact delta_inj s g h e f l
  | node p q h1 h2 => simp only [Tree.map, toy, h1, h2]

theorem toy_ok (d : Nat) (b s : Rat) (hb : 0 ≤ b) (hs : 0 ≤ s) :
    Weights (Zd d) (toy (L := Zd d × Fin d) b s) b s := by
  have fs : ∀ f : Zd d × Fin d, FS (fun l => delta s f l) := fun f =>
    ⟨[f], fun l hl => delta_ne _ _ _ fun e => hl (by rw [e]; exact List.mem_singleton_self _)⟩
  have fw : ∀ t : Tree (Zd d × Fin d), FS (fun l => toy b s t l) := by
    intro t
    induction t with
    | leaf f => exact fs f
    | node p q h1 _ => exact FS.of_imp h1 fun l h => by simp only [toy, h]; grind
  refine ⟨?_, ?_, ?_, fs, ?_, ?_⟩
  · intro t l
    induction t with
    | leaf f =>
      by_cases h : f = l
      · rw [h]; simp only [toy, delta_same]; exact hs
      · simp only [toy, delta_ne s f l h]; exact Rat.le_refl
    | node p q h1 h2 => exact Rat.mul_nonneg hb (Rat.mul_nonneg h1 h2)
  · intro a t l
    exact toy_map b s (FreeAct.act a) (FreeAct.act (Grp.inv a)) (act_act_inv a) t l
  · intro l l'
    let φ : Zd d × Fin d → Zd d × Fin d := fun x => if x = l then l' else if x = l' then l else x
    have h : ∀ x, φ (φ x) = x := by intro x; simp only [φ]; grind
    refine ⟨φ, φ, h, h, fun t => ?_⟩
    have := toy_map b s φ φ h t l
    rwa [show φ l = l' from if_pos rfl] at this
  · intro l
    have c : ∀ f, f ∉ [l] → delta s f l = 0 := fun f hf =>
      delta_ne _ _ _ fun e => hf (by rw [e]; exact List.mem_singleton_self _)
    refine ⟨⟨[l], c⟩, ?_⟩
    show tot (fun f => delta s f l) = s
    rw [tot_eq _ [l] (by simp) c]
    simp only [lsum, delta_same]; grind
  · intro p q
    refine ⟨fw _, ?_⟩
    have h : FS (fun l => toy b s p l * toy b s q l) :=
      FS.of_imp (fw p) fun l h => by simp only [h]; grind
    show tot (fun l => b * (toy b s p l * toy b s q l)) ≤ _
    rw [(tot_smul b h).2]; grind
end toy

/-- Everything joined for SU(3) in Z^3: given weights with b = 5/24, s = 9, the tree sum at
each link, cut at any order, is ≤ t; and if θ is such a sum (or anything ≤ t), step 7 gives
the floor in squared form. -/
theorem master_su3 (Φ : Type _) [FreeAct (Zd 3) Φ] (w : Tree Φ → Zd 3 × Fin 3 → Rat)
    (W : Weights (Zd 3) w (5/24) 9) (l t : Rat) (hl : 0 ≤ l) (ht : 0 ≤ t)
    (hroot : t = 9*l + 5/24*(t*t)) (hr : 0 ≤ 1 - 5/12*t) :
    (∀ k, 1 ≤ k → ∀ e, FS (part w k e)) ∧ (∀ e n, psum (fun k => theta w k e) l n ≤ t) ∧
    ∀ M g c θ : Rat, 0 < M → 0 < c → θ ≤ t → M ≤ g*M/c + 5/12*θ*M →
      0 ≤ g ∧ 1 - 15/2*l ≤ (g/c)*(g/c) := by
  refine ⟨all_finite W (zdLinks 3) (zdLinks_ok 3 (by omega)).1, fun e n => tree_series W (zdLinks 3) (zdLinks_ok 3 (by omega)).1 (by grind) l t hl ht
    hroot e n, fun M g c θ hM hc hθ h => ?_⟩
  have := gap_su3 M g c l θ t hM hc hθ hroot hr h
  exact ⟨this.1, this.2.2.2⟩

end MasterCore

#print axioms MasterCore.link_sq
#print axioms MasterCore.link_fund
#print axioms MasterCore.one_link
#print axioms MasterCore.act_free
#print axioms MasterCore.orbit_rep
#print axioms MasterCore.unfold
#print axioms MasterCore.unfold_pairs
#print axioms MasterCore.site_step
#print axioms MasterCore.all_finite
#print axioms MasterCore.tree_recursion
#print axioms MasterCore.majorant_le
#print axioms MasterCore.majorant
#print axioms MasterCore.tree_series
#print axioms MasterCore.gap_step
#print axioms MasterCore.r_sq
#print axioms MasterCore.gap_sq
#print axioms MasterCore.gap_su3
#print axioms MasterCore.four_b_s
#print axioms MasterCore.lamc_inv
#print axioms MasterCore.s_parts
#print axioms MasterCore.label_to_b
#print axioms MasterCore.r_sq_lamc
#print axioms MasterCore.constants
#print axioms MasterCore.zdLinks_ok
#print axioms MasterCore.toy_ok
#print axioms MasterCore.master_su3
