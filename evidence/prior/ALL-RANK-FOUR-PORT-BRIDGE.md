# A bounded trace reduction for the entire long bridge

## Statement and boundary

Let \(T\) have exactly two forks \(u,v\), with at least two
pendant arms on each side, all of length at least two.
Write \(x_1,\ldots,x_n\), \(n\ge9\), for its internal bridge
vertices. Fix an admissible rank \(1\le r\le\mu(T)/2\).
Let \(L,R\) be the two preferred actual leaves (shortest
odd arm on a side if available, otherwise longest even arm).
There is a four-symbol weighted relaxation of the full
intersecting problem, with two real leaf symbols and two
virtual ports:
\[
 \eta=x_1\quad(u\notin A),\qquad \eta=x_2\quad(u\in A);
 \qquad
 \theta=x_n\quad(v\notin A),\qquad \theta=x_{n-1}\quad(v\in A).
\]
Here a symbol is present if its representative is chosen
for that actual independent set \(A\). Exact weights count
all independent \(r\)-sets with that trace. The maximum
weight of an intersecting family of these four-symbol
traces is a single-symbol star. Therefore
\[
  \max |\mathcal F|\ \le\  \max\{S_T^r(L),S_T^r(R),
                                   S_T^r(\eta),S_T^r(\theta)\}.
\]
The two virtual weights are **not** actual vertex stars.
They must be compared separately before any EKR conclusion.
The relaxation applies even when the ordinary bridge
contraction creates an inadmissible child.

The two virtual star weights are in fact identical. If **either
side has an odd arm of length at most \(n\)**, that side's
preferred real leaf dominates both virtual terms. This structural
class satisfies the full non-strict Holroyd–Talbot bound
at **every admissible rank**, including the critical rank.
This is not a claim for arbitrary even-arm sides.

## 1. Left port projection

By CHECKPOINT §§15–16 (use the versions retaining every
actual bridge vertex), we can reduce to a weighted
intersecting trace family with the two preferred leaves
and all bridge vertices as real labels. All completions
have weight one before aggregation.

Apply the following operation to the actual completions of
that family. For sets avoiding \(u\), move \(x_2\) to \(x_1\)
if they contain \(x_2\) and their shifted set is not already
present; otherwise leave the set unchanged. This move is
legal, injective, and keeps every other physical vertex.
Keep just the label \(\eta\) in place of \(x_1,x_2\) as
defined above. The new traces are still intersecting.
Indeed if two new traces were disjoint, their origins
could have shared only \(x_2\), since old \(x_1\) always
gives \(\eta\). At least one origin must avoid \(u\) and
have kept its original \(x_2\), since otherwise both
give \(\eta\). That origin's shifted set was in the old
family, so its old trace (using \(x_1\) instead of \(x_2\))
would miss the other old trace. Contradiction. Saturate
all completions of the surviving new traces.

## 2. Sweep: erase \(x_3,\ldots,x_{n-2}\)

Here is a self-contained accounting of the bridge-specific
part of the local replacement, adapting the earlier arm
flows while keeping the opposite bridge-end restriction.
Let \(y=x_j\), \(w=x_{j-1}\), \(z=x_{j-2}\), proceeding
in increasing order \(3\le j\le n-2\). The letters \(w,z\)
in this section are physical vertices. The only possible
remaining label among the earlier physical positions is
the left state-dependent port.

First \(y\to\eta\) is weight-nondecreasing for every trace
containing \(y\) but not \(\eta\). In its fixed \(u\)-state,
let \(d=1\) or \(2\) be the representative of \(\eta\).
Remove \(x_j\), shift selected positions in \([d+1,j-2]\)
one step right, and add \(x_d\). The interval is hidden
and the change is injective, including the empty interval
cases. No outside adjacency is created: \(x_{j+1}\) was
absent and the earliest shifted position is \(x_{d+2}\).
Thus take a maximum weight intersecting trace family
with as few \(y\)-traces as possible; the standard
replacement argument makes it stable under \(y\to\eta\).
The graph on \(y\)-traces adjacent when meeting *only* at
\(y\) is bipartite, with parts given by \(\eta\)-presence.
Every bad edge has exactly one \(\eta\)-endpoint.

