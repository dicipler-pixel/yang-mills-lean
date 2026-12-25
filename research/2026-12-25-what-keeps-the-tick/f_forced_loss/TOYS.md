# TOYS, lane "change of scale"
25 December 2026. AI-assisted (Claude). No claim of newness; no prior art was searched. Marks: EXACT, COMPUTED, GUESS, KNOWN.

Words: the **ledger** W is one over the coupling, W = 1/t. The **tick** is the decay rate per original room. **Turning in n directions**: each room holds an arrow with n components, so n = 2 is a circle, n = 3 a sphere.

## 1. The ledger that loses a fixed piece each joining
**Source.** matter-at-a-scale-lean (zero, span and the logarithm between them; `eigenspace_add_scalar`, `eigenspace_smul`), B63, B80, B72, B102, B203, foft-lean (offset).
**Move.** Take his ledger at its word: add a to the zero, and the span stretches. Ask how much each peel takes.
**Map.** Arrows with very many directions, four neighbours, fixed coupling. The ledger must be paid by the modes: W = average over modes of 1/(sum of 4 sin^2(k/2) + m^2). m is not put in; it is what the equation leaves. KNOWN model (sphere model).
Peel the modes shell by shell, halving the range of k each time. Ledger taken per peel, COMPUTED:

| arrangement | peel 1 | 3 | 5 | 8 | total | what the tick does |
|---|---|---|---|---|---|---|
| line | 0.159 | 0.416 | 1.62 | 12.97 | endless | lives at every W |
| sheet | 0.1707 | 0.1132 | 0.1105 | 0.11032 | endless, one piece each | lives at every W, tiny |
| solid | 0.1496 | 0.0249 | 0.0061 | 0.0008 | 0.2527 | dies if W is more than 0.2527 |

The sheet's piece tends to ln2/(2 pi) = 0.110318 (EXACT).
**Tick on the sheet**, width 4, 16, 64, 256, 1024, 16384:
- W = 0.6: 0.29593, 0.15006, 0.12946, 0.12943, 0.12943, 0.12943. Second way, endless sheet by an elliptic integral: 0.1294325.
- W = 0.8: 0.20228, 0.07849, 0.04140, 0.03709, 0.03709, 0.03709. Second way 0.0370860.
- Law sqrt(32) exp(-2 pi W): 0.13041 and 0.03712.

Solid, W = 0.35: 0.178, 0.0167, 0.0012, 0.00008 at widths 4, 16, 64, 256. It dies.
**Zero and span.** W to W + a is size to size x exp(2 pi a). For a = 0.1 the stretch should be 1.8745; found 1.8211, 1.8660, 1.8735, 1.8744 at W = 0.4, 0.6, 0.8, 1.2. So a length appears from an offset alone.
**The rule this gives (EXACT in this model).** The tick lives at every coupling exactly when the pieces lost per peel add up without limit. A loss that shrinks geometrically leaves a remainder and the tick dies.
**Traps.** (a) none, m is solved for; (b) none, four neighbours, fixed W; (c) none, the endless value is known. Script f1_ledger.py.

## 2. Where the piece comes from: the bend of the turning space
**Source.** B148 and B144 (joining), B96, foft (each step an exact loss), votkp two-trees (steps that do not commute), r2_doors ("the sheet has no length of its own").
**Map.** One joining = bs rooms in a row, then bp rows side by side. In a row: spreads add, t to bs t. Side by side: kernels multiply. On a bent space the kernel has a bend factor (theta/sin theta)^((n-2)/2), about exp((n-2) theta^2/12), and multiplying counts it bp times where once is wanted. So

    W  ->  (bp/bs) W  -  (bp - 1)(n - 2)/6        (EXACT to leading order at large W)

KNOWN relatives: Migdal-Kadanoff steps; the flow by Ricci bend.
**Numbers, joining by 2, W = 2.5, 5, 10, 20:**

| n | hand | loss found |
|---|---|---|
| 2 | 0 | 0.00022, 0, 0, 0 |
| 3 | 0.16667 | 0.2013, 0.1807, 0.1732, 0.1698 |
| 4 | 0.33333 | 0.3881, 0.3581, 0.3450, 0.3390 |
| 6 | 0.66667 | 0.6776, 0.6969, 0.6837, 0.6754 |

