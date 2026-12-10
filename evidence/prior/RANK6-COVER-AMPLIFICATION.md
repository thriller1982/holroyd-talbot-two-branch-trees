# Rank six: forbidden extensions of a small cover

**Proved here:** for every double-fork tree with arms of length at
least two and at least nine internal bridge vertices, rank six
is EKR for \(N\ge33\). At \(N=31,32\) it already holds for every
intersecting family with a two-point cover (and for all
low-diversity families). At order 32 the three-point cover case
is also closed, using Zhang's preprint stated in §5.
No claim for unrestricted families
at the smaller orders is made here.

## 1. Enlarge an independent family in ordinary set space

Let \(C\) be any cover of a nonempty intersecting independent
\(r\)-family \(F\) on the vertices of a graph \(T\). The ordinary
set family \(F^+=F\cup\{A\in\binom{V(T)}r:C\subseteq A\}\) is
intersecting and has at least the original diversity and covering
number: each off-center or missed-cover count is nondecreasing.
Every nonindependent superset of \(C\) in the \(r\)-layer adds a new
member, certainly absent from \(F\). Thus any ordinary upper bound
that applies also to \(F^+\) can be lowered by the number of these
forbidden supersets. This is safe even if \(C\) is not independent.

For \(r=6\) and a two-point cover \(C=\{u,v\}\), put
\[
 f=\binom{N-1}{5}-\binom{N-4}{5}+\binom{N-4}{3},\quad
 q=\binom{N-4}{3},\qquad L=\binom{N-6}{5}.
\]
If \(\gamma(F)\ge q\), use the Kupavskii–Zakharov bound \(f\) for
\(F^+\), not only for \(F\). If \(u,v\) are adjacent, all
\(\binom{N-2}{4}\) added supersets are forbidden. Otherwise let
\(b=|N_T(C)|\). Every leaf in the given double-fork tree has a
degree-two neighbor (no one-edge arms). Two leaves cannot have
a common neighbor: such a degree-two parent would disconnect
those three vertices from the rest of the tree. Therefore \(b\ge2\).
At least
\[
 B_b(N)=\binom{N-2}{4}-\binom{N-2-b}{4}
\]
supersets are forbidden by the boundary alone. This is
nondecreasing in \(b\). Additional forbidden supersets avoiding
that boundary are exactly the 4-sets containing an edge of
\(H=T-N_T[C]\), counted separately. In the nonadjacent case we
thus subtract from \(f\) both \(B_b(N)\) and any lower bound for
the edge part in \(H\).

The cases \(\gamma(F)<q\) hold for all \(N\ge31\), regardless of
the cover. Use §1 of SPARSE-DIVERSITY-BOUND.md without \(P_1\):
when the most popular vertex has degree at least six, \(P_3\)
alone settles it; otherwise \(P_2\) gives enough star losses.
For rank six both \(P_2,P_3\) and all their forward differences
are nonnegative at 31, as the arithmetic checker confirms.

## 2. Rank six at order 33 or more

For 33 and 34, if \(\tau(F)\ge3\), the Frankl–Wang bound
(`2605.08603v1`, Theorem 1.9 and §6) is respectively \(77{,}518\)
and \(87{,}263\), strictly below \(L=80{,}730\) and \(98{,}280\).
For a two-point cover and high diversity, subtracting \(B_2(N)\)
alone leaves \(78{,}561\) and \(90{,}335\), respectively.
The adjacent cover case subtracts more. A singleton cover
is a star. At \(N\ge35\) the general sparse theorem already
settles rank six. Thus \(N\ge33\) is closed.

## 3. Two-point covers at order 32

For \(N=32\), \(f=74{,}907\) and \(L=65{,}780\).
If \(b\ge3\), \(f-B_3(32)=65{,}052<L\).
For \(b=2\), the tree contains a matching of at least eleven
edges: after deleting its two centers the paths contain 30
vertices in total, at most seven odd arms (each at least three
vertices, and there are at most 21 total arm vertices), and
at most one odd bridge component. Summing the integral
half-lengths of these paths gives at least \((30-8)/2=11\)
disjoint edges. Deleting the four vertices of \(N_T[C]\)
removes at most four matching edges. Seven remaining disjoint
edges in \(H\) on 28 vertices forbid at least
\[
 7\binom{26}{2}-\binom{7}{2}=2254
\]
4-sets. This follows by the first two inclusion–exclusion terms
(already exact for seven pairwise disjoint edges at rank four).
Now \(f-B_2(32)-2254=65{,}723<L\).

## 4. Two-point covers at order 31

