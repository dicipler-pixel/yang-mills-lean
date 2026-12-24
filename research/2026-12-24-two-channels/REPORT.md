> **SUPERSEDED:**  see [two-channels-REPORT-v2.md](two-channels-REPORT-v2.md). Wrong here: the Z4 ordinary channel looked blind only because a complex conjugate was missing; the orientation-odd channel is not heavier everywhere (equal for Z4 to Z8, lighter for 2T) and, depending on the path, is not a single state or a mass of the gauge-invariant theory; "nobody measures" it is unsupported (path-joined loop correlators are standard); the flux identity does not explain the decay, its control rate is not 1-1/N for Z4, and C is not half of the ordinary correlator.

# Two channels in the two-loop correlator

**Jeromie Beasley** — 24 December 2026

## What this is

Starting from the oldest work on this problem and the question of how much of a
fused loop is new information, the two-loop correlator of lattice gauge theory
splits into two pieces that decay at different rates. The piece nobody measures
is a single clean state with its own mass.

## Where the question comes from

Pauli wrote the first non-Abelian gauge theory between 22 and 25 July 1953,
generalising Kaluza-Klein to six dimensions and obtaining the correct
non-Abelian field strength months before Yang and Mills. He never published it.
His reason, to Pais on 6 December 1953, was that one would always obtain vector
mesons with rest mass zero. At Yang's Princeton seminar in February 1954 he
stood up and asked what the mass of the field was. The first non-Abelian gauge
theory was withheld because of the mass gap.

The second thread is Mandelstam's. Traced Wilson loops in a single
representation give only character data, and which loop data are admissible is
fixed by Cayley-Hamilton trace identities together with inequalities; Giles
showed in 1981 that the order-N constraints suffice to reconstruct the gauge
potential. So the question of how much a fused loop adds to what its two halves
already say is sixty years old, and its answer depends on the dimension of the
holonomy.

## The objects

For two loops A and B joined by a path, with character chi and chi(e) the
dimension:

    C      = E chi(U_A U_B)      - E chi(U_A) E chi(U_B) / chi(e)
    C_rev  = E chi(U_A U_B^-1)   - E chi(U_A) E chi(U_B) / chi(e)
    D      = E chi(U_A U_B^-1)   - E chi(U_A U_B)
    Cov    = E[chi(U_A) chi(U_B)] - E chi(U_A) E chi(U_B)

D is odd under reversing one loop, so its sign is a convention and |D| is the
invariant.

## Results

**1. A conservation law, exact for a 2x2 holonomy of determinant 1.**
Cayley-Hamilton gives chi(AB) + chi(AB^-1) = chi(A) chi(B) pointwise. On Q8,
which sits inside SU(2), the residual over all 32768 configurations is
0.000e+00, and therefore

    C + C_rev = Cov          exactly, at every coupling

Conferral is one half of the ordinary two-loop correlator. S3 breaks this by
exactly its reflection sector; A4 breaks it because a 3x3 holonomy obeys a cubic
identity instead. Pauli's own group is where it closes.

**2. The split is the free part, and Z4 proves the two halves are independent.**
In Z4 the ordinary correlator is identically zero -- |Cov| sits between 1e-16
and 1e-17 at every separation and every coupling -- while |D| runs from 2.77e-02
down through 1.48e-09 as a clean exponential. There is a gauge theory in which
the standard two-loop observable sees nothing at all and the orientation-odd
channel sees a single state.

**3. Both vanish when the path is cut.** Removing the connecting plaquettes from
the action sends C, C_rev and D to machine zero (worst 1.3e-15) for every group
tested. This kill line was written before the run.

**4. The mechanism.** Summing the four side plaquettes of one slice of the tube
gives W_k - W_(k+1), and summing over slices telescopes, so

    total flux through the connecting tube  =  A - B      identically

confirmed with 0 violations in 50000 random configurations for Z3, Z4, Z5 and
Z7 at separations 1, 2, 5 and 9, against a control that fires at the expected
(1 - 1/N) rate. So chi(A B^-1) is a function of the flux through the surface
joining the two loops -- the quantity the action weights -- while chi(A B) is
tied to nothing. That is why D survives, why Cov can vanish identically, and why
cutting the path kills D exactly.

**5. The orientation-odd channel is a separate, heavier state.**

![Two decay channels](fused_loop_channels.png)

Panel a: for Q8 the two channels are straight lines on a log scale with
different slopes. Panel b: the running mass settles on two well-separated
plateaus. Solid is the ordinary channel, dashed the orientation-odd one.

| group | beta | m_Cov | m_D | gap |
|---|---|---|---|---|
| Q8 (inside SU(2)) | 1.00 | 2.3327 | 3.1321 | 0.799 |
| Q8 | 1.25 | 2.0703 | 2.8982 | 0.828 |
| A4 | 1.00 | 2.2293 | 3.2578 | 1.029 |
| S3 | 1.00 | 2.1445 | 3.7274 | 1.583 |
| Z3 | 1.00 | 2.6239 | 3.3069 | 0.683 |
| Z4 | 1.00 | none | 3.3481 | none |

The gap is positive in every case. Its size is not universal and no law for it
is claimed.

## Method

Lattice gauge theory on a tube of unit cubes, each plaquette weighted by the
real part of its character. The two loops are the end faces. Gauge-fixing the
rails along the tube to the identity turns the system into a one-dimensional
chain whose transfer matrix factorises as a Kronecker product, which makes any
separation exactly computable.

Calibration: the transfer matrix was checked against directly written
enumeration code on a different encoding of the same lattice. Worst relative
error 2.9e-04 across Z3 at three separations and three couplings, where the
reference was printed to four digits; the single-cube values for Q8, S3, A4 and
Z4 agree to six decimals.

## What is not established

- These are finite gauge groups on a fixed small lattice. Q8 lies inside SU(2),
  but nothing here addresses the continuum limit, and none of this is a
  statement about the Yang-Mills mass gap. It is evidence of a structure in the
  two-loop correlator, not a gap proof.
- C and Cov are differences of order-one numbers, so they fall into
  double-precision roundoff once the mass times the separation exceeds about 37.
  Points beyond that are excluded, not fitted.
- Z4 has no m_Cov. Its |Cov| is at roundoff at every separation, so a ratio of
  those values is noise over noise; the negative figures an earlier run produced
  for it were that artifact and are not measurements.
- The first mechanism I tested, with the opposite sign, failed its own kill
  line. The corrected identity above is the one that holds.

## Files

- `fused_loop_channels.png` — the figure
- `fused_loop_channels.csv` — |Cov|, |D| and the running masses at every
  separation for all six cases
