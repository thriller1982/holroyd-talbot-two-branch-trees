# A four-edge arm suffices for the true bound at every legal rank

Together with the independent earlier six-edge and odd-arm
arguments, the only still unresolved double-fork trees have
every arm of length **exactly two**. This note finishes the
case of arm lengths in \(\{2,4\}\) with at least one length
four, without restrictions on the two side degrees, bridge,
or legal rank. It asserts a mathematical proof with an
explicit finite coefficient certificate, not a Lean theorem.

## 1. Uniform proof and exact parameter boxes

Use the previously solved shape reductions and restrict to
\(m\le60\), \(n\ge9\), \(7\le r\le r_*\le n+2\), \(r<5m\).
Let \(v\ge1\) be the number of four-edge arms, \(N=n+2m+2v\)
and \(B=\Lambda(T-\{u,w\})=2m+v+\Lambda(P_n)\).
The earlier true literal bridge argument covers \(r\le R_0\)
in MIXED-TWO-FOUR-REAL-LITERAL-BALANCED; the previous sparse
bound covers \(12r\le N\) or, for \(r\ge10\), \(23r\le4N\).

The statewise exact independent domination count is
\[
  \mu=\min_{s,t\in\{0,1\}}\{
      m+v+s+t-sv_L-tv_R+\lceil(n-s-t)/3\rceil\}.
\]
An unselected hub permits an optimal independent dominating
pattern choosing the first point on at least one of its arms:
one point on a \(P_2\), two on a \(P_4\). A selected hub
dominates its first arm points and the neighboring bridge
endpoint; the remaining \(P_1\) or \(P_3\) requires one
point per arm. The left and right bridge endpoints can be
handled independently except through the remaining real path.
Using either both hubs or only the side with more four-edge
arms yields the common upper bound
\[
 H=\min\{((m+2+\lfloor n/3\rfloor)/2)_{\rm floor},
     ((m+v+1-\lceil v/2\rceil+\lceil(n-1)/3\rceil)/2)_{\rm floor},
     5m-1,n+2\}.
\]
For \(r\ge10\), \(N<23r/4\) and the first upper bound give
\(n<21m+138-48v\). For \(r<10\), \(N<120\).
Consequently each true shape \((m,v,n)\) has at most two
joint rank bands: one ending at nine and one starting
at ten, intersected with these exact bounds. We need not
pick or classify an intersecting family.

## 2. A tighter upper bound on the actual gap

Use the existing inward two-port board, with one true
middle point kept except that the nine-point bridge keeps
all three. Let \(V\) be the virtual star, \(V_0\) its 00
part, \(M\) the true maximum star, \(E=(V-M)_+\), \(J\) the
joint virtual count and \(P^*\) the both-real and neither-
virtual overlap. The earlier theorem reduces to
\(D>(c+1)E\), \(2J/V+P^*/M+(4c+1)E/V<1\) for \(n>9\),
plus the terminal singleton comparison. The initial reserve
is \(D=I_{r-2}(G_6)\) as usual; \(c=\gamma/(\gamma-1)\) from
the allowed one-sided exchange. The terminal board nestedness
and independence-number/net-mask deficit at most two hold by
the actual at-least-four arm case in the existing proof.
For \(n=9\) no middle sweep is made and no pair inequality
is needed.

Let \(H_0\) be all but the marked four-edge arm with
\(P_{n-6}\). The exact marked-arm gap gives
\(E\le I_{r-5}(H_0)+I_{r-6}(H_0)\), and the previous
true reinsertions give \(V_0\ge[x^{r-1}]I(H_0)P_4P_3\).
**Keep the deleted arm when measuring the initial reserve**:
\(D=[x^{r-2}]I(H_0)P_4\). At each degree use the maximum
of the true \(\Lambda(H_0)=2m+v-3+\Lambda(P_{n-6})\) and
raw \(|H_0|=N-10\) extension inequalities. If \(g_i\)
lower bounds \(I_{r-1-i}/I_{r-2-i}\) for \(i=0,\ldots,4\),
then
\[
 \frac E D\le\frac{1+1/g_4}{g_1 g_2 g_3+4g_2g_3+3g_3},
 \qquad
 \frac E{V_0}\le
 \frac{1+1/g_4}{g_0g_1g_2g_3+7g_1g_2g_3+16g_2g_3+13g_3+3}.
\]
These are uniform coefficient inequalities. Each \(g_i\)
can be evaluated at the **large** end of a rank band since
both lower extension ratios decrease in rank.

