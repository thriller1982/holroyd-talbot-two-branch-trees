# Two general refinements: remembered witnesses and illegal-set LYM

These lemmas organize the cover arguments in the double-fork project.
They do not solve the full conjecture or assert a priority result.

## 1. Remembered-witness decoding at a prescribed covering number

Let \(F\) be an intersecting \(r\)-uniform family of cover number
\(t\). Fix \(E\in F\) with an order on its \(r\) vertices.
The unknown member \(A\in F\) reveals its least selected point in \(E\),
and the earlier points of \(E\) are known absent. At each subsequent
stage choose a witness \(W\in F\) disjoint from the known selected
prefix \(S\) of size \(j<t\). To decode the next selected point
one may take the first point in \(A\cap W\) after deleting
known absent points from the ordered witness.

Remember one previously used witness \(H\) together with \(a\)
distinct points of \(H\) known absent from \(A\). Every remembered
witness contains the point selected when it was used, which is
still in \(S\). Put \(s=|S\setminus H|\le j-1\).
If \(a\ge j+r-t\), select \(s+r-t+1\le a\) known absent points
as \(U\subseteq H\). Then
\[
  (H\setminus U)\cup(S\setminus H)
\]
has size exactly \(t-1\) and contains \(S\). It is not a cover.
A witness \(W\) disjoint from it must meet \(H\) within \(U\),
so at least one identified point of \(W\) is already absent.
This step has at most \(r-1\) choices instead of \(r\).
If the condition fails, choose an ordinary witness disjoint
from \(S\), guaranteed by \(j<t\).

For a deterministic upper-bound decoder, set
\(\delta=1\) when the previous rule is guaranteed and use
exactly one designated known absent point of the new witness;
otherwise set \(\delta=0\). Order its remaining \(r-\delta\)
points. For response index \(p=0,\ldots,r-\delta-1\), the new
witness has at least \(\delta+p\) points now known absent.
The remembered lower bound on absent points can thus be
updated by \(a\mapsto\max(a,\delta+p)\). This yields an integer
state recurrence for the number of prefix histories; a distinct
set prefix is counted no more than its number of histories.
At the first query \(j=0\) simply use \(E\), with (r) possibilities
if \(r=6\). No disjoint witness is needed at depth \(t\).

At \(r=6\), the resulting depth-\(t\) bounds are:
\[
\begin{array}{c|rrrr}
t&3&4&5&6\\ \hline
\text{prefixes}&194&1007&4884&22493 .
\end{array}
\]
The bound at \(t=6\) also bounds the entire ordinary family.
It is an ordered-decoding refinement of the Erdős–Lovász
argument as presented e.g. by [Arman and Retter](https://arxiv.org/abs/1604.04686),
and the dyadic state bookkeeping is only a sufficient upper bound,
not a characterization of extremizers.

## 2. A stronger Boolean LYM bound on forbidden completions

Let \(F\) be any family of **independent** sets in a graph.
A cover is *minimal* when no proper subset covers \(F\).
Suppose \(B\) is a nonindependent \(r\)-set, pick a graph edge
\(ab\) inside \(B\), and identify its two ends to one fresh point
in a set of size \(r-1\). Project every minimal independent cover
\(C\subseteq B\) to this new ground set. These projections are
distinct and form an antichain.

To verify this, if projections of distinct covers \(C,D\)
satisfy \(C'\subseteq D'\), then either \(C\subseteq D\) in the
original graph, which contradicts minimality, or (after swapping
the edge labels) \(a\in C,\ b\in D\) and
\(C-\{a\}\subseteq D-\{b\}\). The proper subset \(D-\{b\}\)
is not a cover. Take an actual member of \(F\) avoiding it.
This member must contain \(b\) to meet \(D\), so cannot contain
\(a\), and misses \(C\) altogether. This also handles equality
of the projected sets. Neither cover can contain both endpoints,
by independence.

Uniform random orders of the \(r-1\) points produce a maximal
Boolean chain meeting at most one element of an antichain.
Consequently
\[
 \sum_{\substack{C\subseteq B\\ C\text{ minimal independent cover}}}
    \frac{1}{\binom{r-1}{|C|}}\ \le\ 1. \tag{1}
\]
In particular a bad six-set contains **at most one minimal
independent five-cover**; if it contains one it cannot contain a
different minimal independent cover of any size. At level four the
denominator is five, not the nine slots from the purely geometric
estimate that does not use actual minimal-cover witnesses.

For a concrete family of admissible independent \(r\)-sets,
we may assume it is inclusion-maximal in its layer. Its independent
covers of size at most \(r\) pairwise intersect by disjoint extension
using \(\mu(T)\ge2r\) (see COVERING-REDUCTION.md).
Thus all ordinary \(r\)-supersets of any of its independent
minimal covers can be added simultaneously in ordinary set-space
without destroying intersection. If \(G\) is the union of forbidden
supersets added in this way, summing (1) gives
\[
 |G|\ \ge\sum_C
 \frac{\#\{\text{nonindependent }r\text{-supersets of }C\}}
      {\binom{r-1}{|C|}},
\]
for any collection of minimal independent covers of sizes
at most \(r-1\). Purely rank-\(r\) independent covers have no
forbidden supersets and need not be included. This is finite
incidence counting, not a purported LYM theorem for a graph
independence complex.

## 3. Geometry of small deficient boundary sets

Stay in the no-one-edge-arm double-fork region, with the two
split vertices at distance at least ten. If an independent set
\(S\) of at most five vertices has \(|N(S)|<|S|\), choose an
inclusion-minimal deficient \(S_0\subseteq S\).
As in RANK6-ORDER32-HIGH-COVERS.md, its open neighborhood has
\(|S_0|-1\) vertices, and the bipartite forest between \(S_0\)
and that neighborhood is connected with every neighborhood
vertex of induced degree exactly two. Connectivity to the
outside world requires a split vertex in the neighborhood.
The small induced tree has at most nine vertices, cannot contain
both split vertices, and cannot follow the original bridge away
from its unique split vertex: the internal bridge vertices
would force the rest of the bridge by degree two. It therefore
consists of two whole odd-length terminal arms at the same
split vertex, with points of \(S_0\) on their odd levels.
Both lengths are at least three, so the possible arm lengths
are \(3,3\) (then \(|S_0|=4\)) or \(3,5\) (then \(|S_0|=5\)).
These are actual edge lengths.

In particular for \(N=31\), every independent five-set has
at least four neighbors. If it contains a \(3,3\) obstruction
and has only four neighbors, its extra vertex outside the two
three-edge arms and their center must be either another leaf
or a degree-two neighbor of that split vertex. Indeed the only
vertex of the three-point boundary that can have an outside
neighbor is the split vertex (the other two are penultimate
degree-two vertices). An outside vertex must contribute at least
one new neighbor: if it were a leaf at the split vertex this
would be a one-edge arm, which is excluded. It contributes
at most one by the assumption on the total boundary.
Thus, if \(p\) is the split vertex's number of arms and \(q\)
the other count, there are at most \((p+q-2)+(p-1)\) choices
for the extra vertex. Once two length-three arms exist, the
arm-vertex budget \(31-n-2\le20\) implies \(p+q\le9\), hence
at most thirteen extra choices. At most six three-edge arms
or four five-edge arms can occur in the total arm budget.
The number of deficient five-sets is consequently bounded by
\[
 \binom62\cdot13+6\cdot4=219.
\]
This deliberately overcounts by allowing arm pairs at
different forks; the upper bound remains valid.
