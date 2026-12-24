# The sign the floor forgets: charge conjugation and reflection

**Jeromie Beasley** — 24 December 2026. AI-assisted; attacked by a second agent, nothing broken. Theorem C is replaced by the stronger form in [STRONGER_FLOOR.md](STRONGER_FLOOR.md). Conditional on THEOREM.md.

**In plain words.** The vacuum looks the same when every U is replaced by its complex conjugate. So every neutral state is either even or odd under that swap, and Im tr U_f is the simplest odd reading. The floor treats both kinds alike. Reading them apart splits the first band exactly in half, gives a ceiling for the odd gap with nothing to subtract, and shows which kind is lower. It also led to a better floor for small coupling. Fixed spacing and strong coupling only.

Notation as in THEOREM.md and CONSEQUENCES.md: x = λ/λ_c, s = √(1−x), 2bθ = 1−s, c = 4C_F. Conjugation is (𝒞f)(U) = f(Ū). R = Re tr U_f, I = Im tr U_f. ⟨·⟩ is the average in the squared vacuum. For U(1) put C_F = b = 1.

## 1. The first band splits into Q even and Q odd levels. PROVED
**Theorem A.** N ≥ 3 or U(1), and λ in the range of Corollary 1 (λ < (9/25)λ_c; N = 4: (13/49)λ_c). Of the 2Q levels in [cs, c(2−s)], exactly Q are even and Q are odd. For SU(2) there is no odd neutral state at all.

*Proof.* Conjugation is an automorphism of the group. It keeps C and S, so it commutes with H. The vacuum is the only positive ground state, so it is even. Block X goes to X̄. At λ = 0 the band is spanned by tr U_γ and its conjugate, γ over the Q closed 4-link paths. For N ≥ 3 these are independent. The sums (Re tr U_γ) are even and the differences (Im tr U_γ) are odd: Q each. In each parity sector separately, the ordered levels are continuous in λ, and the empty window above the band stays open. So neither count can change.
For SU(2), Ū = σ₂Uσ₂, which is a gauge change with the same σ₂ at every site. So 𝒞 is the identity on neutral states. ∎

This also corrects a possible misreading: the odd half exists only for N ≥ 3 and U(1).

## 2. Ceiling for the odd gap. PROVED
Let f be a face with four different links. For N ≥ 3, by the completeness relation of the t^a,

- |∇I|² = N + Re tr U_f² − (2/N)R²
- |∇R|² = N − Re tr U_f² − (2/N)I²

For U(1): 4cos²θ_f and 4sin²θ_f.

Since the squared vacuum is even, ⟨I⟩ = 0 exactly, for every λ > 0 and every box. Hence

**odd gap ≤ ⟨N + Re tr U_f² − (2/N)R²⟩ / ⟨I²⟩**, for every λ > 0.

*Proof.* Iψ is odd, so it is orthogonal to the vacuum. Its energy above the vacuum is ⟨|∇I|²⟩/⟨I²⟩ by equation (6). ∎ The even case needs ⟨R²⟩ − ⟨R⟩² below the line.

**Explicit numbers, the same for every box.**
- For x in the range of Corollary 1: odd gap ≤ c(2−s) (Theorem A).
- For all λ ≤ λ_c: **both the odd and the even gap are ≤ 4C_F·exp(4N²(1−s)/(N+2))**; for U(1), ≤ 4exp(2(1−s)).

*Proof of the second.* Fix all links except one link e of f. By (5), the part of T that contains e is at most θ/C_F in size. So the squared vacuum, as a function of U_e, varies by a factor of at most K = e^{4θ/C_F}, and 4θ/C_F = 4N²(1−s)/(N+2) because bC_F = (N+2)/(2N²). For fixed other links and U_e uniform, U_f is uniform, with means of |∇I|² and I² equal to 2C_F and ½. The ratio is therefore at most K·4C_F. For the even gap use the minimum over constants a of ⟨(R−a)²⟩, which obeys the same bound. ∎
This is weak near λ_c (7144 for SU(3) at x = 1). An explicit bound for λ > λ_c is OPEN.

## 3. Which is lower, odd or even?
**One square, exact expansion. PROVED** (perturbation theory of a finite-multiplicity level), CHECKED by diagonalisation. Lowest odd level minus first even level:

| N | difference | why |
|---|---|---|
| 3 | **+λ** + O(λ²) | F⊗F contains F̄, so the levels are 16/3 ± λ/2 above the vacuum at first order |
| 4 | **+(1/5 − 2/255)λ²** + O(λ³) = +0.19216 λ² | F and F̄ both reach the six-dimensional Λ² |
| ≥ 5 | **−N λ²/(2(N⁴−1))** + O(λ³) | the even state is pushed up by the vacuum more than it is pushed down by the adjoint |

