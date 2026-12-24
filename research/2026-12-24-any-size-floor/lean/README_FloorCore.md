# FloorCore: what Lean checks, and what it does not

Lean 4.33.0, core only (no Mathlib). Run `bash check.sh /path/to/lean`; 
`FloorCore.lean` and `controls_floor/Refuted.lean` compile. The four `controls_floor/Control*.lean` files are false on purpose and fail; `Refuted.lean` proves each of those statements false, so they do not fail only because a tactic was weak.
No `sorry`, no `native_decide`, no added axioms. `#print axioms` lists at most `propext`, `Classical.choice`, `Quot.sound`.

## Checked
| Part | Lean names | Content |
|---|---|---|
| A | `q_33`, `q_33bar`, `q_average`, `split_10_27`, `second_order_source` | 4/9, 8/27, 10/27 = (5/18)(3/16)(4/3)(16/3), and 8032/3 |
| B | `c3_ge_4k`, `c3_ge_9`, `label_int`, `label_sq`, `label_fund` | 3C ≥ 4k; 3C ≥ 9 beyond the fundamentals; the squared label inequality for all nontrivial pairs except both fundamental, which is exact equality |
| C | `flux_count`, `casimir_cost`, `casimir_floor` | on any finite simple bipartite graph with the vertex inequality: total ≥ 4k(e), C(X) ≥ C(r) + 4k(r), C(X) ≥ 16/3 |
| C, charges | `cut_count`, `cut_carries`, `static_pair` | triality conservation mod 3 forces every cut to carry flux, so C(X) ≥ (4/3)·d(y) for any height d with d(x) = 0 that changes by at most 1 along edges, such as the distance |
| D | `ball_maps`, `ball_contracts`, `gap_from_M` | over any ordered field: x ↦ s + a x² keeps [0,n]; 2an < 1 gives contraction; M ≤ gM/c + bM gives g ≥ c(1−b) |

`flux_sharp` and `static_pair_sharp` show that 4 and 4/3 cannot be raised and that the hypotheses can be met.
`ball_maps` does not need 2an < 1; only `ball_contracts` does. It also assumes a, s ≥ 0.

## Put in by hand, not derived
- The channels 3⊗3 = 6+3̄ and 3⊗3̄ = 8+1, and the Casimir and dimension formulas. Lean checks only that dimensions add up and Σ D_z dim z = 0.
- The vertex inequality (from invariant tensors and subadditivity of p+q), and triality conservation at a vertex.
- The face counts 4, 12, 72 and the norms 172/3, 24, 30. Lean checks only the arithmetic that joins them.
- That a cubic box is a simple bipartite graph.

## Not formalised
- Peter–Weyl, blocks, trace norms, pinching and partial trace, Schur at a vertex (the mixed links).
- The general bound q ≤ √(C C'/8). `label_sq` bounds the right-hand side of that estimate, not q itself.
- The bilinear bound of step 5.
- The vacuum equation, the fixed point in the space of functions, smoothness, positivity and uniqueness of the vacuum.
- The spectral step from an eigenfunction to M ≤ gM/c + bM.
- The closed forms with square roots, λ < 1/15, λ*, ρ, and the 35β linear term.
- The upper bound (4/3)·dist for the static pair.

So this is a check of the arithmetic and counting inside the proof. It is not a formal proof of the gap theorem.

