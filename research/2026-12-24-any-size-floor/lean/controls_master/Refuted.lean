/- # SCRIPT: Refuted.lean   MUST COMPILE: each control statement is false,
so the controls do not fail merely because a tactic was weak. -/
import MasterCore
open MasterCore

/-- Two fundamentals: 2/9 > (10/27)². -/
theorem not1 : ¬ ∀ p q p' q' : Nat, ¬(p = 0 ∧ q = 0) → ¬(p' = 0 ∧ q' = 0) →
    cas p q * cas p' q' / 8 ≤
      ((5/24) * (cas p q * cas p' q')) * ((5/24) * (cas p q * cas p' q')) :=
  fun h => absurd (h 1 0 1 0 (by decide) (by decide)) (by decide +kernel)

/-- z.1.1 is the base site of x, z.2.1 that of l. F = 1 at x = 0, l = 1 only: the sum over x mod translation is 1, over l it is 0. -/
def o0 : Zd 1 × Fin 1 := (fun _ => 0, 0)
def o1 : Zd 1 × Fin 1 := (fun _ => 1, 0)
open Classical in
theorem not2 : ¬ ∀ F : Zd 1 × Fin 1 → Zd 1 × Fin 1 → Rat,
    FS (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.1.1 = Grp.one then F z.1 z.2 else 0) →
    tot (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.2.1 = Grp.one then F z.1 z.2 else 0) =
    tot (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.1.1 = Grp.one then F z.1 z.2 else 0) := by
  intro h
  have p0 : o0.1 = Grp.one := rfl
  have p1 : ¬ o1.1 = Grp.one := fun e => by
    have := congrFun e 0
    exact absurd (show (1:Int) = 0 from this) (by decide)
  let F : Zd 1 × Fin 1 → Zd 1 × Fin 1 → Rat := fun x l => delta 1 (o0, o1) (x, l)
  have c : ∀ z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1), z ∉ [(o0, o1)] →
      (if z.1.1 = Grp.one then F z.1 z.2 else 0) = 0 := by
    intro z hz
    have hd : F z.1 z.2 = 0 := delta_ne _ _ _ fun e => hz (by
      rw [show z = (o0, o1) from e.symm]; exact List.mem_singleton_self _)
    rw [hd]; split <;> rfl
  have h1 := h F ⟨_, c⟩
  rw [tot_eq _ _ (by simp) c] at h1
  have h2 : (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.2.1 = Grp.one then F z.1 z.2 else 0) = fun _ => 0 := by
    funext z
    by_cases hz : (o0, o1) = z
    · subst hz; exact if_neg p1
    · have hd : F z.1 z.2 = 0 := delta_ne _ _ _ hz
      rw [hd]; split <;> rfl
  rw [h2, tot_zero] at h1
  simp only [lsum, p0, if_true] at h1
  rw [show F o0 o1 = 1 from delta_same _ _] at h1
  exact absurd h1 (by decide +kernel)

/-- θ = (1,0,0,...), b = s = l = 1, t = 0: the first partial sum is 1 > 0. -/
theorem not3 : ¬ ∀ (θ : Nat → Rat) (b s l t : Rat), 0 ≤ b → 0 ≤ l → 0 ≤ t →
    (∀ k, 1 ≤ k → 0 ≤ θ k) → θ 1 = s → (∀ k, 2 ≤ k → θ k ≤ b * conv θ k) →
    t ≤ s*l + b*(t*t) → ∀ n, psum θ l n ≤ t := by
  intro h
  have h0 : ∀ k, 0 ≤ (fun k => if k = 1 then (1:Rat) else 0) k := by
    intro k; show 0 ≤ if k = 1 then (1:Rat) else 0
    split <;> decide +kernel
  have h1 := h (fun k => if k = 1 then 1 else 0) 1 1 1 0 (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (fun k _ => h0 k) rfl (fun k hk => by
      have h2 : 0 ≤ conv (fun k => if k = 1 then (1:Rat) else 0) k :=
        lsum_nn _ _ fun i _ => Rat.mul_nonneg (h0 _) (h0 _)
      show (if k = 1 then (1:Rat) else 0) ≤ _
      rw [if_neg (by omega)]; grind) (by decide +kernel) 1
  exact absurd h1 (by decide +kernel)

/-- l = 0, larger root t = 24/5, g = 0: the hypothesis reads 1 ≤ 2, the claim 1 ≤ 0. -/
theorem not4 : ¬ ∀ M g c l t : Rat, 0 < M → 0 < c → 0 ≤ l → 0 ≤ t → 0 ≤ g →
    t = 9*l + 5/24*(t*t) → M ≤ g*M/c + 5/12*t*M → 1 - 15/2*l ≤ (g/c)*(g/c) :=
  fun h => absurd (h 1 0 1 0 (24/5) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel) (by decide +kernel))
    (by decide +kernel)

/-- d = N = 3: the product is 1/2, not 1. -/
theorem not5 : ¬ ∀ d N : Rat, 2 ≤ d → 2 ≤ N → 4 * bN N * ((d-1)*(N*N)/4) * lamc d N = 1 :=
  fun h => absurd (h 3 3 (by decide +kernel) (by decide +kernel)) (by decide +kernel)

#print axioms not1
#print axioms not2
#print axioms not3
#print axioms not4
#print axioms not5
