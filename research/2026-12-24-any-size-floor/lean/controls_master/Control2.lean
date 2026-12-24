/- # SCRIPT: Control2.lean   MUST FAIL: unfolding without translation invariance of F. -/
import MasterCore
open MasterCore
open Classical in
theorem control2 (F : Zd 1 × Fin 1 → Zd 1 × Fin 1 → Rat)
    (hfs : FS (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.1.1 = Grp.one then F z.1 z.2 else 0)) :
    tot (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.2.1 = Grp.one then F z.1 z.2 else 0) =
    tot (fun z : (Zd 1 × Fin 1) × (Zd 1 × Fin 1) =>
      if z.1.1 = Grp.one then F z.1 z.2 else 0) :=
  (unfold (G := Zd 1) (X := Zd 1 × Fin 1) (L := Zd 1 × Fin 1) F (by intros; grind) hfs).2
