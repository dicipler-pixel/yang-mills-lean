# CHECK.md, round two, folder r2_open (24 Dec 2026). AI-assisted (Claude), playing on Jeromie Beasley's atlas.

I did not make these toys. I read every TOYS.md and NOTES.md of 1_light to 8_flow. I did NOT open any maker's script; every number below comes from my own code by a different road. Marks: EXACT (derived here), COMPUTED, GUESS, KNOWN.

## One line per claim

| toy | claim | ruling |
|---|---|---|
| 5_balls 1 | node with q lines out is a face, Gamma = (q-1)/(q+1), return 4/9 at q = 5 | HOLDS (EXACT) |
| 5_balls 1 | endless tree returns everything slower than arcsin Gamma | HOLDS (EXACT, new road: band edge 2 sqrt(q)/(q+1) of a Jacobi chain) |
| 5_balls 1 | still part L/(L + 1/(q-1))^2, 16/25 and 32/81 | HOLDS, REWORDED: true when the light is a unit stretch in one swing cell and "held" is energy left in the swing; no rungs at L = 1, 2 (confirmed), rungs from L = 3 |
| 5_balls 1 | long swing keeps (2/pi) arcsin Gamma = 0.4646 | HOLDS as a limit (mine 0.4798, 0.4700, 0.4674 at L = 40, 160, 640, from above; the maker's 0.4630 came from below, so the light was placed differently) |
| 5_balls 3 | all-up slowest 0.7739, 0.7330, 0.72994, 0.72974 | HOLDS to every digit; closed form arccos(2 sqrt(q)/(q+1) cos(pi/(N+1))), EXACT |
| 5_balls 3 | one taken out 0.588, one turned over 0.3313, two 0.138, three 0.060 | HOLDS to every digit; also two/three taken out 0.4394, 0.3458 |
| 5_balls 3 | hill dies exponentially, valley holds, alternating 0.0036 at 640 | HOLDS (0.00365) |
| 5_balls 3 | random fall N^(-ln q/(2 ln(p/(1-p)))) "argued from the longest downhill run" | HOLDS, REWORDED: the formula is right but its reason is the deepest drop of the running ledger, not the longest downhill run |
| 5_balls 3 | quarter turn: alternating row = all-up row heard a quarter turn higher | HOLDS, REWORDED: in the string road the twin of an all-up row of N faces is an alternating row of 2N+1 faces, with lambda_alt^2 = 1 - lambda_up^2 (EXACT, checked) |
| 5_balls 3 | leaf spring s* = sqrt q arcsin Gamma | NOT CHECKED |
| 5_balls 4 | tan(pi E/d) = -i kappa; loss (d/pi) artanh kappa; half tooth past the match; springy beam arctan | HOLDS (EXACT by the cot sum; COMPUTED 401 clocks) |
| 4_memory 1 | reversing one level of a nested word keeps the offset, moves the echo phase | HOLDS, proof finished (EXACT) |
| 4_memory 1 | extra twins 1 at length 9, 4 at 12, none at 10, 11, 13, 14; 65770 sizes at length 18 | HOLDS to the integer, and the counts are generic: they come out with my own step 0.7123 and seam 1.3171 |
| 4_memory 1 | echo phase = constant + signed sum of level turns | NOT REBUILT beyond: three reversal choices give three phases |
| 4_memory 2 | lateness = T (cosh tau_L + cosh tau_R)/2 | HOLDS, proof finished (EXACT; 300 chains, worst miss 7e-9) |
| 4_memory 2 | one seam: current/lateness = sech A; 8 bits at A = 8 give 0.160, 238 times | HOLDS (0.1598, 238.3) |
| 4_memory 2 | table 11013, 786, 149, 35.9, 18.3, 40.4 | HOLDS (11013.23, 785.77, 149.42, 35.89, 18.26, 40.42) |
| 4_memory 2 | extra falls towards L^2/8N | HOLDS, and a floor for every N is proved: extra >= L^2/(8(N-1)) (EXACT) |
| 4_memory 3 | mean T 0.80 at 10 to 4000 seams; 961 without memory | HOLDS (0.804, 0.799, 0.801, 0.803; 960.9) |
| 4_memory 3 | threshold a* = 2.0904 (one bit), 3.6915 (two) | HOLDS |
| 4_memory 3 | "each extra bit adds close to 2 ln 2" | HOLDS, REWORDED: it approaches 2 ln 2 = 1.386 from above (1.601, 1.478, 1.430, 1.408) |
| 1_light 1 | colour-mean pass 0.75, 0.6, 0.535714, 0.500017, then 1 - g | HOLDS, proof finished (EXACT) |
| 1_light 1 | half-endless stack at g^2 = 1/2 gets in at 1 - 2/pi | HOLDS (0.363380) |

Nothing was BROKEN. Three things were reworded.

## Detail

### 5_balls (scripts b1_row_rebuild.py, b2_quarter_turn.py, b3_clocks.py)
**What would make them false or empty.** (i) "Slowest swing" depends on the end condition, so the all-up numbers could just be one convention. (ii) The defect numbers could be finite-size artefacts. (iii) The random-sign law could be a fit with a story attached. (iv) "Still part" could be built in by how "held" is measured.

**My road.** Get rid of the edges. A unit edge at frequency k carries u_n sin(k(1-x)) + u_{n+1} sin(kx), all over sin k. Balancing Z u' at node n gives Z_n u_{n+1} + Z_{n-1} u_{n-1} = (Z_{n-1} + Z_n) cos k u_n. Divide by sqrt(Y_n) with Y_n = Z_{n-1} + Z_n. That gives a Jacobi chain with zero diagonal, eigenvalue cos k, and bonds
  a_n = 1/sqrt((1 + q^(-s_n))(1 + q^(s_{n+1}))).
So the only bonds are sqrt(q)/(q+1) (sign kept), q/(q+1) (hill: up then down) and 1/(q+1) (valley: down then up). EXACT. Holding the ends gives Dirichlet. I cross-checked by direct shooting on the string: 0.73300220195 both ways, and 0.33132899216 both ways for one turned-over face.
- All up: cos(slowest) = 2 sqrt(q)/(q+1) cos(pi/(N+1)). This gives the maker's four numbers exactly, so their convention is clamped nodes. (k - wall) N^2 tends to 5.51, which is the 5.5/n^2 in their notes.
- The defect values are the same at 40, 160 and 640 faces. The ratio between two and three turned over tends to sqrt q (2.4071, 2.2883, ..., 2.2363 out to 7 faces).
- Random signs, 200 rows per point. The fitted exponents are 0.313, 0.389, 0.578 and 1.303 against 0.273, 0.366, 0.580 and 1.300 from the formula. At p = 0.65 the correlation of log(slowest) with the deepest drop of the ledger S (running maximum minus S) is -0.96, and with the longest downhill run it is -0.51. Mechanism (EXACT in the scaling): a hill of drop D holds a swing at k^2 ~ q^(-D). A biased walk's deepest drop grows like ln N / ln(p/(1-p)) (KNOWN). So the formula holds; "longest downhill run" names the wrong thing, since that grows like ln N / ln(1/(1-p)) and would give 0.767 at p = 0.65.
- Quarter turn. For uniform rows the identity is SSH-type: lambda_alt^2 = (1+Gamma^2)/2 + (1-Gamma^2)/2 cos(theta) and lambda_up = sqrt(1-Gamma^2) cos(theta'), with theta = pi - 2 theta'. All 10 of 10 values of an all-up row of 20 appear in an alternating row of 41. The maker checked their claim in time steps; mine is the frequency form.
- Still part. The still state is u = x on the swing with flux 1, and the tree adds resistance sum q^(-n) = 1/(q-1). Its energy is E_s = L + 1/(q-1). Light that is a unit stretch in one cell has overlap 1 with it, so the amplitude is 1/E_s and the energy left in the swing is L/E_s^2. That is the maker's formula. If the light is spread evenly over the swing instead, the share is L/(L+1/(q-1)), not squared. So the formula is true for this one choice of light. Rungs below the wall: 0 at L = 1, 2, then 1, 1, 2, 9 at L = 3, 5, 10, 40 (agrees with their "list of rungs was empty").
- Clocks. Sum over n of 1/(E - n d) = (pi/d) cot(pi E/d) gives tan(pi E/d) = -i kappa exactly. With 401 clocks: loss 0.25564 and 0.25599 against exact 0.25615 for kappa = 2/3 and 3/2. The offset from a whole tooth is 0.008 against 0.481, and one clock breaks away (loss 116). Springy beam: 0.14751 against 0.14758.

### 4_memory (script m1_memory_rebuild.py)
**What would make them false.** (i) The twin counts might belong to one lucky step size. (ii) Lateness might be defined so that the formula is built in. (iii) The table might be a local minimum only. (iv) The 0.80 might drift down at longer lengths.
- Nested reversal, proof. Reversing a block gives M_{v^R} = R M_v^T R^(-1). For any [[al, be],[be*, al*]] the transpose equals D M D^(-1) with D diagonal. Diagonal matrices commute with every seam and with the sign flip sigma_z, and only seams and sigma_z sit between blocks. So the D's cancel in pairs and leave the whole word conjugated by one diagonal matrix: |alpha| is unchanged and beta turns. EXACT.
- Counts: 2, 3, 6, 10, 20, 36, 72, 135, 272, 528, 1052, 2080, 4160, ..., 65770 at length 18. Extra coincidences beyond flip and reversal: 1 at 9 and 4 at 12, zero elsewhere to 14. These come with my own generic step and seam.
- Lateness, proof. Write the chain as A R(th) B. Then d arg(alpha)/d th = (|A11|^2|B11|^2 - |A12|^2|B21|^2)/(2|alpha|^2), and cosh^2 a cosh^2 b - sinh^2 a sinh^2 b = (cosh 2a + cosh 2b)/2. So lateness (2 d arg/d th) = T (cosh tau_A + cosh tau_B)/2. EXACT. It is the phase derivative, not built in.
- Table: my own optimiser (frames in SO(2,1), equal steps, closure as a constraint, 6 to 12 starts) lands on the same minima.
- Floor for every N, EXACT: cosh d >= 1 + d^2/2, and each step is at most d_before + d_after, so the sum of d is at least L/2 and the sum of d^2 is at least L^2/(4(N-1)). Hence extra >= L^2/(8(N-1)): 1.282 at N = 40 against 1.417 found. It is reached by a zigzag straddling home.
- Threshold: the inward-half average of ln(cosh a - sinh a cos phi) equals 2 ln cosh(a/2) - (4/pi) Ti2(tanh(a/2)) to 10 digits at three values of a (COMPUTED; not proved here). At large a the root moves by 2 ln 2 per halving of the sector (EXACT asymptotics), which is why the steps come from above.
- Simulation, 4000 chains by 4000 seams: T 0.804, 0.799, 0.801, 0.803. With a = 3 and one bit the drift is 0.6411 per seam, so 2565 at 4000 seams (the maker had 2571). The 0.80 is just the stationary mean at a = 1, not a constant of the geometry.

### 1_light toy 1 (script l1_endless_stack.py)
- Colour means at g = 1/2: 0.750000, 0.600000, 0.535714, 0.500017, 0.500000. At g = 0.2, 0.7071, 0.9 the limit is 1 - g to 10 digits.
- Proof finished, EXACT. Let I(g) = integral of sqrt(1 - g^2/sin^2 phi) over the band. Then dI/dg = -g times the integral of dx/((1-x^2) sqrt(c^2 - x^2)) over (-c, c), with x = cos phi and c^2 = 1 - g^2. That integral is pi/g (KNOWN). So dI/dg = -pi, I(0) = pi, and I = pi(1 - g).
- Half-endless stack: 0.363380 at g^2 = 1/2. At g = 1/2 I get 0.564009, the same number 1_light's diary gives for the absorbed share with vanishing loss (0.5640). These are two roads to one number: what gets in is what a lossy endless stack eats (GUESS for why: KNOWN-type statement, not derived here).
