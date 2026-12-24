/- # SCRIPT: ControlA.lean   MUST FAIL: q(3,3bar) is 8/27, not 4/9. -/
import FloorCore
open FloorCore
theorem controlA : qf (1,0) (0,1) ch33bar = 4/9 := by decide +kernel
