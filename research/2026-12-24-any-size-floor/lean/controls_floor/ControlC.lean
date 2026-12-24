/- # SCRIPT: ControlC.lean   MUST FAIL: total ≥ 5 k(e); the true constant is 4. -/
import FloorCore
open FloorCore
theorem controlC (col : Nat → Bool) (E : List (Nat × Nat)) (k : Nat × Nat → Nat)
    (G : Bip col E) (hv : VertexIneq E k) (e : Nat × Nat) (he : e ∈ E) :
    5 * k e ≤ S E k := by
  have := flux_count col E k G hv e he
  omega
