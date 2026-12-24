> **SUPERSEDED:**  see [conferral-REPORT-v2.md](conferral-REPORT-v2.md). Wrong or incomplete here: C = 0 across a free link also needs the two sides independent and an irreducible character; the cut does change the single-loop averages; 9.81 is a one-step factor, not a rate per cube (it settles near 8.54); the Z3 covariance data column omitted the complex conjugate (it holds the real-part covariance); conferral is the known lattice connected correlator plus a covariance term, not a new quantity.

# Conferral: what two loops share that neither holds alone

Jeromie Beasley, 24 December 2026.

This takes up a question from the 2025 chats and answers it. His words, three
times over, in three different chats:

> "when a route full of energy prunes itself, you're gonna bulk up energy in the system?"

> "are loops within the overall loop relative in a sense that they dont know they
> are a part of the whole and their identity is somewhat skewed"

> "light always knows all loops data and **confers** with all loops"

All three ask the same thing: when you cut, what does the remainder still know,
and what is the thing two loops share that neither of them holds by itself?

---

## 1. The quantity

Let A and B be closed loops on a lattice of links, sharing no link and no vertex,
joined by a path P. Write U_A and U_B for their holonomies and chi for the
character of the representation the action uses. Define the **conferral**

    C  =  E[ chi(U_A . P U_B P-dagger) ]  -  E[chi(U_A)] . E[chi(U_B)] / chi(e)

The first term is the two loops **fused into one** through the connecting path.
The second is what you would predict from each loop on its own. C is the gap
between them.

## 2. The claim, stated before the computation

If every path from A to B contains a link whose holonomy is Haar-distributed
given all the others -- a bridge, or any link that appears in no term of the
action -- then **C = 0 exactly**, for any gauge-invariant measure, any group,
any dimension.

The mechanism is the character identity

    integral over x of  chi(a x b x-inverse) dx  =  chi(a) . chi(b) / chi(e)

A free link randomises the relative frame between the two loops by a Haar
element, which is exactly the hypothesis of that identity.

Prediction made before running: the collapse is not to zero and not to the
product, but to **the product divided by chi(e)** -- a specific number.

## 3. What the computation found

Exact enumeration. Every gauge configuration summed, no sampling, no statistical
error. Gauge-fixed on a spanning tree so only the independent cycle variables
remain.

**The character identity.** All 36 (a,b) pairs in S3, worst error **0.000e+00**.

**The cut sends C to zero.** Max |C| over the whole coupling sweep:

| group | | geometry | max abs C |
|---|---|---|---|
| S3 | nonabelian | cube, side faces out of the action | 1.3323e-15 |
| Q8 | nonabelian | same | 2.220e-16 |
| A4 | nonabelian | same | 6.661e-16 |
| Z3 | abelian | same | 3.331e-16 |
| Z4 | abelian | same | 1.110e-16 |
| S3 | nonabelian | dumbbell, two squares on one bridge link | < 1e-16 |

Machine precision at every coupling, in both geometries, for every group.

**The intact lattice does not do this**, so the test has power -- the cut is what
kills C, not the method:

| group | peak abs C | at coupling |
|---|---|---|
| A4 | 0.13469 | 0.85 |
| S3 | 0.10442 | 1.00 |
| Z3 | 0.034173 | 1.25 |
| Q8 | 0.027321 | 1.25 |

## 4. Three findings

**Conferral is not the ordinary correlation.** C and Cov(chi_A, chi_B) differ for
every group tested. At coupling 1.0: S3 gives C = 0.1044 against Cov = 0.1407;
A4 at 0.75 gives C = 0.1013 against Cov = 0.2956.

**Q8 changes sign.** At couplings 0.25 to 0.75 the conferral is negative
(-2.233e-04, -2.479e-03, -3.207e-03) while the ordinary covariance is positive
(2.691e-04, 5.443e-03, 3.486e-02). The fused loop is anticorrelated while the two
separate loops are correlated. It flips positive at coupling 1.0. This is the
sharpest evidence that the fused loop carries information the pair does not: no
function of the two separate traces could produce that sign.

**Conferral peaks in the middle and dies at both ends.** Zero at zero coupling
(everything random) and vanishing at strong coupling (everything frozen), maximum
between. At its peak the connecting path carries 9.0% of the whole joint
invariant.

**Reach.** For S3 at coupling 1.0, C falls from 0.104419 at one cube of
separation to 0.010641 at two: a ratio of 9.81, about a tenfold drop per cube.

## 5. What it answers

Nothing bulks up. The information **partitions**, and all three buckets are now
accounted for:

1. **Cut a loose end** -- nothing is lost. (The loop-core rule: a gauge-invariant
   expectation conditioned on a kept set equals the same conditioned on that
   set's loop core, so links hanging off the loops carry nothing.)
2. **Cut a link inside a loop** -- that loop's own content is lost.
3. **Cut the connecting path** -- the relative frame is lost, exactly, and
   nothing else. Both single-loop traces survive untouched; the joint invariant
   collapses to the product over chi(e).

"Somewhat skewed" was the right word and "decoupled" was the wrong one. A
sub-loop keeps everything of its own under the cut. What it loses is its frame
relative to the other loop -- and that frame lives in the path, which is what
"confers" names.

## 6. Figure

![conferral](conferral.png)

(a) Conferral against coupling for four gauge groups on one cube, and the same
cube with the connecting path cut. (b) The same for two separations, on a
logarithmic scale. Every curve is exact enumeration over all configurations, so
there is no sampling error and the zero in (a) is zero to machine precision.
Full sweep in `conferral.csv`.

## 7. What is not claimed

- No continuum limit is taken. These are single cubes and a chain of two, with
  finite and small gauge groups. The decay per lattice spacing is measured; the
  behaviour at fixed physical separation as the spacing shrinks is not, and that
  is the next thing to do -- it is the lattice form of "the rulers matter per
  scale, or infinity problems persist."
- SU(2) and SU(3) are not tested here. The theorem's proof does not depend on the
  group being finite, but the numbers above are for S3, Q8, A4, Z3 and Z4.
- C is defined for one irreducible character at a time. Whether the full set over
  all characters exhausts the relative-frame information is not settled here.
