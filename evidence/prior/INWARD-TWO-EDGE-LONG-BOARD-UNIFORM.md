# Unrestricted two-edge arm counts on a sufficiently long board

**Theorem.** A double-fork tree all of whose arms have two
edges satisfies the true non-strict Holroyd–Talbot bound at
every legal rank \(r\ge20m\), with no restriction on the
two fork degrees. This is a uniform finite result with no
limiting argument. Together with INWARD-PORT-PREDECESSOR-
REFUND-ALL-EVEN and INWARD-LONG-BRIDGE-LAYER-COMPARISON,
it gives the entire legal interval for **all** double-fork
trees with \(N\ge17940\) nonfork vertices.

Take \(r\ge20m\ge80\), \(N=2m+n\), and \(12r>N\)
(or use the finite sparse result). Then
\(n\ge6r-3m-2\ge117r/20-2\).
Use the two inward ports and true predecessor method.
The growth proof from the preceding long-board result
gives \(\gamma=19/10,\ c=19/9\) since
\(N-4r+3+2s-a_S\ge2r-2m+5\).
Write
\[
  u=\frac{r}{n-r}\le\frac{40}{193},\quad
  V_0=I_{r-1}(G_2),\quad G_i=(\text{full arms})\sqcup P_{n-i}.
\]
Always hold the selected hub state fixed for the middle
one-insertion exchange. Keep three consecutive genuine
middle labels for the final board.

## 1. A second true initial disjoint pool

In the orientation of either port (left in the notation
here), with both hubs omitted, the basic matching compares
\(\{x_2,x_4\}\) and \(\{x_1,x_3\}\) with common
\(G_6\) tails. In the first type the far literal predecessor
\(x_n\) is forbidden, and in the second so too is \(x_5\).
Both types force the desired virtual flag. Their exact rank
\(r-2\) tails have a genuine disjoint perfect matching.

Now take the two true orientation types
\[
    \{x_2,x_4,x_n\}\quad\text{and}\quad\{x_1,x_3,x_5\}
\]
with both actual hubs omitted, and allow tails on all full
arms and \(x_7,\ldots,x_{n-3}\) only (forest \(G_9\)).
The first type has real predecessor \(x_n\) but forbids
\(x_{n-2}\); the second forbids \(x_n,x_{n-1},x_{n-2}\).
If the far port is already declared, it is therefore
**absent in both types**, even though their actual far
predecessor bits differ. These two types have disjoint
true fixed selections, and a disjoint matching of rank
\(r-3\) tails, since
\(\alpha(G_9)\ge\alpha(T)-6\ge2r-6\).
The corresponding condition for \(G_6\) is
\(\alpha(G_6)=\alpha(T)-4\ge2r-4\). These follow by the
exact all-even \(\alpha(T)=m+\lceil n/2\rceil+1\)
and the actual path matching theorem. For either match,
opposite objects cannot both be occupied before port
formation, and neither can be newly produced by the
formation shift (it cannot produce \(x_2,x_4\), and it
does not act when \(x_1\) is selected). The two matchings
count disjoint missing pools: the first type changes its
actual far predecessor between the matches, while the
second changes \(x_5\). Reflect for the other port.
Thus each initial deficit is at least
\(D=I_{r-2}(G_6)+I_{r-3}(G_9)\), including when the
other port was formed first.

Conditional on a fixed arm selection in the 00 virtual
star, write \(j\) for the residual rank on \(P_{n-2}\)
and \(T=n-1-j\). Then \(j\ge r-1-m\ge(15/16)r\),
\(T\ge n-r\), \(T\le n-r+r/16\). In the additional
pool ratios the relevant path coefficients are
\[
\begin{aligned}
 I_{j-1}(P_{n-6})/I_j(P_{n-2})
    &=j(T-j)(T-j-1)/(T(T-1)(T-2)),\\
 I_{j-2}(P_{n-9})/I_j(P_{n-2})
    &=j(j-1)(T-j)(T-j-1)(T-j-2)/
                        (T(T-1)(T-2)(T-3)(T-4)).
\end{aligned}
\]
In the first, the first factor is at least
\((1849/2000)u\); in the second, the first two are each
at least \((913/1000)u\). The complementary factors in each
are at least \(1-u\) (multiply the denominators and use
\(j/T\le u<1/2\)). Thus
\[
        D/V_0\ge (1849/2000)u(1-u)^2+(913/1000)^2u^2(1-u)^3.
                                                               \tag{1}
\]

