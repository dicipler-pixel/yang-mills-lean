# BUILD2, side B, after the switch. Blocks as rooms
25 December 2026. AI-assisted (Claude). ATTACK.md unchanged. A/BUILD.md read in full. No search. KNOWN = from memory.
Model: H1 + c sum |x_i - x_j|^2. c is the plain stiffness between neighbouring blocks.

**Bold sentence.** *Rooms that shake freely in size never lean together, however stiffly they are tied: the shaking makes the tick, at every c, on row, sheet and solid. Doors between them take away even the lean.*

## 1. There is no c where it leans
**Hand (EXACT within Gaussian states, any mesh where all rooms are alike).** q = own spread of a room, g = spread it shares with a neighbour, z = neighbours, lean of size R.
- Cost of a tie: |x cross y|^2 gives 6(q^2 - g^2). So the common swing has frequency^2 = 2z(q - g), and the stiffness becomes c + 2g.
- q > g always, for neighbours that are not locked. So the common swing is held at every finite c.
- Put a common lean R in: d(energy)/d(R^2) = 4(q_side - g_side) per tie, above zero for every R. So neither a slow slide into a lean nor a sudden jump is open.
- For stiff ties the tick falls only as c^(-1/4): 2.26, 2.77, 3.09 times c^(-1/4) on row, sheet, solid. No dependence on the number of rooms. Script c1.

**Runs (COMPUTED, c2, mode 0).** Tick of the common swing at t = 0.5; S(0) = its size, which would grow with the rooms if it leaned.
| | c | side | tick | hand | S(0) |
|---|---|---|---|---|---|
| sheet | 1 | 4, 8, 16 | 2.45(3), 2.43(2), 2.50(9) | 2.52 | 1.226, 1.224, 1.228 |
| sheet | 10 | 4, 8, 16 | 1.46(4), 1.45(5), 1.46(7) | 1.55 | 2.06(2), 2.05(3), 2.09(5) |
| sheet | 100 | 8 | 0.91(5) | 0.875 | 3.6(1) |
| row | 10 | 16, 64 | 1.19(2), 1.21(3) | 1.25 | 2.52(2), 2.50(3) |
| solid | 10 | 4, 6, 8 | 1.58(5), 1.61(12), 1.54(10) | 1.73 | 1.87(3), 1.84(4), 1.96(5) |

Just before and just after a crossing: there is none to stand beside. The tick only slides down with c.
Not used: sheet, c = 100, side 16. It read 1.61 with S(0) = 2.56, but 700 sweeps cannot settle a swing that slow. **c = 100 therefore has one size only.** One time step per row. That the method can see a lean was shown by A (sizes held stiff by hand: tick 0.69 down to 0.25).
**What makes the difference:** freedom of size. Nothing here pins |x|. Pin it and leaning comes back.

## 2. A turning door on each link
- **Door with very fast motion (EXACT):** the tie averages over all turns to (2/3)|x|^2|y|^2 + c(|x|^2 + |y|^2). No direction is left to share, and each room gets a spring of its own.
- **Any door motion, own turning at every room allowed:** a common lean is not a thing that can happen, since names can be changed room by room (KNOWN, Elitzur). Only readings that ignore names count: size |x|^2, and the tie x . R y.
- **Runs, sheet (c2, mode 1).** kappa = door motion, lam = price of a turned face.

| c, kappa, lam | side | S(0) against x^2 (equal = no shared lean) | tick, size | tick, tie |
|---|---|---|---|---|
| 1, 1, 1 | 3 | 0.648 / 0.652 | 9.5(3) | 9.2(2) |
| 1, 1, 1 | 6 | 0.663 / 0.652 | 8.8(4) | 8.9(3) |
| 10, 1, 0 | 3 | 0.253 / 0.253 | 15(4) | 19(7) |
| 10, 0.1, 100 | 4 | 1.40 / 0.32 | 4.0(3) | 4.0(2) |

Read at t = 0.2, so these are upper readings: slower states below them are not excluded. The last line has slow doors, and neighbours do share a direction over this small sheet in the names used. Its size dependence was not run.

## 3. Real blocks on the sheet
Block side B, X = g^2 B. From the small-swing formula, scaling the constant swing of a block to H1 form (EXACT scaling):
**c = X^(-2/3), kappa = X^(2/3), lam = X^(-4/3), tick = (1/2) g^2 X^(-2/3) t(c).**
| X | c | t, slower of size and tie (side 4, t = 0.2) | tick / g^2 |
|---|---|---|---|
| 0.3 | 2.23 | 7.1(2) | 7.9 |
| 1 | 1 | about 9 (sides 3, 6) | 4.5 |
| 3 | 0.48 | 8.5(2) | 2.0 |

**Against the line:** there is no line, so every block size is on the live side.
**But the block does not choose its own size.** tick/g^2 falls as X grows instead of standing still. It meets A's level of 1.6 near X = 4, where A's full run also stops moving (1.63 at g^2 L = 4.0). That match is GUESS: X = 4 is outside the small-swing formula, and I picked the X that fits.
**What my own attack does to it.** A uniform lean of all blocks IS the constant swing of the whole sheet. Break 1 says its wall is 1.587/L, so it goes. H1 + c without doors gives it a wall that does not go, and a tick 1.384 g^2 X^(-1/2), which grows without end for small blocks. So the wall of the door-free version is partly made by cutting. The doors must stay in. Also, a real block has two swings a, b with |a cross b|^2 inside the block, and only sideways differences cost between blocks. My one-swing room is a stand-in for that.

**Solid:** the same scaling gives c = g^(-4/3) with NO block size in it, and tick = (1/2) t(c) g^(2/3)/B (EXACT scaling). Every c lives, but nothing fixes B. So the solid still needs the running of the coupling to supply a length. NOT shown.

## 4. Left standing
1. The bold sentence. Hand proof in Gaussian states; runs at c = 1 and 10 at several sizes, c = 100 at one.
2. Shaking-made blocks sit on the live side at every size, on the sheet. The tick is alive at each X, but its value is not yet predicted.
3. H2 in new words: **on the sheet the constant swing of a block of about g^2 B = 4, not of the whole mesh, carries the tick.** GUESS.

**The number that would break the bold sentence:** sheet, c = 100, doors off, side 16 and 32, run until S(0) settles. Hand says tick 0.875 and S(0) near 3.4 at both. If S(0) grows with the number of rooms, or the tick at side 32 is under 0.5, it is broken.
**The number that would break point 3:** A's even tick on full sheets under 1.2 g^2 at any g^2 L of 8 or more.
**Next step:** the two-swing block with doors, B halved at fixed g. The tick must stand still. If it goes as X^(-1/2) or X^(-2/3), the blocks are only a cut-off effect.
Scripts: c1_gap.py, c2_doors.c. Outputs: c1.out, c2_sheet.out, c2_rest.out, c2_d1.out, c2_d2.out.
