# What follows from the master theorem: bands, locality, clustering, infinite volume, static potential

**In plain words.** At strong coupling and fixed lattice spacing, the box-independent estimate behind the gap also shows five things. The energy levels sit in separate bands. The vacuum is local. Distant measurements are almost independent. The vacuum and its Hamiltonian have a limit as the box grows, and the limit keeps the gap. The energy of a static pair of charges is trapped between two straight lines. None of this is the continuum limit.

Notation, step numbers (1–9) and constants are those of `THEOREM.md`. In addition:

- x = λ/λ_c and s = √(1−x), so 2bθ = 1 − s. For real μ with xe^μ ≤ 1, s_μ = √(1 − xe^μ).
- G ranges over the tree terms of step 3, with their factor λ^k (k = number of leaves). A box Λ keeps the terms whose faces lie in Λ: T_Λ = Σ_{G in Λ}G. T_∞ is the sum over all terms in Z^d.
- ν_e(F) = Σ_{X∋e}C_e(X)‖F_X‖, ν(F) = max_e ν_e(F), M(F) = Σ_XC(X)‖F_X‖ = Σ_eν_e(F), |F|_* = Σ_{X nonconstant}‖F_X‖ ≤ M(F)/(least C in F).
- L_T = C − 2∇T·∇, L_Λ = L_{T_Λ}. On functions f, the operator ψ^{-1}(H−E_0)ψ is L_Λ.
- ⟨·⟩_Λ is the average in ψ_Λ², normalised. "Distance" is the number of links of a shortest lattice path between sites; for a link, use its nearer end.
- "Neutral" = gauge invariant without charges. All functions f, u below are neutral, or covariant for given charges; T is always real and neutral.

**Two facts used throughout.** For any function T built from tree terms with coefficients in [−1,1] (real, neutral),

**(F1)** Σ_Z‖(2∇T·∇f)_Z‖ ≤ 2bΣ_eν_e(f)ν_e(T) ≤ (1−s)M(f) (steps 2 and 5).

**(F2)** For real T, ∫e^{2T} h̄ L_Tf = ∫e^{2T}∇h̄·∇f (integration by parts). T need not be a vacuum.

---
## 1. Bands
**Theorem 1.** Let 0 < λ < λ_c. In every box and every charge sector, every energy E ≠ E_0 satisfies E − E_0 ∈ ⋃_c [sc, (2−s)c], where c runs over the values C(X) of the nonconstant blocks that can occur.
If c⁻ < c⁺ are neighbouring values and (2−s)c⁻ < sc⁺, the number of levels (with multiplicity) below that empty window is the same as at λ = 0.

*Proof.* Put f = φ/ψ and g = E − E_0. Then (C(Z) − g)f_Z = (2∇T·∇f)_Z for nonconstant Z. Sum norms and use (F1): Σ|C(Z)−g|‖f_Z‖ ≤ (1−s)ΣC(Z)‖f_Z‖, with a finite positive right-hand sum. So some Z has |C(Z)−g| ≤ (1−s)C(Z).
For the count: H is C plus λ times a bounded operator and has compact resolvent, so its ordered eigenvalues, and E_0, are continuous in λ. The window is open for every smaller λ, because s decreases with λ. No level can cross it. ∎

**Corollary 1 (first neutral band).** Let Q be the number of closed 4-link paths in the links of Λ, *whether or not their faces are in Λ*. Suppose
**λ < (9/25)λ_c for U(1) and every N ≠ 4, and λ < (13/49)λ_c for N = 4.**
Then exactly 2Q levels lie in [4C_Fs, 4C_F(2−s)] (exactly **Q** for SU(2)). Every other level above E_0 is at least 6C_Fs above it (N = 4: 10s). For U(1) put C_F = 1.

- *Open box:* every such path is the edge of a unit square, so Q = F, the number of faces, provided every unit square whose four links are present is in Λ. For an arbitrary set of faces Q can exceed F.
- *Periodic cube:* Q = F if the side is ≥ 6. If the side is 4, the straight lines round the torus are also closed 4-link paths, and Q = F + d·4^{d−1}.

