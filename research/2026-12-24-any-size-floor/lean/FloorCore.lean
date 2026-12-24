/-
# SCRIPT: FloorCore.lean
The arithmetic and counting that carry the numbers in THEOREM.md
(one gap floor for every open box, SU(3), strong coupling) and in statement S2.
Core Lean 4.33.0 only: no imports, no Mathlib.
What is NOT here is listed in README.md.
-/
namespace FloorCore

/-! ## Part A. Colour factors from the channel data -/

/-- Casimir of the irrep (p,q): (p^2+q^2+pq)/3 + p + q. -/
def cas (p q : Nat) : Rat := ((p*p + q*q + p*q : Nat) : Rat) / 3 + (p : Rat) + (q : Rat)
/-- Weyl dimension of (p,q). -/
def dim (p q : Nat) : Rat := (((p+1)*(q+1)*(p+q+2) : Nat) : Rat) / 2
def rabs (x : Rat) : Rat := if x < 0 then -x else x

/-- Contracted-derivative weight of channel z in r ⊗ r'. -/
def dz (r r' z : Nat × Nat) : Rat := (cas r.1 r.2 + cas r'.1 r'.2 - cas z.1 z.2) / 2

/-- q(r,r') = Σ_z |D_z| n_z dim z / (dim r dim r'), channels given as (z, n_z). -/
def qf (r r' : Nat × Nat) (ch : List ((Nat × Nat) × Nat)) : Rat :=
  (ch.map fun z => rabs (dz r r' z.1) * (z.2 : Rat) * dim z.1.1 z.1.2).foldr (· + ·) 0
    / (dim r.1 r.2 * dim r'.1 r'.2)

/-- Input data: 3 ⊗ 3 = 6 + 3bar. -/
def ch33 : List ((Nat × Nat) × Nat) := [((2,0),1), ((0,1),1)]
/-- Input data: 3 ⊗ 3bar = 8 + 1. -/
def ch33bar : List ((Nat × Nat) × Nat) := [((1,1),1), ((0,0),1)]

def chDim (ch : List ((Nat × Nat) × Nat)) : Rat :=
  (ch.map fun z => (z.2 : Rat) * dim z.1.1 z.1.2).foldr (· + ·) 0
def chTrace (r r' : Nat × Nat) (ch : List ((Nat × Nat) × Nat)) : Rat :=
  (ch.map fun z => dz r r' z.1 * (z.2 : Rat) * dim z.1.1 z.1.2).foldr (· + ·) 0

/-- Checks on the input: dimensions add to 9, and Σ D_z dim z = 0 (traceless generators). -/
theorem channels_ok :
    chDim ch33 = 9 ∧ chDim ch33bar = 9 ∧
    chTrace (1,0) (1,0) ch33 = 0 ∧ chTrace (1,0) (0,1) ch33bar = 0 := by decide +kernel

theorem q_33 : qf (1,0) (1,0) ch33 = 4/9 := by decide +kernel
theorem q_33bar : qf (1,0) (0,1) ch33bar = 8/27 := by decide +kernel
theorem q_average :
    (qf (1,0) (1,0) ch33 + qf (1,0) (0,1) ch33bar) / 2 = 10/27 := by decide +kernel
theorem split_10_27 : (10/27 : Rat) = (5/18) * (3/16) * (4/3) * (16/3) := by decide +kernel
theorem second_order_source : (4 * (172/3) + 12*24 + 72*30 : Rat) = 8032/3 := by decide +kernel

/-! ## Part B. Labels, for every irrep -/

/-- Three times the Casimir, as a natural number. -/
def c3 (p q : Nat) : Nat := p*p + q*q + p*q + 3*(p+q)

theorem cas_eq (p q : Nat) : cas p q = (c3 p q : Rat) / 3 := by
  simp only [cas, c3, Rat.natCast_add, Rat.natCast_mul]
  grind

theorem c3_ge_4k (p q : Nat) : 4*(p+q) ≤ c3 p q := by
  have hp : p ≤ p*p := Nat.le_mul_self p
  have hq : q ≤ q*q := Nat.le_mul_self q
  unfold c3; omega

theorem c3_ge_9 (p q : Nat) (h0 : ¬(p = 0 ∧ q = 0))
    (h1 : ¬(p = 1 ∧ q = 0)) (h2 : ¬(p = 0 ∧ q = 1)) : 9 ≤ c3 p q := by
  have hp : p ≤ p*p := Nat.le_mul_self p
  have hq : q ≤ q*q := Nat.le_mul_self q
  unfold c3
  by_cases hk : 3 ≤ p+q
  · omega
  · have : (p = 1 ∧ q = 1) ∨ (p = 2 ∧ q = 0) ∨ (p = 0 ∧ q = 2) := by omega
    rcases this with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

theorem sq_ge (x y : Nat) : 4*(x*y) ≤ (x+y)*(x+y) := by
  have h : (0:Int) ≤ ((x:Int)-y)*((x:Int)-y) := by
    rcases Int.le_total 0 ((x:Int)-y) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have e : ((x:Int)-y)*((x:Int)-y) = x*x - 2*(x*y) + y*y := by grind
  have g : (((x+y)*(x+y) : Nat) : Int) = x*x + 2*(x*y) + y*y := by grind
  have g2 : ((4*(x*y) : Nat) : Int) = 4*(x*y) := by grind
  omega

/-- AM-GM tail: (c' + 12k')^2 ≥ 48 k' c'. -/
theorem tail (c k : Nat) : 48*(k*c) ≤ (c + 12*k)*(c + 12*k) := by
  have h := sq_ge c (12*k)
  have e : 4*(c*(12*k)) = 48*(k*c) := by grind
  omega

/-- Label inequality, squared and cleared of denominators, for ALL pairs of nontrivial
irreps except (fundamental, fundamental). -/
theorem label_int (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0))
    (hnf : ¬(p + q = 1 ∧ p' + q' = 1)) :
    10368 * c3 p' q' ≤
      25 * (c3 p q * ((c3 p' q' + 12*(p'+q')) * (c3 p' q' + 12*(p'+q')))) := by
  have ht := tail (c3 p' q') (p'+q')
  have h4 := c3_ge_4k p q
  by_cases hf : p + q = 1
  · by_cases hk : 3 ≤ p'+q'
    · have h1 : 3 * c3 p' q' ≤ (p'+q') * c3 p' q' := Nat.mul_le_mul_right _ hk
      have h2 := Nat.mul_le_mul_right
        ((c3 p' q' + 12*(p'+q')) * (c3 p' q' + 12*(p'+q'))) (show 4 ≤ c3 p q by omega)
      omega
    · have hc : c3 p q = 4 := by
        have : (p = 1 ∧ q = 0) ∨ (p = 0 ∧ q = 1) := by omega
        rcases this with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide
      have : (p' = 1 ∧ q' = 1) ∨ (p' = 2 ∧ q' = 0) ∨ (p' = 0 ∧ q' = 2) := by omega
      rw [hc]
      rcases this with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide
  · have h9 : 9 ≤ c3 p q := c3_ge_9 p q h (by omega) (by omega)
    have h1 : 1 * c3 p' q' ≤ (p'+q') * c3 p' q' := Nat.mul_le_mul_right _ (by omega)
    have h2 := Nat.mul_le_mul_right
      ((c3 p' q' + 12*(p'+q')) * (c3 p' q' + 12*(p'+q'))) h9
    omega

/-- The same in the units of THEOREM.md step 4: the square of
√(C C'/8) ≤ (5/18)(√3/2)C (√3/8)(C'+4k'), note (√3/2)(√3/8) = 3/16. -/
theorem label_sq (p q p' q' : Nat) (h : ¬(p = 0 ∧ q = 0)) (h' : ¬(p' = 0 ∧ q' = 0))
    (hnf : ¬(p + q = 1 ∧ p' + q' = 1)) :
    cas p q * cas p' q' / 8 ≤
      ((5/18) * (3/16) * cas p q * (cas p' q' + 4*((p'+q' : Nat) : Rat))) *
      ((5/18) * (3/16) * cas p q * (cas p' q' + 4*((p'+q' : Nat) : Rat))) := by
  have h0 := label_int p q p' q' h h' hnf
  have h1 := Nat.mul_le_mul_left (c3 p q) h0
  have h2 : ((c3 p q * (10368 * c3 p' q') : Nat) : Rat) ≤
    ((c3 p q * (25 * (c3 p q * ((c3 p' q' + 12*(p'+q')) * (c3 p' q' + 12*(p'+q'))))) : Nat) : Rat) :=
      Rat.natCast_le_natCast.mpr h1
  rw [cas_eq, cas_eq]
  generalize c3 p q = x at *
  generalize c3 p' q' = y at *
  generalize p' + q' = z at *
  simp only [Rat.natCast_add, Rat.natCast_mul] at h2
  grind

/-- Both fundamental: the exact average meets the bound with equality. -/
theorem label_fund :
    (qf (1,0) (1,0) ch33 + qf (1,0) (0,1) ch33bar) / 2
      = (5/18) * (3/16) * cas 1 0 * (cas 1 0 + 4*1) := by decide +kernel

/-- The exclusion of (fundamental, fundamental) is needed: the squared form fails there. -/
theorem label_fund_needs_exact :
    ¬ (10368 * c3 1 0 ≤ 25 * (c3 1 0 * ((c3 1 0 + 12*1) * (c3 1 0 + 12*1)))) := by decide

/-! ## Part C. Counting flux on a finite graph -/

/-- Sum of f over a list. -/
def S {α : Type _} : List α → (α → Nat) → Nat
  | [], _ => 0
  | a :: l, f => f a + S l f

section sums
variable {α β : Type _}

theorem S_le (l : List α) (f g : α → Nat) (h : ∀ a ∈ l, f a ≤ g a) : S l f ≤ S l g := by
  induction l with
  | nil => exact Nat.le_refl _
  | cons a l ih =>
    have h1 := h a List.mem_cons_self
    have h2 := ih fun b hb => h b (List.mem_cons_of_mem _ hb)
    simp only [S]; omega

theorem S_add (l : List α) (f g : α → Nat) : S l (fun a => f a + g a) = S l f + S l g := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [S, ih]; omega

theorem S_mul (l : List α) (c : Nat) (f : α → Nat) : S l (fun a => c * f a) = c * S l f := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [S, ih, Nat.mul_add]

theorem S_zero (l : List α) (f : α → Nat) (h : ∀ a ∈ l, f a = 0) : S l f = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [S, h a List.mem_cons_self, ih fun b hb => h b (List.mem_cons_of_mem _ hb)]

theorem S_one (l : List α) : S l (fun _ => 1) = l.length := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [S, ih, List.length_cons]; omega

theorem S_mem (l : List α) (f : α → Nat) (a : α) (h : a ∈ l) : f a ≤ S l f := by
  induction l with
  | nil => cases h
  | cons b l ih =>
    simp only [S]
    rcases List.mem_cons.mp h with rfl | h
    · omega
    · have := ih h; omega

theorem S_swap (l : List α) (m : List β) (f : α → β → Nat) :
    S l (fun a => S m (f a)) = S m (fun b => S l (fun a => f a b)) := by
  induction l with
  | nil => exact (S_zero m _ fun _ _ => rfl).symm
  | cons a l ih => simp only [S, ih, S_add]

/-- A function living on one point of a duplicate-free list sums to at most its bound. -/
theorem S_single (l : List α) (hn : l.Nodup) (f : α → Nat) (x : α) (M : Nat)
    (h0 : ∀ a ∈ l, a ≠ x → f a = 0) (hM : f x ≤ M) : S l f ≤ M := by
  induction l with
  | nil => exact Nat.zero_le _
  | cons a l ih =>
    obtain ⟨ha, hl⟩ := List.nodup_cons.mp hn
    simp only [S]
    by_cases hax : a = x
    · subst hax
      have := S_zero l f fun b hb =>
        h0 b (List.mem_cons_of_mem _ hb) (fun e => ha (e ▸ hb))
      omega
    · have h1 := h0 a List.mem_cons_self hax
      have h2 := ih hl fun b hb => h0 b (List.mem_cons_of_mem _ hb)
      omega
end sums

section flux
variable {V : Type _} [DecidableEq V]

/-- A finite simple bipartite graph: a duplicate-free list of edges, each written
(black end, white end). -/
structure Bip (col : V → Bool) (E : List (V × V)) : Prop where
  nodup : E.Nodup
  black : ∀ e ∈ E, col e.1 = true
  white : ∀ e ∈ E, col e.2 = false

/-- The vertex inequality: at either end x of an edge e, k(e) is at most the sum of k
over the OTHER edges at x. (In the paper: an invariant exists at x.) -/
def VertexIneq (E : List (V × V)) (k : V × V → Nat) : Prop :=
  ∀ e ∈ E, ∀ x, (x = e.1 ∨ x = e.2) →
    k e ≤ S E (fun e' => if e' ≠ e ∧ (e'.1 = x ∨ e'.2 = x) then k e' else 0)

/-- The other edges together carry at least 3 k(e). -/
theorem flux_others (col : V → Bool) (E : List (V × V)) (k : V × V → Nat)
    (G : Bip col E) (hv : VertexIneq E k) (e : V × V) (he : e ∈ E) :
    3 * k e ≤ S E (fun e' => if e' ≠ e then k e' else 0) := by
  obtain ⟨u, v⟩ := e
  have hu : col u = true := G.black _ he
  have hw : col v = false := G.white _ he
  -- S1: other edges at u
  have h1 : k (u,v) ≤ S E (fun e' => if e'.1 = u ∧ e'.2 ≠ v then k e' else 0) := by
    refine Nat.le_trans (hv _ he u (Or.inl rfl)) (S_le _ _ _ ?_)
    intro e' he'
    have := G.white _ he'
    obtain ⟨a, b⟩ := e'
    grind
  -- S2: other edges at v
  have h2 : k (u,v) ≤ S E (fun e' => if e'.1 ≠ u ∧ e'.2 = v then k e' else 0) := by
    refine Nat.le_trans (hv _ he v (Or.inr rfl)) (S_le _ _ _ ?_)
    intro e' he'
    have := G.black _ he'
    obtain ⟨a, b⟩ := e'
    grind
  -- S3: edges touching neither u nor v carry at least as much as S1
  have h3 : S E (fun e' => if e'.1 = u ∧ e'.2 ≠ v then k e' else 0) ≤
      S E (fun e' => if e'.1 ≠ u ∧ e'.2 ≠ v then k e' else 0) := by
    have s1 : S E (fun e' => if e'.1 = u ∧ e'.2 ≠ v then k e' else 0) ≤
        S E (fun a => S E (fun b =>
          if a.1 = u ∧ a.2 ≠ v ∧ b.2 = a.2 ∧ b ≠ a then k b else 0)) := by
      apply S_le
      intro a ha
      by_cases hc : a.1 = u ∧ a.2 ≠ v
      · rw [if_pos hc]
        refine Nat.le_trans (hv a ha a.2 (Or.inr rfl)) (S_le _ _ _ ?_)
        intro b hb
        have := G.black _ hb
        have := G.white _ ha
        grind
      · rw [if_neg hc]; exact Nat.zero_le _
    refine Nat.le_trans s1 ?_
    rw [S_swap]
    apply S_le
    intro b _
    by_cases hc : b.1 ≠ u ∧ b.2 ≠ v
    · rw [if_pos hc]
      refine S_single E G.nodup _ (u, b.2) _ ?_ ?_
      · intro a _ hax
        obtain ⟨a1, a2⟩ := a
        grind
      · grind
    · rw [if_neg hc]
      refine Nat.le_of_eq (S_zero _ _ ?_)
      intro a _
      obtain ⟨a1, a2⟩ := a
      obtain ⟨b1, b2⟩ := b
      grind
  have h4 : S E (fun e' => ((if e'.1 = u ∧ e'.2 ≠ v then k e' else 0) +
      (if e'.1 ≠ u ∧ e'.2 = v then k e' else 0)) +
      (if e'.1 ≠ u ∧ e'.2 ≠ v then k e' else 0)) ≤
      S E (fun e' => if e' ≠ (u,v) then k e' else 0) := by
    apply S_le
    intro a _
    obtain ⟨a1, a2⟩ := a
    grind
  rw [S_add, S_add] at h4
  omega

/-- Lemma 4, combinatorial form: the whole graph carries at least 4 k(e). -/
theorem flux_count (col : V → Bool) (E : List (V × V)) (k : V × V → Nat)
    (G : Bip col E) (hv : VertexIneq E k) (e : V × V) (he : e ∈ E) :
    4 * k e ≤ S E k := by
  have h1 := flux_others col E k G hv e he
  have h2 := S_mem E (fun e' => if e' = e then k e' else 0) e he
  have h3 : S E (fun e' => (if e' = e then k e' else 0) + (if e' ≠ e then k e' else 0)) ≤ S E k := by
    apply S_le; intro a _; by_cases h : a = e <;> simp [h]
  rw [S_add] at h3
  simp only [if_true] at h2
  omega

/-- Casimir form, in thirds: 3C(X) ≥ 3C(r) + 12 k(r), that is C(X) ≥ C(r) + 4k(r). -/
theorem casimir_cost (col : V → Bool) (E : List (V × V)) (p q : V × V → Nat)
    (G : Bip col E) (hv : VertexIneq E (fun e => p e + q e)) (e : V × V) (he : e ∈ E) :
    c3 (p e) (q e) + 12 * (p e + q e) ≤ S E (fun e' => c3 (p e') (q e')) := by
  have h1 := flux_others col E _ G hv e he
  have h2 := S_mem E (fun e' => if e' = e then c3 (p e') (q e') else 0) e he
  have h3 : S E (fun e' => (if e' = e then c3 (p e') (q e') else 0) +
      4 * (if e' ≠ e then p e' + q e' else 0)) ≤ S E (fun e' => c3 (p e') (q e')) := by
    apply S_le; intro a _
    have := c3_ge_4k (p a) (q a)
    by_cases h : a = e
    · simp [h]
    · simp only [h, if_false, ne_eq, not_false_eq_true, if_true]; omega
  rw [S_add, S_mul] at h3
  simp only [if_true] at h2
  omega

/-- 3C(X) ≥ 16, that is C(X) ≥ 16/3, as soon as one edge is nontrivial. -/
theorem casimir_floor (col : V → Bool) (E : List (V × V)) (p q : V × V → Nat)
    (G : Bip col E) (hv : VertexIneq E (fun e => p e + q e)) (e : V × V) (he : e ∈ E)
    (hne : 1 ≤ p e + q e) : 16 ≤ S E (fun e' => c3 (p e') (q e')) := by
  have h1 := casimir_cost col E p q G hv e he
  have h2 := c3_ge_4k (p e) (q e)
  omega

/-- The edge e joins the two sides of the cut {d ≤ n}. -/
def Cross (d : V → Nat) (n : Nat) (e : V × V) : Prop :=
  (d e.1 ≤ n ∧ n < d e.2) ∨ (d e.2 ≤ n ∧ n < d e.1)
instance (d : V → Nat) (n : Nat) (e : V × V) : Decidable (Cross d n e) := by
  unfold Cross; infer_instance

omit [DecidableEq V] in
/-- Cut version. d is any height that changes by at most 1 along an edge (for example the
distance to the first charge). If each of the D cuts carries at least 1, the total is ≥ D.
The cuts are disjoint because of `hd`. No colouring is needed. -/
theorem cut_count (E : List (V × V)) (k : V × V → Nat) (d : V → Nat) (D : Nat)
    (hd : ∀ e ∈ E, d e.1 ≤ d e.2 + 1 ∧ d e.2 ≤ d e.1 + 1)
    (hc : ∀ n, n < D → 1 ≤ S E (fun e => if Cross d n e then k e else 0)) :
    D ≤ S E k := by
  have h1 : S (List.range D) (fun _ => 1) ≤
      S (List.range D) (fun n => S E (fun e => if Cross d n e then k e else 0)) :=
    S_le _ _ _ fun n hn => hc n (List.mem_range.mp hn)
  rw [S_one, List.length_range, S_swap] at h1
  refine Nat.le_trans h1 (S_le _ _ _ ?_)
  intro e he
  have hde := hd e he
  refine S_single _ List.nodup_range _ (min (d e.1) (d e.2)) _ ?_ ?_
  · intro n _ hn
    have : ¬ Cross d n e := by unfold Cross; omega
    exact if_neg this
  · split <;> omega
end flux

/-! ### Why each cut carries flux: Gauss's law mod 3 (triality) -/

/-- Integer sum over a list. -/
def Z {α : Type _} : List α → (α → Int) → Int
  | [], _ => 0
  | a :: l, f => f a + Z l f

section isums
variable {α β : Type _}
theorem Z_congr (l : List α) (f g : α → Int) (h : ∀ a ∈ l, f a = g a) : Z l f = Z l g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [Z, h a List.mem_cons_self, ih fun b hb => h b (List.mem_cons_of_mem _ hb)]
theorem Z_zero (l : List α) (f : α → Int) (h : ∀ a ∈ l, f a = 0) : Z l f = 0 := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    simp only [Z, h a List.mem_cons_self, ih fun b hb => h b (List.mem_cons_of_mem _ hb)]
    rfl
theorem Z_add (l : List α) (f g : α → Int) : Z l (fun a => f a + g a) = Z l f + Z l g := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [Z, ih]; omega
theorem Z_sub (l : List α) (f g : α → Int) : Z l (fun a => f a - g a) = Z l f - Z l g := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [Z, ih]; omega
theorem Z_swap (l : List α) (m : List β) (f : α → β → Int) :
    Z l (fun a => Z m (f a)) = Z m (fun b => Z l (fun a => f a b)) := by
  induction l with
  | nil => exact (Z_zero m _ fun _ _ => rfl).symm
  | cons a l ih => simp only [Z, ih, Z_add]
theorem Z_single (l : List α) (hn : l.Nodup) (f : α → Int) (x : α) (hx : x ∈ l)
    (h0 : ∀ a ∈ l, a ≠ x → f a = 0) : Z l f = f x := by
  induction l with
  | nil => cases hx
  | cons a l ih =>
    obtain ⟨ha, hl⟩ := List.nodup_cons.mp hn
    simp only [Z]
    by_cases hax : a = x
    · subst hax
      have := Z_zero l f fun b hb => h0 b (List.mem_cons_of_mem _ hb) (fun e => ha (e ▸ hb))
      omega
    · have h1 := h0 a List.mem_cons_self hax
      have hxl : x ∈ l := (List.mem_cons.mp hx).resolve_left (fun e => hax e.symm)
      have h2 := ih hl hxl fun b hb => h0 b (List.mem_cons_of_mem _ hb)
      omega
theorem Z_mod3 (l : List α) (f g : α → Int) (h : ∀ a ∈ l, ∃ m, f a = g a + 3*m) :
    ∃ m, Z l f = Z l g + 3*m := by
  induction l with
  | nil => exact ⟨0, rfl⟩
  | cons a l ih =>
    obtain ⟨m1, h1⟩ := h a List.mem_cons_self
    obtain ⟨m2, h2⟩ := ih fun b hb => h b (List.mem_cons_of_mem _ hb)
    exact ⟨m1 + m2, by simp only [Z, h1, h2]; omega⟩
end isums

section confine
variable {V : Type _} [DecidableEq V]

/-- Triality conservation at every vertex: (out) - (in) ≡ charge (mod 3),
with t(e) = p(e) - q(e) running from e.1 to e.2. -/
def Gauss (L : List V) (E : List (V × V)) (p q : V × V → Nat) (ch : V → Int) : Prop :=
  ∀ x ∈ L, ∃ m : Int, Z E (fun e =>
    (if e.1 = x then (p e : Int) - q e else 0) - (if e.2 = x then (p e : Int) - q e else 0))
      = ch x + 3*m

/-- If the charges sit at x0 and y0 only, and the charge at x0 is not 0 mod 3,
every cut {d ≤ n} with x0 inside and y0 outside carries at least 1. -/
theorem cut_carries (L : List V) (hL : L.Nodup) (E : List (V × V))
    (hE : ∀ e ∈ E, e.1 ∈ L ∧ e.2 ∈ L) (p q : V × V → Nat) (ch : V → Int)
    (hg : Gauss L E p q ch) (x0 y0 : V) (hx0 : x0 ∈ L)
    (hch : ∀ x ∈ L, x ≠ x0 → x ≠ y0 → ch x = 0) (htri : ch x0 % 3 ≠ 0)
    (d : V → Nat) (n : Nat) (hin : d x0 ≤ n) (hout : n < d y0) :
    1 ≤ S E (fun e => if Cross d n e then p e + q e else 0) := by
  refine Nat.pos_of_ne_zero fun hz => ?_
  have hflat : ∀ e ∈ E, Cross d n e → p e = 0 ∧ q e = 0 := by
    intro e he hcr
    have := S_mem E (fun e => if Cross d n e then p e + q e else 0) e he
    simp only [if_pos hcr] at this
    omega
  obtain ⟨m, hm⟩ := Z_mod3 L
    (fun x => if d x ≤ n then Z E (fun e =>
      (if e.1 = x then (p e : Int) - q e else 0) -
      (if e.2 = x then (p e : Int) - q e else 0)) else 0)
    (fun x => if d x ≤ n then ch x else 0) (by
      intro x hx
      obtain ⟨m, hm⟩ := hg x hx
      by_cases h : d x ≤ n
      · exact ⟨m, by simp only [if_pos h, hm]⟩
      · exact ⟨0, by simp only [if_neg h]; rfl⟩)
  have hR : Z L (fun x => if d x ≤ n then ch x else 0) = ch x0 := by
    rw [Z_single L hL _ x0 hx0]
    · exact if_pos hin
    · intro x hx hne
      by_cases h : d x ≤ n
      · have hy : x ≠ y0 := by intro e; subst e; omega
        simp only [if_pos h, hch x hx hne hy]
      · exact if_neg h
  have hLz : Z L (fun x => if d x ≤ n then Z E (fun e =>
      (if e.1 = x then (p e : Int) - q e else 0) -
      (if e.2 = x then (p e : Int) - q e else 0)) else 0) = 0 := by
    have e1 : Z L (fun x => if d x ≤ n then Z E (fun e =>
        (if e.1 = x then (p e : Int) - q e else 0) -
        (if e.2 = x then (p e : Int) - q e else 0)) else 0) =
        Z L (fun x => Z E (fun e =>
          (if d x ≤ n ∧ e.1 = x then (p e : Int) - q e else 0) -
          (if d x ≤ n ∧ e.2 = x then (p e : Int) - q e else 0))) := by
      apply Z_congr
      intro x _
      by_cases h : d x ≤ n
      · simp only [h, if_true, true_and]
      · simp only [h, if_false, false_and]
        exact (Z_zero E _ fun _ _ => rfl).symm
    rw [e1, Z_swap]
    apply Z_zero
    intro e he
    have h12 := hE e he
    rw [Z_sub]
    rw [Z_single L hL (fun x => if d x ≤ n ∧ e.1 = x then (p e : Int) - q e else 0) e.1 h12.1
      (fun a _ ha => if_neg fun h => ha h.2.symm)]
    rw [Z_single L hL (fun x => if d x ≤ n ∧ e.2 = x then (p e : Int) - q e else 0) e.2 h12.2
      (fun a _ ha => if_neg fun h => ha h.2.symm)]
    have hf := hflat e he
    unfold Cross at hf
    by_cases ha : d e.1 ≤ n <;> by_cases hb : d e.2 ≤ n <;>
      simp only [ha, hb, true_and, false_and, if_true, if_false] <;> omega
  rw [hR, hLz] at hm
  omega

/-- Static pair at x0, y0 with d(x0)=0, d(y0)=D and d changing by at most 1 along edges:
3C(X) ≥ 4D, that is C(X) ≥ (4/3)·dist. -/
theorem static_pair (L : List V) (hL : L.Nodup) (E : List (V × V))
    (hE : ∀ e ∈ E, e.1 ∈ L ∧ e.2 ∈ L) (p q : V × V → Nat) (ch : V → Int)
    (hg : Gauss L E p q ch) (x0 y0 : V) (hx0 : x0 ∈ L)
    (hch : ∀ x ∈ L, x ≠ x0 → x ≠ y0 → ch x = 0) (htri : ch x0 % 3 ≠ 0)
    (d : V → Nat) (hd0 : d x0 = 0)
    (hd : ∀ e ∈ E, d e.1 ≤ d e.2 + 1 ∧ d e.2 ≤ d e.1 + 1) :
    4 * d y0 ≤ S E (fun e => c3 (p e) (q e)) := by
  have h1 := cut_count E (fun e => p e + q e) d (d y0) hd fun n hn =>
    cut_carries L hL E hE p q ch hg x0 y0 hx0 hch htri d n (by omega) hn
  have h2 := S_le E (fun e => 4 * (p e + q e)) _ fun e _ => c3_ge_4k (p e) (q e)
  rw [S_mul] at h2
  omega

/-- `static_pair` is not vacuous and is sharp: charges 1 and -1 at the ends of the path
0 - 1 - 2, one fundamental flux along it, distance 2, and 3C = 8 = 4·2. -/
theorem static_pair_sharp :
    Gauss [0,1,2] [((0:Nat),1),(1,2)] (fun _ => 1) (fun _ => 0)
      (fun x => if x = 0 then 1 else if x = 2 then -1 else 0) ∧
    S [((0:Nat),1),(1,2)] (fun _ => c3 1 0) = 4 * 2 := by
  refine ⟨?_, by decide⟩
  intro x hx
  refine ⟨0, ?_⟩
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
  rcases hx with rfl | rfl | rfl <;> decide
end confine

/-! ### Sharpness and the need for "no double links" -/

/-- One square: vertices 0,2 black, 1,3 white. -/
def sq : List (Nat × Nat) := [(0,1),(0,3),(2,1),(2,3)]
/-- On one square with k = 1 the hypotheses hold and the total is exactly 4 = 4 k(e). -/
theorem flux_sharp : Bip (fun v : Nat => v % 2 == 0) sq ∧ VertexIneq sq (fun _ => 1) ∧
    S sq (fun _ => 1) = 4 := by
  refine ⟨⟨by decide, by decide, by decide⟩, ?_, by decide⟩
  intro e he x hx
  simp only [sq, List.mem_cons, List.not_mem_nil, or_false] at he
  rcases he with rfl | rfl | rfl | rfl <;> rcases hx with rfl | rfl <;> decide

/-! ## Part D. The quadratic step and the last implication, over any ordered field
(so over the reals too; Mathlib's reals are an instance of these classes only via Mathlib) -/

section quad
open Lean.Grind Std
variable {K : Type _} [Field K] [LE K] [LT K] [LawfulOrderLT K] [IsLinearOrder K] [OrderedRing K]

theorem mul_nn {x y : K} (hx : 0 ≤ x) (hy : 0 ≤ y) : 0 ≤ x * y :=
  OrderedRing.mul_nonneg hx hy

/-- x ↦ s + a x² sends [0,n] into itself when a n² - n + s = 0. -/
theorem ball_maps (a s n x : K) (ha : 0 ≤ a) (hs : 0 ≤ s)
    (hroot : a*(n*n) - n + s = 0) (h0 : 0 ≤ x) (hx : x ≤ n) :
    0 ≤ s + a*(x*x) ∧ s + a*(x*x) ≤ n := by
  have h1 : 0 ≤ a*(x*x) := mul_nn ha (mul_nn h0 h0)
  have h2 : 0 ≤ (n - x)*(n + x) := mul_nn (by grind) (by grind)
  have h3 : 0 ≤ a*((n - x)*(n + x)) := mul_nn ha h2
  constructor <;> grind

/-- The step a·N(T-T')·N(T+T') contracts by 2 a n < 1 on that ball. -/
theorem ball_contracts (a n x y t : K) (ha : 0 ≤ a) (hq : 2*a*n < 1)
    (hx : x ≤ n) (hy : y ≤ n) (ht : 0 < t) : a*(t*(x+y)) < t := by
  have h1 : 0 ≤ (a*t)*(2*n - (x+y)) := mul_nn (mul_nn ha (by grind)) (by grind)
  have h2 : 0 < t*(1 - 2*a*n) := OrderedRing.mul_pos ht (by grind)
  grind

/-- Step 7, last line: M ≤ gM/c + bM with M, c > 0 gives g ≥ c(1-b). -/
theorem gap_from_M (M g c b : K) (hM : 0 < M) (hc : 0 < c)
    (h : M ≤ g*M/c + b*M) : c*(1 - b) ≤ g := by
  apply Classical.byContradiction
  intro hn
  have hlt : 0 < c*(1 - b) - g := by grind
  have h1 : 0 < M*(c*(1 - b) - g) := OrderedRing.mul_pos hM hlt
  have h2 : 0 ≤ c*(g*M/c + b*M - M) := mul_nn (by grind) (by grind)
  have hc0 : c ≠ 0 := by grind
  have h3 : c*(g*M/c) = g*M := by grind
  grind
end quad

/-- The Rat instances, as asked. -/
theorem ball_maps_rat (a s n x : Rat) (ha : 0 ≤ a) (hs : 0 ≤ s)
    (hroot : a*(n*n) - n + s = 0) (h0 : 0 ≤ x) (hx : x ≤ n) :
    0 ≤ s + a*(x*x) ∧ s + a*(x*x) ≤ n := ball_maps a s n x ha hs hroot h0 hx
theorem gap_rat (M g b : Rat) (hM : 0 < M) (h : M ≤ g*M/(16/3) + b*M) :
    (16/3)*(1 - b) ≤ g := gap_from_M M g (16/3) b hM (by decide +kernel) h

end FloorCore

#print axioms FloorCore.channels_ok
#print axioms FloorCore.q_33
#print axioms FloorCore.q_33bar
#print axioms FloorCore.q_average
#print axioms FloorCore.split_10_27
#print axioms FloorCore.second_order_source
#print axioms FloorCore.c3_ge_4k
#print axioms FloorCore.c3_ge_9
#print axioms FloorCore.label_int
#print axioms FloorCore.label_sq
#print axioms FloorCore.label_fund
#print axioms FloorCore.label_fund_needs_exact
#print axioms FloorCore.flux_count
#print axioms FloorCore.casimir_cost
#print axioms FloorCore.casimir_floor
#print axioms FloorCore.cut_count
#print axioms FloorCore.cut_carries
#print axioms FloorCore.static_pair
#print axioms FloorCore.static_pair_sharp
#print axioms FloorCore.flux_sharp
#print axioms FloorCore.ball_maps
#print axioms FloorCore.ball_contracts
#print axioms FloorCore.gap_from_M
#print axioms FloorCore.ball_maps_rat
#print axioms FloorCore.gap_rat
