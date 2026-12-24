/- # SCRIPT: Control3.lean   MUST FAIL: majorant with t only below the root, t ≤ s l + b t², in place of equality. -/
import MasterCore
open MasterCore
theorem control3 (θ : Nat → Rat) (b s l t : Rat) (hb : 0 ≤ b) (hl : 0 ≤ l) (ht : 0 ≤ t)
    (h0 : ∀ k, 1 ≤ k → 0 ≤ θ k) (h1 : θ 1 = s) (hk : ∀ k, 2 ≤ k → θ k ≤ b * conv θ k)
    (hroot : t ≤ s*l + b*(t*t)) (n : Nat) : psum θ l n ≤ t :=
  majorant θ b s l t hb hl ht h0 h1 hk (by grind) n
