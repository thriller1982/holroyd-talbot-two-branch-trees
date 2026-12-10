# Rank six, order 31: the three-point-cover case

Scope: two split vertices, all pendant arms of length at least two,
at least nine internal vertices on the bridge, order 31, and
(\mu(T)\ge 12). Every intersecting family of independent six-sets
with a minimum ordinary cover of size three is bounded by an
actual vertex star. This is a finite-profile certificate, not a
full rank-six or a Lean result. Diversity below 2925 is already
covered by RANK6-COVER-AMPLIFICATION.md.

## Exact sections and cross bounds

Fix a minimum cover (C={u_0,u_1,u_2}). The five-tail families
(A_i) record members whose selected points in (C) are exactly
({u_i}), and each is nonempty because (C-{u_i}) does not
cover. The four-tail family (B_i) has cover trace (C-{u_i});
the three-tail (H) has trace (C). All tails have a common
potential ground set of size 28. Distinct (A_i,A_j) are
cross-intersecting, as are (A_i,B_i). These statements do not
assume that (C) is independent.

For (k=4,5) and (a \ge 1), let (p_k(a)) count the (k)-sets
in ([28]) whose lex-first disjoint five-set has zero-based lex
rank at least (a). By [Hilton's lex lemma, as quoted in
Frankl–Wang, Lemma 2.5](https://arxiv.org/html/2605.08603v1), if
a family of (a) five-sets crosses a family of (k)-sets, the
other family has size at most (p_k(a)). The numerical
comparison passes to initial lex segments only; no graph family
is shifted. The rank for a five-set (v_1<\cdots<v_5) counts the
five-sets first differing at position (i) by choosing (v)
between (v_{i-1}) and (v_i), then taking the remaining
(5-i) points to the right of (v). For any fixed tail, its
first disjoint five-set is the five least points not in the tail.

If two five-tail families both have size strictly greater than
(\binom{27}4-\binom{22}4+1=10236), the Frankl–Kupavskii
[Theorem 1.5 in Huang–Kupavskii](https://arxiv.org/html/2606.20085v1)
with (a=b=u=v=5, n=28) gives both zero diversity. Such a
section, if centered at (x) outside (C), has size at most
15471, or 13309 when (C) is independent. Indeed the tree has a
matching of at least 11 edges (cf. RANK6-COVER-AMPLIFICATION §4).
After deleting (C \cup {x}), at least seven survive, giving
(\binom{27}4-7\binom{25}2+\binom72=15471) for the residual
four-sets. When (C) is independent, a neighbor of (u_i)
lies outside (C) and differs from (x) (the original set is
independent). Delete that neighbor too. Six surviving edges
give (\binom{26}4-6\binom{24}2+\binom62=13309).
Other possible restrictions can only lower these bounds.

If (a=max_i|A_i|) is within the respective centered cap,
maximize (v+p_4(v)) over the positive values up to that cap.
The exact maxima are 16234, 18396, respectively. If (C)
is independent then (H) has at most (\binom{25}3) members:
the union of the neighborhoods of three independent vertices
has at least three, since each has at least one, any two
leaves have distinct parents and a two-point boundary for
three independent vertices would force two leaves at a
degree-two parent or at least one cycle. In detail the
induced graph between three points and a boundary of size
two is a forest, so has at most four edges. If all three
points are leaves they have distinct parents; if only one
is a leaf degrees sum at least five; if two are leaves the
remaining point must have degree two, adjacent to the
distinct parents, and those parents (each of degree two)
already have both incident edges, making the resulting
five-vertex path an entire component, impossible here.
Thus size at most (3(16234)+\binom{25}3=51002). If (C) is
not independent, one (B_i) and (H) are empty, and the
sum is at most (2(18396)+15471=52263). Both are below
the universal leaf lower bound (L=\binom{26}5=53130).

## The upper envelope for a section larger than the centered cap

Let (a=|A_i|) be largest and exceed the applicable cap, and
let (x,y) be the other two singleton sizes. The centered cap
and the cross theorem give
\[
  1le x,yle s=\min(a,p_5(a),10236),\qquad
  x+yge d=\max(0,2925-b_i^+).
\]
Here (b_i^+=p_4(a)) unless the complementary pair in (C)
is an edge, in which case (b_i^+=0). The lower bound on
(x+y) follows because exactly (x+y+|B_i|) members avoid
(u_i), at least the assumed diversity 2925.

For the other two pair sections, let (c) be their larger
graph-allowed cap rounded *up* to a multiple of 128, never
allowing a value below either cap after first clipping by
(p_4(1)). A tail of size (j) occupying a fixed independent
trace (Ssubset C) must lie in (T-(Ccup N(S))), so the
unrounded caps are its exact order-(j) independent-set
counts. Any trace spanning an edge has cap zero. Use
\[
 a+b_i^++|H|^+ +
 max_{substack{1le x,yle s\x+yge d}}
  (x+\min(p_4(x),c)+y+\min(p_4(y),c)).
\]
If a different complementary pair is forced zero, omit the
bonus on that coordinate. The formula is symmetric in
(x,y), so the identity of the omitted side is irrelevant.
If both other pairs are forced zero, omitting only one is a
relaxation. When one bonus is omitted, its coordinate may be
set to (s) without decreasing the expression or violating
the constraint. Otherwise suffix maxima in the (y) term
give the integer maximum exactly. Empty feasible boxes have
no contribution. Graph cap for (|H|) is counted as above.

In the same graph with (m) available vertices for (A_i),
choose one five-tail in another nonempty singleton section.
At least (\binom{m-9}{5}) independent five-sets avoid that
witness: at least (m-5) vertices remain, and the minimum
forest independent-set count at any fixed order and rank is
the path count (see SPARSE-DIVERSITY-BOUND.md). Consequently
(ale i_5(T-(Ccup N(u_i)))-\binom{m-9}{5}).
The code keeps prefix maxima of the expression excluding
(|H|^+), as (a) ranges up to the permitted value.

## Finite census and arithmetic

The input census consists of (nin[9,21]) internal bridge
points and two sorted lists of at least two arm lengths at
least 2, totaling (29-n). Ordering the lists up to bridge
reversal represents every eligible tree. Rooted-tree counts
for minimum independent domination use three states:
selected (children unselected), unselected and dominated
by a selected child, or unselected and requiring the parent
as its dominator (children unselected and dominated below).
At the root only the first two states are allowed. There are
469 legal trees. For each of (\binom{31}3=4495) covers,
all three choices of its largest singleton are included,
even if the cover cannot occur. Residual independent counts
use inclusion–exclusion on forest edges; at rank five only
edge groups spanning at most five points contribute. For
three edges those groups are trees on four points or a path
with two edges plus a disjoint edge. For four edges the
five-point trees are a path, star, or fork.
The true star at each vertex (z) is (i_5(T-N[z])).

`verify-rank6-order31-tau3.cpp`: all 6,324,465 envelopes
(including technically inapplicable profiles) are at most
52476; the uniform star lower bound is 53130. Together
with the centered-cap case this closes (N=31,\tau=3).
A few direct independent layer counts are included as
arithmetic controls, not as the principal certificate.
