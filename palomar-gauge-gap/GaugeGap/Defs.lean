module

public import Mathlib

/-!
# Gauge transformations and closed trails

The definitions used in the statement of the main theorem; the same text appears in `Challenge`.
-/

@[expose] public section

namespace GaugeGap

section Definitions

variable {G V E F : Type*} [Group G]

/-- The gauge action of `g : V → G` on link variables `U : E → G`. The link `e` runs from `src e`
to `tgt e`, and `U e` becomes `g (src e) * U e * (g (tgt e))⁻¹`. -/
def gaugeAct (src tgt : E → V) (g : V → G) (U : E → G) : E → G :=
  fun e => g (src e) * U e * (g (tgt e))⁻¹

/-- A function of the link variables is gauge invariant if no gauge transformation changes it. -/
def IsGaugeInvariant (src tgt : E → V) (ψ : (E → G) → F) : Prop :=
  ∀ (g : V → G) (U : E → G), ψ (gaugeAct src tgt g U) = ψ U

/-- A dart is a link with a direction of travel; `(e, true)` starts at `src e` and `(e, false)`
starts at `tgt e`. -/
def dartStart (src tgt : E → V) (d : E × Bool) : V := if d.2 then src d.1 else tgt d.1

/-- The vertex at which a dart ends. -/
def dartEnd (src tgt : E → V) (d : E × Bool) : V := if d.2 then tgt d.1 else src d.1

/-- `IsWalk src tgt u l v`: the darts of `l`, taken in order, lead from `u` to `v`. -/
def IsWalk (src tgt : E → V) : V → List (E × Bool) → V → Prop
  | u, [], v => u = v
  | u, d :: l, v => dartStart src tgt d = u ∧ IsWalk src tgt (dartEnd src tgt d) l v

/-- A closed trail: a nonempty closed walk that uses each link at most once. A loop is a closed
trail of length one, and two links with the same ends form one of length two. -/
def IsClosedTrail (src tgt : E → V) (l : List (E × Bool)) : Prop :=
  l ≠ [] ∧ (l.map Prod.fst).Nodup ∧ ∃ u, IsWalk src tgt u l u

end Definitions

end GaugeGap

end
