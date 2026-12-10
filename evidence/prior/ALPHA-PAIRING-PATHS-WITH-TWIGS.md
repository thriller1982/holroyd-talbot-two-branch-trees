# Disjoint pairing up to the alpha rank sum for paths with two-edge twigs

Let \(\mathscr C\) consist of a disjoint union of base paths,
with arbitrarily many pendant two-edge twigs attached at
any of the base vertices. A twig here has two new vertices
and two new edges, out from its base vertex. The new
vertices of different twigs are distinct, and no new twig
is attached to another twig's vertex. The base path
components can include isolates. This class includes all
two-edge-arm double-fork trees and their exterior tail
forests \(R_p(a)\) used in physical bridge matching.

The following inexpensive specialization of [Kamat's leaf
compression](https://arxiv.org/abs/1010.0947) gives a
substantially larger allowance than min-maximal rank alone:
\[
  0\le s\le t,\qquad s+t\le\alpha(H),\quad H\in\mathscr C
  \quad\Longrightarrow\quad
  I_s(H)\text{ injects disjointly into }I_t(H).
\]
Here \(\alpha(H)\) is the size of a largest independent
set, not \(\mu(H)\). The assertion concerns a disjoint
transfer, not an EKR statement about a largest star in
a tree lacking isolates.

## Proof of the closure and rank allowance

If any twig is present, choose its terminal leaf \(z\)
and its neighbor \(p\) (the nearer of the two new
vertices), which has degree two. If there are no twigs
but there is an edge, choose an endpoint \(z\) of a base
path and its neighbor \(p\) of degree at most two.
The main child \(H-p\) remains in \(\mathscr C\) and its
\(\alpha\) is unchanged because a maximum independent set
using \(p\) can instead choose \(z\). The duplicate-tail
child \(H-N[p]\) also remains in \(\mathscr C\). If a
twig played the role of \(z,p\), its base vertex is
removed, the other twigs there become ordinary isolated
edges, and the original base path splits at that vertex.
If no twig was present in the graph, deletion in the tail
child simply shortens paths.

The three possible vertices in \(N[p]\) induce a path
(and for degree one only an edge); hence an independent
set loses at most two vertices on this deletion. Thus
\(\alpha(H-N[p])\ge\alpha(H)-2\), maintaining the
hypothesis for the two ranks \(s-1,t-1\).
The ordinary cross-intersecting two-child sum induction
of MIXED-RANK-FOREST-COVER §1 now applies with \(\alpha\)
in both children. The base, an edgeless graph, is exactly
the Hall matching of disjoint ordinary sets, and a
zero source rank also causes no problem. This proves
the statement without a \(\mu\) restriction.

The direct Boolean interval proof in
MIXED-RANK-FOREST-COVER §5 now gives **mixed-rank**
unit-sliding transfers for the same common exterior
class, whenever \(s+t\le\alpha(H)+\lceil a/2\rceil\),
including when \(2t\) exceeds that bound.

## Isolates also give an actual EKR consequence

If \(H\in\mathscr C\) contains an isolated point \(x\), then
an actual \(x\)-star is maximum at every \(2r\le\alpha(H)\).
Run the same leaf compression on intersecting families
in a single rank. Both children keep \(x\), the main
child's rank remains admissible by preservation of
\(\alpha\), and the duplicate rank \(r-1\) is admissible
by its loss of at most two. The ambient \(x\)-star has
exact size equal to the sum of the \(x\)-stars of those
two children: each \(p\)-lift with \(x\) has its \(z\)-lift,
the other main-branch \(x\)-sets are just those in \(H-p\),
and \(x\) is unaffected by removing \(N[p]\). Thus both
child bounds add to the actual parent's star.
The edgeless base is ordinary EKR; rank one is immediate.
No isolate is assumed in the main double-fork problem,
so this corollary must not be used to claim that problem.

This proof note does not claim bibliographic priority.
It identifies a larger actual matching leverage at
shortened bridge domains; crossing between different
port-bearing slices remains a separate mathematical issue.

## Several cross families on the same real forest

The same proof supports \(k\ge2\) pairwise cross-intersecting
families \(\mathcal A_i\subseteq I_{r_i}(H)\) of possibly
different ranks, \(r_1\le\cdots\le r_k\):
\[
 H\in\mathscr C,\quad \sum_i r_i\le\alpha(H)
 \quad\Longrightarrow\quad
 \sum_i|\mathcal A_i|\le |I_{r_k}(H)|.
\]
Compress all families at the same leaf, and apply the
two-child cross-sum induction to every pair concurrently.
The duplicate-tail rank sum decreases by \(k\ge2\), so
the possible drop of two in \(\alpha\) causes no loss.
For rank zero, a nonempty family forces all other families
empty; empty zero-rank families may simply be dropped.
In the edgeless base, sample uniformly disjoint sets of
sizes \(r_i\) from a random permutation of the universe.
At most one belongs to its corresponding family; the
resulting sum-of-densities bound gives the cardinality
bound because \(\binom n{r_i}\le\binom n{r_k}\) when
\(r_i+r_k\le n\) and \(r_i\le r_k\).
For arbitrary forests the same proof at rank sum at most
\(\mu(H)\) needs no closure restriction. For positive
ranks it also gives the boundary
\(\sum_i r_i\le\min(\mu(H)+k-1,\alpha(H))\): the main
branch preserves the parameters, and the duplicate
branch drops \(k\) rank units and uses the ordinary
\(\mu\) allowance, valid also if it has rank-zero families.
This applies only to actual common domains. In the
bridge work, giving each of three physical alternatives
its own unequal tail domain still requires an additional
joint allocation, not three separate pair matches.
