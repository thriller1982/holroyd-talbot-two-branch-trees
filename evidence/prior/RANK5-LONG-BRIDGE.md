# Rank five in the long-bridge region: complete proof with a two-graph certificate

**Claim.** Let \(T\) be a tree with exactly two split vertices, each with
at least two arms, all arms of length at least two edges. Assume the
bridge has at least ten edges and \(r=5\le\mu(T)/2\).
Every intersecting family of independent five-sets is no larger than
a maximum actual five-star of \(T\). This handles the remaining
long-bridge region at rank five only. It makes no claim of Lean
verification or of a full-rank theorem.

Use \(N=|V(T)|\), \(n=\) number of internal bridge vertices, \(n\ge9\).
As proved in COVERING-REDUCTION.md §1, if \(N\le22\), then \(\mu(T)\le9\),
so such parameters do not occur. The argument for \(N\ge25\) is
entirely mathematical. For \(N=23,24\) the only potentially
admissible cases are two explicitly generated graphs, and a checked
finite matching certificate closes them.

## 1. Diversity pays for every nonstar at \(N\ge25\)

The diversity \(\gamma(F)=\min_z|\{A\in F:z\notin A\}|\) is the
number of members outside a most popular vertex. Theorem 2 of
[Kupavskii–Zakharov, *Regular bipartite graphs and intersecting families* (2018)](https://old.mccme.ru/circles/oim/mmks/works2017/1-s2.0-S0097316517301607-main.pdf),
at uniformity five and its parameter \(u=3\), says
\[
 \gamma(F)\ge q_N:=\binom{N-4}{2}\quad\Longrightarrow\quad
 |F|\le f(N):=\binom{N-1}{4}-\binom{N-4}{4}+\binom{N-4}{2}.
\]
It applies to the actual independent sets considered as ordinary
sets, with no compression or assumption on their point of maximum
degree. All \(N\) here exceed \(2\cdot5\).

For \(N\ge26\), \(f(N)\le\binom{N-5}{4}\), the standard path lower
bound on a real leaf star. Indeed the difference at \(N=26\) is
\(5985-5566=419>0\). Its first and second forward differences there
are \(548\) and \(140\); its third is \(N-8>0\) for \(N\ge26\).
These follow by applying Pascal to the explicit polynomial.

For \(N=25\) the standard leaf bound is \(4845\), six short of
\(f(25)=4851\). The following surplus fixes it. If \(G\) is a nonpath
tree on \(m\ge7\) vertices, then
\[
  i_4(G)\ge i_4(P_m)+\max(0,m-9).
\]
Choose a fixed induced claw in \(G\) and repeatedly delete a leaf \(x\)
outside it, which exists while more vertices remain. The leaf recurrence
for \(i_4\), minus the path recurrence, has nonnegative contribution
\(i_3(G-N[x])-i_3(P_{|G|-2})\) at each step (forest path bound).
For steps at sizes at least seven it contributes at least one, except
possibly when the neighbor of \(x\) is one of the three fixed claw leaves
and has degree exactly two. Each such neighbor can be exceptional at most
once: deleting its outside leaf leaves it with the sole fixed incident
edge. In every other case, deleting \(N[x]\) either retains the claw or,
if its neighbor has degree at least three, disconnects the remaining
forest. A connected tree with a claw has more independent triples
than a path: the excess is \(\sum_v\binom{d(v)-1}{2}\), by counting
forbidden edges and overlapping pairs of edges. For a disconnected
forest on at least five vertices, connecting two component endpoints
of degrees at most one by a new edge destroys at least one independent
triple (choose the third point outside their old closed neighborhoods);
the resulting forest still has at least the path count. Thus among the
\(m-6\) steps down to size six at most three contribute zero, establishing
the surplus. Now for any real leaf of \(T\) its neighbor has degree two
since no arm has length one; deleting its closed neighborhood leaves
a connected tree on 23 vertices and leaves the other split vertex of
degree at least three. Its four-set count gains at least \(23-9=14\),
enough.

It remains for \(N\ge25\) to handle \(\gamma(F)<q_N\). If it is zero,
\(F\) is a star subfamily. Otherwise take a most popular vertex \(z\)
and a member \(A\) avoiding it. Every z-star member disjoint from \(A\)
is absent from \(F\). Their count is \(i_4(T-N[z]-A)\), at least
\[
 \binom{N-9-d_T(z)}{4}.
\]
Indeed there are at least \(N-1-d_T(z)-5\) vertices left, and for
\(m'\) forest vertices the lower bound is \(\binom{m'-3}{4}\).
Because there are at least nine internal bridge vertices, and on the
other side of each branch at least two arms, every vertex has
\[
 d_T(z)\le\left\lfloor\frac{N-13}{2}\right\rfloor.
\]
For a branch vertex with \(p\) arms, \(N\ge 11+2(p+2)\) implies
this for degree \(p+1\); other degrees are at most two.
Put \(h=\lceil(N-5)/2\rceil\ge10\), so the exclusion count is at least
\(\binom h4\). Since \(N\le 2h+5\), we have
\(\binom h4\ge\binom{2h+1}2\ge q_N\): the first is equivalent to
\((h-1)(h-2)(h-3)\ge24(2h+1)\), equality at \(h=10\) and a larger
increment on the cubic side thereafter. Thus the missing star members
outnumber all \(\gamma(F)\) off-star members, proving the bound
at the original legal rank, including critical rank.