In any nontrivial component choose the heavier part. For
each trace \(P\) in it fix a bad neighbor \(D\). We send
its completions with total fractional output at least one
per completion to rank-\(r\) sets whose traces contain
\(P-y\), lack \(y\), and miss \(D-y\). Total input at any
target will be at most one. Two output traces meet, and
an output also meets each retained old trace: on the
chosen part there is no bad edge, and outside the
component there is no bad edge with a source. Each
output is missing from the old family because it misses
the chosen \(D\). Return all such outputs and drop the
lighter part of the component; the weight cannot fall
and the number of \(y\)-traces decreases. Thus no bad
edge remains and \(y\) can be forgotten. Saturating new
trace classes only increases their weight.

### Counts and markers for the flow

Use \(G=T-\{u,v\}\), a disjoint union of paths; the
inherited path-extension bound is \(L(G)\ge4r-2\), with
\(L(P_h)=h-\lfloor h/3\rfloor\), and an independent
\(d\)-set permits at least \(L(P_h)-2d\) additions in
\(P_h\). A forbidden trace label removes at most one
available physical vertex once the target center state
is fixed. In particular at most \(r-1\) vertices are
excluded by \(D-y\).

States are \(00,10,01,11\) (chosen forks). For sources
in \(00\), remove \(y\) then add one point, excluding
\(y\), all labels of \(D-y\), and \(z\) if it was absent.
There are at least \(L(G)-2(r-1)-r\ge r\) possibilities.
The extra exclusion of \(z\) costs no slack in this
lower bound: if \(z\) is addable, the three consecutive
points \(z,w,y\) are all addable before imposing the
exclusions. Writing \(h=3q+t,0\le t\le2\) for the path
length, if \(d<q\) use \(h-3d\ge L(P_h)-2d+1\);
if \(d\ge q\), the base \(L(P_h)-2d\) is at most two,
so three available points also provide the spare unit.
Give each edge mass \(1/r\).

For \(10\), remove \(u,y\), shift selected positions
\([2,j-2]\) left one, and add \(w\). This preserves the
left port: a chosen \(x_2\) now becomes \(x_1\).
The other genuine pendant arms need not change.
The set is independent, contains \(w\), lacks \(z\)
(its neighbor), and \(y\) is forbidden by \(w\).
There are at least \(r+1\) choices for a final point
avoiding \(D-y\); give mass \(1/(r+1)\) each.
A \(00\)-target containing \(w\) has at most one \(00\)
inverse (the added point must be \(w\)) and at most
\(r-1\) \(10\) inverses (remove the last added point then
invert the fixed shift). It therefore retains capacity
\(h_0=1-1/r-(r-1)/(r+1)=(r-1)/(r(r+1))\).
A \(00\)-target containing \(z\) has no \(10\) inverse
and at most \(r-1\) \(00\) inverses, with spare \(1/r\).
Other \(00\)-targets have at most \(r\) \(00\) inverses.

For \(01\) remove \(y\). For \(11\) remove \(u,y\) and
do the same left shift plus \(w\) as for \(10\).
Keep \(v\) initially, leaving \(r-2\) nonfork points.
The paths at \(v\) and the bridge lose one end relative
to \(G\). Each has at most one unit deficit in its
add-point bound (for \(01\), count the extra \(z\)
prohibition as described below). A deficit in a true
pendant arm gives an identifiable freed marker after
dropping \(v\), in the usual way:
- For a two-edge arm, there is a deficit only if its
  leaf is absent; the first vertex is then the marker.
- For a longer arm, a deficit requires length \(3q+1\)
  or \(3q+2\), with \(q\) disjoint three-point closed
  neighborhoods covering \(3q\) positions in the
  shortened path. Its first remaining position (actual
  second vertex) is unselected. After dropping \(v\),
  also shift the selected second vertices of all
  longer true arms to their first positions, as in the
  inherited arm flow. A deficit arm with its third
  vertex chosen marks its first vertex; otherwise it
  marks its second vertex. In the output, a first
  vertex together with a chosen third vertex identifies
  the first kind of mark; an actual second vertex
  identifies the other. Inverting nonmarked first
  positions restores their shifted second vertices.
  These newly added markers never equal a retained leaf.

