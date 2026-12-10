# Inward-port absence equals real endpoint deletion without locking predecessor bits

This exact reduction is for counting fixed real middle
cohorts; it does not assert an implication between individual
projected sets. Condition on actual chosen hub state, never
on actual predecessor bits. Fix a nonempty independent set of
middle bridge points in \(x_4,\ldots,x_{n-3}\), and delete
their true neighborhoods. The old left endpoint component
is a path. If its near hub is selected, its port already is a
real endpoint (possibly its only vertex). If the hub is not
selected, this left path has length \(L\ge2\); the flag's
two literal modes contribute
\[
 x P_{L-3}(x)+x^2P_{L-4}(x)=xP_{L-2}(x)\quad(L\ge4),
\]
and the \(L=2,3\) contributions are \(x,x+x^2\), respectively.
For \(L=3\) the second literal mode adds the first and third
positions simultaneously. For \(L=2\) it cannot occur. Thus
the flag is polynomially identical to selecting its true
outermost endpoint, and its absence is **exactly** \(P_{L-1}\).
If the hub was selected, the endpoints are shifted by one
and the interpretation remains literal. There is always at
least one available position. The two conditioned extremes
lie in disjoint components; their omissions multiply. No
error from a near pair whose representatives depend on a
predecessor bit is needed, even for \(n=9\).

## Exact odds upper bounds

Let \(s\) be the number of selected hubs, \(b\) their number
of deleted actual arm firsts, \(N\) the order without the
hubs, and \(k=r-1-s\) the residual rank after fixing the
first center. For the two-port joint, the first port's full
contribution has bridge factor \(P_{n-s-2}\), on which
the second port's marginal is exactly the endpoint
marginal by the same recurrence. Drop the test endpoint in
the denominator; selecting it additionally drops its one
neighbor, which is an endpoint of this reduced forest.
For genuine independent middle \(y,z\), fix \(y\) then
remove testing point \(z\) in the denominator. Selecting
\(z\) deletes one available neighbor at separation two and
two at larger separation. Each is a true endpoint in the
denominator. After dropping these neighbors, omission of
each port is one further endpoint deletion by the exact
identity above. These two endpoints are in the extreme
components and are counted independently.

On any resulting path forest throughout these deletions,
the sum of orders plus the number of odd components is at
most \(N-1\): the trimmed even arms retain their original
paired slot count and each bridge side hub deletes at most
its endpoint. For the real-pair denominator the bridge
has lost the three-point \(y\)-neighborhood plus \(z\),
and has at most three components. For the port-joint
denominator it is a single path shortened by at least
three positions. Subsequent true endpoint deletions
cannot increase the sum of orders plus odd components.
The actual endpoint occupancy lemma from
TWO-EDGE-LITERAL-RANK-THRESHOLD therefore gives a deletion
cost factor at most \(q=1-(k-1)/N\) at the common test
degree \(k-1\).

Write the following denominators and numerators:
\[
\begin{array}{c|c|c}
 & L & A\\ \hline
 J & \max(2r-1+s-b,\ N-3r+3+2s-b) & kq\\
 P^* & \max(2r-2+s-b,\ N-3r+2+2s-b) & kq^3
\end{array}
\]
For \(P^*\) the exponent rises to four at separation at
least three. The \(L\) rows come from the usual \(\Lambda\)
extension bound \(\Lambda(T-\{u,v\})\ge4r-2\), with at
most \(b+s+3\) or \(b+s+4\) deleted positions, plus
the raw order bound in the same forest. Every underlying
rank \(k-1\) set then has at least \(L\) actual extensions,
while a \(k\)-set has \(k\) deletions. The relevant
conditional probability is at most \(A/(A+L)\) for
\(L>0\) and trivially one otherwise. For \(P^*\) only
successful events enter the numerator; the denominator
still contains the entire event not selecting \(z\).
An adjacent pair contributes zero. If \(k\le0\) a
second inclusion is impossible. The final \(P^*\) row
is precisely the event with both chosen genuine points
and **both** inward flags absent, not a purported
unconditional bound on all actual pairs.

The independent physical-pattern checker
\`verify-inward-literal-endpoints.py\` compares the genuine
predecessor-bit enumeration to the endpoint polynomial on
326,040 modes: every bridge order 9–52, all real singleton
or independent pair positions, all hub states, both port
modes (also the empty base). This exact reduction supports
tighter rank/density envelopes, but is not by itself a
proof of the remaining global cases.