*Proof.* In a neutral block no site has exactly one nontrivial link. If the nontrivial links form a 4-path, the label is one irrep r carried round it (or r̄), so C = 4C(r), with one invariant function per choice of r. The label r = F or F̄ gives 4C_F: two functions, or one if N = 2, where tr U is real.
Otherwise the set of nontrivial links has at least 6 links. With 5 links and every used site on at least two, there are 4 or 5 sites. Five sites give a 5-path, which cannot be two-coloured. Four sites give a complete graph less one link, which contains a triangle. So C ≥ 6C_F.
The next label on a 4-path (A2 of the master proof): C(r)/C_F > 2 at level ≥ 2, and C(Λ^k)/C_F ≥ 2(N−2)/(N−1) for 2 ≤ k ≤ N−2. The last number is 4/3 for N = 4, 3/2 for N = 5 (a tie with 6C_F), and more for N ≥ 6. So the second value is ≥ 6C_F except for N = 4, where it is ≥ 4·5/2 = 10 against 4C_F = 15/2.
The window is open when 4(2−s) < 6s, i.e. s > 4/5. For N = 4 the condition is (15/2)(2−s) < 10s, i.e. s > 6/7. ∎

**Corollary 2 (static pair).** Charges F and F̄ at sites whose graph distance *in Λ* is D ≥ 1. If λ < λ_c(2D+1)/(D+1)², exactly as many levels as there are shortest paths in Λ lie in [C_FDs, C_FD(2−s)]. The rest are at least C_F(D+2)s above E_0. For U(1) take charges ±1 and C_F = 1.

*Proof.* The nontrivial links join x to y (otherwise a centre element on one component gives a contradiction). They number at least D. Consider D+1 links. They cannot be a path from x to y, by the two-colouring. They cannot be a shortest path plus one link, since a new link would either join two sites of the shortest path or end at a chargeless site with nothing else on it. So the count is D or at least D+2. With exactly D links the set is a shortest path. The charge F at the end forces the label on the first link, and so on all of them. The window is open when D(2−s) < (D+2)s. ∎

---
## 2. Locality of the vacuum
**Theorem 2.** Let 0 < λ < λ_c. For every link e, every box and every integer R ≥ 1, the blocks X∋e that touch a site at distance ≥ R from e satisfy

Σ C_e(X)‖(T_Λ)_X‖ ≤ **x^R/(4bR(1−x))**.

*Proof.* θ_kλ^k is at most the k-th coefficient of θ = (1−√(1−x))/(2b) = b^{-1}Σ_kCat_{k−1}(x/4)^k, by the recursion of step 4 and induction. As Cat_{k−1} ≤ 4^{k−1}/k, θ_kλ^k ≤ x^k/(4bk).
A nonzero term with k faces has a connected set of faces, consecutive ones sharing a link. If one face contains e, the j-th face of a chain has a site within distance j−1 of e, and all its sites within distance j. So reach ≥ R needs k ≥ R. Sum over k ≥ R. ∎

Same for differences of box and larger box. **(2′)** If every face having a site within distance r of e lies in Λ, then for Λ ⊂ Λ' (Λ' may be Z^d) a term in Λ' but not in Λ that touches e has k ≥ r+2. So ν_e(T_{Λ'}−T_Λ) ≤ x^{r+2}/(4b(r+2)(1−x)).
At λ = λ_c the same sum still converges, but the bound falls only like R^{−1/2}.

---
## 3. Clustering
**Theorem 3.** Let 0 < λ < λ_c, let A, B be neutral smooth functions of finitely many links, B real, supports at distance R ≥ 0. In every box and for every μ ≥ 0 with xe^μ < 1,

**|⟨AB⟩ − ⟨A⟩⟨B⟩| ≤ (b/s_μ)|A|_*ν(B)e^{−μR}.**

