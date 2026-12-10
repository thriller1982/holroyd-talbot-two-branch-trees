# Red-team repair: the local 1+1/(5r) gain really starts at seven

The older amplification note for \(r\ge18\) used crude
worst simultaneous denominators \(r-3,r-4\). Merely
replacing them by \(r-1,r-2\) is not justified when
the local blocker strata are locked. This note repairs
the low-rank use of that gain at \(r\ge7\), **without**
changing any of the subsequent rank-band coefficients.

Keep the exact physical exchange and no-new-blockers
stratification in INWARD-PORT-PREDECESSOR-
REFUND-ALL-EVEN §2. Use \(q\) physical selected
second neighbors, \(a\) forbidden absent blockers,
\(s\) selected hubs, \(\beta\) real deficit marks,
\(d=r-s-q\), and \(\delta=1/(5r)\). The main floor
is \(r+s-\beta-a\). With no free private neighbor
we know \(a=0,q\in\{1,2\}\); with one free neighbor
we know \(a\le1,q\le1\); with two, top-up already
pays \(\gamma=1+\delta\). Old exact reconstruction
and the main-stream inverse counts are unchanged.

In 00 give ordinary arcs weight \(1/(d+4/5)\);
top up a private arc only to \(r/(r+4/5)\). Its
spare, shared by all true backups at any 00 target,
is \(4/(5r+4)\).
For no free neighbor the received weight is at least
\(r/(r-1/5)>1+\delta\). For one free neighbor it
is at least \((2r-2)/(r+4/5)>1+\delta\) from
the private cap and \(r-2\) ordinary copies.
The both-private case is even simpler.

For \(s=1,2\), ordinary arcs keep the old weight
\(1/d\) and private top-ups to one. No free neighbor
leaves need at most
\[
  \frac{(\beta-2s-q+d\delta)_+}{d}.
\]
With one free the bound is at most
\((\beta-r-s+2+d\delta)_+/d\); here
\(r+s-2\ge2s+1\), and \(d\ge r-s-1\).
Thus for both the \(q=1\) no-free case and the
one-free case it is enough to use threshold
\(2s+1\) and denominator \(r-s-1\). To see this
also when \(d\) is larger, for a positive remainder
the relevant integer \(\beta-2s-1\) is nonnegative,
and \((\beta-2s-1)/d+\delta\) decreases with \(d\).

Choose backup weights
\[
 w_1=\frac{1}{5(r-2)}+\frac1{50r},\qquad
 w_2=\frac{2}{35(r-3)}+\frac1{175r}.
\]
For \(s=1\) there are \(\binom\beta2\) real two-mark
arcs; for \(s=2\) there are \(\binom\beta3\) real
three-mark arcs. For \(0\le h\le1/5\), the maxima
over the nonnegative integer marker counts in these
cases are respectively
\[
 \max_\beta(\beta-3+h)_+/\binom\beta2=(2+h)/10,
 \qquad
 \max_\beta(\beta-5+h)_+/\binom\beta3=(2+h)/35.
\]
At impossible denominator zero take zero (the
respective numerator is also zero). The first maximum
is at five, the second at seven. Check the preceding
indices and then use the decreasing consecutive ratio.
Use \(h=(r-s-1)\delta\) for the asserted rates.

For the \(q=2\) no-private case keep its **additional**
unit in the deficit debit, instead of just dropping
it when using the smaller denominator. The corresponding
upper maxima with threshold \(2s+2\), at \(h\le1/5\),
are \(16/105\) (two marks, attained at seven) and
\(11/280\) (three marks, attained at eight). For
\(r\ge7\),
\[
 \frac{16/105}{r-3}\le\frac{1/5}{r-2}\le w_1,\qquad
 \frac{11/280}{r-4}\le\frac{2/35}{r-3}\le w_2.
\]
Thus all blocker geometries are paid. At most two
one-hub and one two-hub backup inverses hit any 00
target. The sum \(2w_1+w_2<4/(5r+4)\) follows at
seven by exact arithmetic, and for larger \(r\) by
multiplying by \(r\): the left decreases, the right
increases. The backup inversion uses the same fixed
actual original hub subset and reconstructable
genuine marks as the old proof, not an aggregated
port label. This proves \(\gamma=1+1/(5r)\) for
every residual \(r\ge7\).

The script checks the exact scalar inequalities and
the boundary values. The new proof removes the
red-team issue in the low-rank uses of this gain in
the six- and four-edge envelopes and the pure core.
