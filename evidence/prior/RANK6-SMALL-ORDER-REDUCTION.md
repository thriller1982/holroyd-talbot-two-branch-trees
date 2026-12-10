# Rank six: small-order census and low diversity without cases

Let (T) be a double-fork tree on (N) vertices with (n \ge 9)
internal bridge vertices and all arms of length at least two,
and suppose (2r \le \mu(T)).

## No further long-bridge trees below order 28 at rank six

Choose an independent dominating set of each side's arms
which also dominates its unselected fork. With total arm
length (a) on that side this costs at most (lfloor a/2\rfloor).
Indeed an ordinary (\ell)-vertex arm costs (lceilell/3\rceille
lfloorell/2\rfloor); when forced to select its first vertex
it costs (1+lceil(\ell-2)/3\rceillelfloorell/2\rfloor)
except for (\ell=3). If at least one arm has another length,
use it to dominate the fork. Otherwise there are (p \ge 2)
three-edge arms and (p+1lelfloor3p/2\rfloor) suffices.
Both forks remain unselected; on the (n) bridge vertices
use any minimum independent dominating set of the path.
This proves the upper bound
\[
  \mu(T)le leftlfloor\frac{N-n-2}{2}\right\rfloor+
       leftlceil\frac n3\right\rceil.                         \tag{1}
\]
On each fixed residue class of (n) modulo three the
right-hand side is nonincreasing with (n). For (N=27),
checking (n=9,10,11) gives at most 11, and thus no long-bridge
legal rank-six trees at order 27 or below. For (N=28), the
only possibility is (n=10) (check (n=9,10,11,13)).

For (N=28,n=10) the total arm length is 16. The internal
bridge points (1,4,7,10) are independent and dominate both
unselected forks. Thus the sum of ordinary arm costs must
be 8, else a dominating independent set of at most 11 results.
Consequently all arms are even and each satisfies
(lceilell/3\rceil=\ell/2): only lengths 2 and 4 are possible.
If any arm has length 4, select that fork, saving at least one
arm point on this arm. The remaining bridge is a nine-point path
(cost 3 after its neighboring vertex is dominated by the
selected fork). An arm on the other side can dominate its
fork for no additional cost (a length-2 or length-4 arm
can include its first point at the ordinary arm cost).
The result has at most 11 points, contradiction. So order 28
has exactly eight two-edge arms. Sorting the sides up to
reversal gives splits (2+6, 3+5, 4+4). They all have
(\mu=12): the eight arms each require at least one point
regardless of the hub choices; with (s=0,1,2) selected
hubs, the unaffected internal bridge path has (10-s)
points and needs at least (lceil(10-s)/3\rceil);
adding (s) and eight proves the lower bound. The
four-point bridge construction attains the upper bound.

## Any nonstar low-diversity rank-six family is below a star

Use (q=\binom{N-4}3) and let (z) be a maximum-degree
vertex of the family (not necessarily high degree in the
tree). If the family has no member avoiding (z), it is a
star subfamily. Otherwise take a member (A) avoiding (z).

For a nonfork (z) of tree degree at most two, at least
(\binom{N-13}5) of the actual (z)-star members miss (A):
delete both (N[z]) and (A), then apply the minimum forest
path-layer count. At (28le N \le 30) that loss is at least (q),
which pays for all offcenter members when (\gamma<q).
Larger orders were already covered in RANK6-COVER-AMPLIFICATION.

For either fork (z), fix any pendant arm with length
(\ell \ge 2) and leaf (w). Let (H) be the remaining forest
after removing (z) and the whole arm and let (K) be (H)
without the other neighbors of (z). Write (A,C) now for
the independent-set polynomials of (H,K) and (P_ell)
for path polynomials (set (P_{-1}=1)). The polynomials
for the two stars, after their selected points, are
(A P_{\ell-2}+x C P_{\ell-3}) and (C P_{\ell-1}),
respectively. Their difference is ((A-C)P_{\ell-2}).
To lower bound the coefficient at rank (r-1), include the
first bridge point (y) as one of the removed-from-(K)
neighbors. In (H), (y) has degree one. The independent
sets containing (y), with the residual truncated arm,
give a forest of order (N-5) after taking (y) and deleting
its sole neighbor. Thus
\[
  s_T^r(w)-s_T^r(z) ge \binom{N-r-2}{r-2}.
\]
This bound applies at every rank. For (r=6) and the orders
in question it is at least (q), so any additional
(\gamma<q) members still fit below the leaf star.
This route compares two actual stars and does not require
z to be maximum among all real stars.

Finally the rank-six cover number six is excluded at every
remaining order: the stronger remembered-witness bound
(22{,}493) is less than the universal rank-six leaf lower
bound at (N=28) ((\binom{22}5=26{,}334)).
The remaining ranks at orders 28–30 are therefore only the
high-diversity cases with ordinary cover number 2,3,4,5.
No full-rank or Lean claim.