If x ≤ 2R/(2R+1), choosing e^μ = 2R/((2R+1)x) gives ≤ b|A|_*ν(B)·√(e(2R+1))·x^R. So every decay rate below ln(λ_c/λ) per link is allowed.

*Proof.* For a block Z let ρ(Z) be the largest distance from its sites to supp A, and W(u) = ΣC(Z)e^{μρ(Z)}‖u_Z‖. Solve u = C^{-1}P(A + 2∇T·∇u) by iteration.
If X carries e and a term with k faces carries e, all its sites are within k of an end of e. Hence an output block Z has ρ(Z) ≤ ρ(X)+k. C(Z) cancels C^{-1}. So one step of the iteration multiplies W by at most 2bΣ_kθ_kλ^ke^{μk} ≤ 1 − s_μ < 1. The start costs |A|_*, because ρ = 0 on blocks of A. Hence W(u) ≤ |A|_*/s_μ.
u is twice continuously differentiable and L_Tu = A − const. By (F2) with h = 1, const = ⟨A⟩. With h̄ = B, ⟨AB⟩−⟨A⟩⟨B⟩ = ⟨∇B·∇u⟩. By (2) with G = B this is at most bΣ_XΣ_eC_e(X)‖u_X‖ν_e(B), over blocks X that contain a link of supp B. These have ρ(X) ≥ R. So the sum is ≤ bν(B)e^{−μR}W(u). ∎

The proof uses only that T is a sum of tree terms with coefficients in [−1,1]. This is needed next.
*Size of the constants.* For A = B = Re tr U_f: |A|_* = N², ν = C_FN². For SU(2) the bound at R = 0 is 8/s, above the trivial 4. For nonabelian groups the bound says something only when x^R is small enough.

---
## 4. Infinite volume
Let 𝓛 be the links of Z^d and 𝓓 the finite sums of neutral blocks on finitely many links.

**Theorem 4.** Let 0 < λ < λ_c.

**(a) Convergence with a rate.** Let B ∈ 𝓓, and let every face with a site within distance r of supp B lie in both finite boxes Λ_1, Λ_2. For μ ≥ 0 with xe^μ < 1,
|⟨B⟩_{Λ_1} − ⟨B⟩_{Λ_2}| ≤ ((1−s_μ)/s_μ)|B|_*e^{−μ(r+2)}.
So there is one gauge-invariant probability measure ω on SU(N)^𝓛 with ⟨B⟩_Λ → ω(B) for every continuous neutral local B, along every sequence of boxes that exhausts Z^d. The periodic cubes of the master theorem have the same limit.

**(b) Symmetry and uniqueness.** ω is invariant under translations, permutations of the axes and reflections. It clusters with the constants of Theorem 3. It is the only gauge-invariant probability measure m with ∫L_∞F dm = 0 for all F ∈ 𝓓, where L_∞ = C − 2∇T_∞·∇.

**(c) The Hamiltonian.** On the Hilbert space 𝓗 = L²_neutral(ω), L_∞ with domain 𝓓 is symmetric, nonnegative and **essentially self-adjoint**. Its closure H_∞ is the limit of H_Λ − E_0(Λ): for A, B ∈ 𝓓, t ≥ 0, ⟨Ā e^{−tL_Λ}B⟩_Λ → ω(Ā e^{−tH_∞}B).

**(d) Gap and bands.** 0 is a simple eigenvalue of H_∞ (the constant function). The rest of its spectrum lies in ⋃_c[sc,(2−s)c], c over the nonconstant neutral Casimir sums on Z^d. In particular **the gap is at least 4C_F√(1−λ/λ_c)**. The same holds, without the eigenvalue 0, for sectors with finitely many static charges that admit no constant block.

