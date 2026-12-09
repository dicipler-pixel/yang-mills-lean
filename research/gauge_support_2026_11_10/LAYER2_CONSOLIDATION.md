# Layer 2 consolidation — the gauge support rule, as it now stands

*Assembled 2026-11-11 from two agent swarms (`smwbpt369`, `smwbqt4sl`) and checked against the
merged PR train. Status: **no unproved algebraic step remains, and both bricks are now
formalized.** While this note was being written, Grey's `GaugeSupportReshuffle` (#29) and
`GaugeSupportRegroup` (#27) landed the regrouping and the factorwise factorization in Lean, by
the same arguments §2 gives on paper. §10 records what that leaves. This note is a commentary on
`SPATIAL_BASES.md`, `LIMITATIONS.md` and the `TailFloor.lean` header, not a replacement for them.*

> **Note added after the first draft.** The first version of §10 said the two bricks were unproved
> in Lean. That was true of the PR train the swarms were given (through `3422e89`) and false of
> `main` by the time this was committed. The paper-level analysis below is unchanged and still
> worth having — it gives the arguments in a form a referee can read, and it corrects two
> statements that were wrong — but the formalization status has moved and is now reported
> accurately in §1 and §10.

---

## 1. Already kernel-checked — cite, do not re-derive

| fact | Lean name | file |
|---|---|---|
| no invariant vector in a nontrivial irreducible | `GaugeSupport.no_invariant_single` | `GaugeSupport.lean` |
| degree-one vertex has no invariant (general form) | `GaugeSupportFDRep.gauge_no_dangling` | `GaugeSupportFDRep.lean` |
| two-valent vertex: opposite arrows ⇒ same irrep, same arrows ⇒ dual | `GaugeSupportLattice.vertex_two_valent` | `GaugeSupportLattice.lean` |
| `dim (Vᘁ ⊗ W)^G = 1` iff `V ≅ W`, over an algebraically closed field | `GaugeSupportFDRep.gauge_pair_finrank` | `GaugeSupportFDRep.lean` |
| support rule at every vertex, given per-vertex nonzero invariants | `GaugeSupportLattice.lattice_support_rule` | `GaugeSupportLattice.lean` |
| dual of a simple `FDRep` is simple | `DualSimple.dual_simple` | `DualSimple.lean` |
| ≤ 6 links, no degree-1 vertex, bipartite, ≤ 2 common neighbours ⇒ single 4- or 6-cycle | `StructuralSupport.small_support_is_cycle` | `SmallSupportCycle.lean` |
| edge-to-vertex reshuffle `⊗_e(V_e ⊗ V_e*) ≅ ⊗_v W_v`, gauge-equivariant | `GaugeSupportReshuffle.reshuffle`, `reshuffle_equivariant` | `GaugeSupportReshuffle.lean` |
| nonzero gauge-invariant vector forces a nonzero invariant at every vertex | `GaugeSupportRegroup.vertex_invariant_ne_bot_of_gauge_invariant` | `GaugeSupportRegroup.lean` |
| the per-vertex rule with its nonvanishing hypothesis discharged | `GaugeSupportRegroup.gauge_support_rule_regrouped` (`_SU3`) | `GaugeSupportRegroup.lean` |
| small gauge supports on the declared hosts land in `SmallSupportsAreCycles` | `NtListSupport`, `GraphInstances`, `PermCube` | those files |

Note the namespace: the graph lemma is `StructuralSupport.small_support_is_cycle`; there is no
declaration under a `SmallSupportCycle` namespace. `small_support_is_cycle` is a general statement
about graphs, not a check of the five declared graphs; the `decide +kernel` checks in
`TailFloor.lean` and `TailFloorDoubleCube.lean` are the instance checks.

---

## 2. The decomposition of Layer 2

Layer 2 is three statements, not one.

**Claim B — regrouping (bookkeeping).** With `H = {eL, eR : e ∈ E}` the half-edge copies,
`eL ↦ V_e` at the source, `eR ↦ V_e*` at the target, and `p(eL) = s(e)`, `p(eR) = t(e)`,

  T := ⊗_{e ∈ E} (V_e ⊗ V_e*) ≅ ⊗_{h ∈ H} X_h ≅ ⊗_{v ∈ V} (⊗_{h : p(h)=v} X_h) = ⊗_v W_v

as `K^V`-representations. The middle step is iterated associativity; the last is the permutation of
tensor factors along the bijection `H ≅ ⊔_v {h : p(h) = v}`, built from the associator and the
braiding. Both are `K^V`-equivariant: if `X` carries a `K₁`-action and `Y` a `K₂`-action with
`K₁ × K₂` acting factorwise, `β : X ⊗ Y → Y ⊗ X` is `K₁ × K₂`-equivariant because it swaps the two
factors and each group element moves only its own; when both factors sit at one vertex (a loop) it is
the diagonal single-`K` action, where `β` is equivariant as well.

`W_v` here is exactly `GaugeSupportLattice.vertexRep (incident Γ π v)`: `incident` is the outgoing
block followed by the incoming block, and `HalfEdge.factor` is `rep` when out and `repᘁ` when in, so
the fibre of `p` over `v` and the list `incident` index the same multiset in the same order. An empty
fibre (an isolated vertex) gives `W_v = 𝟙 = k`, which is nonzero and never obstructs.

**Claim A — factorwise invariants (a theorem, not an assumption).** For finite `V` and a factorwise
action of `K^V` on `⊗_v W_v`,

  (⊗_v W_v)^{K^V} = ⊗_v W_v^K.

Proof: for `R` a free trivial `G`-module, expand `t = Σ_j w_j ⊗ e_j` in a basis `e_j` of `R`. The
action is `g·t = Σ_j (g·w_j) ⊗ e_j`, so by uniqueness of coefficients `t` is invariant iff every
`w_j` is. Then `(W₁ ⊗ W₂)^{G₁×G₂} = W₁^{G₁} ⊗ W₂^{G₂}` by intersecting the two partial invariant
spaces, and induction over `V` finishes. Over a field freeness is automatic; there is no averaging,
no compactness, no characteristic hypothesis and **no complete reducibility**.

`GAUGE_SUPPORT_RULE.md` justifies the same line with "(use complete reducibility of each `W_v`)";
that reason should be struck. What makes it true is that the action is *factorwise*.

*The factorwise hypothesis is sharp.* For the diagonal action the statement is false, and not for
want of semisimplicity: `K = ℤ/2`, `V = W` the sign representation over `ℂ`, gives `V^K = W^K = 0`
while `V ⊗ W` is the trivial line, so `(V ⊗ W)^K` is one-dimensional.

**Bridge.** `T^{K^V} ≠ 0 ⇒ W_v^K ≠ 0` for every `v ∈ V`, because a tensor product of vector spaces
over a field is zero iff some factor is zero. This is a statement about *spaces*, not about the
components of a particular vector: a gauge-invariant `ψ` need not be a pure tensor, and it does not
have to be, since the argument uses only `ψ ∈ T^{K^V}` and the value of that space. Superpositions of
labellings therefore raise no separate issue.

**Consequence.** Assemble: `W_v^K ≠ 0` at every vertex, then `lattice_support_rule` (with
`dual_simple` discharging `Simple (π_e)ᘁ`) gives rule (a) at every vertex and rule (b) at every
two-valent vertex. This is the whole of Layer 2's algebraic content.

**Both bricks are in Lean on `main`.** `GaugeSupportReshuffle.reshuffle` is Claim B as an explicit
`≃ₗ` — three steps (`pairEquiv`, `regroupEquiv`, `vertexEquiv`), surjectivity on pure tensors plus
`finrank_piTensorProduct` for bijectivity, with `reshuffle_equivariant` giving that it intertwines
the link action with the vertex action. `GaugeSupportRegroup` is Claim A in the direction the rule
needs — `vertex_invariant_ne_bot_of_gauge_invariant` is proved by exactly the coordinates-in-a-basis
argument above, and its header says "no complete reducibility" — plus
`support_vertex_invariant` and `gauge_support_rule_regrouped`, which is Layer 2 with the per-vertex
hypothesis discharged, Peter–Weyl entering only as the named structure `PeterWeylSU3` /
`PeterWeylLattice`. The paper argument below therefore stands as a referee-readable companion, not
as a substitute for checking the Lean.

---

## 3. The vertex condition is triality, not a case table

At a vertex with `a` incident links contributing `3` and `b` contributing `3̄`, the centre
`ℤ/3 ⊂ SU(3)` acts by `ω^a` on `3^{⊗a}` and by `ω^{-b}` on `(3*)^{⊗b}`, so a nonzero invariant
requires

  a − b ≡ 0 (mod 3),

and this is sufficient for the cases that occur. For vertex degrees ≤ 4, which covers every graph
here (the double cube is the only one with a degree-4 vertex), the possibilities are:

| degree | splits with an invariant |
|---|---|
| 2 | (1,1) — the pairing |
| 3 | (3,0), (0,3) — the ε line and its conjugate |
| 4 | (2,2) — the pairing of pairs |

`(4,0)` and `(0,4)` are **excluded**: their triality is 4 ≡ 1, so `(3^⊗4)^G = 0` because the centre
acts by `ω`. Recorded because an earlier note of mine allowed them — the recollection "6 ⊗ 6 contains
a singlet" is false. `6 ⊗ 6 = (4,0) ⊕ (2,1) ⊕ (0,2)` with dimensions 15 + 15 + 6 = 36, and every
summand has triality 1. State the rule in the triality form; it gives all degrees at once and shows
why the ε line is the degree-3 case.

---

## 4. The sharp graph hypothesis

Let `SSC(G)` be: every edge support with at most six links and no vertex of degree one is a single
4- or 6-cycle. That is `SmallSupportsAreCycles` in `TailFloor.lean`. `SSC` is **necessary as well as
sufficient** for the restricted-window statement and the `28/3` floor. Simplicity and girth ≥ 4 are
strictly weaker:

| witness | why it separates |
|---|---|
| `K_{2,3}` | simple, girth 4, `¬ SSC` (`k23_control` in `TailFloor.lean`) |
| adjoint `8` on a triangle | `3E = 3·9 = 27`, so `24 < 3E < 28`: kills the floor statement |
| fundamental on a triangle | `3E = 3·4 = 12 ≤ 24`, not a 4/6-cycle: kills the window classification |
| fundamental on a pentagon | `3E = 20 ≤ 24`, not a 4/6-cycle: same |

So the two general claims in `SPATIAL_BASES.md` are different theorems. The girth-`g` statement — the
pure-electric gap is `4g/3`, attained by a fundamental Wilson loop on a shortest cycle — needs only
L2a plus "min degree ≥ 2 contains a cycle", and holds for every `g`, including odd `g`: a closed
Wilson loop is gauge invariant at every length because the product telescopes. The `28/3` tail floor
and the exact `3E ≤ 24` classification need `SSC`.

---

## 5. The floor is L2a's doing, not link counting

Drop the degree-one exclusion and the infimum of `3E` over the omitted window is **25**, not 28: the
irrep `(3,1)` on a single link has `3C₂(3,1) = 9 + 1 + 3 + 9 + 3 = 25`, and `24 < 25 < 28`. So
"seven or more links gives at least 28" is not the reason; the reason is that supports with a
degree-one vertex carry no invariant. That is the sharpest statement of why L2a is load-bearing.

---

## 6. 28/3 is attained

On the cube, take `S = [(0,1),(1,3),(2,3),(0,2),(1,5),(4,5),(0,4)]` — the two faces `{0,1,3,2}` and
`{0,1,5,4}` sharing edge `(0,1)`. Then `|S| = 7`, the degrees are `(3,3,2,2,2,2)`, and with the
repo's own predicates (`TailFloor.admissible`, `TailFloor.shortCycle`): `admissible S = true`,
`shortCycle S = false`. With the fundamental on each link and orientation
`(0,1):0→1, (0,2):0→2, (0,4):0→4, (1,3):3→1, (1,5):5→1, (2,3):2→3, (4,5):4→5`, vertex 0 is all-out
(the ε line), vertex 1 is all-in (the conjugate line), the rest are one-in-one-out (the pairing).
Every vertex space has a one-dimensional invariant, so by §2 the state exists and `3E = 28` exactly.

Counting supports that admit such a labelling (subsets up to size 7, testing admissibility,
non-shortness and the triality condition of §3):

| graph | links | realisable omitted supports, ≤ 7 links | least |
|---|---:|---:|---:|
| two squares | 7 | 1 | 7 |
| three-square strip | 10 | 2 | 7 |
| three-face corner | 9 | 3 | 7 |
| cube | 12 | 12 | 7 |
| double cube | 20 | 28 | 7 |

So `28/3` is attained on all five graphs and on the double cube, and the omitted spectrum begins
exactly at 28. Values in `(24, 28)` cannot occur: six or fewer links forces a 4- or 6-cycle at 16 or
24, seven or more forces at least 28. The `C ≤ 8` window is tight, not merely bounded below.

The attainment statement is also the first place the bridge is actually used, which is a good sign it
is not decoration: per-vertex nonzero invariants are what make the state exist, and that step is
Claim A.

---

## 7. Settled: uniform labels, not alternation

A consistently oriented cycle carries one irrep on every link; the alternation `ρ, ρ̄` is the
bookkeeping of reading both incident half-edges as `V` rather than one as `V*`. Flipping an arrow
exchanges `3` and `3̄` and leaves the invariant space unchanged. A fundamental on an odd cycle is an
ordinary gauge-invariant Wilson loop. The `{3, 3̄}` restriction comes only from the energy window
`3E ≤ 24`, never from the vertex rule.

---

## 8. Load-bearing hypotheses

Two, and neither is decoration:

* **Gauss law at every vertex.** Ungauged boundary vertices admit a single link ending there, with
  `3E = 4`; the floor drops to `4/3`. "Open boundary" alone does not buy the rule.
* **Simple graph.** A self-loop carries `V ⊗ V*` at one vertex and always has a one-dimensional
  invariant, so the degree-one rule fails there. The periodic length-1 and length-2 directions need
  separate treatment.

---

## 9. Proposed text changes

**`TailFloor.lean` header.** For the line

> Combining: any admissible support state with energy above 8 has energy ≥ 28/3.

substitute

> Combining, on a graph satisfying `SmallSupportsAreCycles` (Layer 3) — every admissible support with
> at most six links is a single 4- or 6-cycle: any physical state with energy above 8 has energy
> ≥ 28/3, and the bound is attained (two cube faces sharing a link: seven links, all fundamentals,
> 3C = 28). The hypothesis is sharp — on a graph with a triangle the adjoint gives 3C = 27, so the
> bound fails without Layer 3, and without the degree-one rule the smallest value above 24 is 25
> (the irrep (3,1) on one link).

**`LIMITATIONS.md`.** The paragraph beginning "The supplied written proof uses a full hidden-sector
lower bound and Schur inertia…" concerns the hidden-sector argument and needs no change. The Layer 2
description should move from written-only to proved: the degree-one rule, the two-valent rule and
dual-simplicity are formalized (`GaugeSupport*.lean`, `DualSimple.lean`), the regrouping and the
factorwise factorization are now formalized too (`GaugeSupportReshuffle.lean`,
`GaugeSupportRegroup.lean`), and the only assumption left is Peter–Weyl for the `L²` decomposition,
carried as `PeterWeylSU3`.

**`GAUGE_SUPPORT_RULE.md`.** In the bullet deriving `(⊗_v W_v(π))^{∏_v G} = ⊗_v W_v(π)^G`, replace
"(use complete reducibility of each `W_v`)" with "(the action is factorwise; no complete
reducibility is needed — see §2)".

