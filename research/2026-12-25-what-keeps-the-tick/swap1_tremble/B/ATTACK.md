# ATTACK on the lead, side B, first half
25 December 2026. AI-assisted (Claude). Folder A was not opened. No outside search.

**Ruling. H1 STANDS: no break found, row to 64 rooms, sheet to 24 by 24. H2 BROKEN as worded: the wall is there, but its height falls as 1/L, it is not built by the other swings, and in three directions its tick dies as 1/L.**

## 0. The number 1.1455, rebuilt
Full tensor space, plain Lanczos, no matrix product states; room functions taken from the 4-room answer. End room odd.
| rooms | 4 | 6 | 8 |
|---|---|---|---|
| tick | 1.15244 | 1.14588 | 1.14557 |
COMPUTED. 4, 5, 6 functions a room agree to 0.00001 (at 8 rooms only 4 and 5 were run). HOLDS. Two swings: 1.27045 with 20 functions (1.27041 stated). Script b2.

## 1. H1: swings in three directions
Method: paths in imaginary time. Given its neighbours, a room's whole path is Gaussian, so it is drawn exactly. Scripts b5, b6. Time step 0.1; checks at 0.05.
**Control, two rooms, against a direct solve** (room set grown to 372, b7): odd room 1.607 direct, 1.600 to 1.608 paths at step 0.05. Turn 2.729 direct (still falling slightly), 2.722 to 2.736 paths.
**Where I was wrong first:** a full-space run on 3 to 6 rooms with only 13 room functions (b4) gave 1.55 for the odd end room; paths give 1.45. The small set is at fault: at two rooms it gives 1.758 where the answer is 1.607. Do not quote b4.

| rings, t about 0.5 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|
| turn of the whole row, all rooms even | 3.77(2) | 3.80(2) | 3.76(2) | 3.75(2) |
| one room odd | 2.227(6) | 2.232(7) | 2.232(4) | 2.238(3) |
| size of the common lean S(0) | 2.263 | 2.259 | 2.259 | 2.261 |

| sheets, periodic | 4x4 | 8x8 | 16x16 | 24x24 |
|---|---|---|---|---|
| turn | 5.00(5) | 5.08(8) | 4.99(13) | 5.20(23) |
| one room odd | 2.996(11) | 2.961(7) | 2.974(8) | 2.971(6) |
| S(0) | 1.284 | 1.281 | 1.277 | 1.281 |

**The slowest found is at the rim, and does not creep.** Odd end room of an open row: 1.451(3), 1.447(3), 1.446(3) at 6, 8, 32 rooms, t = 0.5. By t = 1.5 it reads 1.43 to 1.44(2) at 6 and 32 rooms, so about 1.44. Odd corner of an open sheet: 2.073(4), 2.099(10), 2.119(17) at 3x3, 6x6, 12x12. It goes UP.
Attacks tried:
- **Slow common turn.** If the row leaned together, S(0) would grow with the rooms. It is flat from 8 to 64, and from 16 to 576 on the sheet.
- **Rooms swinging alternately** (every second room at zero, a valley with no cost). S(alternating) flat at 1.72 (row) and 0.96 (sheet). Its reading is faster than the turn.
- **Why it does not lean.** Gaussian mean field, EXACT inside it: across-frequency squared is proportional to (sum of all spreads minus own spread), and spread = 1/(2 x frequency). A lean put on the neighbours comes back times 1/(2(n-1)) for n directions: 1/4 for three. The number of neighbours and the strength both drop out. Leaning together needs 1. So, in mean field, no strength and no neighbour count makes it lean.
- **Strength.** Every tick goes as g^(1/3), so there is no crossing to hunt for (EXACT, any n).
**Limits.** Readings are clean only to t about 1. They are upper readings: a slow state with tiny weight in all of these could hide. Not a proof at every size.

## 2. H2: the constant swing on a flat mesh
Mesh of L^d rooms, constant commuting swing C on every door of one direction. Charged swings at wave k tremble at 2 sqrt(sum sin^2((k+C)/2)). V(C) = their total trembling energy. Script b3.
**Break 1, the wall's height dies.** EXACT: C and C + 2 pi/L differ only by a renaming (a turn that winds once round the mesh). So the wall repeats every 2 pi/L, at every order, not only this one. It cannot keep rising.
| L | 8 | 32 | 128 | largest |
|---|---|---|---|---|
| height x L, sheet | 1.5984 | 1.5873 | 1.5867 | 1.5866 (512) |
| height x L, solid | 3.2536 | 3.2129 | 3.2106 | 3.2105 (192) |
COMPUTED. The endless mesh has no wall at this order.
**Break 2, wrong builder.** Split V at C L = pi, solid L = 96, times L: constant pair +6.283, all the OTHER swings **-3.072**. At every C tried the others pull DOWN. The wall comes from the constant swings at right angles to C, which is the two-swing toy again. The others weaken it.
**Break 3, the tick.** Angle C L, kinetic part g2 L^(2-d)/2, plus V.
| solid, g2 = 0.5, L | 8 | 16 | 32 | 64 |
|---|---|---|---|---|
| tick | 0.2213 | 0.1098 | 0.0548 | 0.0274 |
| tick x L | 1.771 | 1.758 | 1.755 | 1.754 |
Dies as 1/L. On the sheet it does stop: 0.2491 at L = 64, 0.2497 at 256. **With the wall removed it is 0.2500.** What holds it is that the angle closes on itself, not the shaking. Doors that commute have that too.
**Break 4, it is not the only free thing.** The swing of the same colour as C feels no C at this order (EXACT): 2 sin(pi/L) = 0.196, 0.098, 0.049 at L = 32, 64, 128. It dies as 1/L whatever the constant swing does. The g table already showed this kind: floor x L^2 to 4 pi^2/3.
**Break 5, the push off 60 degrees dies.** With the flat triangle floors and two triangles a door, 2(1 - 2 mu) <= floor. So 1 - 2 mu <= 0.0453, 0.0114, 0.0029 at L = 12, 24, 48, about 6.58/L^2. That covers a constant commuting C, small swings.
**What this does not reach.** It is the small-swing regime. When g2 x L (sheet), or the grown coupling (solid), is no longer small, all swings are large together and this sum says nothing.

## 3. Three things side by side
- **Bold:** as in LEAD.md.
- **Broke:** H2, by the five above. The link "that SAME shaking pushes flat space off 60 degrees" goes with it at small swing.
- **Left standing:** H1 whole. For H2: on a mesh of fixed L the constant swing does get a wall, with height 1.587/L (sheet) or 3.21/L (solid).

## 4. Ways round, for the switch
1. **Hold every swing, not the constant one.** H1 works because each room is held by its own neighbours at full strength. On the mesh each swing should be held by the spread of ALL others, solved self-consistently. On the sheet the natural size is a constant times g2, free of L. GUESS. Kill: the number falls with L.
2. **Turn the constant swing off by disagreeing doors.** C is then not allowed. The lowest wave goes as 1/L unless way 1 holds it. GUESS.
3. **Cut the mesh into blocks.** Constant swing of each block = one room of H1, block size fixed by g2 and not by L. Break 3 then gives each block a tick of fixed size. Neighbouring blocks must couple as in H1: a cross-product cost. Unknown: the plain stiffness between blocks, which H1 does not have. That is the one test: H1 plus c |x_i - x_(i+1)|^2. At what c does the sheet begin to lean, and is c above or below it for real blocks?
