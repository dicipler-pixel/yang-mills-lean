# A gap floor and a string-energy window that do not depend on the size of the box

**In plain words.** Take the lattice Hamiltonian of a gauge theory with group SU(N) on a finite piece of a cubic lattice. If the magnetic coupling λ is at most an explicit λ_c, every energy stays above the vacuum by at least a fixed fraction of its value at λ = 0. The fraction is the same for every box. The lattice spacing is fixed and the coupling is strong. This is not the continuum mass gap.

## Setting
- **Lattice Λ.** Any finite set of square faces of Z^d (d ≥ 2) with their links, and possibly further links; an open box of any shape is an example. Or a periodic cube whose d sides all equal the same even number ≥ 4. A link lies in at most m = 2(d−1) faces. "Site" means vertex.
- **Orientation.** Colour sites black and white so that neighbours differ. Orient every link e from black to white; it carries U_e ∈ SU(N), N ≥ 2. Under a gauge change g, U_e is multiplied by g(white end) on one side and g(black end)⁻¹ on the other.
- **Generators** t^a, with tr t^a t^b = δ^{ab}/2. X_e^aF is the derivative of F(…, e^{ist^a}U_e, …) at s = 0. ∇F·∇G = Σ_{e,a}(X_e^aF)(X_e^aG). C = −Σ_{e,a}(X_e^a)² is the electric energy.
- **Casimirs.** C(r) is the value of −Σ_a(X^a)² on the irreducible representation (irrep) r. For the fundamental F, C_F = (N²−1)/(2N). For the k-index antisymmetric Λ^k, C_k = k(N−k)(N+1)/(2N).
- **Hamiltonian.** H = C + λΣ_f(N − Re tr U_f), λ > 0. U_f is the ordered product of the links round the face f. S = Σ_f Re tr U_f.
- **Charges.** Finitely many sites x may carry a finite-dimensional unitary representation R_x. States are functions with values in W = ⊗R_x, covariant under gauge changes. No charges: gauge-invariant functions, the *neutral* sector. E_0 is the lowest neutral energy.
- **Blocks.** A block X assigns an irrep r_e(X) to every link. e ∈ X means that r_e(X) is not trivial. C_e(X) = C(r_e(X)) and C(X) = Σ_eC_e(X). The constant block has only trivial irreps. X̄ has all irreps conjugated. By Peter–Weyl F = Σ_XF_X.

**Constants.** b = (N+2)/(N(N²−1)), λ_c = (N²−1)/(2(d−1)N(N+2)).

## Theorem
Let 0 < λ ≤ λ_c. In every charge sector, every energy E ≠ E_0 satisfies

**E − E_0 ≥ c·√(1 − λ/λ_c)**,

where c is the least C(X) over the nonconstant blocks that can occur in the sector.

- **(i) Gap.** In the neutral sector c ≥ 4C_F, so gap ≥ 4C_F√(1 − λ/λ_c).
- **(ii) Static charges.** Put charges of N-ality k and −k (1 ≤ k ≤ N−1) at two sites joined by a shortest lattice path of L ≥ 1 links. Let V be the lowest energy in that sector minus E_0. Then V ≥ C_kL√(1 − λ/λ_c).
- **(iii) Ceiling.** For the charges Λ^k and its conjugate, V ≤ C_kL, for *every* λ > 0.

For SU(3), d = 3: λ_c = 2/15, gap ≥ (16/3)√(1 − 7.5λ), and the fundamental string costs between (4/3)√(1 − 7.5λ) and 4/3 per link.

**U(1).** Let C = Σn_e² and H = C + λΣ(1 − cos θ_f). The same holds with b = 1, λ_c = 1/(2(d−1)) and c = 4 for the gap. For charges ±n (n ≠ 0), |n|L√(1 − λ/λ_c) ≤ V ≤ n²L.

**Label Lemma (proved in the Appendix).** For irreps r, s let z run over the irreps in r⊗s, with multiplicity n_z. Put p_z = n_z dim z/(dim r dim s) and D_z = (C(z) − C(r) − C(s))/2. Define q(r,s) = Σ_zp_z|D_z| and q̄(r,s) = ½(q(r,s) + q(r,s̄)). Then **q̄(r,s) ≤ b·C(r)C(s)** for all nontrivial r, s, with equality when both are F or F̄. For U(1), q = |nn'| ≤ n²n'².