## 2. Bound the exact virtual/leaf gap by separated path coefficients

Let \(a,b\) be the actual two arm counts, \(A=1+2x,C=1+x\).
For a left marked leaf the virtual-minus-actual-star
difference is exactly
\[
       [x^{r-3}](A^{a-1}-C^{a-1})
                       (A^bP_{n-4}+xC^bP_{n-5}).
\]
Dropping the nonnegative \(C^{a-1}\) gives an upper bound
decomposed into states with the near actual hub absent.
For each fixed actual far state \(s=0,1\), and actual
independent selection in all arms **except** the marked
two-edge arm, let \(j\) be the residual rank in that
state's virtual-star coefficient with the marked arm empty,
\(L=n-2-s\), \(T=L+1-j\).
The virtual-star denominator allows empty marked arm or
one of its two vertices. The gap term uses the same fixed
other-arm choices and the two-shorter bridge at rank \(j-2\).
Therefore the exact ratio for these options is
\[
 \frac{\binom T{j-2}}{\binom Tj+2\binom{T+1}{j-1}}
   =\frac{j(j-1)}
     {(T-j+1)(T-j+2)+2j(T+1)}
   \le \frac{u^2}{1+u^2}.                              \tag{2}
\]
All ranks are positive here from the order/rank bounds
(alternatively use zero in a vanished layer). We used
\(j/T\le u\) and a denominator at least \(T^2+j^2\).
More strongly, let \(\tau\) be the actual near-hub
fraction of the full virtual star. The leaf bound uses
only the near-hub-absent contribution, so
\(E/V\le f(1-\tau)\) where \(f=u^2/(1+u^2)\).
The *same side's real endpoint star* has deficit \(\tau V\),
so also \(E/V\le\tau\). Consequently
\[
                   E/V\le f/(1+f)=u^2/(1+2u^2).
                                                               \tag{3}
\]

For the initial absolute bound, the far-hub-present component
of the near-absent sector is at most \(u/(1-u)\) times \(V_0\)
even before its arm first deletions: for each choice of actual
arms the path ratio is
\(\binom T{j-1}/\binom Tj=j/(T-j+1)\).
A needed refinement is that an endpoint of an undeleted
\(P_2\) in a path-product layer of rank \(h=r-2\) has
occupation at least \(h/(U+b+2)\), where \(U\) bounds
its order and \(b\) bounds component count. Indeed remove
the whole \(P_2\), use the upper extension count
\(U-2(h-1)+b\) on the other paths, and observe that the
endpoint's odds in the **two-choice component** give
probability exactly \(1/(2+I_h/I_{h-1})\) in terms of
the remaining forest. In all affected far states use
\(U\le N,\ b\le m+1\). This gives occupation at least
\((r-2)/(N+m+3)\ge(39/50)u\), using \(r\ge80\) and
\(m\le r/20\).