On the bridge, a deficit means \(x_n\) is a freed
marker. We must check the extra \(01\) rule forbidding
\(z\) from being newly added. If that point was
addable, \(z,w,y\) are all addable in the bridge
shortened at \(v\), since \(j\le n-2\). Put \(n=3q+t\)
and let \(d\) be the number selected there. If \(d<q\)
the point-count floor \(n-1-3d\) leaves a combined
deficit of at most one, even after excluding \(z\).
If \(d\ge q\), the full-path base is at most two, and
the three points pay the extra exclusion. Moreover
if \(x_{n-1}\) was selected, one of the \(d\) covered
neighborhoods has size at most two; the point-count
floor rises to \(n-3d\) and cancels that possible
deficit when \(d<q\). So a combined deficit implies
\(x_{n-1}\) is absent and \(x_n\) is indeed a marker.
If the extra prohibition does not apply (including
\(11\)), the same reasoning without subtracting that
one point gives the usual deficit statement. When the
bad trace \(D\) forbids \(x_n\), do not count this mark;
that exclusion had already been automatic while
keeping \(v\). The available marks, in number
\(\beta\), can be added simultaneously: they lie in
separate pendant arms or at the far bridge endpoint,
and never touch the left \(w,z,y\) positions.

Continuing to keep \(v\), choose a final point avoiding
\(D-y\); for \(01\) also exclude \(y\) and forbid adding
\(z\) if absent. For \(11\) the point \(y\) is blocked
by \(w\). After accounting for any unavailable bridge
mark as an already blocked label, the lower bounds for
the numbers of choices are
\(r+2-\beta\) and \(r+3-\beta\), respectively.
Give these choices mass \(1/(r-1)\) each.
A \(v\)-only target without \(w\) has at most \(r-1\)
\(01\) inverses and no \(11\) inverse. One with \(w\)
has at most one \(01\) inverse (the addition was \(w\))
and at most \(r-2\) \(11\) inverses.

To supplement, drop \(v\) with the above shifts and add:
two marks for \(01\) with \(z\) present (uses spare \(1/r\),
since \(w\) remains absent); \(w\) and one mark for
\(01\) with \(z\) absent (uses spare \(h_0\)); two marks
for \(11\) (uses spare \(h_0\), with \(w\) already present).
The cases are identified in the target by \(w,z\) and
by one versus two marks. Each concrete output has at
most one supplement inverse. For \(r\ge3\), the extra
masses cover the outgoing deficits:
\[
\begin{aligned}
 \binom{\beta}2/r &\ge (\beta-3)_+/(r-1),\\
 \binom{\beta}2 h_0 &\ge (\beta-4)_+/(r-1),\\
 \beta h_0 &\ge
    \min\{(r-2)/(r-1),(\beta-3)_+/(r-1)\}.
\end{aligned}
\]
For the last line the \(01\) source in question always
has the immediate option to add \(w\) while keeping \(v\).
The elementary inequalities follow by splitting at
\(\beta=3,4,r\), or directly multiplying denominators.
Small \(r\) was already handled. This completes the sweep.

## 3. Right port and exact final weights

All that remains are \(L,R,\eta,x_{n-1},x_n\). Apply the
same near-end partial projection from the right, retaining
\(\theta\) instead of the two right positions. Its proof
uses only overlap in the currently retained symbols. No
left port changes in the right swap, so the exact argument
of §1 applies. The final four-symbol weights are therefore
an **upper relaxation**, without assuming that physical
intersection of opposite port orientations was preserved.

Fix a center state \(S\subseteq\{u,v\}\). For a trace \(P\)
let \(l\) count its real leaves, \(e\) its virtual ports.
In each pendant path, choosing its hub deletes its first
vertex; for a marked leaf, forbidding the leaf deletes one
end position, selecting it deletes that position and its
neighbor and contributes one chosen trace point. The
middle free bridge length is \(n-|S|-2-e\): both
center states first remove their adjacent blocked endpoints,
then for each port the inactive flag cuts one more end
point and the active flag cuts two. The remaining graph
\(H_S(P)\) is a disjoint union of paths. Its contribution
to \(W(P)\) is
\[
 i_{r-|P|-|S|}(H_S(P)).
\]
For \(n\ge9\) all these formulas have unambiguous end
intervals; empty arms after truncation contribute 1.

## 4. Four-symbol endgame, no numerical enumeration

