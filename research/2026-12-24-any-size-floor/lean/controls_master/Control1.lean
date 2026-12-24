/- # SCRIPT: Control1.lean   MUST FAIL: two fundamentals included in the squared bound √(CC'/8) ≤ (5/24)CC'. -/
import MasterCore
open MasterCore
theorem control1 (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0)) :
    cas p q * cas p' q' / 8 ≤
      ((5/24) * (cas p q * cas p' q')) * ((5/24) * (cas p q * cas p' q')) :=
  link_sq p q p' q' h h' (by omega)