Choose a marked leaf on the side with fewer arms. If the
larger side has at least ten arms, (2) and the far-layer
comparison give \(E/V_0\le f(1+u(1-.78u)^{10}/(1-u))\).
The added factor is below \(3/50\) since
\(\max_{u\ge0} u(1-.78u)^{10}\) on \(0\le u\le40/193\)
is \((1/(11\cdot .78))(10/11)^{10}\).
If the larger side has at most nine arms, refine (2) by
retaining the \(C^{a-1}\) portion of the gap. Deleting the
first endpoint of each of the at most eight remaining
near-arm edges loses at most \(211/1000\) in any gap layer
\(r-3-s\) (use the same two-choice formula, and bound the
ratio \(I_{h-1}/I_h\) in the remaining forest by
\((r-3)/(N-m-3r+4)\le 10/29\)). The order loss here is
at most \(m+8\), including the other endpoint of the
tested edge. Thus \(C^{a-1}\) pays at least
\((79/100)^8\) of the \(A^{a-1}\) coefficient in each
gap layer. The optional far-sector factor is now bounded
using the at least two far-arm deletions, and
\[
 (1-(79/100)^8)\left(1+\frac{u}{1-u}(1-39u/50)^2\right)<53/50.
\]
The left side increases up to \(u=40/193\), where the exact
rational inequality holds. In both cases we have
\(E/V_0\le(53/50)f\). The right of (1) divided by \(u\)
decreases (differentiate \(a_0(1-u)^2+b_0u(1-u)^3\) and
use \(2a_0>b_0\)); \(f/u\) increases throughout this range.
At the upper endpoint \(u=40/193\), the strict comparison
\(D/V_0>(28/9)(53/50)f\ge(c+1)E/V_0\) holds by exact
rational arithmetic.

## 3. Exact joint virtual count and conditioned real pair bound

In a fixed actual state \(s\) both chosen inward flags
have bridge factor \(x^2P_{n-4-s}\); a single chosen
flag has factor \(xP_{n-2-s}\). This follows separately
at each end from the usual inward endpoint recurrence;
the two short end intervals do not overlap here.
Conditional on any actual arm selection, the ratio
from one flag to both is \(j/T\le u\), since
\([x^{j-1}]P_{L-2}/[x^{j}]P_L
=\binom{T-1}{j-1}/\binom Tj=j/T\). Thus \(J/V\le u\).

For two real sweep endpoints at distance at least three,
the raw insertion denominator is at least
\(N-a_S-3r+2\ge(1913/1000)r\), and both physical neighbors
survive. With \(N\le7r\) their two endpoint factors are
at most \((140/159)^2\) from \(k\ge r-3\). With
\(N\ge7r\) the raw ratio alone is at most \(20/79\).
In both cases the conditional probability is less than
\(211/1000\). Summing actual hub states gives \(P/M\le211/1000\).
Now
\[
     2J/V+P/M+(4c+1)E/V
     \le 2u+211/1000+(85/9)u^2/(1+2u^2)<1 ,
\]
using the upper endpoint of \(u\). This certifies the
unchanged simultaneous two-ended batch rule.

For the terminal board of nine labels, the ordinary
order comparison from the preceding long-board result
gives statewise nonempty inclusion monotonicity on
the actual nested forests. Thus \(V\) is the
unrestricted cap, also on intermediate weights.
An exact virtual singleton in 00 has its own real
predecessor absent. Its forest is \(G_2\) minus at
most eight genuine locations (one for moving the center
in, two opposite flags, two leaves, three middle marks).
Throughout these deletions the raw ratios through rank
\(r-1\) are at most \(7/20\): use denominator
\(N-3r-4\ge59r/20-6\). The 00 singleton difference to
each proper superset is therefore at least
\((1-7/20)(1+7/20)^{-8}V_0\), exceeding the upper
bound \((53/50)f\) at \(u=40/193\). The exact singleton transport
debits and centered cases complete the proof.

## 4. Effective all-shape bound and exact residual cut

Take any still-unsettled tree. The new high-arm theorem
gives \(m\le299\); by the new sparse result \(N<12r\).
If there is a longer arm or \(m\ge69\), the strengthened
long-board theorem gives \(r<5m\) (in the second case one
side has at least 35 arms). Therefore \(N<60m\le17940\).
Otherwise all arms are two-edge, \(m\le68\), and the
present proof gives \(r<20m\). Hence \(N<240m\le16320\).
In particular, for **every** double-fork tree with
\(N\ge17940\) nonfork vertices, \(T\) is r-EKR at **all**
legal ranks \(r\). No census of these graphs or of rank
values was used. All residual cases satisfy \(r<1495\),
as well as the earlier even-arm and true bridge conditions.
This is not yet a proof for **every** double fork.