*Proof of (a).* Put Δ = T_{Λ_2}−T_{Λ_1} and T_t = T_{Λ_1}+tΔ on the union of the two sets of links. In T_t each tree term has a coefficient in [0,1]; in Δ its coefficient is −1, 0 or 1. Let ⟨·⟩_t be the average in e^{2T_t}. Then d⟨B⟩_t/dt = 2(⟨BΔ⟩_t − ⟨B⟩_t⟨Δ⟩_t).
Solve as in Theorem 3 with B in the role of A. The derivative is at most 2bΣ_XΣ_eC_e(X)‖u_X‖ν_e(Δ). An end of e lies within ρ(X) of supp B, so every face with a site within r − ρ(X) of e is in both boxes. By (2′) a term of Δ touching e has k ≥ r+2−ρ(X). Therefore ν_e(Δ) ≤ Σ_kθ_kλ^ke^{μ(k−r−2+ρ(X))} ≤ θ(λe^μ)e^{−μ(r+2)}e^{μρ(X)}, with 2bθ(λe^μ) = 1−s_μ. This also holds when r − ρ(X) < 0, where it follows from ν_e(Δ) ≤ θ. The derivative is thus ≤ (1−s_μ)e^{−μ(r+2)}W(u), and W(u) ≤ |B|_*/s_μ.
𝓓 is dense in the continuous neutral local functions (Peter–Weyl). A non-neutral local function has the average of its gauge average. So the averages of all continuous local functions converge, and the limit is a probability measure on the compact product space. For the torus, take Λ_1 = a cube of faces in the torus that does not wrap round, Λ_2 = the torus; the argument is the same. ∎

*Proof of (b).* A moved box is again a box, and limits do not depend on the boxes. Clustering passes to the limit. Uniqueness: ν_e(T_∞) ≤ θ, so ∇T_∞·∇F converges uniformly for F ∈ 𝓓 and L_∞F is continuous. Given B ∈ 𝓓, let u be the solution of u = C^{-1}P(B+2∇T_∞·∇u), which has M(u) < ∞. Then L_∞u = B − β with a number β = β(B). Cut u to finitely many blocks, u_n ∈ 𝓓, M(u−u_n) → 0. By (F1) L_∞u_n → B−β uniformly. So m(B) = β for every such m. ω is one, by (F2) with h = 1 and ν_e(T_Λ−T_∞) → 0 at each link. ∎

*Proof of (c): the core argument.* Symmetry and positivity: ω(ḠL_∞F) = ω(∇Ḡ·∇F) is the limit of (F2).
Take B ∈ 𝓓 and κ > 0. Solve (C+κ)u = B + 2∇T_∞·∇u, constant block included. On nonconstant blocks C/(C+κ) ≤ 1, so by (F1) the iteration contracts M by the factor 1−s < 1. The constant block is then given by dividing by κ. Thus M(u) < ∞ and (L_∞+κ)u = B.
Cut u to finitely many blocks: u_n ∈ 𝓓 and Σ‖((L_∞+κ)(u−u_n))_Z‖ ≤ (2−s)M(u−u_n) + κΣ‖(u−u_n)_Z‖ → 0. So (L_∞+κ)u_n → B uniformly, hence in 𝓗. **The range of L_∞+κ on 𝓓 is therefore dense in 𝓗. A symmetric nonnegative operator with this property is essentially self-adjoint.** Also (H_∞+κ)^{-1}B = u.
Limit of the boxes (here L_Λ is read on Z^d, with all link Casimirs and the drift from T_Λ; u_Λ solves that equation too, since it does not depend on outside links): for the solution u_Λ with T_Λ, (L_Λ+κ)(u−u_Λ) = −2∇(T_∞−T_Λ)·∇u. So M(u−u_Λ) ≤ (2b/s)Σ_eν_e(u)ν_e(T_∞−T_Λ) → 0 by dominated convergence, since Σ_eν_e(u) = M(u) and each factor ν_e(T_∞−T_Λ) ≤ θ tends to 0. The constant blocks converge too. Hence u_Λ → u uniformly and ⟨Āu_Λ⟩_Λ → ω(Āu) for each κ > 0. These are ∫(κ+E)^{-1} against the (complex) spectral measures, which are bounded, so those converge weakly. That gives convergence for e^{−tE}. ∎

