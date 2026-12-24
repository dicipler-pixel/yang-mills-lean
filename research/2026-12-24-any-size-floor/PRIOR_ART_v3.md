# What was known, and how this compares (version 3)

**Jeromie Beasley** — 24 December 2026

Version 1 missed earlier work. Version 2 corrected that, but its table against Daugherty, Ward and Ryan set our gap for gauge-invariant states against their floor for all states, which start 4 times apart at λ = 0. The table here compares like with like.

All ranges are in λ for H = C + λΣ(N − Re tr U), three dimensions, tr t^a t^b = δ/2. For a Hamiltonian aC + bΣ(1 − Re tr U/N), λ = b/(aN).

## The closest method: Umeno, 6 November 2026
[zenodo.24012955](https://doi.org/10.5281/zenodo.24012955), Section 2, SU(3). It has the backbone of steps 1, 3 and 5 of [THEOREM.md](THEOREM.md):

- the same equation for the logarithm of the vacuum, K S = uM + QΓ(S,S), with the constant removed;
- the same trace norm of the Fourier coefficients, with links oriented from black to white sites;
- fusion of the shared link into its output channels before taking norms;
- a quadratic majorant whose fixed point bounds the vacuum in every box.

This work reached those steps later. Its working files show no sign that this paper had been seen; two of his earlier papers, on finite clusters, were known from their abstracts or a listing. **The steps are Umeno's, and are credited to him.** A companion paper, [zenodo.24029470](https://doi.org/10.5281/zenodo.24029470) (7 November), sharpens the bounds; only its record page was read.

What is different here:

| Step | Umeno | Here |
|---|---|---|
| What is summed at a link | the whole electric energy of every block through the link | only that link's share |
| Counting | a root link, with a worst-case count | a sum over all links of the infinite lattice, so nothing is counted twice |
| Contracted derivative | bounds for SU(3) | the evenly mixed state of a link, and the Label Lemma, for every N |
| From vacuum to energies | center heat baths and a curvature bound | the same norm applied directly to the excited state |
| Groups | SU(3) | every SU(N), and U(1) |

| SU(3) | Umeno | the floor here at that λ |
|---|---|---|
| static pair, λ ≤ 1/37 | 0.656 per link | 1.190 |
| static pair, λ ≤ 1/67 | 1.11259 per link | 1.256 |
| gauge-invariant gap, λ ≤ 1/67 | 4.45036 | 5.026 |
| range | 1/37 = 0.027 | 2/15 = 0.133 |

## The longest earlier range: Daugherty, Ward and Ryan, 19 December 2026
[zenodo.25430404](https://doi.org/10.5281/zenodo.25430404), version 1.4.1, 75 pages, **now read in full**; notes in [READING_DAUGHERTY_WARD_RYAN.md](READING_DAUGHERTY_WARD_RYAN.md). The method is the curvature of the logarithm of the vacuum. Version 1 of this file quoted its ranges from the record page, and the paper confirms them:

| N | range here | their range | their floor at its end, all states | the floor here at that λ, all states | ratio |
|---|---|---|---|---|---|
| 2 | 0.0938 (0.0997 extended) | 0.041 | 0.275 | 0.562 | 2.0 |
| 3 | 0.1333 (0.1435 extended) | 0.100 | 0.412 | 0.666 | 1.6 |
| 4 | 0.1563 | 0.120 | 0.64 | 0.903 | 1.4 |

"All states" means that charges may sit anywhere. The floor here is then C_F√(1 − λ/λ_c), because the least nonconstant block is one link. For gauge-invariant states our floor starts 4 times higher. For those states, SU(3) at λ = 0.05, their level comparison gives 0.473·16/3 = 2.52, against 4.216 here and 4.685 in [STRONGER_FLOOR.md](STRONGER_FLOOR.md).

**Where theirs goes further:** range from N = 5 on; a range that survives large N at fixed g²N; every level compared one by one; an area law for Wilson loops in space; screening of adjoint charges; vortex insertions; one infinite-volume string tension. Two results here now build on theirs: [LEVELS_ONE_BY_ONE.md](LEVELS_ONE_BY_ONE.md) and [STRING_TENSION.md](STRING_TENSION.md).

**A wall they found.** Their Theorem 24 shows that the curvature condition itself fails on some periodic SU(3) lattices once λ > 2. That limits their method. It says nothing about the gap.

## Other work on the same Hamiltonian

| Source | Result | Range | What was read |
|---|---|---|---|
| Yarotsky, [math-ph/0412040](https://arxiv.org/abs/math-ph/0412040) | uniform gap; constants not numerical | – | abstract |
| Gauvin, [arXiv:2503.15539](https://arxiv.org/abs/2503.15539) | SU(3) gap 8/3 | 1/1944 | page summary |
| Daugherty, Ward, Ryan, 23 October 2026, [zenodo.23597997](https://doi.org/10.5281/zenodo.23597997) | gauge-invariant gap 3/2 for SU(2), 8/3 for SU(3); static charges at distance ≥ 6 | 1/95; 1/48 | record page |
| Zimmerman, 28 October 2026, [zenodo.23740101](https://doi.org/10.5281/zenodo.23740101) | gap for every N by a Kirkwood–Thomas argument | about 0.0011 | record page, pages 1–2 |
| Cooperman and Petrunina, 10 November 2026, [zenodo.24107214](https://doi.org/10.5281/zenodo.24107214) | gap for every N through Yarotsky's theorem | not numerical | text of the paper |
| Eriksson, 29 November 2026, [zenodo.24665775](https://doi.org/10.5281/zenodo.24665775) | bounds on ladders | – | as described by Daugherty, Ward and Ryan |

The classical source for the Euclidean theory is Osterwalder and Seiler (1978). None of the 2026 deposits above, nor this work, is refereed as far as could be seen.

## What is left as this work's own
As far as this search shows, and searches do not prove absence:

1. the formula c√(1 − λ/λ_c) with explicit λ_c for every N and d, for every sector of charges;
2. the Label Lemma and the sum over all links that gives it its range;
3. the longest proved range and highest floor found for SU(2), SU(3) and SU(4);
4. the bound on products of levels, and the bands on the infinite lattice;
5. the two extensions of Daugherty, Ward and Ryan named above.
