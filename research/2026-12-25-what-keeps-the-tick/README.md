# What keeps the slowest tick alive while the system grows
25 December 2026. Jeromie Beasley, with AI assistance (Claude). Play around the problem. Nothing here is a proof about Yang-Mills, and nothing here is refereed.

A **tick** is the lowest nonzero frequency, level spacing or decay rate. It **lives** if it stays above zero as size grows with everything local held fixed. Marks used: EXACT, COMPUTED, GUESS, KNOWN.

**How far this got.** Seven players. Five finished (b, c, d, f, g). Two (a, e) were cut off by a usage limit after their runs and before their write-up: their folders hold scripts and outputs only, and what is said about them below was read off those outputs. The swap round, where others try to break the results, had only started (r2, r3). **So treat everything as unattacked, except what is marked "rebuilt".**

## Ways a tick stayed alive
1. **A wall made of trembling** (b, toy 1). H = p^2 + q^2 + x^2 y^2 has no wall and no mass. Leave one swing out and its shaking walls in the other. Tick 1.27041, *rebuilt by a second method*. In a row, lowest tick found 1.1455 at 8, 16 and 32 rooms. Cancel the shaking and the tick dies. The two-swing case is KNOWN (Simon). Open: swings that can also turn together.
2. **Tightness** (g, toy 1). If every point's neighbours are tied tighter than cos 60 degrees, small swings cannot slow down at any size. Flat meshes sit exactly on cos 60. Idea KNOWN (Garland).
3. **Loss at every joining** (f, toys 1 to 3). With three directions of turning the ledger loses about the same piece each time rooms are joined, and a size appears that nobody put in. With two directions at weak coupling nothing is lost and the tick dies. A loss that only happens most of the time is not enough: rare untouched spots own the slowest tick.
4. **Closing the tree** (d, b toy 3). The norm-5 tree folded onto a prime keeps its tick above 6 - 2 sqrt 5 = 1.5279 at every size (KNOWN theorem, Lubotzky, Phillips and Sarnak; run to 148,824 rooms). Left open, or closed in order, it dies. This is not flat space.
5. **Disagreeing doors round a narrow side** (a, outputs only). Quantum tops of three directions, narrow side W, long side 24. The directions the door turns have tick close to 2 arcsinh(sin(pi/2W)): at W = 4, 0.750 and 0.738 against 0.748. **But the one direction the door leaves alone dies** (0.0009). Take the head off the arrow, so a line is the same as its reverse, and at W = 3 the tick is 0.57 to 0.67 for long sides 8 to 48, against 0.671. With plain doors it is 0.013. As W grows the number falls about like 1/W, as it must.

## A test that sees the difference
**The pull between two ends** (e, outputs only; from the "vacuum between" move). Join two pieces with a middle M and keep only what reaches across: V = E(M + both) - 2 E(M + one) + E(M). In rows of quantum tops: where the tick dies, V falls with a steady power near 3. Where it lives, the power keeps climbing (8, 10, 12, 14, 16). It uses lowest energies only. Limit: for spin 1 it needs rows longer than about 20 before it shows. *The short rows were rebuilt.*

## One result about boxes
On an open flat box with n points a side, n even, the cost of the faces that do not close is at least 2/n times the distance to the nearest closed gauge, for any group and any dimension from 2 up, and that is the best constant (g, toy 2; EXACT as derived, not yet attacked). On the complete web the same count gives k/3.

## What failed, and how
- One fixed line for the doubling cost: near the turning point the cost at small sizes goes the wrong way first (r2_double), so passing at one size below ln 2 is not enough.
- The escapement keeps the size of a swing, not its phase.
- The kicked row (b, toy 2) had not levelled off. Not claimed.

## Outside facts met on the way
- T. Misumi, arXiv:2612.00849 (2026): SU(2) lattice gauge theory on two endless directions times a small torus with disagreeing doors. States a living tick at weak coupling with the number of torus sites fixed. No continuum limit, nothing uniform in the torus size.
- H. Shen, arXiv:2611.39042 (2026): in three dimensions, one family of planes at any coupling and the other two weak: the tick lives.

## The one next thing
Give the swings of item 1 three directions and let them turn together. Does the wall of trembling hold, and does it push flat space off cos 60?
