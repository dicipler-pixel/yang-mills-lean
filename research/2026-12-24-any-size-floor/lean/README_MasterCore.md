# MasterCore: what Lean checks, and what it does not

Lean 4.33.0, core only (no Mathlib). Run `bash check.sh /path/to/lean`.
`MasterCore.lean` and `controls_master/Refuted.lean` compile. The five `controls_master/Control*.lean` files are false on purpose and fail; `Refuted.lean` proves each statement false (`not1` to `not5`).
No `sorry`, no `native_decide`, no added axioms. `#print axioms` lists at most `propext`, `Classical.choice`, `Quot.sound`.

## Checked
| Part | Lean names | Content |
|---|---|---|
| 1 | `link_fund`, `cas_prod_ge_4`, `link_sq`, `one_link` | SU(3), all nontrivial irreps. Both fundamental or conjugate: CC' = 16/9 and 10/27 = (5/24)CC'. Otherwise CC' ≥ 4 and CC'/8 ≤ ((5/24)CC')² |
| 2 | `unfold`, `unfold_pairs` | Any group G (finite torus or infinite Z^d) acting freely, finite-support sums. Σ_{x mod G} Σ_l F = Σ_{l mod G} Σ_x F for invariant F. For two families: Σ_{pairs mod G} Σ_l u v = Σ_{links at one site} (Σu)(Σv) |
| 2 | `site_step`, `all_finite`, `tree_recursion` | For binary trees with a face on each leaf and weights meeting `Weights`: every θ_k is a finite sum (proved), θ_1 = s, θ_k ≤ b Σ_{i+j=k} θ_iθ_j |
| 3 | `majorant_le`, `majorant`, `tree_series` | any ordered field: Σ_{k≤n} θ_k l^k ≤ t for every n, if t ≥ 0 and t = sl + bt² (either root; t ≥ sl + bt² is enough) |
| 4 | `gap_step`, `r_sq`, `gap_sq`, `gap_su3` | M ≤ gM/c + 2bθM with θ ≤ t gives g ≥ c(1−2bt); (1−2bt)² = 1−4bsl; SU(3), d = 3: 1−(15/2)l; (g/c)² ≥ 1−(15/2)l **if 2bt ≤ 1** |
| 5 | `four_b_s`, `lamc_inv`, `r_sq_lamc`, `s_parts`, `label_to_b`, `constants` | rational N ≥ 2, d ≥ 2: 4bs = 2(d−1)N(N+2)/(N²−1) = 1/λ_c; s = m·C_F·N²/(4C_F); b = 4K; values 5/24, 9, 15/2, 2/15, and for SU(2) 2/3, 3/32 |
| all | `master_su3` | parts 2, 3, 4 joined for Z³ with b = 5/24, s = 9 |

`zdLinks_ok`: Z^d has exactly d links per site in this encoding. `toy_ok`: the hypotheses `Weights` can be met on Z^d. The toy is diagonal (each tree uses one face), not the gauge theory.

## A condition that is needed
(g/c)² ≥ 1−7.5l needs 2bt ≤ 1, that is, t is the smaller root. With l = 0 and the larger root t = 24/5 the claim fails at g = 0 (`not4`). THEOREM.md step 5 takes the smaller root.

## The controls
1: two fundamentals put into the squared bound (2/9 > (10/27)²). 2: unfolding without invariance. 3: t only below the root. 4: the condition above dropped. 5: d−1 faces per link in place of 2(d−1).

## Put in by hand (hypotheses, not derived)
- The colour factor is 10/27 for two fundamentals (computed from channels in `C4_lean/FloorCore.lean`) and at most √(CC'/8) otherwise.
- For general N: q̄ ≤ K·C·(C'+3μ) and μ ≤ C'. Part 1 is SU(3) only.
- The structure `Weights`. In the paper w(t,l) = Σ_{X∋l} C_l(X)‖(G_t)_X‖. The fields say: w ≥ 0; translation invariant; some relabelling of the faces carries any link to any other; a face touches finitely many links; the faces at a link have total weight s; and Σ_l w(node(p,q),l) ≤ b Σ_l w(p,l)w(q,l).
  **The last field carries the analysis** (trace norms, C⁻¹, Casimir sums, one-link inequality). It is assumed, not proved. It is not proved that the gauge weights form a `Weights`.
- M ≤ gM/c + 2bθM and c > 0, M > 0.

## Not formalised
- Peter–Weyl, blocks, trace norms, the operators C, ∇, P, and the box independence of the G_t (step 2).
- Passing from the partial sums ≤ t to the infinite series, the vacuum equation, smoothness, positivity and uniqueness of the vacuum. `gap_step` takes any number θ ≤ t.
- Existence of t. It is given as a root, so √(1−λ/λ_c) and the condition λ ≤ λ_c appear only through t.
- Charge sectors, c = 16/3 or 4C_F, C_k L, the ceiling (trial state), and the U(1) case.

So this checks the counting and arithmetic of the proof, and the step "nothing is counted twice" in full. It is not a formal proof of the gap theorem.