Here \(f=64{,}701\), \(L=53{,}130\). If \(b\ge5\), \(B_5(31)\)
alone suffices. If \(b=4\), the original matching has size at
least eleven: the paths have 29 total vertices, at most six odd
arms (at most 20 arm vertices), and at most one odd bridge.
Thus \(H\) on 25 vertices after six deletions retains at least
five matching edges, forbidding at least \(5\binom{23}{2}-10\),
which suffices in addition to \(B_4(31)\).

For the remaining cases the following elementary forest estimate
is used. If a forest \(J\) on \(m\) vertices has \(e\) edges and
\(a=\sum_x\binom{d_J(x)}2\) adjacent pairs of edges, then it has
at least
\[
 e\binom{m-2}{2}-\binom e2-a(m-4)
\]
4-sets containing an edge. In two-edge pairs, a disjoint pair
uses exactly four vertices and an incident pair uses three,
giving precisely the second-order inclusion–exclusion terms.

**Case \(b=3\).** At most one split vertex of \(T\) is removed.
If either of \(u,v\) is itself a split vertex, then its three
neighbors exhaust the boundary and the other cover vertex has
all its neighbors among them. This cannot reach the opposite
split vertex (the bridge is long). If neither is split but both
split vertices are adjacent to the cover, each needs a different
cover vertex. The two cover vertices have disjoint neighborhoods
because they are at distance at least eight.
Each would have degree at least two, as no leaf touches a split
vertex, contrary to \(b=3\). The maximum degree in \(T\) is at
most nine by the arm-count bound in RANK5-LONG-BRIDGE.md.
There are at least three internal edges in the five-vertex
deleted set \(N_T[C]\), one from the cover for each of its
three neighbors. If exactly one split vertex is removed,
we lose at most \(9+4\cdot2-3=14\) edges, so \(e\ge16\) in
the 26-vertex \(H\); there \(a\le\binom92+25=61\).
If no split vertex is removed, \(e\ge23\) and
\(a\le2\binom92+24=96\). The edge-part estimate is monotone
in \(e\) for fixed \(m,a\) in this range, so these lower
bounds yield at least \(2954\) and \(3983\) forbidden
supersets beyond \(B_3(31)\). Both suffice.

**Case \(b=2\).** Either both cover vertices are leaves with
distinct parents, or one is a leaf and the other has degree two
and both boundary vertices as neighbors. If neither were a leaf,
the two cover vertices and both neighbors would form a cycle.
In the first case, deletion removes two terminal two-vertex
path segments. In the second case the deleted induced set is
the first four vertices of a pendant path starting at the leaf.
If no split vertex is deleted, \(H\) is a connected 27-vertex
tree. Write \(p,t\) for the original two arm counts; \(p+t\le10\),
\(p,t\ge2\). The adjacent-edge-pair count is at most
\(25+\binom82+\binom22=54\), by
\(\sum_x\binom{d(x)}2=(m-2)+\sum_x\binom{d(x)-1}2\) in a tree
and since neither hub degree can increase. The edge-part
bound with \(e=26\) suffices beyond \(B_2(31)\).
If the fourth deleted vertex is a split vertex, it was at
the end of a three-edge arm. Let \(p\) be its original arm count
and \(t\) the opposite count. Now \(p+t\le9\), \(2\le p\le7\).
The residual graph has exactly \(p\) components (the \(p-1\)
other arms, and the remaining bridge with the other split
vertex and its arms) and no isolates, so \(e=27-p\) and
\(a=(27-2p)+\binom t2\). Substituting \(t\le9-p\) gives at least
\(5488\) edge-forbidden supersets for every \(2\le p\le7\)
(six exact integer substitutions). This also suffices beyond
\(B_2(31)\), for a combined forbidden count at least
\(6201+5488=11{,}689> f-L=11{,}571\).

## 5. Three-point covers at order 32 via the second ordinary extremum

Assume \(\tau(F)=3\) and fix a minimum cover \(C\).
In the ordinary set space enlarge by every six-set containing \(C\),
then complete to an inclusion-maximal intersecting family \(\widehat F\).
The completion still has \(\tau=3\): adding sets cannot lower the
covering number, and no new six-set avoiding \(C\) can be included,
because some six-set containing \(C\) is disjoint from it (\(32\ge12\)).