For a path union \(H\), set \(B(H)=\sum\lceil m/2\rceil\).
The path polynomial has a decomposition into
\(x^f(1+x)^c\) with \(2f+c\ge B(H)\): for each path
branch on selection of its second point. If unselected
the first is a free point and continue after two; if
selected it contributes one fixed point and continue
after three. The base paths of length zero or one are
immediate. Multiplication over components proves the
claim. Consequently coefficients are nondecreasing from
degree \(k-1\) to \(k\) whenever \(2k-1\le B(H)\).

Write \(U=\sum_{\rm arms}\lceil(\ell-1)/3\rceil\).
Choosing both forks in a minimum-support construction
gives \(2r\le U+2+\lceil(n-2)/3\rceil\).
Each unmarked arm contributes at least its term of \(U\)
after the hub truncation; each marked arm may lose one
for its fixed halo status and one further unit if its
hub is chosen. Explicitly
\[
 B(H_S(Q))\ge U-|S|-l_Q+
                  \lceil(n-|S|-2-e_Q)/2\rceil
             \ \ge\ 2r-2|S|-|Q|-2 .
\]
The last comparison uses
\(\lceil(n-|S|-2-e_Q)/2\rceil\ge
\lceil(n-2)/2\rceil-|S|-e_Q\).
For nonempty \(Q\), this suffices for monotonicity up to
\(r-|Q|-|S|\). If \(Q\subseteq P\), each hidden path for
\(P\) embeds in that for \(Q\), so \(W(Q)\ge W(P)\).

Also \(W(\{a\})\ge W(\overline{\{a\}})\) for every symbol
\(a\). Hold the same hub state. If \(a\) is a port, both
the singleton and the complement triple choose one port,
and both pendant paths of the singleton are longer
(the leaves are now absent). If \(a\) is a leaf, its
marked arm in the singleton is one position shorter
than in the complement triple. Its bridge, however,
is two positions longer: if the target bridge has length
\(m\), fit the source bridge in its first \(m-2\)
positions, leave a spacer at \(m-1\), and map the surplus
vertex of the source arm to position \(m\). This breaks
a source edge at that arm endpoint but introduces no
new edge among images, so preserves independence.
The other marked arm only grows. If no shortening
actually affects the chosen arm (empty in a hub state),
no surplus embedding is necessary. In either case
the source coefficient at the original degree embeds
into the target at that degree, and the previous bound
promotes it two degrees to the singleton target rank.

On four symbols any maximal intersecting family with a
singleton is its star. Otherwise it contains the four
triples and the full set, and one pair from each
complementary pair of pairs. These three pairs are a
triangle or a pair-star. A pair-star differs from its
ordinary symbol star only by substituting the singleton's
complementary triple for that singleton, which cannot
raise weight. For a triangle on \(a,b,c\) with remaining
symbol \(d\), compare against the mean of the three stars
at \(a,b,c\). After cancellation, use the three
singleton-to-pair comparisons \(a\subset ab,b\subset bc,
c\subset ca\) and the three pair-to-triple comparisons
\(ad\subset abd,bd\subset bcd,cd\subset cad\).
Each uses monotonicity on nonempty subsets. Thus the
maximum is a symbol star, as asserted.

## 5. A single suitable odd arm dominates both virtual ports

For a left arm of length \(\ell\), use the polynomials
\(A_0,C_0,F,\Delta\) from ALL-RANK-BRIDGE-STAR-ORDER.
The virtual port star polynomial with its symbol factor
removed equals the actual \(x_1\)-star plus
\(x C_0 P_{\ell-1}F(n-3)\):
the extra class has \(u,x_2\) chosen. For the leaf \(L\)
of that arm the earlier identity now simplifies to
\[
 S_T(L)-S_T(\eta)
       = x(A_0-C_0)\Delta(\ell-2,n-2).
\]
Indeed \(P_{\ell-3}F(n-1)-P_{\ell-1}F(n-3)
=-\Delta(\ell-2,n-2)\) by the same two-step recurrences,
including \(\ell=2\) with \(P_{-1}=1\).
The virtual-star polynomial itself expands as
\[
 A_L A_R P_{n-2}+x(A_LC_R+C_LA_R)P_{n-3}+x^2 C_LC_R P_{n-4}.
\]
This is symmetric in the two sides, so \(S_T(\eta)=S_T(\theta)\)
coefficientwise. When \(\ell\le n\) is odd, the recurrence for \(\Delta\)
makes it nonnegative coefficientwise. Also \(A_0-C_0\)
is nonnegative since deleting first arm vertices reduces
the independence polynomial. The same comparison holds for an
odd arm on the right, and proves the stated one-side odd-arm region.
For an even arm the sign reverses; the relaxation alone
does not settle those sides. In the symmetric two-2-arm
case the excess \(S_T(\eta)-S_T(L)=x^3F(n-4)\) is real,
so a virtual port must not be reported as a true star.

