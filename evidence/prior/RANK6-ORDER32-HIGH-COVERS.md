# Rank six, order 32: ruling out four- and five-cover counterexamples

**Claim.** The admissible rank-six case on 32 vertices in the remaining
long-bridge, no-one-edge-arm region is EKR. Together with the preceding
rank-six notes this settles all orders at least 32 in that region.
This proof uses the numerical statement of Zhang's 2026 preprint as
an external theorem, not a classification of independent families.

Let \(T\) be a tree with two split vertices, each with at least two
arms, all of length at least two. There are \(n\ge9\) internal bridge
vertices and \(N=32\) total vertices. Assume \(\mu(T)\ge12\).
A real leaf star has at least
\[
 L=\binom{26}{5}=65{,}780
\]
members. By RANK6-COVER-AMPLIFICATION.md it suffices to treat ordinary
cover number \(t=4,5\) for the actual independent intersecting family.
We may take a maximum family \(F\), in particular inclusion-maximal
among the independent six-sets. If working instead from a hypothetical
larger family, extending it to a maximum can only increase its cover
number, and all cover cases are considered.

## 1. Independent covers and forbidden completions

Any two disjoint independent sets \(C,D\) of sizes at most six can
be extended to disjoint independent six-sets: extend \(C\) to a
maximal independent set, remove \(D\), choose six containing \(C\);
then extend \(D\) to maximality, remove the chosen six, and choose
six containing \(D\). Each step leaves at least six vertices by
\(\mu(T)\ge12\). If the two original sets are both covers of \(F\),
both extensions must be in \(F\) by maximality, a contradiction.
Therefore all independent covers of sizes four and five are
pairwise intersecting. Adding all ordinary six-sets through any
of these covers preserves intersection with each other and with
\(F\). Complete the resulting family to a maximal *ordinary*
intersecting family \(\widehat F\). Cover number cannot decrease
when adding members, so \(\tau(\widehat F)\ge4\).