*Proof of (d).* Let I be a closed bounded real interval that misses 0 and all bands. For z = q+iε, q ∈ I, solve (C−z)u = B + 2∇T_∞·∇u. The factor is (1−s)sup_{c}c/|c−z| ≤ (1−s)sup_{c}c/|c−q|. This is < 1 uniformly on I: each c gives a value < 1, the values c are discrete, and the ratio tends to 1−s as c → ∞. The constant block needs only z ≠ 0. As in (c), u = (H_∞−z)^{-1}B for ε ≠ 0. The series is continuous in z down to ε = 0 from both sides, with the same value. By Stone's formula the spectral measure of B gives I no mass. B runs over a dense set, so I contains no spectrum.
Simple 0: in every box ⟨|∇F|²⟩_Λ ≥ 4C_Fs(⟨|F|²⟩_Λ − |⟨F⟩_Λ|²) for F ∈ 𝓓. Take the limit; 𝓓 is a core by (c).
With charges, replace neutral f, u, F by covariant ones. T stays neutral, so nothing else changes, and κ is allowed to be any number ≥ 0. ∎

*What is not said.* E_0(Λ) itself grows with the box; only energy differences have a limit. Essential self-adjointness is proved for the operator read on neutral or charged functions in L²(ω).

---
## 5. Static potential
Charges Λ^k and its conjugate (1 ≤ k ≤ N−1) at sites x, y; V_Λ = lowest energy in the sector minus E_0(Λ).

**Theorem 5.**
**(a) Every box.** If D is the graph distance of x and y in Λ, C_kDs ≤ V_Λ for 0 < λ ≤ λ_c, and V_Λ ≤ C_kD for every λ > 0. In a box that contains a shortest lattice path, D is the lattice distance.
**(b) Infinite volume.** Let 0 < λ < λ_c, and let V_∞(x,y) be the bottom of the spectrum of H_∞ in the sector. Then **C_kDs ≤ V_∞ ≤ C_kD**, V_∞ depends only on y−x (up to lattice symmetry), and limsup V_Λ ≤ V_∞ along boxes exhausting Z^d.
**(c) Convergence.** If moreover **s > C_kD/(C_kD+4C_F)**, then V_Λ → V_∞, and V_∞ is an eigenvalue. For k = 1 the condition is λ < λ_c·8(D+2)/(D+4)², i.e. (24/25)λ_c, (8/9)λ_c, (40/49)λ_c for D = 1, 2, 3.
**(d)** Every limit point of V_∞/D as D → ∞ lies in [C_ks, C_k].

*Proof.* (a) is the master theorem, with the cuts taken by distance in Λ and the trial path in Λ.
(b) The floor is Theorem 4(d) with c ≥ C_kD. For the ceiling use the path function f of step 8: |∇f|² = C_kD|f|² at every point. For F covariant with finitely many blocks, V_Λ ≤ ⟨|∇F|²⟩_Λ/⟨|F|²⟩_Λ, and both averages converge. Such F form a core. Symmetry is that of ω.
(c) Put C* = C_kD+4C_F. In a block of the sector the nontrivial links joined to x reach y and cost ≥ C_kD, and any other component is closed and costs ≥ 4C_F. So blocks with C(Z) < C* ("low" blocks) are connected to x and have fewer than C*/C_F links. They form one finite set, the same for all large Λ, with ρ ≤ r_0, where now ρ is measured from {x,y}.
Let f_Λ be the eigenfunction with g = V_Λ ≤ C_kD and M(f_Λ) = 1. On other blocks 1−g/C(Z) ≥ κ_0 := 4C_F/C* > 1−s.
*Mass stays low:* Σ|C(Z)−g|‖f_Z‖ ≤ 1−s gives low blocks a share ≥ 1−(1−s)/κ_0 > 0 of M.
*Mass stays near:* choose μ > 0 with 1−s_μ < κ_0. With the weight e^{μρ}, the same estimate gives κ_0W_high ≤ (1−s_μ)(W_high+e^{μr_0}). So W(f_Λ) is bounded uniformly in Λ.
Take boxes along which V_Λ → g_∞ := liminf V_Λ. Passing to a subsequence, every block of f_Λ converges. The limit f has M(f) ≤ 1 and f ≠ 0. In (C(Z)−V_Λ)f_Z = (2∇T_Λ·∇f)_Z with Z fixed, terms of T with more than K faces, or blocks of f with ρ > R, contribute arbitrarily little, uniformly in Λ. What is left uses finitely many tree terms and finitely many blocks of f. So the equation passes to the limit: L_∞f = g_∞f.
Cutting f to finitely many blocks shows that f is in the domain of H_∞. It is nonzero in L²(ω): f is a continuous function and satisfies |f| ≥ ε > 0 on some closed set of positive Haar measure given by finitely many links S, and there ω has density ≥ exp(−4|S|θ/C_F) with respect to Haar measure, because the terms of 2T that touch S have total size ≤ 2|S|θ/C_F in every box. So g_∞ is an eigenvalue of H_∞ and V_∞ ≤ liminf V_Λ. With (b) this is convergence. (d) follows from (b). ∎