[Huajun Zhang, *Large Maximal Intersecting Families with Covering
Number at Least Three*, arXiv:2611.00149v1, Theorem 1.3](https://arxiv.org/html/2611.00149v1)
is an ordinary set-space stability result, used here as an external
preprint theorem, not as a proof about independent sets. It says
that an ordinary maximal family of cover number at least three
is either the exceptional \(\mathcal G_1(N,r)\) (three nonhub
members) or has size at most \(\max(q_{\rm Z},g_2)\). In the
latter case at \(N=32,r=6\) the bound is \(g_2=66{,}762\):
\(32\ge3\cdot6-1\), and
\(g_2=68{,}532-\binom{23}{3}+1\).

If \(C\) is nonindependent, every member of its ordinary up-star
is forbidden in \(F\). If it is independent, its boundary has
at least three vertices. In fact if there were only two boundary
vertices, at least two of the three cover vertices would have to be
leaves (two degree-two-or-more cover vertices adjacent to both would
produce a cycle). The leaves have distinct degree-two parents, and
the third cover vertex has both as neighbors. These five vertices
would form an entire connected component \(P_5\), impossible.
One boundary vertex is also impossible by the absence of shared
leaf parents. Therefore at least
\(\binom{29}{3}-\binom{26}{3}=1054\) supersets of \(C\) in
\(\widehat F\) are nonindependent. In the nonexceptional case,
\[
 |F|\le 66762-1054=65708<65780=L .
\]

If \(\widehat F\cong\mathcal G_1\), then at most three members of
\(F\) avoid its actual hub \(z\). The following argument applies to
any graph at an admissible rank: if at most \(r\) distinct members
avoid \(z\) then \(|F|\le |I_r(T;z)|\). Start from a maximal independent
set of \(T-N[z]\), which extends with \(z\) to one in \(T\), and take
a subset \(J\) of size \(2r-1\). If every off-z member \(A\) lies in
\(J\), the complements \(J-A\), individually joined with \(z\), are
distinct missing star sets. Otherwise a single \(A\) with a vertex
outside \(J\) leaves at least \(r\) vertices in \(J-A\), yielding
at least \(r\) distinct missing star sets through \(z\).
Either suffices, including at the critical admissible rank.
The exceptional class is thus also bounded.

This leaves only \(\tau(F)\ge4\) at order 32 (among rank-six
families of high diversity), and \(\tau(F)\ge3\) at order 31.
No outside priority claim is made.

## 6. Maximal covering number: ordered witness branching

For an intersecting \(r\)-uniform family \(F\) with \(\tau(F)=r\),
fix a member \(E=\{e_1,\dots,e_r\}\) in an arbitrary order.
For every \(A\in F\) let \(i\) be the index of its least point in \(E\).
Thus the first \(i-1\) points are known absent from \(A\).
Suppose the decoder already knows a prefix \(S\subset A\) of \(j\)
distinct vertices, including \(e_i\), and \(1\le j\le i-1\).
Write \(s=|S\setminus E|\le j-1\). Choose \(s+1\) of the known
absent points in \(E\), as a set \(U\). Then
\((E\setminus U)\cup(S\setminus E)\) has size \(r-1\), so there
is a witness \(W\in F\) disjoint from it. In particular \(W\)
avoids \(S\), and since \(W\) intersects \(E\), it contains at
least one point of \(U\). The intersection with the unknown \(A\)
therefore supplies one new point with at most \(r-1\) choices.
For \(i\le j<r\) a witness disjoint from \(S\) gives the ordinary
\(r\)-choice step. Use a fixed order to break ties. At depth \(r\)
each prefix is precisely its decoded member. Summing the leaves
of this ordered branching over \(i\) gives
\[
 |F|\le\sum_{i=1}^{r}(r-1)^{i-1}r^{r-i}=r^r-(r-1)^r.
\]
This is an elementary refinement of Erdős–Lovász branching;
the asymptotic factor \(1-e^{-1}\) is the scale attributed to
Tuza in [Arman–Retter's introduction](https://arxiv.org/abs/1604.04686).
No novelty claim is made for this bound.

In rank six, \(6^6-5^6=31{,}031\) is below the ordinary leaf-star
lower bound \(\binom{23}{5}=33{,}649\) already at \(N=29\).
At order 32 the only remaining high-diversity classes of rank-six
families therefore have covering number exactly four or five.

## Remaining range and audit boundary

The new irreducible rank-six window is contained in orders below
33, with only cover number four or five left at order 32, and cover
numbers three, four or five left at order 31. At orders 29 and 30 the
maximal-covering-number class is also settled.
Ordinary Frankl–Wang bounds alone need not control that window.
No use has been made of Zhang's December 2026 diversity theorem
at these small orders (its hypothesis \(N\ge6000\) forbids that).
