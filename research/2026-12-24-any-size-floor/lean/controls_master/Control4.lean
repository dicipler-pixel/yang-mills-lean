/- # SCRIPT: Control4.lean   MUST FAIL: (g/c)² ≥ 1 - 7.5 l from g ≥ 0 alone; the smaller-root condition 1 - (5/12)t ≥ 0 is dropped. -/
import MasterCore
open MasterCore
theorem control4 (M g c l t : Rat) (hM : 0 < M) (hc : 0 < c) (_hl : 0 ≤ l) (_ht : 0 ≤ t)
    (_hg : 0 ≤ g) (hroot : t = 9*l + 5/24*(t*t)) (h : M ≤ g*M/c + 5/12*t*M) :
    1 - 15/2*l ≤ (g/c)*(g/c) :=
  (gap_su3 M g c l t t hM hc (by grind) hroot (by grind) h).2.2.2