## Proof
**1. Norm and mixed links.** Every entry of r_e(U_e) has one index at the black end and one at the white end of e. So F_X is given by a coefficient operator A_X between a "black" and a "white" space. Charges at black sites belong to the first space, charges at white sites to the second. Let ‖F_X‖ be the trace norm of A_X. Then sup|F_X| ≤ ‖F_X‖.

Write A_X = Σ_is_i|w_i⟩⟨b_i| with s_i > 0, orthonormal b_i and orthonormal w_i, and Σs_i = ‖F_X‖. Covariance acts on the two spaces separately, so each b_i is invariant at every black site and each w_i at every white site. Trace out everything except one link e, charges included. The reduced state of b_i commutes with the irrep r_e, so by Schur's lemma it is 1/dim r_e. The same holds for w_i.

If F is real, ‖F_X̄‖ = ‖F_X‖. Reversing the orientation of links conjugates labels and transposes A_X. So it changes neither ‖F_X‖ nor C_e(X). It does not change ∇F·∇G either, since Σ_at^a⊗t^a commutes with g⊗g.

**2. One contracted derivative.** Let G be neutral, and let r, s be the irreps of F_X and G_Y at a link e. The e-part of ∇F_X·∇G_Y multiplies the component z ⊂ r⊗s of the product by −D_z. Sorting into output blocks Z means projecting both sides of A⊗B onto the same components and tracing out multiplicity spaces. Neither step raises the total trace norm. For one pair of singular vectors, step 1 gives P_z(b⊗b') and P_z(w⊗w') the same squared length p_z, because the reduced state on r⊗s is 1/(dim r dim s). Therefore

Σ_Z‖(e-part of ∇F_X·∇G_Y)_Z‖ ≤ q(r,s)‖F_X‖‖G_Y‖.

Now let G be real and sum over Y. The blocks Y and Ȳ have equal norms, equal C_e and the same links, so q may be replaced by q̄. The Lemma and the triangle inequality give

**(2)** Σ_Z‖(∇F·∇G)_Z‖ ≤ b Σ_e Σ_{X∋e}Σ_{Y∋e} C_e(X)‖F_X‖·C_e(Y)‖G_Y‖.

F need not be real. The constant output block is included on the left.

**3. Vacuum equation.** Let P remove the constant block. For real T, C(e^T) = (CT − ∇T·∇T)e^T. So e^T is an eigenfunction of H if

**(3)** CT = P(∇T·∇T + λS).

Try T = Σ_{k≥1}λ^kT_k with T_1 = C⁻¹S and T_k = C⁻¹PΣ_{i+j=k}∇T_i·∇T_j. Multiplying out,

T_k = Σ_{(τ,σ)}G_{τσ}.

Here τ is an ordered binary tree with k leaves, and σ puts a face on each leaf; repeats are allowed. A leaf gives G_f = Re tr U_f/(4C_F). Joining two subtrees gives C⁻¹P(∇G_1·∇G_2). Each G_{τσ} is a real neutral function of the links of its own faces. P only removes a number, and C⁻¹ sees only the labels. So **G_{τσ} does not depend on the box**. The box decides only which σ are allowed.

**4. Unfolding.** Let Z^d stand for the whole lattice, or for the torus itself when Λ is periodic. For a link e let

θ_k(e) = Σ_{(τ,σ)}Σ_{X∋e}C_e(X)‖(G_{τσ})_X‖, over all σ in Z^d.

*Finite.* G_{τσ} = 0 unless its k faces form a connected set, and e must lie in one of them.

*Independent of e.* Translations and permutations of the axes carry any link to any other and permute the pairs (τ,σ). They keep or reverse the black-to-white orientation, which is harmless by step 1. On a torus the permutations need equal sides. Write θ_k.

*Sum over translations.* No nontrivial translation fixes a face (on the torus because the sides are ≥ 3), so none fixes a pair (τ,σ) or an ordered pair of them. All terms are nonnegative, so sums may be reordered. There are d links per site, hence