---

## 10. What remains

1. **Nothing algebraic.** Both bricks are formalized: `GaugeSupportReshuffle.reshuffle` for the
   regrouping and `GaugeSupportRegroup.vertex_invariant_ne_bot_of_gauge_invariant` for the
   factorwise step, with `gauge_support_rule_regrouped` assembling Layer 2 and
   `lattice_support_rule_of_simple` supplying the per-vertex rules. The proposed Lean work in the
   first draft of this note — the coefficient extraction from `Module.Free k W`, and the induction
   over `TensorProduct.assoc` and `TensorProduct.comm` — is done.
2. **Peter–Weyl.** Stays a named assumption, and is now carried as a structure rather than a
   footnote: `GaugeSupportPeterWeylFinite` proves it for *finite* groups over ℂ and
   `GaugeSupportRegroup` states `PeterWeylSU3` for the compact case. Nothing in the algebraic part
   depends on it; what it buys is that every `L²` state has a nonzero block. Without it the theorem
   is conditional on the state having a nonzero `(π_e)`-block, which is what
   `support_vertex_invariant` consumes.
3. **Beyond Layer 2.** Volume uniformity, the thermodynamic limit and the continuum are untouched
   by all of the above, as `LIMITATIONS.md` says.

Two docstrings still describe the older state and should be corrected in a reviewed commit:
`GaugeSupportRegroup.lean`'s header is accurate, but `research/gauge_support_2026_11_10/GAUGE_SUPPORT_RULE.md`
still opens "The lattice wrapper … is proved on paper here and is not yet formalized", and its §Setting
still justifies the factorization with "use complete reducibility of each `W_v`". Both are now false,
for the reasons §2 gives.

