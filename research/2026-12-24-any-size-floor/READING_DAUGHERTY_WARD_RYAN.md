# Reading notes: Daugherty, Ward and Ryan, zenodo.25430404, version 1.4.1

Read in full on 24 December 2026, pages 1 to 75, through the PDF viewer of the record page. The file could not be saved, so its checksum was not compared. In the viewer's text, formulas are flattened and the last lines of the table on page 63 are cut. Their programs and Lean files were not run.

**Dictionary.** Their b/a is λN here. Their λ is λ/(N² − 1) here. Their x is (d − 1)λ/(N² − 1).

| Section | What it does | Use here |
|---|---|---|
| 3–7 | Second derivatives of the logarithm of the vacuum bounded by a maximum principle; a gap follows from positive curvature | a second route to the gap, independent of ours |
| 8–11 | Trial functions of second, third and fourth order with certified lattice sums | supplies the constants in LEVELS_ONE_BY_ONE.md |
| 12 | A sum-of-squares identity for one plaquette; the sharp bound 2d/N for the plaquette sum | could sharpen any curvature bound |
| 13 | Every N at once, with a range that survives large N | our λ_c does not survive large N; this is the thing to learn from |
| 14–15 | Clustering and the infinite lattice, for functions of the links | overlaps with CONSEQUENCES.md sections 3 and 4 |
| 16 | Static charges from cuts and the centre; vortices; adjoint screening | same cuts as our step 7; screening is not covered by ours |
| 17 | Area law for Wilson loops in space | not covered by ours |
| 18 | Transport map: every level; string tension; Theorem 24, where curvature must fail | both extensions here start from it |
| 19–21 | What is machine-checked and what is not; limits | – |
| 22 | Related work | led to Umeno and Zimmerman |

**Checked while reading.** The ranges and floors quoted in PRIOR_ART.md agree with Theorems 9 to 12. Their printed barriers for Theorems 9 and 10 close in exact fractions, with curvature 0.2755 and 0.4123 against the stated 0.275 and 0.412. No error was found. This was a reading, not a referee's check.

**Where the two methods cross.** Near λ = 0 our floor falls like 1 − N(N + 2)x and their level comparison like 1 − 32x. N(N + 2) is 24 for N = 4 and 35 for N = 5, so ours is stronger up to N = 4 and theirs from N = 5.

**Next question from it.** Their Section 13 keeps its range at large N because it measures a gradient in the operator norm. Ours loses a factor N(N + 2) by summing trace norms over all labels. Whether the tree expansion can be run in a mixed norm is untested.
