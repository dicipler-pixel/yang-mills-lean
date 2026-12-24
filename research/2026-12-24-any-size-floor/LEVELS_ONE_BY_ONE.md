# Every single energy level, one by one, for SU(2) and SU(3)

> Referee check, 24 December: the bounds stand, given the imported polynomials. Read "(both the map and its inverse) stretch no length by more than θ^(−1/2)". Leave the vacuum out of both lists. The line joining this to THEOREM.md needs open boxes, or periodic cubes with even side at least 10. For the gap itself use [STRONGER_FLOOR.md](STRONGER_FLOOR.md) and [CEILING.md](CEILING.md), which are better.

**Jeromie Beasley** — 24 December 2026

**In plain words.** [LEVELS.md](LEVELS.md) bounds the *product* of the lowest n energies and leaves open whether each level obeys a bound by itself. On a shorter range of λ the answer is yes, from above and from below. The tool is the transport map of Daugherty, Ward and Ryan, fed with the sharper constants they proved for SU(2) and SU(3) but did not use there. Their level comparison starts at SU(3) and stops at λ = 0.05. This one includes SU(2) and carries SU(3) to λ = 0.1.

## Statement
Three dimensions; open boxes, and periodic boxes with every side at least 9. H = C + λΣ(N − Re tr U_f). In any sector of static charges let c_k be the k-th energy at λ = 0 and E_k the k-th energy above the vacuum, both with multiplicity. Then

**θ c_k ≤ E_k ≤ c_k/θ for every k,**

with θ depending only on N and λ:

| SU(2): λ | θ | SU(3): λ | θ | θ in their Theorem 21 |
|---|---|---|---|---|
| 0.01 | 0.830 | 0.01 | 0.937 | 0.914 |
| 0.02 | 0.649 | 0.025 | 0.840 | 0.768 |
| 0.03 | 0.448 | 0.05 | 0.667 | 0.473 |
| 0.04 | 0.169 | 0.08 | 0.422 | – |
| 0.041 | 0.118 | 0.1 | 0.119 | – |

θ stays positive up to λ = 0.0420 for SU(2) and 0.1018 for SU(3). Values are rounded down.

Together with [THEOREM.md](THEOREM.md): **E_k ≥ max(θ c_k, c_1√(1 − λ/λ_c))**.

## Proof
Write ψ for the vacuum, w = −2 log ψ, R_w for the matrix of its ordered second derivatives in the link frames, and ρ = N/4 for the Ricci curvature of the group. In their notation b/a = λN.

1. **Transport** (their Lemmas 51, 52 and Proposition 53). If ‖R_w‖ ≤ r at every configuration and 2r < ρ, there is a gauge-equivariant map between the vacuum measure and the uniform measure that stretches no length by more than θ^(−1/2), with θ = 1 − 2r/ρ. Comparing the two quadratic forms level by level gives the displayed inequalities. Nothing in that argument needs N ≥ 3; they use N ≥ 3 only to obtain r.
2. **The bound r.** Split w = S + u, S their fourth-order trial function. Then ‖R_w‖ ≤ ‖R_S‖ + ‖R_u‖. Their Section 12 proves ‖R_S‖ ≤ Q_op for N = 2, 3, and their Theorem A″ proves ‖R_u‖ < K* whenever the two inequalities (12.4) hold for all smaller couplings.
3. **Choice of barriers.** The left sides of (12.4) increase with the coupling and the right sides decrease. So it is enough that they hold at the coupling in question, with G*, K* chosen for that coupling. The program takes the smallest K* that closes them, checks both in exact fractions, and returns θ = 1 − 2(Q_op + K*)/ρ. ∎

`checks/levels_transport.py` first confirms that their own printed barriers close at the ends of their Theorems 9 and 10, and that a coupling beyond the range fails.

## What this rests on
- **Their numbers.** The polynomials for Q_op and the remainders come from their certified lattice sums (Corollary 19 and Proposition 27 of version 1.4.1). Those sums were not replayed here. If one is wrong, the table above changes.
- **A weak test.** On one square, the first 12 levels at λ = 0.041 (SU(2)) and 0.1 (SU(3)) lie within 1 % of their λ = 0 values, far inside the allowed interval.
- **Still open.** One-by-one bounds on the rest of the range, λ up to 3/32 and 2/15, and the constant s in place of θ.

Fixed lattice spacing and strong coupling only.
