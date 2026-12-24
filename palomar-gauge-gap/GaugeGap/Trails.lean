module

public import Mathlib
public import GaugeGap.Gauge

/-!
# Closed trails in a finite directed multigraph

A dart is a link with a direction of travel. A nonempty set of links that no vertex meets exactly
once contains a nonempty closed trail.
-/

@[expose] public section

namespace GaugeGap

variable {V E : Type*}

/-- Starting vertex of a dart: `(e, true)` runs from `src e` to `tgt e`. -/
def dartStart (src tgt : E → V) (d : E × Bool) : V := if d.2 then src d.1 else tgt d.1

/-- Final vertex of a dart. -/
def dartEnd (src tgt : E → V) (d : E × Bool) : V := if d.2 then tgt d.1 else src d.1

/-- `IsWalk src tgt u l v`: the darts in `l` can be traversed in order from `u` to `v`. -/
def IsWalk (src tgt : E → V) : V → List (E × Bool) → V → Prop
  | u, [], v => u = v
  | u, d :: l, v => dartStart src tgt d = u ∧ IsWalk src tgt (dartEnd src tgt d) l v

/-- A nonempty closed walk that uses each link at most once. -/
def IsClosedTrail (src tgt : E → V) (l : List (E × Bool)) : Prop :=
  l ≠ [] ∧ (l.map Prod.fst).Nodup ∧ ∃ u, IsWalk src tgt u l u

variable {src tgt : E → V}

theorem isWalk_append {l₁ l₂ : List (E × Bool)} :
    ∀ {u v : V}, IsWalk src tgt u (l₁ ++ l₂) v ↔ ∃ x, IsWalk src tgt u l₁ x ∧ IsWalk src tgt x l₂ v := by
  induction l₁ with
  | nil => intro u v; simp [IsWalk]
  | cons d l ih => intro u v; simp [IsWalk, ih, and_assoc]