dθ_k = Σ_{(τ,σ) up to translation}Σ_XC(X)‖(G_{τσ})_X‖.

For k ≥ 2, C(X) cancels the C⁻¹ in G_{τσ} = C⁻¹P(∇G_1·∇G_2). Apply (2) to each term. The result is a sum over ordered pairs of trees up to translation, and over all links e. Undoing the translations turns it into the sum over the d links at one site and over *all* ordered pairs of trees. For each such link this sum factorises, so

**θ_k ≤ b Σ_{i+j=k}θ_iθ_j.**

*First order.* Round a face, tr U_f = tr(|b⟩⟨w|). Each of b, w joins two pairs of N-valued indices, so |b| = |w| = N, and the blocks of Re tr U_f have total norm N². With C(X) = 4C_F and at most m faces on a link, θ_1 = m·C_F·N²/(4C_F) = mN²/4.

**5. Convergence.** Note 4bθ_1λ = 2(d−1)N(N+2)λ/(N²−1) = λ/λ_c ≤ 1. Let θ be the smaller root of θ = θ_1λ + bθ², so that **2bθ = 1 − √(1 − λ/λ_c)**. If Θ_K = Σ_{k≤K}θ_kλ^k ≤ θ, then Θ_{K+1} ≤ θ_1λ + bΘ_K² ≤ θ. So Σ_kθ_kλ^k ≤ θ, also at λ = λ_c.

A sum over σ in Λ is part of the sum over σ in Z^d. Hence in Λ

**(5)** Σ_{X∋e}C_e(X)‖T_X‖ ≤ θ for every link e,

and Σ_XC(X)‖T_X‖ ≤ (number of links)·θ < ∞. First derivatives of F_X are at most √C_e(X)‖F_X‖, second ones at most C(X)‖F_X‖. So the series converges uniformly with its first two derivatives, T is real and twice continuously differentiable, and it solves (3).

Put ψ = e^T > 0 and Hψ = E'ψ. For φ = ψf in any sector,

