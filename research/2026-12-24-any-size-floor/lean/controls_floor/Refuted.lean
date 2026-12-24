/- # SCRIPT: Refuted.lean   MUST COMPILE: each control statement is actually false,
so the controls do not fail merely because the tactic was weak. -/
import FloorCore
open FloorCore
theorem notA : ¬ (qf (1,0) (0,1) ch33bar = 4/9) := by decide +kernel
theorem notB : ¬ ∀ p q : Nat, ¬(p = 0 ∧ q = 0) → ¬(p = 1 ∧ q = 0) → 9 ≤ c3 p q :=
  fun h => absurd (h 0 1 (by decide) (by decide)) (by decide)
theorem notC : ¬ ∀ (col : Nat → Bool) (E : List (Nat × Nat)) (k : Nat × Nat → Nat),
    Bip col E → VertexIneq E k → ∀ e ∈ E, 5 * k e ≤ S E k :=
  fun h => absurd (h _ sq (fun _ => 1) flux_sharp.1 flux_sharp.2.1 (0,1) (by decide)) (by decide)
theorem notD : ¬ ∀ M g c b : Rat, 0 < M → 0 < c → 0 ≤ b → M ≤ g*M/c + b*M → c ≤ g :=
  fun h => absurd (h 1 (1/2) 1 (1/2) (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel)) (by decide +kernel)
/-- Bipartiteness is needed in flux_count: a triangle with k = 1 has total 3 < 4. -/
theorem triangle : VertexIneq [((0:Nat),1),(1,2),(2,0)] (fun _ => 1) ∧
    S [((0:Nat),1),(1,2),(2,0)] (fun _ => 1) = 3 := by
  refine ⟨?_, by decide⟩
  intro e he x hx
  simp only [List.mem_cons, List.not_mem_nil, or_false] at he
  rcases he with rfl | rfl | rfl <;> rcases hx with rfl | rfl <;> decide
#print axioms notA
#print axioms notB
#print axioms notC
#print axioms notD
#print axioms triangle
