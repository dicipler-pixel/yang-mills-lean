# A stronger floor on the whole range

> For SU(2) and SU(3) in three dimensions a better floor, on the longer range, is in [COMBINED_WINDOW.md](COMBINED_WINDOW.md).

**Jeromie Beasley** — 24 December 2026. AI-assisted: found by one Claude agent, strengthened by a second that was sent to break it, checked line by line by a third reading. Conditional on THEOREM.md. Prior art not searched.

**In plain words.** THEOREM.md lets the vacuum pull every state down by the same worst-case amount. But a single loop of four links cannot be pulled down at first order: a neighbouring face always makes a longer loop, and longer loops cost more. Counting that once, and not twice, raises the floor for every coupling below the end of the range. The end of the range itself does not move.

Notation of THEOREM.md: x = lambda/lambda_c, s = sqrt(1-x), c = 4C_F, c_2 = second neutral energy at lambda = 0 (6C_F; N = 4: 10), M(f) = sum of C(X)||f_X||, beta = 1 - s = 2b theta.

## Theorem
Let 0 < lambda <= lambda_c. Neutral sector. kappa = c/c_2 = 2/3 (N = 4: 3/4). e = 0 for U(1) and N not 3. For SU(3): e = -lambda/2 for even states; for odd states e = +lambda/2 if every closed 4-link path of the box is the edge of a face, else e = 0. Put sigma = s + x/2 + e/c and

y* = [1 + kappa sigma - sqrt((1 - kappa sigma)^2 + 2 kappa x (1-s))]/(2 kappa).

Then every level g > 0 above the vacuum satisfies **g >= c max(s, min(y*, s/kappa))**. For e = 0, y* <= s/kappa always, and **y* > s for every 0 < x < 1**: this floor is better than the old one on the whole range, with no side condition.
Expansion for e = 0: y* = 1 - (7/8)x^2 + ..., N = 4: 1 - (9/8)x^2.

*Proof.* Let g = cy be a level, y < 1 + e/c and y <= s/kappa (otherwise done). f = phi/psi, f_1 its low part, f_h the other nonconstant blocks, a = M(f_1), h = M(f_h), G = 1 - kappa y. Then G >= beta, and G > 0.
Move the first-order low term lambda S on f_1 to the left side. Let ua be the norm of the low output of T' on f_1, va that of the high output of T on f_1, and ph, p'h the low and high output of T on f_h. By (2) and (5):
u <= beta - x/2, u + v <= beta, p + p' <= beta.
(For the second: lambda S gives at most (x/2)a, T' at most (beta - x/2)a in total.)
The equations (C(Z)-g)f_Z = (2 grad T.grad f)_Z, summed in norm, give

low: (1 + e/c - y)a <= ua + ph;  high: Gh <= va + p'h <= (beta-u)a + (beta-p)h.

a > 0: if a = 0, the second gives (G - beta + p)h <= 0 and the first p h >= 0; with G > beta, h = 0, impossible. (G = beta means y = s/kappa, which is already the claim.)
So ph <= (beta-u)a p/(G-beta+p) <= (beta-u)a beta/G, since p <= beta and G >= beta. The right side of "low" is then at most a[u + (beta-u)beta/G], which grows with u. Put u = beta - x/2:

**1 + e/c - y <= beta - x/2 + beta x/(2(1 - kappa y))**, i.e. (sigma - y)(1 - kappa y) <= x(1-s)/2.

The left side falls in y up to its first zero, so y is at least the smaller root y*. For e = 0, at y = s the left side is (x/2)(1 - kappa s) > (x/2)(1-s), so y* > s. At y = s/kappa it is (s + x/2 - s/kappa)(1-s) <= x(1-s)/2, so y* <= s/kappa. QED

| x | s | first form, now replaced | C' | C', N = 4 |
|---|---|---|---|---|
| 0.05 | 0.9747 | 0.9976 | 0.9978 | 0.9972 |
| 0.1 | 0.9487 | 0.9893 | 0.9911 | 0.9888 |
| 0.2 | 0.8944 | 0.9455 | 0.9648 | 0.9570 |
| 0.3 | 0.8367 | 0.8297 | 0.9230 | 0.9096 |
| 0.5 | 0.7071 | – | 0.8002 | 0.7805 |
| 0.8 | 0.4472 | – | 0.5116 | 0.4954 |

(units of c = 4C_F, e = 0)

**Corollary (straight charge pair). PROVED.** Charges F and F-bar joined by exactly ONE shortest path in the box, of D links (e.g. along a lattice line in an open box). Then V >= C_F D y* with kappa = D/(D+2), e = 0. *Proof.* Same argument with c = C_F D, c_2 = C_F(D+2) (Corollary 2). The low part is the single block on that path; a face shares at most one link with a straight path, or in general cannot return the path to itself, so there is no first-order term. As D grows y* -> s, so this does **not** improve the string tension.


## Why nothing stays low at first order, except for SU(3)
Two different closed 4-link paths share at most one link. So a face other than the path leaves at least 6 links, which is a high block. The path's own face gives a low block only if F x F contains F-bar, that is N = 3. There the shift is -lambda/2 for states even under U -> conj(U) and +lambda/2 for odd ones (one square, exact slopes -0.4998 and +0.5002).

## Numbers, three dimensions (rounded down)
| SU(2) lambda | old floor | new floor | | SU(3) lambda | old floor | new floor |
|---|---|---|---|---|---|---|
| 0.01 | 2.835 | **2.969** | | 0.01 | 5.129 | **5.301** |
| 0.03 | 2.473 | **2.738** | | 0.05 | 4.216 | **4.685** |
| 0.05 | 2.049 | **2.324** | | 0.08 | 3.373 | **3.810** |
| 0.07 | 1.509 | **1.727** | | 0.1 | 2.666 | **3.012** |
| 0.09 | 0.600 | **0.682** | | 0.13 | 0.843 | **0.908** |

SU(3) uses the even shift, which is the lower of the two. Values from checks/stronger_floor.py.

## Limits
Neutral states, and straight pairs as stated. For a pair round a corner the formula is false: U(1), x = 0.05, exact 1.98753 against 1.99683. The string tension does not improve. Tests on one and two squares are weak near x = 1, where the true gap hardly moves. Fixed spacing, strong coupling; not the continuum.