**(6)** ⟨φ,(H−E')φ⟩ = ∫ψ²|∇f|² ≥ 0.

So E' = E_0, and only f constant gives the energy E_0. By elliptic regularity ψ is smooth.

**6. Floor.** Let Hφ = Eφ with E ≠ E_0. Put g = E − E_0, which is > 0 by (6), and f = φ/ψ. Then f is smooth and covariant, has a nonconstant block, and satisfies Cf = gf + 2∇T·∇f. Let M = Σ_XC(X)‖f_X‖; the constant block contributes 0. M is positive. It is finite because the blocks of a smooth function decay faster than any power of C(X), while dimensions grow like powers.

Sum the norms of the equation over the nonconstant blocks. There ‖f_X‖ ≤ C(X)‖f_X‖/c. The product term is bounded by (2) with F = f and G = T, and then by (5):

M ≤ (g/c)M + 2bΣ_eΣ_{X∋e}C_e(X)‖f_X‖·θ = (g/c)M + 2bθM.

The constant block of f never enters, because ∇ removes it. Hence g ≥ c(1 − 2bθ) = c√(1 − λ/λ_c). ∎

**7. The number c.** *An irrep s of N-ality j ≠ 0 has C(s) ≥ C_j, and C(s) ≥ C_F for every s ≠ 1.* See (A2) in the Appendix.

(i) A neutral block with a nontrivial link at a site has a second one there. So its nontrivial links contain a closed path without repeated links. By the two-colouring and because no two links join the same two sites, that path has at least 4 links. Each costs at least C_F, so c ≥ 4C_F. One face attains it.

(ii) Let A_j be the set of sites at lattice distance ≤ j from x, for j = 0,…,L−1. It holds x and not y. A gauge change by a centre element on A_j shows that the N-alities of the links leaving A_j, signed outward, add up to ±k mod N. Put h(i) = i(N−i), so C_i = h(i)(N+1)/(2N). Then h(i)+h(j)−h(i+j) = 2ij if i+j ≤ N, and h(i)+h(j)−h(i+j−N) = 2(N−i)(N−j) if i+j ≥ N. Both are ≥ 0, so splitting never pays and these links cost at least C_k. Links leaving A_j join distance j to j+1, so the L sets are disjoint and c ≥ C_kL.

**8. Ceiling (iii).** For any λ > 0 the lowest neutral eigenfunction ψ is smooth and strictly positive, because e^{−tH} improves positivity. So (6) holds. Take f = Λ^k(ordered product of the links on a shortest path). It is covariant for the two charges. Its Hilbert–Schmidt length is constant, and Σ_a|X_e^af|² = C_k|f|² for each of the L links at every point. Hence V ≤ ∫ψ²|∇f|²/∫ψ²|f|² = C_kL. ∎

**9. U(1).** There is one output per pair of charges and |D| = |nn'|, so (2) holds with b = 1. A face has norm 1 and energy 4, so θ_1 = m/4 and 4bθ_1λ = 2(d−1)λ. A cut with total charge n costs Σn_i² ≥ Σ|n_i| ≥ |n|. The string e^{in(…)} costs n²L. ∎

## Appendix: proof of the Label Lemma
**A1. Second moment.** On r⊗s the operator Σ_at^a⊗t^a equals D_z on z. Its normalised trace is 0. Since tr_r(t^at^c) = δ^{ac}C(r)dim r/(N²−1), its square has normalised trace C(r)C(s)/(N²−1). So

Σp_zD_z = 0, and q(r,s)² ≤ Σp_zD_z² = C(r)C(s)/(N²−1).

Put x_r = C(r)/C_F and κ² = (N²−1)(N+2)²/(4N⁴). The last bound implies the Lemma whenever **x_rx_sκ² ≥ 1**. Here κ² ≥ ¼, because 4N⁴(κ²−¼) = 4N³+3N²−4N−4 > 0. Also κ² = 3/4 for N = 2 and 50/81 for N = 3.

**A2. Sizes.** Let ω_1,…,ω_{N−1} be the fundamental weights, ρ half the sum of the positive roots, and C(r) = ½(r,r) + (r,ρ). All (ω_i,ω_j) > 0. So r = ω_{i_1}+…+ω_{i_ℓ} (level ℓ) has C(r) ≥ ΣC_{i_j}, strictly if ℓ ≥ 2. Hence x_r ≥ Σs_{i_j} with s_j = C_j/C_F = j(N−j)/(N−1) ≥ 1. Also x_r > 2 for level ≥ 2, and s_j ≥ s_2 = 2(N−2)/(N−1) for 2 ≤ j ≤ N−2.

If r has N-ality j ≠ 0, r − ω_j is a sum of positive roots, and so C(r) ≥ C_j.

**A3. Neither label is F or F̄.**
- *N = 2, 3.* Both labels have level ≥ 2, so x_rx_s > 4 ≥ 1/κ².
- *N ≥ 5.* x_rx_sκ² ≥ s_2²κ² ≥ 1, because N⁴(N−1)(s_2²κ²−1) = 2(N⁴−4N³−4N²+8N+8) > 0.
- *N = 4.* If one level is ≥ 2, then x_rx_sκ² ≥ (4/3)·2·(135/256) > 1. The remaining case is Λ²⊗Λ², which contains dimensions 1, 15, 20 with D = −5/2, −1/2, 1/2. So q = (5/2 + 15/2 + 10)/36 = 5/9. The Lemma allows (1/10)(5/2)² = 5/8.

**A4. One label is F or F̄; the other is s.** Both sides are symmetric in r and s, and unchanged under conjugating either label. So take r = F.

*Level 1.* F⊗Λ^k contains Λ^{k+1} with p = (N−k)/(N(k+1)) and D = −k(N+1)/(2N). The other component has D > 0. As Σp_zD_z = 0, q(F,Λ^k) = 2p|D| = 2C_k/(N(k+1)). Averaging k with N−k gives

q̄ = C_k(N+2)/(N(k+1)(N−k+1)), against bC_FC_k = C_k(N+2)/(2N²).

The Lemma is therefore (k+1)(N−k+1) − 2N = (k−1)(N−k−1) ≥ 0. Equality holds exactly for k = 1, N−1.

*Level ≥ 2, N = 2, 3.* x_s > 2 > 1/κ².

*Level ≥ 4, N ≥ 4.* x_s ≥ 4 ≥ 1/κ².

*Level 2 or 3, N ≥ 4, large x_s.* Put N = N_0+u; each numerator below has only positive coefficients in u.

| labels | x_s at least | x_sκ² − 1 at least | N_0 |
|---|---|---|---|
| ω_i+ω_j, both i, j in 2..N−2 | 2s_2 | (3N³−2N²−12N−8)/N⁴ | 4 |
| ω_i+ω_j, i in {1,N−1}, j in 3..N−3 | 1+s_3 | (5N³−9N²−32N−20)/(2N⁴) | 6 |
| level 3 with some index in 2..N−2 | 2+s_2 | (7N³+N²−16N−12)/(2N⁴) | 4 |

*The six labels left, up to conjugation, N ≥ 4.* Write [α;β] for the irrep with fundamental boxes α and antifundamental boxes β. Since Σp_zD_z = 0, q is twice the sum of p|D| over the components of one sign. That sign is chosen to have one component, or two in the case marked *.

| s | q(F,s) from | q(F,s̄) from | q̄ |
|---|---|---|---|
| 2ω_1 = [2;–] | [3;–]: p = (N+2)/(3N), D = (N−1)/N | F̄: p = 2/(N(N+1)), D = −(N−1)(N+2)/(2N) | (N−1)(N+2)(N+4)/(3N²(N+1)) |
| ω_1+ω_{N−1} = [1;1] | [2;1]: p = (N+2)/(2(N+1)), D = ½ | the same | (N+2)/(2(N+1)) |
| ω_1+ω_2 = [21;–] | [31;–]: p = 3(N+2)/(8N), D = (2N−3)/(2N) | * [–;11], [–;2]: p = 3/(2N(N±1)), D = −½(N±1−3/N) | 3(N+2)(2N³+5N²−18N+3)/(16N²(N²−1)) |
| ω_1+ω_{N−2} = [1;11] | [2;11]: p = (N−1)(N+2)/(2N²), D = (N+1)/(2N) | [21;1]: p = 2(N+2)/(3(N+1)), D = (N−1)/(2N) | (N−1)(N+2)(7N²+6N+3)/(12N³(N+1)) |
| 3ω_1 = [3;–] | [4;–]: p = (N+3)/(4N), D = 3(N−1)/(2N) | [–;2]: p = 3/(N(N+2)), D = −(N−1)(N+3)/(2N) | 3(N−1)(N+3)(N+6)/(8N²(N+2)) |
| 2ω_1+ω_{N−1} = [2;1] | [3;1]: p = (N+1)(N+3)/(3N(N+2)), D = (2N−1)/(2N) | [2;2]: p = (N+3)/(2(N+2)), D = (N+1)/(2N) | (N+1)(N+3)(7N−2)/(12N²(N+2)) |

The remaining margins bC_FC(s) − q̄ are all positive for N ≥ 4:

| s | bC_FC(s) − q̄ |
|---|---|
| 2ω_1 | (N−1)(N+2)(N²+N+6)/(6N³(N+1)) |
| ω_1+ω_{N−1} | (N+2)/(2N(N+1)) |
| ω_1+ω_2 | 3(N+2)(2N⁴−5N³+2N²−3N+12)/(16N³(N²−1)) |
| ω_1+ω_{N−2} | (N−1)(N+2)(N+3)/(6N²(N+1)) |
| 3ω_1 | 3(N−1)(N+3)(N²+2N+8)/(8N³(N+2)) |
| 2ω_1+ω_{N−1} | (N+1)(N³+7N²+15N−6)/(6N³(N+2)) |

∎

## Limits
Fixed spacing and strong coupling only. In the usual units λ = 4/g⁴, so the range is g² ≥ 2/√λ_c. Not covered: periodic sides that are odd, equal to 2, or unequal. The floor (ii) says nothing for charges of N-ality 0. For charges R of N-ality k other than Λ^k, the ceiling is C(R)L in place of C_kL.