## 3. Growth, mixtures and terminal reserve on the whole band

Use the greatest available gain:
(a) \(1+1/(5r)\) from INWARD-LOCAL-GAIN-SEVEN-REDTEAM;
(b) \((\max(\Lambda_A+n/2-2r-5/2,\Lambda_A+n-4r+3)-d)/r\),
\(d=3\) at \(r\ge10\), and \(d=4\) on the lowest band;
(c) the minimum over the four actual states of
\((N-4r+3+2s-b)/(r-s)\), with \(s\) the number of chosen
hubs and \(b\) their sum of actual arm counts, from the raw
one-step bound. The crude choices \(b=0,m-2,m\) bound (c)
from below when the individual side counts are unknown.
All lower gains in this comparison decrease in \(r\)
(where (b)/(c) matter, i.e. are greater than one), so take
their lower bounds at the top end \(H\).

Apply INWARD-LITERAL-ENDPOINT-OMISSIONS with the true \(B\)
rather than its legal floor \(4r-2\). The raw and \(\Lambda\)
denominators are both bounded below at \(H\); the numerator
\(k(1-(k-1)/N)^j\), \(j=1,3\), increases on the whole
actual interval \(k\le r-1\le N/4\).
The relative weight of actual state \(s,b\), compared to
the 00 first-center layer, is bounded by the consecutive
ratios from \(\Lambda\ge B-3\) in that layer, times
\((1-(R-1-s)/N)^b\) with \(R\) the low end of the band.
The latter accounts for removal of genuine arm endpoints.
For the two one-hub states, use their counts \(b,m-b\)
together, not independently. For a candidate normalized
probability \(z\), retaining the actual mixture denominator
reduces the check to
\[
 z-p_0\ \ge\ \max_{2\le b\le m-2}
 \{\tau_1(b)(p_1(b)-z)_+ +\tau_1(m-b)(p_1(m-b)-z)_+\}
 +\tau_2(m)(p_2(m)-z)_+ .
\]
This applies to both \(J/V\) and \(P^*/M\), using the fact
that the count through a first true middle vertex is at most
the true maximum star. The outward-rounded bisection returns
an endpoint already certified by this inequality, with the
initial upper endpoint \(1\) trivially certified.

For the terminal 00 virtual singleton, at most \(d=6\)
(\(d=8\) if \(n=9\)) true locations are additionally
removed relative to \(G_2\). Put
\(\lambda=(r-1)/(\Lambda(G_2)-d-2(r-2))\).
It is an upper bound on the consecutive downward ratio
in all relevant forests. For a valid terminal ratio
\(\lambda<1\), the actual singleton difference to any
superset is at least \((1-\lambda)/(1+\lambda)^d\,V_0\),
as in the earlier terminal proof. Taking the top rank
of the band gives a uniform lower bound.

## 4. Replay and mathematical coverage

The small C++ verifier uses outward rational rounding
(fixed denominator \(10^6\), integer comparisons) to
certify **326,412 whole rank intervals** indexed by
\((m,v,n)\), checking the two growth reserves and the
terminal singleton gap. The other 200 profile intervals
are all dense corners. For them, cap rank using the
exact actual \(\mu\) above and compute both the exact
virtual and a real lower maximum star, from actual path
products on the two sides. The accompanying Python
verifier checks all 2,048 actual shape intervals from
the corner list (3,471 coefficient/rank entries), including
all the initial and terminal comparisons. For the last
five near-pair comparisons it uses the exact three residual
path products after choosing both real points and dropping
the two port-endpoint vertices proved in
INWARD-LITERAL-ENDPOINT-OMISSIONS. All pass strictly.
This closes the **whole mixed two/four arm class**; the
same proof covers an entire rank band at once except for
the bounded exact coefficient fallback. No intersecting
families, clique listings, or Lean recurrences are used.

Replay in this directory (one process at a time):
    g++ -O2 -Wall -Wextra verify-four-edge-entire-rank-corridor.cpp -o .four-rank-verifier
    ./.four-rank-verifier 4 60 export > four-edge-corridor-counts.log 2> .four-edge-residual.txt
    python verify-four-edge-remainder.py .four-edge-residual.txt