By [Huajun Zhang, *Large Maximal Intersecting Families with
Covering Number at Least Three*, arXiv:2611.00149v1, Theorem 1.3](https://arxiv.org/html/2611.00149v1),
the ordinary numerical bound at these parameters is
\(\max(q_{\rm Z},g_2)=66{,}762\) unless the family is isomorphic
to \(\mathcal G_1\). That exception has cover number three,
and so does not apply. If \(G\) denotes the set of forbidden
(nonindependent) six-sets among the added completions, then
\(G\subseteq\widehat F\setminus F\). In a hypothetical case
\(|F|\ge L\), there is the tight budget
\[
 |G|\le66{,}762-|F|\le982. \tag{1}
\]
The bound and cover monotonicity remain valid if only a chosen
subcollection of independent covers is used to add completions.

## 2. A reduced ordered branching bound at intermediate depth

This is a non-uniform bound on the number of decoded *prefixes*,
not an assertion that the number of minimum covers is small.
Fix an ordered \(E=\{e_1,\ldots,e_6\}\in F\). Each unknown
\(A\in F\) has a least selected point \(e_i\) in \(E\), so
\(e_1,\ldots,e_{i-1}\) are known absent from \(A\). At depth \(j\),
with \(1\le j<t\), a prefix \(S\subset A\) contains \(e_i\)
and \(j-1\) other known points. Normally a witness disjoint
from \(S\) exists and supplies at most six branches.
When \(i\ge j+6-t+1\), put \(s=|S\setminus E|\le j-1\).
Choose an absent set \(U\subseteq E\) of size \(s+7-t\).
Then
\[
 D=(E\setminus U)\cup(S\setminus E)
\]
has size \(t-1\) and contains \(S\). It is not a cover.
There exists a witness \(W\in F\) disjoint from \(D\), hence
from \(S\). Since \(W\) intersects \(E\), it includes a point
of \(U\), which is already forbidden for \(A\).
Thus this query supplies at most **five** branches. All witnesses
and orders can be chosen deterministically from the prefix data,
using the least admissible new point of the unknown set as the
answer. A prefix can occur on different query histories; for
upper bounds on resulting extension classes deduplicate its
underlying set after branching.

More explicitly, \(s+7-t\le j+6-t\le i-1\), explaining the
condition on \(i,j\). At depth \(t\), summing the products of
query bounds through the six first-index choices gives:
\[
\begin{array}{c|c|c}
 t &\text{pruned queries in branches }i=1,\ldots,6&
       \text{number of depth-}t\text{ prefixes at most}\\
 4&(0,0,0,1,2,3)&3\cdot216+180+150+125=1103\\
 5&(0,0,1,2,3,4)&2\cdot1296+1080+900+750+625=5947 .
\end{array}
\]

## 3. Five-point covers

If \(t=5\), let \(c_5\) be the number of independent five-covers.
Every such cover has at least two neighbors outside it: otherwise
its vertices would be leaves all attached to the same parent,
impossible here. Each yields at least two forbidden ordinary
completions. A forbidden six-set contains at most two independent
five-subsets, since omitting one point must destroy a fixed edge.
Hence (1) gives \(c_5\le982\).

Decode to depth five. A noncover prefix has at most six actual
extensions in \(F\), because a witness avoiding it must meet the
new singleton. A cover prefix has at most \(32-5=27\) extensions.
Therefore
\[
  |F|\le6\cdot5947+21c_5\le56{,}304<L.
\]

## 4. Four-point covers: compare multiplicities in forbidden six-sets

Let \(\mathcal C_4\) be all independent four-covers, and let
\(\mathcal C_5^\circ\) be all independent five-covers that
contain no such four-cover. (Only the latter can arise from
a decoded member that contains no four-cover.)
For \(C\in\mathcal C_4\), define
\(v(C)=i_2(T-N[C])\), the number of valid independent six-extensions.
Let \(b(C)=\binom{28}{2}-v(C)=378-v(C)\) be the forbidden count.

### The worst four-cover still forbids at least 97 extensions

The following argument applies to every independent four-set.
If its open boundary has size at least four, there are at most
24 vertices left beyond its closed neighborhood, so \(v(C)\le276\).

If its boundary is smaller than four, choose an inclusion-minimal
nonempty subset \(S\subseteq C\) with \(|N(S)|<|S|\).
Minimality implies \(|N(S)|=|S|-1\), and every boundary vertex
has at least two neighbors in \(S\): otherwise removing the
unique neighbor would leave a smaller deficient set. The bipartite
forest on \(S\cup N(S)\) has at least \(2(|S|-1)\) edges and at most
that many; it is connected, and all boundary vertices have
exactly two neighbors in \(S\). A boundary vertex therefore
has degree two in the full graph unless it is a split vertex.
The subgraph must contain a split vertex in its boundary, since
otherwise it would be a whole connected component of size at
most seven. It cannot contain both split vertices as they are at
distance at least ten. The two retained directions at the
boundary split vertex do not use the connecting bridge: along
the bridge through degree-two vertices the closure conditions
would force the entire bridge through the other split vertex.
Instead both run along whole terminal arms. They must terminate
in \(S\) (boundary vertices already have degree two in the
induced graph), so both arm lengths are odd, each at least three.
The size bound of seven forces exactly two arms of length three,
\(S=C\), and \(|N(C)|=3\).

Deleting \(N[C]\) removes those two full arms and their fork.
If that fork originally had \(p\) arms and the opposite
one had \(q\ge2\), their total arm vertices are at least
\(2(p+q)+2\) and at most 21, whence \(p\le7\).
The residual forest on 25 vertices has exactly \(p-1\)
components: \(p-2\) remaining detached arms and the other
component containing the opposite fork. It has at least
\(25-6=19\) edges, so \(v(C)\le\binom{25}{2}-19=281\).
Thus in all cases
\[
 v(C)\le281,\qquad b(C)\ge97,\quad
 v(C)\le\frac{281}{97}b(C). \tag{2}
\]

### Charge four- and five-cover completions without counting twice

Take \(G\) in (1) from both \(\mathcal C_4\) and \(\mathcal C_5^\circ\).
For a forbidden six-set \(B\), let \(a_B\) count the independent
four-covers in it and \(d_B\) count its five-covers from
\(\mathcal C_5^\circ\). Any one tree edge in \(B\) excludes six
of its 15 four-subsets, so \(a_B\le9\), and \(d_B\le2\).
If \(d_B=1\), every counted four-cover contains the vertex
outside this minimal five-cover, and must avoid at least one
of its neighbors (the other five vertices are independent).
Hence \(a_B\le\binom43=4\). If \(d_B=2\), the only edge in \(B\)
is between the two distinct omitted vertices; every independent
four-subset lies in at least one of the minimal five-covers,
so \(a_B=0\). Therefore
\[
 a_B/9+d_B/2\le1
\]
in all cases. Summing and charging at least two forbidden
extensions per minimal independent five-cover, as before, yields
\[
 \sum_{C\in\mathcal C_4}b(C)/9+|\mathcal C_5^\circ|\le |G|. \tag{3}
\]

Finally, members containing a four-cover number at most
\(\sum_{C\in\mathcal C_4}v(C)\). In the residual family no prefix
of size four is a cover of \(F\), so each of the at most 1103
depth-four prefixes has at most six branches to depth five.
Noncover five-prefixes yield at most six completions each;
a cover five-prefix of a residual member is in
\(\mathcal C_5^\circ\) and yields at most 27 completions, with
deduplication as above. Thus (1)–(3) give
\[
\begin{aligned}
 |F| &\le 36\cdot1103+\sum_{C\in\mathcal C_4}v(C)
                  +21|\mathcal C_5^\circ|\\
 &\le39{,}708+\frac{2529}{97}|G|
 \le39{,}708+\frac{2529}{97}\cdot982
 <65{,}780.
\end{aligned}
\]
This handles \(t=4\), completing the claim. It does not settle
the remaining 31-vertex or smaller region, where the allowance
from the ordinary second extremum is larger.

## 5. Follow-up: five-point covers at order 31

The remembered-witness recurrence and the stronger illegal-set
incidence bound in COVER-DECODING-LYM.md give one step further.
For \(N=31\) and cover number five, let \(c_5\) be the number of
independent five-covers, all minimal. All but at most 219 of
them forbid at least five ordinary six-extensions; the exceptional
ones still forbid at least four. By the compressed LYM injection
the forbidden completions of distinct such covers do not
overlap. Thus their ordinary saturation adds at least
\(5c_5-219\) illegal sets.

Now the second-extremal ordinary bound from Zhang is \(58{,}735\)
at \(N=31,r=6\), applicable because five is greater than the
exceptional family's cover number. The leaf-star floor is
\(L=\binom{25}{5}=53{,}130\). If \(|F|\ge L\), the budget for
added illegal sets is at most \(5605\), whence
\(c_5\le\lfloor(5605+219)/5\rfloor=1164\).

Remembering the best earlier witness rather than always using the
first witness yields at most 4884 size-five decoded prefixes.
Noncover prefixes have at most six completions, cover prefixes
have at most \(31-5=26\). Consequently
\[
 |F|\le6\cdot4884+20c_5\le52{,}584<53{,}130.
\]
Therefore at order 31 the remaining high-diversity rank-six
classes have cover numbers three or four. The ordinary
maximal-completion theorem is again used only for a numerical
budget; the ordered prefixes and forbidden-neighbor counts
are in the actual graph.