## 2. At most two 24-vertex cases below the diversity cutoff

For fixed \(N\le24\) and \(n\ge9\), one has \(n\le14\) and
the two sorted arm-length lists are integer partitions of
\(N-n-2\) into parts \(\ge2\), split into two lists of at least two
parts each. Reflecting the bridge exchanges the lists; keeping only
lexicographically ordered pairs loses no isomorphism class.
The bounded checker `verify-rank5-census.py` enumerates exactly these
lists for \(N=23,24\) and constructs an actual independent dominating
set of size at most nine for every rejected tree. It independently
checks domination and independence of each witness. The only retained
types are the 24-vertex trees with \(n=10\), and all six arms of
length two, split \(2+4\) or \(3+3\). Both have \(\mu=10\): each
arm always needs one vertex, and every chosen bridge or center
vertex dominates at most three internal bridge vertices, so at
least \(\lceil10/3\rceil=4\) extra vertices are required. Choosing
the six arm first vertices and an independent dominating set of
the ten-vertex interior reaches ten. The checker need not be trusted
as a minimum solver to discard a tree; an explicit valid size-nine
or smaller witness suffices.

## 3. Finite matching certificate handles every two-point cover

On each of the two remaining graphs the Frankl–Wang bound in
COVERING-REDUCTION.md §1 excludes every family of cover number
at least three, since \(m(24,5,3)<\binom{19}{4}\).
A one-point cover is a star. For a two-point cover \(u,v\), let
\(L=I_4(T-N[u]-\{v\})\), \(R=I_4(T-N[v]-\{u\})\) be the two
exclusive tail domains. Members using only \(u\) and using only \(v\)
are cross-intersecting in those domains. On disjoint copies of \(L,R\)
put an edge for disjoint tails. Then at most one endpoint of each
matching edge can be present in the two subfamilies. If \(s_{uv}\)
is the number of independent five-sets through both points, a
matching of size \(m\) gives the bound \(|L|+|R|+s_{uv}-m\).
This does not assume the ambient graphs \(L,R\) are the same.

The finite verifier `verify-rank5-cover.cpp` uses each of the
\(2\binom{24}{2}=552\) actual vertex pairs and checks matchings
directly: every matched pair is disjoint and no left/right slot is
reused. The ambient layer is checked in two ways, by splitting all
independent five-sets and by deleting exact closed neighborhoods.
The verifier succeeds only if each checked matching covers at least
\(|L|+|R|+s_{uv}-M\), where \(M\) is the maximum of the 24 actual
star counts. It does not need an unverified claim that the matching
algorithm finds an optimum.

## Reproduction and limits

Run `verify-rank5-census.py` with Python 3 and build
`verify-rank5-cover.cpp` as C++17 without `NDEBUG`. The paper
bound for all \(N\ge25\) and the finite construction for exactly
two graphs below that cutoff are separate. No large numerical
enumeration is used to extrapolate bridge lengths, and the proof
does not extend the rank range beyond five. The inherited short-bridge
and one-edge-arm arguments remain in CHECKPOINT.md. The existing
short-bridge endgame verifier was rerun for internal bridge counts
4 through 8; it is not used as a certificate at count 9 or 10.