So "odd above even" is true for SU(3) and SU(4) and BROKEN for N ≥ 5 on one square at small λ. At larger λ the order turns round (CHECKED only): at λ ≈ 0.370 for N = 5 and λ ≈ 2.980 for N = 6. SU(3) stays odd-above-even on the whole grid 0.01 to 50.

**Many squares, SU(3). PROVED, uniform in the box.**
**Theorem B.** Suppose every closed 4-link path is the edge of a face of the box. Put r = c[(1−s−x/2) + (1−s)²/(s − g₊/(6C_F))], g₊ = c(2−s), where the last denominator is positive. Then all Q odd levels lie within r of c + λ/2 above the vacuum, and all Q even levels within r of c − λ/2. As x → 0, r = (7/8)c x² + O(x³). In particular **every odd level of the band lies above every even one** for x < 0.0138 in three dimensions (λ < 0.0018) and x < 0.0268 in two (λ < 0.0071), in every such box. Proof in section 4. The range is small because the estimate is crude.

**Many squares, N ≥ 4, order λ². PROVED for each fixed box as λ → 0**; the remainder is not shown uniform in the box. In units of λ²/4 put

α = N/(2(N²−1)(2N²−1)), β = N/(2(N²−1)(4N²−9)), δ = 2N/(N⁴−1) (for N = 4 subtract 4/5 from δ).

Two faces sharing a link are joined by the amplitude −α if they run through it in opposite directions and −β if in the same direction. So, up to one shared constant,

- even levels: eigenvalues of δ − (α+β)(D + A)
- odd levels: eigenvalues of −(α+β)D − (α−β)A′

A is the neighbour matrix of the faces, D the number of neighbours, A′ is A with a minus sign for each pair running the same way through the shared link.
*Derivation.* The product of the two faces has, on the shared link, the pieces z with weight p_z and energy 4C_F + 2D_z above the starting state. The return through the vacuum gives 1/(4C_F) with the other sign. So α = Σp_z/(4C_F+2D_z) − 1/(4C_F) over F⊗F̄, and β the same over F⊗F. Both are positive. Disjoint faces cancel exactly.

*Results* (periodic cube, side even and ≥ 6, or as stated):
- **d ≥ 3, every N ≥ 4: the lowest even level is below the lowest odd one.** Even: δ − n(α+β) with n = 4(2d−3). Odd: at least −n(α−β). The difference is 2nβ − δ, positive because 2(2d−3)(N²+1) > 4N²−9.
- **d = 2, N ≥ 5: the lowest odd level is below the lowest even one**, because now 8β < δ. The same holds for every flat open sheet and for the surface of one cube. For N = 4 even is lower.

So the odd level can be the gap itself. The order depends on N, on the dimension and on the number of neighbours.

## 4. Can the floor be sharpened for each parity?
**λ_c: not by this route.** λ_c is where the series for T is shown to converge. T is the one vacuum shared by both sectors, so the parity of f cannot move it. The vacuum itself is even, and the averaging q̄ already uses that.

**The averaging q̄: neither better nor worse.** f of either parity has ‖f_X̄‖ = ‖f_X‖. Averaging over X as well gives the same q̄, since q(r̄,s) = q(r,s̄). There is one true extra cancellation for odd f: the constant and adjoint outputs of a face with itself vanish (χ_F χ̄_F − χ̄_F χ_F = 0). It does not survive at a link where f and the face are different loops, so it gives no better bound link by link.

**The coefficient of the floor: yes, for both parities. PROVED**
**Theorem C (quadratic floor).** Let c₂ be the second neutral value, 6C_F (N = 4: 10), and e the first-order shift: e = 0 for U(1), SU(2) and N ≥ 4. For SU(3) take e = −λ/2 for even states; for odd states e = +λ/2 if every 4-link path is the edge of a face, else e = 0. Let e⁺ = max(e,0). If s > (c+e⁺)/c₂, every level g above the vacuum in the sector satisfies

**g ≥ c + e − c[(1−s−x/2) + (1−s)²/(s − (c+e⁺)/c₂)].**

For N ≠ 3 this is c(1 − (7/8)x² + …) (N = 4: 1 − (9/8)x²), where the old floor is c(1 − x/2 − …). With e = 0 it beats c√(1−x) for x < 0.293 (N = 4: 0.227). For larger x keep the old floor. For SU(3), d = 2, x = 0.1: old 5.060, even 5.263, odd 5.290.

