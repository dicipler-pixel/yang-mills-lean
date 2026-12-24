/- # SCRIPT: ControlD.lean   MUST FAIL: g ≥ c with the loss b dropped. -/
import FloorCore
open FloorCore
theorem controlD (M g c b : Rat) (hM : 0 < M) (hc : 0 < c) (_hb : 0 ≤ b)
    (h : M ≤ g*M/c + b*M) : c ≤ g := by
  have := gap_from_M M g c b hM hc h
  grind
