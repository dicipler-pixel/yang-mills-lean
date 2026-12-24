# Conferral: what two loops share through the path between them

**Jeromie Beasley** — 24 December 2026

The question: if the connection between two loops is cut, what is left of the
thing they share? Does each loop know it is part of a whole? Everything below is
for small finite gauge groups on small finite lattices.

## 1. The quantity

Every link of a lattice carries an element of a group, written as a d x d matrix.
chi is the trace and E the average with weight exp(beta Re chi(x)) on every
square face with holonomy x (the ordered product of its link matrices); beta is
the coupling. A and B are two closed loops with no common link or vertex, P is a
path of links from A to B, U_A and U_B are the loop holonomies, and W = P U_B
P^-1 is B carried back to A. Write V = U_A. The **conferral** is

    C = E chi(V W) - E chi(V) E chi(U_B) / d

The first term is the two loops fused into one through the path. The second is
what the two loop averages would predict.

## 2. When it vanishes exactly

Suppose (i) chi is irreducible (the matrices leave no smaller subspace
invariant), (ii) the path matrix P is uniformly (Haar) distributed and
independent of the two loops, and (iii) U_A and U_B are independent of each
other. Then C = 0.

Proof: by Schur's lemma, the average of P U_B P^-1 over uniform P is
(chi(U_B)/d) I. So E chi(V W) = E[chi(V) chi(U_B)] / d by (ii), and (iii)
factorises that into E chi(V) E chi(U_B) / d.

On a lattice, all three conditions on the path and loops hold when A and B sit in
two parts of the weight that share nothing, joined only by a link that appears in
no face. Condition (iii) cannot be dropped: with a free path but a direct weight
exp(g chi(V) chi(W)) added between the loops, S3 at beta = 1 gives C = +0.081 for
g = 0.3 and C = -0.260 for g = -0.3. The argument uses only Haar averaging, so it
applies to compact groups such as SU(2) and SU(3) as well.

The identity behind it, average over x of chi(a x b x^-1) = chi(a) chi(b) / d,
was checked on all 36 pairs (a, b) of S3 (worst error 2e-16).

## 3. What the computation gives

All results are exact sums, with no sampling. The groups are S3 (symmetries of a
triangle), Q8 (quaternion group), 2T (binary tetrahedral group), A4 (rotations of
a tetrahedron, 3 x 3) and the cyclic groups Z3, Z4 (1 x 1). The main geometry is
a row of L unit cubes with A and B the two end squares and P along one edge.

**Cut.** With the side faces removed, |C| is at most 4e-15 for all six groups
and all couplings up to 3. Two squares joined by one bridge link, summed over all
6^9 link settings for S3, give |C| below 4e-16.

**Intact.** C is not zero, so the test can tell the difference.

| group | largest \|C\| on the grid, one cube | at beta | value there |
|---|---|---|---|
| S3 | 0.1044 | 1.00 | positive |
| Q8 | 0.0273 | 1.25 | positive |
| A4 | 0.1347 | 0.85 | positive |
| 2T | 0.0723 | 1.75 | negative |
| Z3 | 0.0342 | 1.25 | positive |

The grid is beta = 0.05 to 3 in steps of 0.05. Z4 gives C = 0 to roundoff on the
intact cube too.

![conferral](conferral_v2.png)

(a) C against coupling for four groups on one cube, and S3 with the sides
removed. (b) S3 at one and two cubes of separation, logarithmic scale.

**The cut changes the loops too.** Removing the side faces changes the weight, so
single-loop averages change: for S3 at beta = 1, E chi(U_A) is 1.453 on the
intact cube and 1.262 with the sides removed. What vanishes is the excess of the
fused loop over the prediction from the two averages.

**Separation.** For S3 at beta = 1, C falls from 0.10442 at one cube to 0.01064
at two, a factor 9.81. That factor is not a rate: further steps give 9.43, 9.09,
... and it settles at about 8.54, the rate of the ordinary covariance.

## 4. How it relates to the ordinary covariance

Let Cov = E[chi(U_A) conj chi(U_B)] - E chi(U_A) conj E chi(U_B), where conj is
complex conjugation. Then C splits exactly into

    C = F + Q/d
    F = E chi(V0 W0)
    Q = E[chi(U_A) chi(U_B)] - E chi(U_A) E chi(U_B)

where V0 = V - (chi(V)/d) I and W0 are the traceless parts. When the trace is
real (S3, Q8, A4, 2T), Q = Cov.

F is, up to normalisation, the connected correlator already used in lattice
gauge theory, the trace of the joined product minus 1/d times the average of the
product of the two traces
([arXiv:1903.10463](https://arxiv.org/abs/1903.10463), eq. (2), there with two
further loops as sources; see also
[arXiv:hep-lat/9808056](https://arxiv.org/abs/hep-lat/9808056)). Conferral is
that known quantity plus Q/d.

One cube, beta = 1 (last column: two cubes):

| group | C | F | Q/d | Cov | C, two cubes |
|---|---|---|---|---|---|
| S3 | 0.1044 | 0.0341 | 0.0703 | 0.1407 | 0.0106 |
| Q8 | 0.0135 | -0.0392 | 0.0527 | 0.1054 | 0.0034 |
| A4 | 0.1006 | 0.0016 | 0.0990 | 0.2969 | 0.0110 |
| 2T | -0.0309 | -0.0388 | 0.0079 | 0.0158 | -0.0010 |
| Z3 | 0.0264 | 0 | 0.0264 | 0.0434 | 0.0022 |

So C and Cov are different numbers. For one-dimensional traces F = 0.

**Signs.** For Q8, C is negative at every grid coupling up to 0.80 and positive
from 0.85, while Cov is positive throughout: F is negative and wins at weak
coupling. At beta = 0.25, 0.50, 0.75 the values are C = -0.00022, -0.00248,
-0.00321 and Cov = 0.00027, 0.00544, 0.03486. For 2T, C is negative at every grid
coupling.

**The path matters.** C and F belong to the two loops *and* the path. A tube one
square wide is too small to show this. In a tube two squares wide, one cube long,
with S3 and A, B on the left squares:

| beta | F, path on the outer edge | F, path on the shared edge | F, path on the far edge |
|---|---|---|---|
| 0.5 | 0.0053 | 0.0053 | 0.0019 |
| 1.0 | 0.0380 | 0.0380 | 0.0297 |

## 5. What this says about the question

No energy is computed here. What the sums show is this: with the connection cut,
the excess C is exactly zero, so the fused loop holds nothing beyond what the two
loop averages predict. With the connection in place, C collects two things, the
alignment of the loops' internal frames as seen along the route (F) and a
covariance term (Q/d). Each loop's own average is not sealed off from the rest of
the lattice: removing faces changes it.

## 6. Not claimed

- No continuum limit is taken. The lattices are a few cubes and the computed
  groups are finite. How C behaves at fixed physical separation as the lattice
  spacing shrinks is open.
- SU(2) and SU(3) numbers are not computed here.
- C is defined for one irreducible trace at a time. Whether all of them together
  capture everything about the relative frame is not settled here.
- The observable is not new in itself; see section 4.

## Files

`conferral_v2.py` (imports `two_channels_v2.py`), `conferral_v2.csv`,
`conferral_v2_checks.json`, `conferral_v2.png`.

## AI use

Claude, GPT, Open Math and Grok assisted this work and are credited equally. The ideas and direction are Jeromie Beasley's.
