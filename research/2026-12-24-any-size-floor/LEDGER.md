# Ledger: what failed on the way

| What was said | What happened |
|---|---|
| December journal: floor 3.87259 at λ = 1/24, proof open | the missing estimate is supplied; the number came out the same, then was improved twice |
| "Three disjoint cuts must each carry flux" | false reason (two loops joined by one adjoint link). Replaced by a count at single corners; later not needed at all |
| Worst-link norm, range 1/15, with cluster check 0.07797 | right, but counts each output twice. Replaced by adding over all links: 2/15 |
| Range 0.1451151 with float cluster norms | wrong: a table without labels p+q ≥ 3 lost blocks. Exact fractions give 0.1435416 |
| Ceiling (4/3)L for flux wound round a periodic box | not proved for SU(N); needs ⟨\|tr P\|²⟩ ≥ 1 in the vacuum |
| "Exactly 2F levels in the first band, every box" | the count is closed 4-link paths. A cube less one face has 12, a 4×4 torus 48 |
| A weight on every link to reach further | cannot close: the weight of the quark label would have to be at least 1 |
| Curvature route with large-N scaling | a proof with λ_H = N²/(256m), m faces per link, was written, then set aside: Daugherty, Ward and Ryan already have a much better constant |
| First static-charge test on one SU(2) square | failed its own calibration (loop operator 39.6, allowed 2); rebuilt with squared recoupling factors |
| Gap test "floor with the factor set to 1 must fail" | uninformative for SU(2), whose gap rises with λ; a static-charge control was added |
| Every single level at least s times its electric value | open. The product version is proved. One by one it does not follow from the norm bound alone (explicit 2 by 2 example in LEVELS.md) |

## Added after reading Daugherty, Ward and Ryan in full
- **Wrong claim corrected.** The first prior-art file said the method was different from all published work. Umeno's paper of 6 November 2026 has the vacuum equation, the trace norm and the majorant. Found through the reference list of Daugherty, Ward and Ryan.
- **Open item partly closed.** One-by-one bounds on levels: proved for SU(2) up to λ = 0.042 and SU(3) up to 0.1018, using their certified constants. Open beyond that.
- **Open item partly closed.** A string tension exists for the Wilson-line potential on the whole range. Open for the lowest energy of the sector.

## 24 December 2026, reading five of the author's papers

- In: Count Me as One, The Offset Speed Limit, The Weight Between, the Exit Line, the vacuum disk, the Flock breakdown. Notes and exact extent read: READING_HIS_FIVE_PAPERS.md.
- Out: rung +1 of The Weight Between's ladder identified for the vacuum as the energy-weighted sum rule (standard result), checked on one square. Gives a ceiling S_1/S_0 beside the floor.
- Next: bound <|grad K|^2>/Var(K) in the lattice vacuum so the ceiling is a number for every size.
