# Two correlators for a pair of lattice loops

**Jeromie Beasley** — 24 December 2026

## What this is

How much does a fused loop say that its two halves do not? This report computes,
exactly, two correlators for a pair of loops in lattice gauge theory with small
finite gauge groups: the ordinary covariance of the two separate loops, and the
difference between the two ways of fusing them into one loop. Everything here is
about a thin finite lattice. It says nothing about the continuum limit or the
Yang-Mills mass gap.

## Background

In July 1953 Pauli worked out a non-Abelian gauge theory from a Kaluza-Klein
construction, including its field strength. He did not publish it, seeing no way
to give the vector mesons a mass, and in February 1954 he asked Yang at a
Princeton seminar what the mass of the field was (N. Straumann,
[arXiv:gr-qc/0012054](https://arxiv.org/abs/gr-qc/0012054), which also notes an
earlier appearance of the field strength in Klein's work of 1938).

The loop side of the question goes back to Mandelstam. Traces of Wilson loops
obey identities that depend on the size of the matrices, and Giles proved that,
for the group U(N), traces satisfying these constraints come from N x N matrices
(see the review [arXiv:hep-th/9403006](https://arxiv.org/abs/hep-th/9403006)).
So what a fused loop adds depends on the dimension of the matrices.

## The lattice and the symbols

The lattice is a row of L unit cubes, so its vertices form a 2 x 2 x (L+1) grid.
Every link carries an element of a finite group G, given as a matrix. Every
square face (plaquette) of the lattice is weighted by exp(beta Re chi(x)), where

- x is the product of the four link matrices around the face,
- chi is the trace,
- beta is a positive number, the coupling.

Loops A and B are the two end squares, L cubes apart. The holonomy of a loop is
the ordered product of its link matrices. V is the holonomy of A. W is the
holonomy of B carried back to A along a path P, a straight line of links along
one edge of the tube. d = chi(identity) is the matrix size, E is the average
over the lattice with the weight above, and a bar is complex conjugation.

| name | definition | meaning |
|---|---|---|
| Cov | E[chi(V) conj chi(W)] - E chi(V) conj E chi(W) | covariance of the two separate loops |
| C | E chi(V W) - E chi(V) E chi(W) / d | fused loop, same orientation |
| C_rev | E chi(V W^-1) - E chi(V) conj E chi(W) / d | fused loop, B reversed |
| D | E chi(V W^-1) - E chi(V W) | difference of the two fusings |

Reversing one loop changes the sign of D, so only its size |D| is used.

The groups are Q8 (the quaternion group, 8 elements, 2 x 2 matrices of
determinant 1), 2T (the binary tetrahedral group, 24 elements, also 2 x 2 of
determinant 1), S3 (the six symmetries of a triangle, 2 x 2), A4 (the twelve
rotations of a tetrahedron, 3 x 3) and the cyclic groups Z3 to Z8 (N-th roots of
unity, 1 x 1).

## Method

Set the links that run along the tube to the identity (a choice of gauge). Each
cross-section square then has a holonomy, and summing over the links of the next
square turns the problem into a chain on that holonomy alone. The new square's
links are the old ones times independent random elements a with weight
exp(beta Re chi(a)). That weight is unchanged by conjugation and inversion, so
the new holonomy is the old one multiplied by four independent such elements.
One step is therefore a |G| x |G| matrix, and any separation L is computable
without sampling.

Two checks: the chain agrees with a direct sum over all |G|^8 settings of one
cube's face links to within 5e-15 (Q8, S3, A4, Z3, Z4), and the formulas used for
long separations agree with the direct definitions to within 7e-15 for L up to 3.

## Results

**1. An exact identity for 2 x 2 matrices of determinant 1.**
The Cayley-Hamilton theorem gives chi(VW) + chi(VW^-1) = chi(V) chi(W) for every
pair of such matrices. Hence, for Q8, 2T and SU(2),

    C + C_rev = Cov

at every coupling and separation. The same expression does not hold for the S3
matrices (some have determinant -1) or for the 3 x 3 matrices of A4: at beta = 1,
the largest value of |C + C_rev - Cov| over L = 1, 2, 3 is 0.073 for S3 and
0.059 for A4.

**2. Removing the sides of the tube.**
If the side faces are removed from the weight, the two loops are independent and
the frame carried by the path is uniformly random. Then C, C_rev and D all
vanish exactly for Q8, S3, A4 and 2T, whose matrices are irreducible (they leave
no smaller subspace invariant). For Z3 and Z4 they vanish too. Numerically the
largest value over beta up to 3 is 4.0e-15.

**3. A lattice identity for the cyclic groups.**
For Z_N write every link and loop as an integer modulo N. Adding the oriented
side faces of the tube gives A - B (mod N), where A and B are the integers of the
two loops: the interior edges cancel in pairs. Random tests (50000
configurations each, N = 3, 4, 5, 7 and L = 1, 2, 5, 9) show no violation. The
control with A + B in place of A - B fails at the expected rate: about 2/3, 1/2,
4/5 and 6/7 for N = 3, 4, 5, 7. This identity alone does not determine any decay
rate.

**4. Decay rates.**
The running rate at separation L is m = ln( |X(L-1)| / |X(L)| ), with X either
Cov or D.

![Cov and D](fused_loop_channels_v2.png)

Panel a: |Cov| and |D| against separation for Q8 at beta = 1. Panel b: the two
rates for each case, read at L = 20.

| group | beta | m(Cov) | m(D) | m(D) - m(Cov) |
|---|---|---|---|---|
| Q8 | 1.00 | 2.3327 | 3.1321 | 0.799 |
| Q8 | 1.25 | 2.0704 | 2.8982 | 0.828 |
| A4 | 1.00 | 2.2293 | 3.2578 | 1.028 |
| S3 | 1.00 | 2.1445 | 3.7274 | 1.583 |
| 2T | 1.00 | 3.7562 | 3.4997 | -0.256 |
| Z3 | 1.00 | 2.6280 | 3.3069 | 0.679 |
| Z4 | 1.00 | 3.3481 | 3.3481 | 0 |
| Z5 | 1.00 | 3.3574 | 3.3574 | 0 |
| Z6 | 1.00 | 3.3557 | 3.3557 | 0 |
| Z7 | 1.00 | 3.3551 | 3.3551 | 0 |
| Z8 | 1.00 | 3.3551 | 3.3551 | 0 |

The cyclic rows are read at L = 60, where the two rates have come together for
Z4 to Z8 (at L = 20 they still differ by up to 0.003).

So D has no fixed place relative to Cov. It decays faster than Cov for Q8, A4,
S3 and Z3, at the same rate for Z4 to Z8, and more slowly for 2T.

## Reading the two cases

**Cyclic groups.** V and W are numbers and the path drops out. Splitting chi into
real and imaginary parts, Cov is the sum of the real-real and imaginary-imaginary
covariances, and D is twice the imaginary-imaginary one. D is therefore one part
of the ordinary covariance, not a separate observable. In Z4 the two parts are
equal. As a result the product without conjugation,
E[chi(V) chi(W)] - E chi(V) E chi(W), vanishes (to roundoff) while Cov does not
(0.0277 at L = 1, beta = 1). The conjugate is essential for complex characters.

**Matrix groups with real trace (Q8, 2T, S3, A4).** Here C and C_rev each split
into the covariance term Cov/d and a remainder built from the traceless parts
V0 = V - (chi(V)/d) I and W0:

    C = F + Cov/d,      C_rev = F_rev + Cov/d,      D = F_rev - F
    F = E chi(V0 W0),   F_rev = E chi(V0 W0^-1)

For Q8 and 2T, F = -F_rev, so D = 2 F_rev. F and F_rev depend on the path. They
are correlators with a colour charge sitting at the corner where the path
attaches, and states with such a charge are not among the states that two
separate closed loops can reach. A decay rate of D is therefore a property of
the loops together with the path, not a mass of the gauge-invariant theory, and
an exponential fit does not single out one state. In a tube two squares wide, the
value of F for S3 does depend on where the path runs (see the conferral report).

Fused-loop correlators joined by a path are standard lattice tools: see the
connected correlator in [arXiv:1903.10463](https://arxiv.org/abs/1903.10463) and
the field-strength correlator in
[arXiv:hep-lat/9808056](https://arxiv.org/abs/hep-lat/9808056).

## What is not established

- The groups are finite and the lattice is one square wide. Q8 and 2T lie inside
  SU(2), but no continuum limit is taken and this is not a gap proof.
- The rates are computed at the couplings listed. No law for them is claimed.
- SU(2) and SU(3) themselves are not computed.

## Files

- `two_channels_v2.py` — the whole computation
- `fused_loop_channels_v2.csv` — every quantity at L = 1 to 20 for all cases
- `two_channels_v2_checks.json` — the checks quoted above
- `fused_loop_channels_v2.png` — the figure

## AI use

Claude, GPT, Open Math and Grok assisted this work and are credited equally. The ideas and direction are Jeromie Beasley's.
