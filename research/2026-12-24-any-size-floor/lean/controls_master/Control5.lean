/- # SCRIPT: Control5.lean   MUST FAIL: d-1 in place of 2(d-1) faces on a link in s. -/
import MasterCore
open MasterCore
theorem control5 (d N : Rat) (hd : 2 ≤ d) (hN : 2 ≤ N) :
    4 * bN N * ((d-1)*(N*N)/4) * lamc d N = 1 := by
  have := (lamc_inv d N hd hN).2
  unfold sN at this
  grind