## 6. Long-arm comparison and an all-rank sign classification

The same formula gives the sign even when the arm being
compared is longer than the bridge. Write \(d=\ell-n>0\).
Iterating only \(n-2\) steps gives
\[
 S_T(L)-S_T(\eta)
 =(-1)^{n-2}x^n (A_0-C_0)
       (A_RP_{d-2}-C_RP_{d-1}).                         \tag{3}
\]
For \(d=1\) the last difference is \(A_R-C_R\ge0\).
For \(d\ge2\) it is
\((A_R-C_R)P_{d-2}-x C_RP_{d-3}\).
We compare at a legal rank \(r\); the latter bracket
may be negative in high, inadmissible degrees.

Partition \(A_0-C_0\) according to the least chosen first
point among the other left arms. It equals \(x\) times a
sum of products \(D\) of path polynomials: for the chosen
arm delete its first two points, for earlier arms delete
their first points, and leave later arms unchanged.
Also \(A_R-C_R\) is at least \(x\) times the sum over right
arms of \(C_R\) with the corresponding \(P_{\ell_i-1}\)
replaced by \(P_{\ell_i-2}\). In checking a coefficient of
\((A_0-C_0)(A_RP_{d-2}-C_RP_{d-1})\), it suffices to
replace \(P_{d-2}\) in these positive contributions by
\(P_{d-3}\). Choose any two right arms. Their shortened
summands count respectively the sets in the path forest
with polynomial \(D C_R P_{d-3}\) avoiding an endpoint
of the corresponding right arm.

The degree to test in that forest, after the two explicit
factors of \(x\) and \(x^n\), is \(j=r-n-3\).
For either endpoint \(a\), the sets containing \(a\)
inject by deleting \(a\) into the \((j-1)\)-layer of
the forest with \(a\) deleted. That forest has Boolean
capacity \(B\) at least
\[
 U-\lceil(\ell-1)/3\rceil-2+
          \lceil(\ell-n-3)_+/2\rceil .
\]
Here at worst one extra unit is lost on the chosen left
arm and one on the shortened right arm. This capacity
is at least \(2j-1\): use \(2r\le U+2+\lceil(n-2)/3\rceil\)
and
\[
 \lceil(\ell-1)/3\rceil-\lceil(\ell-n-3)_+/2\rceil
       \le \lceil(n+2)/3\rceil
       \le 2n+3-\lceil(n-2)/3\rceil .
\]
Thus its \((j-1)\)-layer is no larger than its \(j\)-layer.
For each endpoint, at least half the source sets avoid it.
The two contributions sum to at least the full negative
term. Negative \(j\) is vacuous. This proves that the
coefficient multiplying the sign in (3) is nonnegative
at every admissible rank.

In summary, for any arm of length \(\ell\ge2\), the sign
of its actual leaf star minus the common virtual star,
at any legal rank, is determined weakly as follows:
- If \(\ell\le n\), the leaf wins (possibly ties) for odd
  \(\ell\), and the virtual star wins (possibly ties) for
  even \(\ell\).
- If \(\ell>n\), the leaf wins (possibly ties) for even
  \(n\), and the virtual star wins (possibly ties) for odd
  \(n\).
The sides also tie through degree \(\ell\) in the former
comparison, since \(A_0-C_0\) has zero constant coefficient,
and through degree \(n+1\) in the latter.

Hence an **even bridge with any arm longer than the bridge**
is another entire all-rank region. More generally the
four-port bound proves the original result whenever one
actual pendant leaf ties or exceeds the virtual cap,
including ranks \(r\le\ell+1\) for any arm \(\ell\le n\),
or \(r\le n+2\) when some arm is longer than \(n\).
This does not settle the residual even/long-odd parity
patterns at larger legal ranks.