*Proof.* If g ≥ c + e⁺ there is nothing to show. Otherwise split f into f₁ (blocks on one 4-link path with label F or F̄) and f_h (all other nonconstant blocks, C ≥ c₂). Let a = M(f₁) and h = M(f_h).
1. *High blocks.* (1 − g/c₂)h ≤ (1−s)(a+h) by (F1), so a > 0 and h/a ≤ (1−s)/(s − g/c₂).
2. *Low blocks.* The equation is (c−g)f₁ = low part of 2∇T·∇f. Split T into λS/(4C_F) and the rest T′. By the majorant, Σ_{X∋e}C_e‖T′_X‖ ≤ θ − θ₁λ, and 2bθ₁λ = x/2. So T′ acting on f₁ contributes at most (1−s−x/2)a. All of T acting on f_h contributes at most (1−s)h.
3. *λS acting on f₁.* A face sharing one link with the path gives a block with at least 6 nontrivial links. Two different closed 4-paths never share two links. So only the path's own face can give a low block, through F⊗F ∋ F̄. That happens only for N = 3. There D = −2/3 on each of 4 links, so the low part of ∇R·∇R is (4/3)R and of ∇R·∇I is −(4/3)I. With the factor 2λ/(4C_F) = 3λ/8 this is +(λ/2)f₁ for even and −(λ/2)f₁ for odd.
4. So (c+e−g)a ≤ c[(1−s−x/2)a + (1−s)h]. Insert step 1. ∎
*Theorem B* is the same proof with absolute values and g ≤ g₊ from the band theorem.

## 5. The other forgotten sign: reflection
Turning a face over sends U_f to its inverse. So R is unchanged by every lattice symmetry, while I changes sign when the direction round the face is reversed. I behaves like a magnetic field component. The floor sees neither sign.

**Theorem D. PROVED.** Periodic cube, side even ≥ 6, 0 < λ ≤ λ_c, N ≥ 2 (U(1) too). Consider neutral states unchanged by all translations.
- **(a)** If the state is odd under inversion x → −x of all axes, then **E − E₀ ≥ 6C_F√(1−λ/λ_c)**.
- **(b)** The same bound holds for charge-odd states unchanged by the half-turns about the lattice axes (d ≥ 3), and for d = 2 for charge-odd states unchanged by a reflection of one axis.

*Proof.* Such states stay in their sector, so step 6 of the master proof runs with c the least C(X) among blocks that occur in it. (a) Inversion and a translation map each square to itself and keep its direction round. So the coefficient a_r of tr_r U_γ satisfies a_r = −a_r. (b) The half-turn about an in-plane axis, with a translation, maps the square to itself reversed: a_r = a_r̄. Charge-odd gives a_r̄ = −a_r. In both cases blocks on 4-link paths vanish, for every label r, and the next blocks have at least 6 links. ∎
In (a) the value 6C_F is reached at λ = 0 in d ≥ 3 by two squares joined at a right angle.

So reading the sign can raise the floor by half, but only in sectors where the sign forbids a single face.

## 6. What is known
Charge parity of glueballs, Im tr U_f as the odd (1⁺⁻) operator, the first band with 0⁺⁺ and 2⁺⁺ even and 1⁺⁻ odd, strong-coupling series for them, and the energy-weighted sum rule are known physics. No literature was searched for the box-independent inequalities.

## 7. Checks
`check_odd.py`, run through the science tool; kill conditions are at the top of the file. None fired.
- One square, SU(3) to SU(6), 630/560/495/462 characters. (odd−even)/λ = 0.9996 at λ = 0.02 for SU(3). (odd−even)/λ² = 0.19215 for SU(4), −0.0023166 for SU(6), predicted 0.192157 and −0.0023166. SU(5): −0.00395, −0.00390, −0.00379 at λ = 0.005, 0.01, 0.02, going to the predicted −0.0040064.
- Sum rule direct against the gradient formulas: agree to 4e−15. Odd ceiling for SU(3) at x = 1: 5.47184 against the exact 5.47124.
- Theorems B and C contain every exact one-square level tested, 24 cases.
- The second-order matrices against full diagonalisation of U(1) sheets of 1, 2, 3 and 4 squares (there α = 1/4, β = −1/12): agree to about 1e−4. The SU(N) values of α, β were checked only as algebra, not by diagonalising two SU(N) squares.
- Theorems A and D were not tested numerically beyond one square and the U(1) sheets.

One square with one face is a weak test of box-independent claims.

## Open
- Order of the lowest odd and even level up to λ_c, and the uniform remainder for N ≥ 4.
- A box-independent explicit ceiling beyond λ_c.
- A parity-dependent improvement of λ_c would need a proof of the floor that does not pass through T.
