# A third genuine initial deficiency pool on the inward bridge

This is a supplementary true combinatorial initial reserve
for every residual \(n\ge9\), independent of the selected
rank \(r\ge4\), for the same two-inward-port endgame. Both
old orientation pairings of INWARD-TWO-EDGE-LONG-BOARD-UNIFORM
apply for this bridge length; in their two pairs choose
common bridge tails \(x_6,\ldots,x_{n-1}\) and
\(x_7,\ldots,x_{n-3}\) respectively. Empty ranges are
interpreted literally.

Use a third left-port pair, with both hubs absent, fixed
real points
\[
  \{x_2,x_4,x_6,x_n\}\quad\text{and}\quad
  \{x_1,x_3,x_5,x_{n-2}\}
\]
and full arms and \(x_8,\ldots,x_{n-4}\) for common
tails. At \(n=9\) both fixed sets are independent and
disjoint, as they are for all larger \(n\).
The right port is absent on both supports: the right
predecessor \(x_n\) is chosen only in the first, where
\(x_{n-2}\) is not chosen; in the second, the alternate
representative \(x_{n-1}\) is not chosen. There are no
interferences between either fixed set and any tail point.
The left flag is chosen in both. The usual real
formation cannot create either of these: the first
contains \(x_2,x_4\), which are not jointly producible
by shifting \(x_3\) to \(x_2\); the second selects \(x_1\).
Even if the opposite port was previously formed, opposite
matched members share neither an actual point nor that
opposite label.

Cross-type disjointness (for **counting** distinct pools)
uses the two literal left prefixes, and then the extra
points. In the first old left orientation \(x_n\) is absent
and the second and third left orientations contain it; the
third has \(x_6\), excluded from the second's tails.
In the first old right orientation \(x_5\) is absent and the
second/third right orientations contain it; the third has
\(x_{n-2}\), excluded from the second's tails. Hence all
three counted missing pools are mutually disjoint. This
argument only counts original holes, not arbitrary
additional occupied labels. Reflection starts the other port.

The three tail forests use \(P_{n-6},P_{n-9}\) and
\(P_{\max(0,n-11)}\), along with all original even arms.
Their independence numbers are at least
\(\alpha(T)-4,\alpha(T)-6,\alpha(T)-7\) respectively;
\(\alpha(T)=A/2+\lceil n/2\rceil+1\) for even arms.
Because the tail ranks are \(r-2,r-3,r-4\), the actual
path-forest disjoint matchings all exist (\(\alpha(T)\ge2r\)).
Thus the common reserve can be increased to
\[
 D_{\rm new}=I_{r-2}(G_6)+I_{r-3}(G_9)
             +I_{r-4}(G_{\min(n,11)}).
\]
This solely strengthens the initial deficiency criterion.
Do not infer any increase in the true terminal gap or
the gain of the middle exchange from this extra matching.
The residual all-rank pure two-edge theorem is still open.
