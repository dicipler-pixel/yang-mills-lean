# TOYS, d_primes_rooms. 25 December 2026. AI-assisted (Claude)
Scripts: `scripts/prime_rooms_gap_02.py` (output `prime_rooms_gap_02.out`, `sel.out`, `aff.out`, `lps.out`) and `scripts/mersenne_and_magnet_03.py` (output `mersenne_and_magnet_03.out`).

The tick in every toy is the spectral gap: (number of doors) minus (second largest eigenvalue of the door matrix). For a walker, a heat flow or the linearised sync of coupled swings it is the slowest decay rate. For one quantum particle hopping between the rooms it is the first level spacing above the ground state. Every graph keeps the same number of doors in every room at every size, and every door has weight 1. So trap (b) is shut by construction, and nothing is added by hand: no mass, no on-site term, no box. That shuts trap (a).

## Toy 1. Four ways to build rooms from numbers, side by side
Source: atlas cards B196 (a zero leaves the circle exactly when its prime-trace recurrence has a minimal solution), B195 (Ihara zeta pencil), B192 (signless Laplacian gap). Built from the three-door rooms of the Selberg/Lubotzky graph and the norm-5 quaternion tree.

**The map.** Number tree -> rooms and doors:
- cycle: rooms Z/p, doors x -> x +- 1 (2 doors). The control.
- doubling: rooms Z/p, doors x -> x +- 1, 2x, x/2 (4 doors). The rooms are pieces of the affine group of x -> 2x + b.
- Selberg: rooms Z/p plus infinity, doors x -> x +- 1, x -> -1/x (3 doors). Pieces of SL(2, Z).
- LPS (Lubotzky, Phillips, Sarnak): rooms PSL(2, p) or PGL(2, p). Doors are the 6 quaternions of norm 5 with odd real part, a^2+b^2+c^2+d^2 = 5. Pieces of the 6-door tree of norm-5 quaternions.

**Numbers, COMPUTED** (all doors weight 1, gap = doors minus second eigenvalue):

| rooms | cycle gap x p^2 | doubling gap | Selberg gap | LPS gap (rooms) |
|---|---|---|---|---|
| ~100 | 39.466 | 0.3537 | 0.1318 | 1.7503 (2,184) |
| ~400 | 39.478 | 0.1940 | 0.0905 | 1.6911 (4,896) |
| ~1,600 | 39.478 | 0.1204 | 0.0786 | 1.5580 (12,180) |
| ~6,400 | 39.478 | 0.0814 | 0.0723 | 1.5948 (34,440) |
| ~25,600 | | 0.0586 | 0.0719 | 1.5588 (50,616) |
| ~102,000 | | 0.0441 | 0.0709 | 1.5452 (148,824) |

For LPS, p = 13, 17, 29, 41, 37, 53. The floor 6 - 2 sqrt 5 = 1.527864 was never broken. 61 gives 1.5884 with 113,460 rooms.

- Cycle: the gap is 4 pi^2 / p^2 (39.478 = 4 pi^2). It dies. EXACT, KNOWN.
- Doubling: it dies, slowly. Gap x (ln p)^2 = 7.54, 6.97, 6.55, 6.26, 6.04, 5.87, so it falls like 1/(ln p)^2 or a little faster. COMPUTED. Reason, KNOWN: the affine group of x -> 2x + b is solvable, hence amenable, and a walker on an amenable group keeps finding cheap dead ends.
- Selberg: 0.0723, 0.0719, 0.0718, 0.0709 over the last four doublings. It lives, COMPUTED. The fact that it stays above a constant is KNOWN (Lubotzky, using Selberg's 3/16).
- LPS: it lives at every size and never goes below 6 - 2 sqrt 5. COMPUTED. KNOWN as a theorem: LPS 1988, through Deligne's bound on Hecke eigenvalues (Ramanujan-Petersson for the quaternion theta series).

**What about the primes does it.** The rooms are prime-sized in all four builds, and yet two ticks die and two live. So it is not primality. What separates them:
1. Above the finite rooms sits an infinite tree: the free group of SL(2, Z) or of the norm-5 quaternions. That tree has a gap of its own, which is the "open swing" wall of card B95, (q+1) - 2 sqrt q. The doubling rooms sit under a solvable group instead, and that group has no gap.
2. Folding the tree onto the prime-sized rooms adds no slow mode. This is the arithmetic part: strong approximation, plus the bound |eigenvalue| <= 2 sqrt q on the prime traces (card B196: no minimal solution means every zero stays on the circle; card B198 is the same Hasse-type bound for one prime).
The prime p only chooses the finite quotient. The prime q = 5 sets the tick. The bound on the prime traces is what holds it up.

**Variants.**
- Turn the doubling around (x -> x/2 only, in place of both ways): it is the same graph once the doors are made symmetric. Not separate.
- Mersenne primes (2 has tiny order) against nearby primes, doubling rooms: 8191 (order 13) 0.07572, 8179 (order 8178) 0.07656, 8209 (order 2052) 0.07647; 131071 (order 17) 0.04178, 131059 0.04210, 131101 0.04210. The order of 2 shifts the tick by only 1 percent. COMPUTED.

## Toy 2. The quantum version holds the same tick
Source: the open item of last night, "the quantum one hasn't been run".
**The map.** Rooms -> spin-1/2 sites. Each door -> the exchange term (1 - swap of the two spins), which is the spin-1/2 Heisenberg ferromagnet.
**Claim, KNOWN.** The gap above the ground multiplet equals the graph's Laplacian gap (Caputo, Liggett and Richthammer 2010; this was Aldous's spectral gap conjecture).
**Check, COMPUTED by exact diagonalisation:**

| graph | Laplacian gap | quantum gap |
|---|---|---|
| Petersen, 10 spins | 2.0 | 2.0 |
| ring, 12 spins | 0.26794919 | 0.26794919 |
| random cubic, 12 spins | 1.1863935 | 1.1863935 |
| random cubic, 14 spins | 0.79852678 | 0.79852678 |

So on the LPS rooms a many-body quantum magnet has a tick of at least 6 - 2 sqrt 5 at every size. That holds by the theorem plus toy 1; it was not diagonalised at that size.
**Honest limit.** This is a gap above a degenerate multiplet (the ferromagnet's ground states). It is not a gap above a single vacuum, and the system is not a field theory on a lattice of fixed dimension. An expander is not a d-dimensional lattice. Its rooms have no local geometry: the number of rooms within distance r grows like 5^r. A tick that lives on an expander says nothing about one on a grid.