Second way (n = 4, W = 10): closed kernel 0.345037, coefficient sums 0.34504. Start values match Bessel functions to all digits shown.
**Two directions.** The circle is flat, so nothing is lost to bending. What is left is the two ends of the circle overlapping: loss = 8 W^2 exp(-pi^2 W/2) (derived here, leading order). At W = 2.5: 0.00021930 against 0.00021932. Joinings to run the ledger down to 0.3: 8, 31, 166, 425 from W = 1, 1.5, 2, 2.25.
**Tick against ledger.** Slope of ln(1/tick) per unit of coupling: 3.99 (n = 3), 2.00 (n = 4), 1.02 (n = 6), climbing toward 6 ln2/(n-2) = 4.16, 2.08, 1.04.
**Variants, n = 4, coupling 3:** plain 0.0374; by three 0.0889; by four 0.1425; three in a row with two beside 0.2525; side by side first 0.00011 (same loop entered at the other half, with about twice the ledger; piece there is half); two in a row with three beside: ledger GROWS, tick dies; two with four: dies faster.
- Bigger bites cost more: one joining by 4 loses 3 pieces, two joinings by 2 lose 2.
- With supply above loss there is a balance point, hand (bp-1)(n-2)/6 over (bp/bs - 1). For n = 4: 2 by 3 gives 1.56 (hand 1.33); 4 by 5, 5.616 (5.333); 8 by 9, 21.63 (21.33); 10 by 11, 33.64 (33.33). Below it the tick lives, above it dies.
- Opposite bend (a saddle space): the sign turns over and the ledger would gain. Not run.

**Trap: (b) applies.** These steps are exact on a ladder built by doubling, where the busiest corners gain neighbours without limit. For a flat sheet they are only a stand-in. Hence toy 3. Scripts f2_join.py, f5_follow_v2.py.

## 3. The flat sheet itself, joined two by two
**Map.** Square sheet, four neighbours, fixed coupling, no field, no mass. Strip of width L: its transfer step is a ring of L quantum arrows, and the tick is that ring's lowest level spacing. So this is the quantum version of last night's swinging sheet, with plain doors. Not run: doors that disagree.
**Checked two ways:** exact strip against cluster run: n = 2, L = 2: 0.28677 / 0.28703(21); n = 2, L = 4: 0.13399 / 0.13406(21); n = 3, L = 2: 0.47103 / 0.47081(40).

| n, coupling | tick at L = 8, 16, 32, 64 | tick x L |
|---|---|---|
| 2, 1.3 | 0.0680, 0.0334, 0.0167, 0.0084 | 0.544, 0.535, 0.536, 0.535: stands still, tick DIES |
| 3, 1.4 | 0.2057, 0.1593, 0.1467(11), 0.163(10) | 1.65, 2.55, 4.70, 10.5: tick LIVES |
| 3, 1.6 | 0.1437, 0.0903, 0.0640, 0.0528(8) | 1.15, 1.44, 2.05, 3.38: levelling off |
| 4, 2.0 | 0.1960, 0.1446, 0.1298(10), 0.135(7) | 1.57, 2.31, 4.15, 8.63: tick LIVES |
| 2, 0.95 | 0.1466, 0.0944, 0.0710, 0.0644(7) | 1.17, 1.51, 2.27, 4.12: levelling off |

**Ledger lost per doubling**, W = (n-1)/(2 x tick x L). Textbook: (n-2) ln2/(2 pi), times (1 + 1/(2 pi W)).

| n, coupling | lost, 8 to 16 to 32 to 64 | textbook with next term |
|---|---|---|
| 2, 1.3 | -0.015(6), 0.001(10), -0.001(19) | 0 |
| 3, 2.0 | 0.113(5), 0.153(9), 0.124(13) | 0.124, 0.125, 0.127 |
| 4, 2.8 | 0.242(6), 0.244(11), 0.252(18) | 0.240, 0.243, 0.247 |

COMPUTED. The living tick at n = 3 is KNOWN behaviour and not proved in general, as far as I know. For n = 3 at 2.0 the middle value sits 3 error bars high; I read it as noise but did not rerun it.
**Ladder against flat, per unit of ln size:** 1/6 against 1/(2 pi) for each direction above two. Ratio pi/3 in the limit of tiny joinings.
**Traps.** (a) none, (b) none, (c) real: at coupling 2.0 (n = 3) and 2.8 (n = 4) the tick has not levelled by 64. The rows at n = 3, 1.4 and n = 4, 2.0 have. Script f3_sheet.py.

## 4. Loss on most steps is not enough
**Source.** B182 (delay is not trapping), B12/B201 (a forced drain), B20.
**Map.** Ledger of M = 4 pieces. Each joining takes one with chance p, else nothing. Tick = 2^-(joinings until empty). A sheet of width L holds L^2 starting spots.

| p | typical tick | mean size | slowest tick on the sheet |
|---|---|---|---|
| 1 | 0.0625 | 16 | 0.0625 at every L |
| 0.9 | 0.0625 | 25.6 | dies as L^-0.60 |
| 0.8 | 0.031 | 50.6 | dies as L^-0.86 |
| 0.6 | 0.016 | 1296 | dies as 1/L |
| 0.4 | 0.002 | endless | dies as 1/L |

EXACT: slowest tick falls as L to the power -min(1, 2 ln2/|ln(1-p)|), up to logs; the mean size is finite only for p > 1/2 (joining by 2). Independent histories are my assumption; joined spots on a true sheet share history.
**What it says.** A loss that is right on average leaves rare spots with no size yet, and they own the slowest tick. The loss has to be forced at EVERY step, with a floor.
**Traps.** None put in, but it is a picture and not a sheet. Script f4_sometimes.py.
