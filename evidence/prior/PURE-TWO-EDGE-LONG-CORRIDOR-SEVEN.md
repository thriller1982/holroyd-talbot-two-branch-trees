# The pure long-rank cutoff improves to 7m

It suffices to add \(7m\le r<8m\) to the existing
PURE-TWO-EDGE-LONG-CORRIDOR-EIGHT proof, with \(m\le60\)
as there. Use both actual inward ports but retain only
one actual middle point, with the six-cut terminal
reserve and true net independence loss at most two
(the bridge is much longer than 13). Thus the pair
kernel requires three genuine endpoint-absence
factors, not four. The improved simultaneous criterion
is BALANCED-BATCHES-DUAL-UNION-CHARGE.

For the third true orientation matching from
PURE-TWO-THIRD-ACTUAL-INITIAL-POOL, on fixed arm
choices in the 00 star put \(T=n-1-j\). Its exact
bridge coefficient relative to the denominator is
\(\binom{T-6}{j-3}/\binom Tj\).
The three complementary factors are each \(\ge1-u\):
for \(0\le i\le2\),
\((T-j-i)/(T-3-i)\ge1-j/T\) because
\(j/T\le u<1/2\). The rank factors are at least
\((j-2)/T\). The convex lower function
\((1-u)^3((j-2)/T)^3\), valid on the actual range
\(j\ge r-1-m\ge23\), adds the third Jensen
term to the initial \(D\) reserve.

The actual joint conditional \(j/T\) in each hub
state is at most \(u-d/n\) if \(d\) actual arms
are occupied in the first-port layer. The derivative
of \(j/(n-1-s-j)\) is at least \(1/n\) there.
One actual endpoint per remaining nonempty arm
has fixed-layer probability at least \((r-3)/N\),
by the paired-slot lemma: even original arms keep
their one available slot and first-port bridge
truncation leaves the total twice-slot-count at
most \(N\). Since \(m/r>1/8\), this improves
\(J/V\le u-m(r-3)/(Nn)\). On an interval
\(u\in[\ell,h]\), use
\(m/r\ge1/8,\ r\ge R=7m\),
\(N/r\le1+1/\ell+2/7,\ n/r\le1+1/\ell\).
All other marker, endpoint, and charge comparisons
are the same as the previous proof.

In the one-middle terminal board the extra physical
locations from \(G_2\) are at most six, and the raw
adjacent downward ratio is at most
\(r/(N-3r-2)\). The certificate applies
\(E/V_0<(1-\lambda)/(1+\lambda)^6\) using that ratio.
The exact rational script \`verify-pure-two-long-seven.py\`
certifies 26,089 full-rank parameter intervals over the
three shards 4–25, 26–45, 46–60; its strict worst
necessary comparison is below 0.986740. Covers the
stated entire new band regardless of degrees and
without per-rank witness fitting.
