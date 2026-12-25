# Sixteen points with signs only
24 December 2026. Jeromie Beasley, with AI assistance (Claude). Not refereed.

## The question
Put a sign on every pair among n points. A triple is odd when it holds an odd number of minus signs. Let N be the number of odd triples. Let D be the fewest minus signs you can reach by re-signing points (flipping a point flips every pair at it). h(n) is the smallest N/D over all sign patterns with D > 0. It is the first Cheeger constant of the simplex, with signs.

## What was known
- h(n) >= n/3 always, with equality whenever n is not a power of two (Meshulam and Wallach; D. Kozlov, The first Cheeger constant of a simplex, arXiv:1610.07136, 2017).
- For n a power of two, n at least 8: h(n) <= n/3 + 4n/(3(n^2-8)) (Kozlov, Theorem 4.6). At 16 this is 168/31 = 5.4194.
- h(16) > 16/3 (K. Renken, dissertation, Bremen 2021; seen in its abstract only, the full text could not be opened from here).
- Kozlov's Conjecture 5.4, which he calls very daring: every graph that reaches h(n), apart from one small exception (G_2(1) and G_2(1) side by side), can be written as a staircase graph.
- With permutations of three or more letters in place of signs, the constant is n/3 for every n at least 4, powers of two included (J. Beasley, coboundary-k3-lean). The sign case is what that paper leaves.

## Result 1. A graph that beats every staircase
The 38 edges listed in `sixteen_points.py` give N = 204 and D = 38, so
**h(16) <= 102/19 = 5.36842 = 16/3 + 2/57.**
All 18,737 staircase graphs on 16 points were listed. The best one that is cut-minimal gives 27/5 = 5.4.
102/19 is smaller. So no graph that reaches h(16) is a staircase, and **Conjecture 5.4 fails at n = 16**.
This is a finite check with nothing sampled. Three separate programs agree on N and D, one of them in C++.
Not decided here: the exact value of h(16), and the milder conjectures 5.2 (triangle-free) and 5.3 (bipartite). The nine best forms of this graph all hold triangles, but nobody has shown that this graph is the best one.

## Result 2. A closer family of staircases
Take a regular polygon with 2t+1 corners, t even. Put a heap of 4 points on each corner, except one corner with 2 and the two corners opposite it with 3 each. That is n = 8t points. Cut the circle anywhere, and give a pair a minus sign when going out along the line is the long way round. Then
- D = n^2/8 - 2,
- 3N - nD = 6 at every size,
- so **h(n) <= n/3 + 16/(n^2 - 16)** for n = 16, 32, 64 and every larger power of two.

| n | this family, above n/3 | Kozlov's bound, above n/3 |
|---|---|---|
| 16 | 1/15 | 8/93 |
| 32 | 1/63 | 16/381 |
| 64 | 1/255 | 32/1533 |

The known bound closes on n/3 like 1/n. This one closes like 1/n^2.
Checked over all re-signings at n = 16, 24, ..., 72 (heaps may be flipped whole: points of one heap see the same signs and agree with each other). For all n it rests on the lemma below plus a count. The count: N is a cubic and D a quadratic in t, and both formulas are matched at eight values of t.

## The lemma behind it: on a circle, moving the cut is always enough
**Statement.** Put weighted marks on a circle, no two opposite. A pair is minus when the short way crosses the cut. Then among all re-signings, the fewest minus weight is reached by moving the cut.

**Proof.** Walk the circle twice, letting the sign t(u) of each mark change after one turn. Let M be the running sum of w t, centred so M(x + full turn) = -M(x). Counting each mark with the marks within half a turn of it, twice the score is
Q = 2 sum of w t(u) M(u + half turn) - sum of w^2.
In one turn t has an odd number m of blocks of equal sign. A cut is m = 1. M rises or falls steadily on each block, so it has m peaks e(1), ..., e(m) a turn, and block j has weight b(j) <= |e(j-1)| + |e(j)|.

Suppose m is 3 or more, and flipping any single block makes Q smaller.

*Case A, no block longer than half a turn.* Then the average of t(u) M(u + half turn) over block j is more than b(j)/2. So opposite each block M takes a value of size over b(j)/2, and these m values alternate in sign. M has only m peaks a turn, so each value lies under its own peak and the peaks alternate in sign. Then b(j) = |e(j-1)| + |e(j)|. Adding |e(s(j))| > (|e(j-1)| + |e(j)|)/2 over all j gives the sum of |e| greater than itself. Impossible.

*Case B, one block L longer than half a turn.* All other blocks lie in the rest of the circle, so the points opposite them all lie inside L, where M is steady. Say t is + on L. The next two blocks are - and +. Opposite them the carried M is -M on L, which only falls. The block flips ask it to be negative on average over the first and positive on average over the second. Impossible.

So some block can be flipped at no cost. That removes two sign changes. Repeat until m = 1. QED

Also tested on every pattern and every re-signing for 3 to 13 marks, with no failure.

## What still needs doing
A second pair of eyes on the lemma. A Lean check: result 1 is finite and suits it. The full text of Renken's dissertation, in case it already holds a graph like this. A search of the literature on two-graphs, where the same objects go by another name.