---

## 11. Verification run against a merged PR train

At the time the swarms were run, the merged tree (PRs #10, #13, #12, #15, #16, #14, #6 in Red's
order, registry conflicts resolved by union) gave: 31/31 modules elaborating,
`TailFloorDoubleCube` at 132 s, 544 theorems matching `scripts/config.json`, `#print axioms` over
all 544 returning only `propext`, `Classical.choice` and `Quot.sound`, 8/8 false controls rejected
for a mathematical reason, and the token and statement-parity gate passing on 466 frozen
statements. The toolchain there was Lean 4.33.1 / Mathlib 4.33.1 against the pin 4.33.0.

`main` has since moved well past that tree (58 modules, 1286 theorems, 39 false controls at the
commit this note is added to). The numbers in §11 describe the train the analysis was performed on,
not current `main`, and are not a claim about it.

---

## 12. Provenance

From `smwbqt4sl` (the retargeted swarm): Claim A and the diagonal counterexample; Claim B and the
half-edge construction; the block/Peter–Weyl scoping; the `25` sharpness line; the triality rule and
the attainment enumeration. From the earlier `smwbpt369`: the sharp `SSC` hypothesis and its
witnesses, the orientation correction, the no-bypass argument, and the sharpness of the two
hypotheses in §8. Member reports live under `.ultramath/` in the project workspace and are not part
of the repository.

Two errors of the coordinator's own are recorded above rather than quietly fixed: the alternation
clause in the original task statement (§7) and the degree-4 row of the allowed-splits table (§3).