/-- If a dart of `S` starts at `u` and `S` is leafless, a different dart of `S` starts at `u`. -/
theorem exists_other_dart [DecidableEq V] {S : Finset E} (hS : Leafless src tgt S)
    {d : E × Bool} (hd : d.1 ∈ S) :
    ∃ d' : E × Bool, d'.1 ∈ S ∧ d' ≠ d ∧ dartStart src tgt d' = dartStart src tgt d := by
  classical
  by_contra hcon
  push Not at hcon
  apply hS (dartStart src tgt d)
  obtain ⟨e, b⟩ := d
  cases b with
  | true =>
    have h1 : (S.filter fun f => src f = dartStart src tgt (e, true)) = {e} := by
      ext f
      simp only [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hf, hfe⟩
        by_contra hne
        exact hcon (f, true) hf (by simpa using hne) (by simpa [dartStart] using hfe)
      · rintro rfl
        exact ⟨hd, by simp [dartStart]⟩
    have h2 : (S.filter fun f => tgt f = dartStart src tgt (e, true)) = ∅ := by
      ext f
      simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
      intro hf hfe
      exact hcon (f, false) hf (by simp) (by simpa [dartStart] using hfe)
    rw [h1, h2]; simp
  | false =>
    have h1 : (S.filter fun f => tgt f = dartStart src tgt (e, false)) = {e} := by
      ext f
      simp only [Finset.mem_filter, Finset.mem_singleton]
      constructor
      · rintro ⟨hf, hfe⟩
        by_contra hne
        exact hcon (f, false) hf (by simpa using hne) (by simpa [dartStart] using hfe)
      · rintro rfl
        exact ⟨hd, by simp [dartStart]⟩
    have h2 : (S.filter fun f => src f = dartStart src tgt (e, false)) = ∅ := by
      ext f
      simp only [Finset.mem_filter, Finset.notMem_empty, iff_false, not_and]
      intro hf hfe
      exact hcon (f, true) hf (by simp) (by simpa [dartStart] using hfe)
    rw [h1, h2]; simp

/-- A nonempty leafless set of links contains a closed trail. -/
theorem exists_closedTrail_of_leafless [DecidableEq V] {S : Finset E} (hne : S.Nonempty)
    (hS : Leafless src tgt S) :
    ∃ l, IsClosedTrail src tgt l ∧ ∀ d ∈ l, d.1 ∈ S := by
  classical
  by_contra hcon
  push Not at hcon
  have hno : ∀ l, (∀ d ∈ l, d.1 ∈ S) → ¬ IsClosedTrail src tgt l := fun l hl hc => by
    obtain ⟨d, hd, hdS⟩ := hcon l hc
    exact hdS (hl d hd)
  -- without closed trails, trails can be extended for ever
  have ext : ∀ k : ℕ, ∃ (d : E × Bool) (l : List (E × Bool)) (u v : V), l.length = k ∧
      (∀ x ∈ d :: l, x.1 ∈ S) ∧ ((d :: l).map Prod.fst).Nodup ∧ IsWalk src tgt u (d :: l) v := by
    intro k
    induction k with
    | zero =>
      obtain ⟨e, he⟩ := hne
      exact ⟨(e, true), [], _, _, rfl, by simpa using he, by simp, rfl, rfl⟩
    | succ k ih =>
      obtain ⟨d, l, u, v, hlen, hin, hnd, hw⟩ := ih
      have hstart : dartStart src tgt d = u := hw.1
      obtain ⟨d', hd'S, hd'ne, hd's⟩ := exists_other_dart hS (hin d List.mem_cons_self)
      rw [hstart] at hd's
      have hrev : dartStart src tgt (d'.1, !d'.2) = dartEnd src tgt d' := by
        obtain ⟨e, b⟩ := d'; cases b <;> simp [dartStart, dartEnd]
      have hrev' : dartEnd src tgt (d'.1, !d'.2) = dartStart src tgt d' := by
        obtain ⟨e, b⟩ := d'; cases b <;> simp [dartStart, dartEnd]
      by_cases h1 : d'.1 = d.1
      · -- `d` is a loop
        exfalso
        have h2 : d' = (d.1, !d.2) := by
          obtain ⟨e, b⟩ := d; obtain ⟨e', b'⟩ := d'
          simp only at h1; subst h1
          cases b <;> cases b' <;> simp_all
        refine hno [d] (by simpa using hin d List.mem_cons_self) ⟨by simp, by simp, u, hstart, ?_⟩
        rw [h2] at hd's
        obtain ⟨e, b⟩ := d
        cases b <;> simpa [IsWalk, dartStart, dartEnd] using hd's
      by_cases h2 : d'.1 ∈ l.map Prod.fst
      · -- the trail returns to `u`
        exfalso
        obtain ⟨x, hx, hxe⟩ := List.mem_map.1 h2
        obtain ⟨a, b, rfl⟩ := List.append_of_mem hx
        have hw' : IsWalk src tgt u ((d :: a) ++ (x :: b)) v := by simpa using hw
        obtain ⟨y, hy1, hy2, hy3⟩ := isWalk_append.1 hw'
        have hsub : ((d :: a).map Prod.fst).Nodup := by
          refine hnd.sublist ?_
          exact ((List.sublist_append_left a (x :: b)).cons_cons d).map _
        have hsub2 : ((d :: a ++ [x]).map Prod.fst).Nodup := by
          refine hnd.sublist (List.Sublist.map _ ?_)
          have : (a ++ [x]).Sublist (a ++ x :: b) :=
            (List.Sublist.refl a).append (by simp)
          simpa using this.cons_cons d
        by_cases hdir : x.2 = d'.2
        · have hxd : x = d' := Prod.ext hxe hdir
          refine hno (d :: a) (fun z hz => hin z ?_) ⟨by simp, hsub, u, ?_⟩
          · simp only [List.mem_cons, List.mem_append] at hz ⊢; tauto
          · have : y = u := by rw [← hy2, hxd, hd's]
            rwa [this] at hy1
        · have hxd : x = (d'.1, !d'.2) := by
            refine Prod.ext hxe ?_
            cases h : x.2 <;> cases h' : d'.2 <;> simp_all
          refine hno (d :: a ++ [x]) (fun z hz => hin z ?_) ⟨by simp, hsub2, u, ?_⟩
          · simp only [List.mem_cons, List.mem_append, List.cons_append, List.not_mem_nil,
              or_false] at hz ⊢
            tauto
          · refine isWalk_append.2 ⟨y, hy1, hy2, ?_⟩
            change dartEnd src tgt x = u
            rw [hxd, hrev', hd's]
      · refine ⟨(d'.1, !d'.2), d :: l, dartEnd src tgt d', v, by simp [hlen], ?_, ?_, hrev, ?_⟩
        · intro x hx
          rcases List.mem_cons.1 hx with rfl | hx
          · exact hd'S
          · exact hin x hx
        · rw [List.map_cons, List.nodup_cons]
          refine ⟨?_, hnd⟩
          simp only [List.map_cons, List.mem_cons, not_or]
          exact ⟨h1, h2⟩
        · rw [hrev', hd's]; exact hw
  obtain ⟨d, l, u, v, hlen, hin, hnd, -⟩ := ext S.card
  have hle : ((d :: l).map Prod.fst).toFinset.card ≤ S.card := by
    refine Finset.card_le_card fun e he => ?_
    simp only [List.mem_toFinset, List.mem_map] at he
    obtain ⟨x, hx, rfl⟩ := he
    exact hin x hx
  rw [List.toFinset_card_of_nodup hnd] at hle
  simp [hlen] at hle

end GaugeGap

end
