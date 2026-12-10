# The pure two-edge long corridor closes through r ≥ 8m

Every double fork with \(m\) freely distributed two-edge
arms satisfies the true non-strict bound at every legal
rank \(r\ge8m\). Formerly we needed \(20m\). It is enough
to check \(4\le m\le60\), because the large-arm-count
theorem already covers \(m\ge61\). This is a joint proof
for the whole rank range, not a rank list or a Lean result.

Keep the two inward ports, but stop the two-ended sweep
with three consecutive genuine middle positions as in
INWARD-TWO-EDGE-LONG-BOARD-UNIFORM. Thus every pair of
prospective sweep points is separated by at least three
physical edges. The earlier order/nestedness verification of
the three-middle board applies since \(r\ge8m>5m\).
The initial matching deficit is
\(D=I_{r-2}(G_6)+I_{r-3}(G_9)\) by the same two disjoint
true orientation pools. Put \(u=r/(n-r)\). We may assume
\(N<(13/2)r\) by the pure sparse theorem, and \(n\ge6r-3m-2\)
by legality, so for \(K=8,\ R=Km\) we have
\(2/11\le u\le(5-3/K-2/R)^{-1}\). The fixed-hub raw floor
gives
\[
  \gamma\ge\max(2-2/K,\ 1/u-3-1/K)
\]
since every state loses at most \(m\) arm firsts and at most
\(r\) sources can enter a target. We intentionally omit
positive corrections. Write \(c=\gamma/(\gamma-1)\).

## Count the marker obligation inside the gap

The exact leaf gap on a side of \(a\) arms includes
\((1+2x)^{a-1}-(1+x)^{a-1}\): at least one of the
other arm firsts on that side must be chosen. In the gap
layer (on the two-shorter bridge, and one fewer full arm)
condition on all other arms except the one being tested.
With \(j\) available bridge rank and \(T=L+1-j\), the
ratio \(I_{j-1}(P_L)/I_j(P_L)\) is
\[
 \frac{j(T+1)}{(T-j+1)(T-j+2)}
 \le \frac{j/T}{(1-j/T)^2}
 \le \frac{u}{(1-u)^2}.
\]
The same bound holds in the actual nohub \(G_2\) denominator
layer. One particular slot of the test edge is chosen with
probability at most \(p=u/(1+u^2)\); its occupied-edge
probability is at most \(2p\). This conditional bound survives
any sequence of previously forbidden actual firsts on
other edges: condition further on the other actual arm
selections and average. Therefore the marker obligation
costs at most \(1-(1-p)^{a-1}\). Together with the exact
path ratio of the previous long-board proof the relative
leaf gap in the near-hub-absent part is at most
\[
 F_a=\frac{u^2}{1+u^2}\left(1-(1-p)^{a-1}\right).
\]
Using the same side's honest bridge endpoint star eliminates
the full near-selected contribution. Before this
comparison, the upper ratios of the near- and far-selected
states to \(V_0\) are \(\sigma_a,\sigma_b\), where
\(\sigma_d=u(1-\rho)^d/(1-u)\), and a both-selected ratio
\(\sigma_{ab}=(u/(1-u))^2(1-\rho)^m\), with
\(\rho=(r-3)/N\). This is the ordinary fixed-actual-arm
\(j/T\) bridge-truncation comparison, followed by sequential
true even-arm endpoint deletion at degree \(r-2\) or
\(r-3\). Hence take the lesser of the true endpoint and
leaf gap bounds on both sides, namely
\(E/V_0\le\min(\sigma_a+\sigma_{ab},F_a(1+\sigma_b))\)
and \(E/V\le\min((\sigma_a+\sigma_{ab})/(1+\sigma_a+
\sigma_{ab}),F_a/(1+F_a))\), and their reflections.

## Improve the initial deficit using expectation, not worst arm occupancy

In the actual 00 starting virtual star, the same
two-choice conditional argument gives
\(\mathbb E[j]\ge r-1-2mp\) for the residual bridge rank
\(j\) and \(T=n-1-j\). In the two exact disjoint-pool
coefficient ratios of the preceding long theorem, the
complementary factors are at least \(1-u\) (use \(j/T\le u\)
and \(2j\le T\)). The first ratio is at least
\((1-u)^2 j/T\), and the second at least
\((1-u)^3((j-1)/T)^2\). Both functions of \(j\)
are convex increasing on this range. Jensen then gives the
lower bound used in the checker, with \(j_0=1-1/R-2p/K\):
\[
 \frac D{V_0}\ge
 (1-u)^2\frac{u j_0}{1+2pu/K}
 +(1-u)^3\left(\frac{u(j_0-1/R)}{1+2pu/K}\right)^2 .
\]
This bound holds on all arm occupation distributions.

## Uniform pair and terminal caps

The actual joint conditional path ratio gives \(J/V\le u\).
For \(P^*\) after a first real point, use four actual endpoint
absence factors in INWARD-LITERAL-ENDPOINT-OMISSIONS: both
real neighbors of the second point and both inward flags.
All four factors exist because the two sweep points are
at least distance three. The \(00,10,01,11\) mixture
uses the same physical true first-center normalization
as before; with base \(p_0\), it suffices to add
\(\sum \tau_s(p_s-p_0)_+\). The ratio bounds here use
\(\tau_s\le2^{-s}(1-\rho)^d\), where \(d\) is the
selected sides' actual arm count. In the terminal
singleton comparison use \(\lambda\le r/(N-3r-4)\)
by raw order, across eight extra deletions in the usual
three-middle board. Then \(E/V_0<(1-\lambda)/(1+\lambda)^8\)
is checked along with the two batch criteria
\(D>(c+1)E\) and \(2J/V+P^*/M+(4c+1)E/V<1\).

The tiny rational intervals of width \(1/800\) are on
\(u\), not on \(r\). The independent checker proves all
24,402 simultaneous scalar boxes, strict worst sum
below \(0.981462\); the overlap remains strictly bounded
on the entire legal large-r range. No path/family catalogue.
Replay \`verify-pure-two-long-corridor.py 8 LO HI\` over
4–25, 26–45, and 46–60 within process caps. The main
remaining obstruction for all two-branch trees is now
only the intermediate pure two-edge class:
\(r>\lceil2m/3\rceil,\ 7\le r<8m,\ N<13r/2,\ m\le60\),
with the earlier bridge constraints. In particular
\(r<480\) and \(N<3120\).
