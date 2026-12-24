# All energy levels at once, with a constant that does not depend on the box

**In plain words.** THEOREM.md bounds the lowest energy above the vacuum. The same inequality bounds the product of the lowest n energies, for every n. The loss is one factor s per level, and s is the same for every box. Fixed lattice spacing and strong coupling only.

## Setting
Everything is as in THEOREM.md: the same boxes, Hamiltonian, charges and λ_c. Let 0 < λ < λ_c and s = √(1 − λ/λ_c). Fix a box and one charge sector.

- E_1 ≤ E_2 ≤ … are the numbers E − E_0 for the eigenvalues E ≠ E_0 of H in the sector, with multiplicity.
- c_1 ≤ c_2 ≤ … are the numbers C(X) over the nonconstant blocks X of the sector. Each X is listed D_X times, where D_X is the dimension of the space of covariant functions in block X. These are the energies at λ = 0.

The numbers E_j are > 0, by (6) of THEOREM.md. What is left out on both sides has the same dimension: E = E_0 holds exactly for ψ times a covariant constant.

## Theorem
For every n (up to the number of levels, if the sector is finite-dimensional)

**E_1E_2⋯E_n ≥ sⁿ c_1c_2⋯c_n.**

**Consequences.**
- (a) E_n ≥ s·(c_1c_2⋯c_n)^{1/n}. For n = 1 this is the floor of THEOREM.md.
- (b) If Φ is increasing on (0,∞) and x ↦ Φ(e^x) is convex, then Σ_{j≤n}Φ(1/E_j) ≤ Σ_{j≤n}Φ(1/(s c_j)) for every n. Two cases, also for the full sums: ΣE_j^{−p} ≤ s^{−p}Σc_j^{−p} for p > 0, and Π(1 + z/E_j) ≤ Π(1 + z/(s c_j)) for z > 0.

## Proof
All spaces are over the complex numbers.

**1. The space.** Let B_X be the space of covariant functions in block X with the trace norm of THEOREM.md, step 1. Its dimension is D_X < ∞. Let B be the ℓ¹-sum of the B_X over the nonconstant blocks X of the sector, so ‖h‖ = Σ_X‖h_X‖. B is complete. C⁻¹ multiplies B_X by 1/C(X), so it is bounded on B.

**2. The operator A.** For h in a single B_X put Ah = 2P(∇T·∇C⁻¹h), where P removes the constant block. T is neutral, so Ah lies in the same sector. Apply (2) of THEOREM.md with F = h/C(X), G = T, and then (5):

‖Ah‖ ≤ 2b Σ_{e∈X}C_e(X)(‖h‖/C(X))·θ = 2bθ‖h‖ = (1 − s)‖h‖.

A linear map given on the summands of an ℓ¹-sum with a common bound extends uniquely to B with that bound. So **‖A‖ ≤ 1 − s < 1** on all of B. Hence 1 − A is invertible and ‖(1 − A)⁻¹‖ ≤ 1/s. Put G = (1 − A)⁻¹C⁻¹.

**3. Eigenvectors.** Let φ_1, φ_2, … be orthonormal eigenfunctions of H for E_1, E_2, …, and f_j = φ_j/ψ. Each f_j is smooth, so h_j = Cf_j lies in B. The equation Cf_j − 2∇T·∇f_j = E_jf_j determines the constant block of f_j; applying P leaves

(1 − A)h_j = E_jC⁻¹h_j, that is, **Gh_j = h_j/E_j**.

For the smooth f_j the series for 2∇T·∇f_j converges absolutely in the norm, so it agrees with Ah_j. The h_j are linearly independent. Indeed Σa_jh_j = 0 means that Σa_jf_j is constant, so Σa_jφ_j is an eigenfunction for E_0. It is also orthogonal to all those, so every a_j = 0.

**4. Tensor powers.** Let Bⁿ be the n-fold projective tensor product of B, with its norm π, and Λ ⊂ Bⁿ the closed subspace of antisymmetric tensors. If S is a bounded operator on B, then S⊗…⊗S is bounded on Bⁿ with norm at most ‖S‖ⁿ, and it maps Λ into itself. So (1 − A)⁻¹⊗…⊗(1 − A)⁻¹ has norm at most s⁻ⁿ on Λ.

The projective product of ℓ¹-sums is, with equal norm, the ℓ¹-sum of the components B_{X_1}⊗…⊗B_{X_n}. On such a component C⁻¹⊗…⊗C⁻¹ is the number 1/(C(X_1)⋯C(X_n)). Let u ∈ Λ have a nonzero component there. If X occurs k times among the X_i, that component is antisymmetric in k slots with values in B_X, so k ≤ D_X. Therefore the C(X_i) are n different entries of the list c_1, c_2, …, and their product is at least c_1⋯c_n. This holds for every nonzero component, so π(C⁻¹⊗…⊗C⁻¹u) ≤ π(u)/(c_1⋯c_n) for u ∈ Λ.

Together: on Λ, G⊗…⊗G has norm at most 1/(sⁿc_1⋯c_n).

**5. End.** Let w = Σ_σ sgn(σ) h_{σ(1)}⊗…⊗h_{σ(n)} ∈ Λ. By Hahn–Banach there are bounded functionals ℓ_i on B with ℓ_i(h_j) = δ_ij. The functional ℓ_1⊗…⊗ℓ_n is bounded on Bⁿ and equals 1 on w, so w ≠ 0. By step 3, (G⊗…⊗G)w = w/(E_1⋯E_n). An eigenvalue is at most the norm, so 1/(E_1⋯E_n) ≤ 1/(sⁿc_1⋯c_n). ∎

**Consequences.** (a) E_n is at least the geometric mean of E_1, …, E_n. (b) The sequences log(1/E_j) and log(1/(s c_j)) are decreasing, and every partial sum of the first is at most that of the second. By the Weyl–Pólya inequality this passes to sums of any increasing convex function, here x ↦ Φ(e^x). For the full sums let n → ∞.

## Limits
- **Not proved:** E_k ≥ s c_k for each k ≥ 2. It does not follow from the bound on A alone. Take C = diag(1, 5/2), s = 1/2 and A with rows (0, 1/100), (−1/2, 49/100). The columns of A have ℓ¹-norm 1/2. Yet (1 − A)C has the eigenvalues 1.0575 and 1.2175, and s c_2 = 1.25.
- **In a small box it is automatic.** The plaquette term is ≥ 0, so min–max gives E_k ≥ c_k − E_0, with E_0 ≤ λN·(number of faces). This already gives E_k ≥ s c_k whenever c_k ≥ E_0/(1 − s). The Theorem adds something in large boxes, where E_0 grows with the volume and s does not.
- At λ = λ_c the statement is empty (s = 0). For U(1) use the constants given in THEOREM.md. Fixed spacing and strong coupling only.

**Added later the same day.** One-by-one bounds for SU(2) and SU(3) on a shorter range: [LEVELS_ONE_BY_ONE.md](LEVELS_ONE_BY_ONE.md).