**Open.** Convergence of V_Λ for large D at fixed λ (the range in (c) shrinks like 8/D). Existence of lim V_∞/D. The honest wording is "between C_ks and C_k per link", not "the string tension equals".

---
## 6. Numerical checks
(`python3 -B checks/cons_test.py`; bases are truncated, so these are floating-point checks, not proofs).

Run with OPENBLAS_NUM_THREADS=1, about 130 s. No bound was violated.

| Test | Result | Control that must fail |
|---|---|---|
| Bands, U(1): chain of 6, 3×2 sheet, cube, cube less a face, 4×4 torus; x = 0.05, 0.2, 0.34, 0.359 | counts 12, 12, 12, 12, 48 every time; levels inside the bands | "2F" gives 10 and 32 for the last two: fails |
| Bands, SU(2) two squares and three squares in a row (d = 2) | 2 and 3 levels near 3, next at 4.50 | "2F": fails |
| One square, SU(2) to SU(6), just below threshold | 1 or 2 levels; the second value is 10.00 for SU(4) | – |
| Pair bands, U(1), 2×2 sheet, D = 2, 3, 4 | 2, 3, 6 levels = number of shortest paths | – |
| Locality, chain of 6 U(1) squares, end link, orders 1–8 exact, rest by the proved remainder; R = 1–6 | tail below the bound; at x = 0.1, R = 3: 2.0e−7 against 9.3e−5 | "one more face reaches two links further", x^{2R}/(8bR(1−x)): fails for all R at x = 0.001 and 0.1 |
| Clustering, U(1) chain of 7, R = 0–5 | holds; at x = 0.3, R = 2: 3.0e−12 against 0.31 | first excited state in place of the vacuum: fails at x = 0.003 (R = 4, 5) and x = 0.01 (R = 5) |
| Clustering, SU(2) three squares, R = 1 | x = 0.01: below 1e−15 against 0.21; bound already 2.1 at x = 0.1, weak there | first excited state gives 0.33: fails at x = 0.001 and 0.01 |
| Box limit of ⟨cos θ⟩ and of V (D = 1), U(1) chain | x = 0.9: V = 0.983793, 0.983716, 0.983716 for 1, 2, 3 squares a side | – |

A first run of the torus count gave 45 at x = 0.2. That was the iterative eigenvalue routine missing repeated levels; full diagonalisation gives 48.
The true decay is far faster than the bounds, so the constants are safe but loose. The infinite-volume statements are proved on paper only.

**Limits.** Fixed spacing, strong coupling. Everything rests on the master theorem, including its Label Lemma.

**Added later the same day.** The string tension of the Wilson lines exists for all λ < λ_c: [STRING_TENSION.md](STRING_TENSION.md). The limit of V_∞/D itself is still open.
