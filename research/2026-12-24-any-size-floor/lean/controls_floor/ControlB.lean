/- # SCRIPT: ControlB.lean   MUST FAIL: 3C ≥ 9 with the exclusion of (0,1) dropped. -/
import FloorCore
open FloorCore
theorem controlB (p q : Nat) (h0 : ¬(p = 0 ∧ q = 0)) (h1 : ¬(p = 1 ∧ q = 0)) :
    9 ≤ c3 p q := c3_ge_9 p q h0 h1 (by omega)
