# The size-independent floor for SU(3), d = 3, up to λ = 0.1435416

**In plain words.** `THEOREM.md` proves a gap floor for every box size up to λ = 2/15 = 0.1333. Computing the second and third orders exactly, instead of estimating them, pushes the range to λ = 0.1435. Every constant below is an exact fraction. The lattice spacing is fixed. This is not the continuum mass gap.

## Theorem
Setting, symbols and steps 1–9 are those of THEOREM.md with N = 3, d = 3. So Λ is any finite set of faces of Z³, or a periodic cube with equal even sides ≥ 4. Put β = 3λ/16, b = 5/24 and

- E₂ = 91247/1122 (81.3253)
- S₃ = 25240616/3927 (6427.455)
- S₄ = 82986854996/2622675 (31642.07)
- L(λ) = 20β + 2E₂β²
- D(λ) = (1 − L)² − 4b(S₃β³ + S₄β⁴)

**For 0 < λ ≤ 0.1435416 and every charge sector, every energy E ≠ E₀ satisfies E − E₀ ≥ c·√D(λ)**, where c is the least C(X) over the nonconstant blocks X that can occur in the sector.

- Gap (no charges): ≥ (16/3)√D(λ).
- Fundamental charge and its conjugate, L_xy links apart: (4/3)L_xy√D(λ) ≤ V ≤ (4/3)L_xy. The upper bound holds for every λ > 0.

On this range L ≤ 0.657 < 1 and D > 0. D decreases in λ, so the end point decides. In units λ = 4/g⁴ the range is g² ≥ 5.279.

| λ | 0.0416666 | 0.0779 | 0.1 | 0.12 | 0.133 | 0.14 | 0.142 |
|---|---|---|---|---|---|---|---|
| gap floor | 4.43856 | 3.51867 | 2.84146 | 2.07198 | 1.37855 | 0.79648 | 0.52500 |

## Proof
**1. Constant for a known label.** Let c*(s) = max over r ≠ 1 of q̄(r,s)/C(r). Then **c*(s) = ¾q̄(F,s) for every s ≠ 1.**

The value at r = F is ¾q̄(F,s). For any other r, C(r) ≥ 3 and q̄(r,s) ≤ √(C(r)C(s)/8), so q̄/C(r) ≤ √(C(s)/24). It remains to show 9q̄(F,s)²/16 ≥ C(s)/24.

- For s = (p,q) put P = p+1, Q = q+1. By conjugation take P ≥ Q. On F⊗s and F̄⊗s, |D_z| ≤ M = (2P+Q+3)/6, and Σp_zD_z² = C(s)/6. Hence q̄ ≥ C(s)/(6M).
- That suffices when C(s) ≥ (8/3)M², i.e. P² + PQ + 7Q² − 24P − 12Q − 45 ≥ 0. This holds for P ≥ 25: it grows with Q, and at Q = 1 it is P² − 23P − 50.
- For p, q ≤ 25 the inequality is checked in exact fractions. The worst case is s = F, with ratio 0.72.

Values: c*(3) = 5/18, c*(8) = 15/32, c*(6) = 35/72.

**2. Orders one and two.** Write T = T₁ + T₂ + R, with T₁ = βS and T₂ = β²C⁻¹P(∇S·∇S). Counts on Z³: 4 faces per link; each face has 12 neighbours, each sharing exactly one link. The number of faces per site equals the number of links per site, so "per link" and "per face" agree.

| pair | count | label z on the shared links | norm of ∇S·∇S | C(Z) |
|---|---|---|---|---|
| neighbours | 12 | 6, 3̄, 1, 8 | 9, 9, 6, 6 | 34/3, 28/3, 8, 11 |
| same face | 1 | 6, 3̄, 8 (all 4 links) | 24, 12, 64/3 | 40/3, 16/3, 12 |

Let n_s be the sum of ‖T₂,Y‖/β² over blocks Y with label s (or s̄) on a given link: n₃ = 44964/187, n₆ = 1422/85, n₈ = 1352/99. Then per link:

- θ₂ = ΣC(s)n_s = 1252/3
- E₂ = Σc*(s)n_s = 91247/1122
- for T₁: Σc*‖·‖ = 4·9·(5/18)β = 10β
- the source ∇T₂·∇T₂ costs at most β⁴Σn_rn_sq̄(r,s) = S₄β⁴

**3. Order three.** The source 2∇T₁·∇T₂ is a sum over triples of faces. Terms with the same set of faces are added first, then the norm is taken. Such a group does not depend on the box: the box contains all its faces or drops the whole group. Two neighbours f, g form one group {f,f,g} + {f,g,g}. So the unfolding step of THEOREM.md applies with groups in place of single trees.

| group | per link | norm |
|---|---|---|
| f,f,f | 1 | 272/3 |
| {f,f,g} + {f,g,g}, neighbours | 6 | 321628/1309 |
| three faces on one link | 4 | 152172/1309 |
| f,g neighbours, h a third face on an outer link of f∪g (bounded by q̄) | all | 5756400/1309 |

The sum is S₃ = 272/3 + (5756400 + 6·321628 + 4·152172)/1309 = 25240616/3927.

*Last row.* A neighbour pair has 6 outer links with 3 further faces each. So the cost is 2·9·ΣN·18·(10/27), where ΣN = 12(27/34 + 27/28 + 3/4 + 6/11).

*First three rows, exact norms.* Give the three faces the slots 1, 2, 3, each F or F̄. The operator −t_i·t_j on 27 dimensions is a rational matrix, made of the identity and a swap or a contraction.
- f,f,f: the result is a class function Σc_zχ_z(U_f). Its norm is Σ_{z≠1}|c_z|dim(z)², with c₈ = −1/3, c₆ = c₃ = −2/9, c₁₀ = 1/15, c₁₅ = 4/45, and the same for conjugates.
- Neighbours: a block has labels (r on f, s on g, z on the shared link). One of r, s is F or F̄, so z occurs once in r⊗s. The coefficient is one rational number o, and the norm is |o|·dim r·dim s·dim z.
- Three faces on one link: the operator is symmetric and commutes with SU(3). On each z it acts on a space of dimension 1 or 2. There Σ|eigenvalue| = √(tr O² + 2|det O|), and every root is rational.

**4. Remainder.** Let ρ be the sum over orders ≥ 3 of the per-link norm Σ_{X∋e}C_e(X)‖·‖. Step 4 of THEOREM.md, with item 1 used wherever one factor is T₁ or T₂, gives order by order

ρ ≤ S₃β³ + S₄β⁴ + (20β + 2E₂β²)ρ + bρ².

Since L < 1 and D ≥ 0, induction on the order keeps the partial sums below the smaller root ρ₋, and 2bρ₋ = 1 − L − √D. Convergence, smoothness and e^T = vacuum follow as in step 5 there.

**5. Floor in every sector.** For f = φ/ψ, Cf = gf + 2∇T·∇f. In (2) only T must be real and neutral; f may be complex and charged. By item 1, q̄(r,s) ≤ c*(s)C(r) for *every* label r of f. So with M = ΣC(X)‖f_X‖

M ≤ (g/c)M + (20β + 2E₂β² + 2bρ₋)M, hence g ≥ c(1 − L − 2bρ₋) = c√D.

The values of c and the upper bound on V are steps 7 and 8 there. ∎

**Replay** (6 s, exact fractions): `python3 checks/k1_exact.py`

## Limits
Strong coupling and fixed spacing only. The exact norms in item 3 were computed by program and have not been written out by hand. Other N and other dimensions stay at the range of THEOREM.md.
