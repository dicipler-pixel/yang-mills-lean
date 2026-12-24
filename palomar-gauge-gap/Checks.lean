module

import Mathlib
import Solution

/-!
# Checks

The hypotheses hold for `SU(3)` and for a finite group, and the axioms are the standard three.
-/

open MeasureTheory GaugeGap

abbrev SU3 := Matrix.specialUnitaryGroup (Fin 3) ℂ

example : IsTopologicalGroup SU3 := inferInstance
example : CompactSpace SU3 := inferInstance
example : T2Space SU3 := inferInstance
example : SecondCountableTopology SU3 := inferInstance

/-- The four links of a square. -/
example : IsClosedTrail (V := ZMod 4) (E := Fin 4) (fun e => (e.val : ZMod 4))
    (fun e => (e.val + 1 : ZMod 4)) [(0, true), (1, true), (2, true), (3, true)] := by
  refine ⟨by simp, by decide, 0, ?_⟩
  simp [IsWalk, dartStart, dartEnd]
  decide

#print axioms gauge_gap_iff
#print axioms gauge_gap_length_iff
