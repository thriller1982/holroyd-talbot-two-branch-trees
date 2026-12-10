# A larger literal-bridge all-rank corridor for two-edge arms

Let the two forks have \(a,b\ge 2\) two-edge arms, \(m=a+b\), and
let \(n\) be the number of genuine internal bridge vertices. The
non-strict Holroyd–Talbot bound holds simultaneously for
\(1\le r\le\min(r_*,\lceil2m/3\rceil)\), where \(r_*\) is the
legal top rank. In particular every legal rank is covered when
\(n\le m+3,m+5,m+7\) for \(m\equiv0,1,2\pmod 3\), respectively.
The claim for \(m\ge61\) already follows from the arbitrary-length
large-arm-count result. The following finite coefficient
certificate treats all remaining degrees by the same argument.

Erase both hubs and all arms except one literal marked leaf on
each side. Keep the entire bridge, including its actual endpoints.
Complete a literal trace \(Q\) independently on each side.
For a side with \(a\) arms, let \(e\) indicate the selection of
its bridge endpoint and \(l\) the selection of its marked leaf.
The honest generating polynomial of hidden choices is
\[
  F_{a,e,l}(x)=(1+2x)^{a-1}(1+x)^{1-l}
                  +(1-e)x(1+x)^{a-1}.
\]
In the hub-absent class the \(a-1\) full arms are disjoint edges
and the marked parent is available precisely when \(l=0\).
The hub-present class requires \(e=0\) and contains the hub
and \(a-1\) unmarked isolated leaves. The marked leaf, if
present, was already counted in the trace. Consequently the
weight of \(Q\) is \([x^{r-|Q|}]F_{a,e,l}F_{b,f,t}\).

On growing a nonempty trace by one point, its \(e,l,f,t\)
cannot decrease, and neither of these bit changes increases
any coefficient of \(F\). At the old bits the consecutive
coefficient comparison requires growth through degree
\(r-|Q|\), with \(|Q|\ge\max(1,e+l+f+t)\). The independent
checker `verify-pure-two-literal-balanced.py` proves those
consecutive comparisons through the single degree cutoff
\(\lceil2m/3\rceil-\max(1,e+l+f+t)\), for every remaining
\(m\le60\), side split and bit choice. It checks 13,456
actual arm coefficient profiles and 346,024 consecutive
coefficient inequalities. For each \(m\), some allowed bit
pattern has its first decline just above that universal
degree, so a further improvement of this sufficient criterion
requires changing the argument. No intersecting family is
enumerated.

The arm-erasure compression and weighted Kleitman on the
nonempty true traces now bound the family by a real
bridge-or-marked-leaf star; see TWO-EDGE-LITERAL-RANK-THRESHOLD
for these same compression and extremal ingredients.
Every arm requires one chosen point in a maximal independent
set. Choosing a hub costs one additional point, and dominates
its adjacent bridge endpoint. The minimal independent domination
number is
\(m+\lceil n/3\rceil\) (the both-absent state attains the
minimum; each chosen hub costs one and decreases the
bridge domination cost by at most one). Inverting
(lfloor\(m+\lceil n/3\rceil\)/2\rfloor\le\lceil2m/3\rceil)
gives \(n\le6\lceil2m/3\rceil-3m+3\), the stated three
cutoffs. This is a uniform combinatorial bound, not a Lean
verification.
