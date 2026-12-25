# Toys

Object throughout: the ordered product round a polygon, W = overlap(1,2) overlap(2,3) ... overlap(N,1).
price = -log|det W|, phase gamma = arg det W.

## 1. The price of a phase (toy1_price_of_phase.py)
Move: add corners; cut sides.
Map (B27): corner count -> time; price -> dissipation; phase -> area.
- EXACT: regular N-gon: |z| = cos(pi/N) / cos((pi - gamma)/N), 0<=gamma<=2pi, and tan((pi-gamma)/N) = cos(theta) tan(pi/N). Checked to 1e-14.
- So N*price -> gamma(2pi - gamma)/2. Same for gamma and 2pi - gamma.
- KNOWN (from memory of the Bargmann invariant range literature, not checked, no web): this curve bounds all N-corner values. COMPUTED: 40000 random polygons for each of 9 cases, price - bound >= 0 (smallest 3e-9).
- EXACT: rank k is rank one in the wedge space, so it pays the same bound.
- EXACT: price >= L^2/(2N), L = length walked.
- COMPUTED: cutting a triangle's sides into 1..1000 pieces: phase 0.4358191863 fixed, corners*price -> 1.91511 (L^2/2 = 1.88035 is the floor, reached at constant speed; these sides differ in length).

## 2. Swap kept and dropped = walk backward (toy2_kept_dropped.py)
Move: put 1-P wherever P was.
Map: (P, forward) -> (1-P, backward).
- EXACT (Jacobi's complementary minor identity, KNOWN algebra): det W_dropped(forward) = det W_kept(backward), for any corners, any rank, any idempotents, straight or oblique.
- So with straight projectors: det W_dropped = conjugate of det W_kept. Same price, opposite phase, on every polygon, not only smooth loops. COMPUTED error <= 5e-16.
- Oblique (B23, B202): forward and backward sizes differ (|f/b| = 0.907, 1.32, 1.10). Books blind to direction (B202); this loop is not.
- COMPUTED, smooth two-level non-Hermitian loop: N*(1 - fwd*back) -> 3.349 - 1.315i (product: price, dies). fwd/back -> 0.5548 + 1.6899i (ratio: holonomy, stays).
- Only the determinant is shared: traces differ for rank above 1.
- Three-way split does not cancel at finite N: left over times N^2 -> -1.1308 (COMPUTED). It cancels only in the limit; the two-way split cancels exactly.

## 3. The needle and the swapping loop (toy3_needle_and_swap.py)
Move: turn a real direction by half a turn (run it backward, it is the same); walk round an exceptional point twice (B13).
- EXACT: needle, N equal steps: W = -cos^N(pi/N) -> -1. N*price -> pi^2/2 (10000 steps: 4.934802).
- EXACT: exceptional point, two turns: W = -cos^{2N}(pi/2N), forward = backward at every N. Reason via toy 2: the loop exchanges kept and dropped, so its two directions cannot differ.
- So the turning can be made free; the minus sign cannot.
- Triangle and mirror (B115): glued along one side, phase 0.6598 = twice 0.3299; walked one after the other, phase 8e-17 and price 1.029 = sum of both.

## 4. Each solid as an eye (toy4_solid_eyes.py)
Move: corners = directions; walk every face; add phases and prices.
| solid | faces x corners | phase total / 2pi | price total / 2pi | first moment that sees direction |
|---|---|---|---|---|
| tetra | 4x3 | 1 | 1.0491 (= 6 ln 3 / 2pi) | 3 |
| cube | 6x4 | 1 | 0.7744 | 4 |
| octa | 8x3 | 1 | 1.3238 | 4 |
| dodeca | 12x5 | 1 | 0.6503 | 6 |
| icosa | 20x3 | 1 | 1.5446 | 6 |
- EXACT: price total = F * p * log[cos((pi - 2pi/F)/p) / cos(pi/p)].
- KNOWN: the "first moment" column (design strength).
- Fine meshes (COMPUTED): price total does NOT go to zero. Triangles (81920 faces) 1.75122, squares 1.02628, hexagon dual 0.58345.
- EXACT in the flat limit, regular p-gon faces: price / phase = tan(pi/p): 1.73205, 1, 0.57735. Isoperimetry says nothing goes lower; the excess is the mesh's irregularity.
- GUESS: price total of a fine mesh is a reading of its face shape that no refinement washes out. Good eye for mesh shape.
- Odd, not explained: hexagon dual goes 0.5918, 0.5830, 0.5823 (level 3), then up 0.5827, 0.5832, 0.5835. GUESS: the twelve pentagons.

What it makes me see: what stays put when the system grows is what can be read without knowing how finely you walked (the phase, the sign, the shape of the face); what dies is the price of one loop, but make the number of loops grow with the fineness and the price stays too, because each face pays for its own shape and nothing shares the bill.
