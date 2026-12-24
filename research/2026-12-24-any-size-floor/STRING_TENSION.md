# The string tension of the Wilson lines exists, on the whole range

> The results stand. The proof of (b) and (c) is completed, and the limit of V∞/D along an axis is now proved, in [STRING_TENSION_v2.md](STRING_TENSION_v2.md).

**Jeromie Beasley** — 24 December 2026

**In plain words.** Pull a quark and an antiquark apart along a straight line. [CONSEQUENCES.md](CONSEQUENCES.md) traps the energy per link between two numbers, but left open whether it settles to one value. For the energy read off from Wilson lines it does. The argument joins two pieces: the reflection argument of Bachas, in the form given by Daugherty, Ward and Ryan, and the floor and infinite-lattice limit proved here. They have this for N ≥ 3 in three dimensions and, for SU(3), λ ≤ 0.05. Here it holds for every N ≥ 2, every d ≥ 2 and all λ < λ_c, which is 2/15 for SU(3).

## Statement
Let 0 < λ < λ_c, s = √(1 − λ/λ_c), and H_∞, ω the Hamiltonian and vacuum of the infinite lattice (Theorem 4 of CONSEQUENCES.md). Let W_R be the fundamental Wilson line along R links in a lattice direction, and

G_R(t) = (1/N) Σ_ij ⟨W_{R,ij}, e^{−tH_∞} W_{R,ij}⟩,  V_W(R) = −lim_{t→∞} (1/t) log G_R(t).

Then
- **(a)** s C_F R ≤ V_W(R) ≤ C_F R.
- **(b)** V_W is concave in R, so V_W(R)/R and V_W(R+1) − V_W(R) never increase.
- **(c)** **The limit σ = lim V_W(R)/R exists and s C_F ≤ σ ≤ C_F.** For SU(3) in three dimensions, (4/3)√(1 − 7.5λ) ≤ σ ≤ 4/3.
- **(d)** The gap m_∞ on gauge-invariant states satisfies m_∞/σ ≥ 4s.

## Proof
**(a)** In an open box, W_Rψ has norm one and lies in the sector of a quark and an antiquark R links apart. By THEOREM.md (ii) all energies there are at least s C_F R above the vacuum, so G_R(t) ≤ e^{−sC_F R t}. Its mean energy is exactly C_F R (THEOREM.md, step 8), so Jensen's inequality gives G_R(t) ≥ e^{−C_F R t}. Theorem 4(c) of CONSEQUENCES.md, in its version with charges, carries both to the infinite lattice.

**(b)** In a box symmetric under a reflection, the space–time path measure of H is reflection positive, for hyperplanes through sites and for hyperplanes that cut links in half (Theorem 23(b) and Lemma 57 of Daugherty, Ward and Ryan). The proof uses only that the heat kernel and the plaquette weights are positive combinations of characters, which holds for every λ > 0, N and d. The Cauchy–Schwarz inequality for the reflected form gives G_{(p+q)/2}(t)² ≤ G_p(t)G_q(t) for p, q of equal parity. The limit of the boxes does not depend on their shape, so symmetric boxes may be used. With p = R − 1, q = R + 1, take logarithms, divide by t and let t → ∞.

**(c)** A non-negative concave function that vanishes at 0 has V_W(R)/R non-increasing. By (a) it stays between s C_F and C_F.

**(d)** m_∞ ≥ 4C_F s by Theorem 4(d), and σ ≤ C_F. ∎

## Limits
- V_W(R) is the lowest energy that the Wilson line *sees*. It is at least the lowest energy V_∞ of the whole sector. Whether the two are equal is open, and so is the limit of V_∞/D.
- No value of σ is computed, only an interval.
- Fixed lattice spacing and strong coupling only.
