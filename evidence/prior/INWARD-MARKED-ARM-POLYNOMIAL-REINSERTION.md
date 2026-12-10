# Reinsert the marked arm: every arm of length at least eight is covered

**Theorem.** A double-fork tree with at least one arm of length
at least eight satisfies the true non-strict Holroyd–Talbot bound
at all legal ranks. This is a uniform combinatorial proof,
including the critical rank and arbitrary lengths and degrees
elsewhere. It replaces the earlier lower threshold sixteen in
the long-arm theorem. This does not claim that all double-fork
trees are solved or that this theorem has been Lean-verified.

By the all-rank shape reductions it suffices to take even arms
of lengths \(2\le\ell_i\le n\), \(n\ge9\). Pick one distinguished
even arm \(\ell\ge8\). The exact parity formula already implies
the true leaf reaches the unrestricted virtual cap when
\(r\le\ell+1\), so use \(r\ge10\), and \(N<12r\) by the sparse
theorem. The two virtual ports are the inward ones with true
literal predecessors. Use at most one literal middle bridge
position, except on the nine-point bridge, described below.

## 1. Recover both physical chunks in the virtual-star denominator

The virtual-minus-true-leaf difference is given by the exact
parity formula with arm factor \(A_0-C_0\) (the other arms) and
shortened bridge \(F_{\rm far}(n-\ell-2)\), in degree
\(r-1-\ell\). At \(\ell=n\) it has the single \(C_{\rm far}\)
endpoint term, and at \(\ell=n-1\) use the \(F_{\rm far}(-1)\)
convention. Drop the negative \(C_0\) term. Let \(H\) be the
nohub \(G_2\) core (all arms and \(P_{n-2}\)) shortened by eight
end positions on the marked arm and up to eight on the bridge.
Then the arm without its marked path and either actual far
state embeds into \(H\). Weakly raise their degree to \(r-9\)
and \(r-10\), respectively. This is valid since \(\ell\ge8\)
and \(H\) has \(\Lambda(H)\ge4r-16\), giving increasing
layers through those degrees. The last bound is exact: each
shortening by at most eight path endpoints costs at most six
in \(\Lambda\). Thus \(E=V-M\le I_{r-9}(H)+I_{r-10}(H)\).

Conversely, inside the actual 00 virtual star \(V_0\), realize
\(H\) and also two disjoint \(P_7\) paths in the restored chunks.
The arm shortens by eight, so reinsert seven with a one-point
spacer. The bridge has the same spacer construction when
\(n\ge10\); if \(n=9\), its original \(P_7\) is itself the new
component and the shortened bridge is empty. Therefore, with
\(Q(x)=P_7(x)^2\),
\[
             V_0\ge [x^{r-1}] I(H;x)Q(x).
\]
The coefficients of \(Q\), in ascending order, are
\(1,14,79,230,367,314,130,20,1\).
This use of the restored components is substantially stronger
than just throwing them out and advancing eight degrees.

For \(i=0,\ldots,7\), the lower growth from degree \(r-2-i\)
to \(r-1-i\) in \(H\) is
\((2r-12+2i)/(r-1-i)\) by the \(\Lambda\) extension bound.
For all \(r\ge10\) it is at least the minimum \(g_i\) of 2
and its \(r=10\) value. Thus
\[
  \frac{E}{V_0}
  \le \frac{3/2}{\sum_{j=0}^8 Q_j\prod_{i=j}^7g_i}
  = \frac9{129958}.
\]
In the one particularly tight small band \(10\le r\le11\),
use the smaller of the two exact endpoint growth values
for each \(g_i\), and replace \(3/2\) in the numerator by
\(1+(11-9)/(2\cdot11+4)\), bounding the \(r-10\) layer
relative to the \(r-9\) layer. This gives
\(E/V_0<1/600000\). These comparisons remain valid for a
longer marked arm, since its gap was embedded into the very
same eight-position-shortened \(H\).

## 2. A stronger, flexible form of visible-bridge amplification

Use the visible-bridge independently forbidden positions argument
and the ordinary raw bridge count together. For each actual
state \(s\) with \(\beta\) genuine mark deficits, the permitted
one-insertion choices have floor at least \(L_0+3s/2-\beta\),
where
\[
 L_0=\max\{\Lambda_A+n/2-2r-5/2,\;\Lambda_A+n-4r+3\}.
\]
The first term is the cancellation of occupied bridge count
from the actual independent bad labels. For the second, if \(j\)
held points are on the bridge, the real path-arm floor
\(\Lambda_A-2(r-s-1-j)-\beta\) and raw bridge floor
\(n-s-3j\) lose at most \(r\) forbidden choices together;
use \(j\le r-s-1\). This floor even gives \(+2s\)
instead of \(+3s/2\). Both arguments permit insertion of a
real predecessor when safe, exactly as in the inward proof.

If \(\gamma=(L_0-3)/r>1\), use ordinary 00 mass
\(\gamma/L_0\) per arc, leaving reserve \(3/L_0\ge1/(4r)\)
since \(L_0\le N<12r\). Other states still use \(1/(r-s)\).
Their missing source amount is at most
\((\beta-3-(\gamma+3/2)s)_+/(r-s)\).
With the old true marks on dropping all selected hubs, use
\(1/[10(r-1)]\) on each of the 2-mark arcs and
\(1/[50(r-2)]\) on each of the 3-mark arcs. These pay the
missing amount: the first deficit is at most
\(\beta-11/2\) and
\(\binom{\beta}2/10-(\beta-11/2)=(\beta-10)(\beta-11)/20\);
the second is at most \(\beta-8\), and
\(\binom{\beta}3/50\ge\beta-8\) for integer \(\beta\ge8\)
(check 8 through 11 and then increasing differences).
Actual decoding allows at most two one-hub inverse types
and one two-hub inverse type. Combined 00 backup load
\(1/[5(r-1)]+1/[50(r-2)]<1/(4r)\) for \(r\ge10\).
This gives the same true gain accounting with this \(\gamma\).

Since \(\Lambda_A=2U+E_1\) and
\(3r\le3U/2+n/2+3\) from choosing both actual hubs, the
two lower bounds for \((L_0-3)/r\) are
\[
       1+(U/2+E_1-17/2)/r,\qquad
       2-(U-E_1+6)/r.
\]
Their maximum is at least their weighted average (first
weight \(2/3\)), which is at least \(4/3-23/(3r)\).
Use this for \(r\ge25\), giving \(c\le77/2\).
For \(10\le r\le24\) use the tight local gain
of INWARD-LOCAL-GAIN-SEVEN-REDTEAM, which supplies a
blocker-stratified proof already at \(r\ge7\). In
particular \(c=5r+1\le121\) here. This replaces a
premature denominator simplification in the previous
version; all downstream comparisons use the same gain.

## 3. Small-rank density certificates for the actual pair cohorts

Use the previous inward joint and near-pair geometry for
\(n\ge10\). For the two-real-point overlap the relevant cohort
omits **both** virtual ports. In addition to the prior
two-factor comparison, sharpen it as follows:
- With no real predecessor selected, **both** virtual port
  reps remain available after fixing \(y,z\), even at distance
  two. In the case at least three, use two true neighbors and
  at least one virtual absence factor. At distance two use
  one true neighbor and both virtual absence factors.
  All the absence factors are genuine endpoint omissions
  in the successive actual path forests; after fixing the
  second real point, the two distinct endpoint zones are
  separate. The probability is at most the odds conversion
  with numerator \(kq_0^3\), where \(q_0=N/(N+k-1)\).
  Indeed each multiplication of a probability by \(q_0\)
  is bounded by converting the odds after multiplying them
  by \(q_0\).
- With at least one predecessor selected, use the earlier
  two-factor bound: two neighbors if separation at least
  three and one neighbor plus one surviving virtual
  endpoint absence at distance two. Since \(n\ge10\),
  the two endpoints \(x_4,x_{n-3}\) are at distance at least
  three and cannot both block a port in the distance-two case.
  Knowing a predecessor is selected reduces the residual
  \(k\) by at least one and raises the insertion denominator.

For exact hub state \(s\), use representative branch triples
\((j,d,p)=(1,3,0)\) for \(J\), or \((3,4,0),(2,3,1)\)
for \(P^*\). These give numerator \(kq_0^j\) with
\(k\le r-1-s-p\); the \(\Lambda\) denominator is at least
\(2r-d+2s+p-b\), raw at least \(N-3r+3s+2p+\chi-b\),
where \(\chi=1\) for \(J\) and zero otherwise. Here \(p=1\)
means at least one predecessor is selected. If two are
selected these same bounds are conservative. If \(j=3\),
the point \(kq_0^j\) still increases with \(k\le r-1\),
using \(N\ge4r-2\).

Certify the small-rank ranges \([10,11],[12,13],[14,17],[18,24]\).
For a range \([R,H]\) and a nonfork order/rank band
\(a\le N/r\le d_1\), put
\[
  \begin{split}
   A_{s,p}&=R(1-(1+s+p)/H)
           \left(\frac{d_1R}{(d_1+1)R-2-s-p}\right)^j,\\
   L_{s,p}&=\left\lfloor \max\left\{
       2R+\min(K,KR/H),\ (a-3)R +(3s+2p+\chi)R/H
                    \right\}\right\rfloor,\quad K=-d+2s+p .
  \end{split}
\]
These scale the odds numerator from above and the denominator
base from below by \(r/R\): \(k/r\le1-(1+s+p)/H\),
the endpoint absence-factor upper decreases with \(r\)
at fixed \(N/r\), and the signed constants in the denominator
are bounded with \(R\) or \(H\) in the corresponding direction.
The conditional probability in this state is at most
\(p_s(b)=\max_{j,d,p} A_{s,p}/(A_{s,p}+L_{s,p}-b)\),
using value one if \(b\ge L_{s,p}\).

The old full nohub denominator can be used without the
normalization refinement here. The selected-state relative
weight is at most \(\tau_s(b)=u_s(1-\rho_s)^b\), where
\(u_1=(H-1)/(2H-1), u_2=u_1(H-2)/(2H+1)\), and
\(\rho_s=(R-1-s)/(d_1 R)\). These use the actual even-arm
endpoint disappearance lemma and the \(\Lambda\ge4r-5\)
lower ratios on either 00 first-center forest. Hence the
whole pair probability is upper bounded by
\[
     p_0(0)+2\max_{b\ge2}\tau_1(b)(p_1(b)-p_0(0))_+
             +\max_{b\ge4}\tau_2(b)(p_2(b)-p_0(0))_+ .
\]
For each state the finite maxima need no \(b\) beyond
the greatest of its denominator thresholds; thereafter
only the exponentially decreasing weight remains.
For \(N/r\le6\), use the common band endpoints
\(19/5,4,9/2,5,21/4,11/2,6\).
The exact calculator bounds \(2J/V+P^*/M\) by
\(0.993125,0.934405,0.921275,0.903622\) in the four ranges.
These are rounded upwards for exposition only; the true
integer rational tests use exact values. In the first range
combine the sharper gap \(1/600000\) with \(c\le56\).
In the other ranges use \(9/129958\), verifying
\(2J/V+P^*/M+(4c+1)E/V<1\).

For \(r\ge25\), use the simple exact common-denominator
mixture of INWARD-LONG-ARM-RESIDUAL-CUT at lower endpoint
25, with \(N\le6r,\rho\ge(25-3)/(6\cdot25)\) and
\((A,L)=(6\cdot25/7,2\cdot25-3)\) or
\((36\cdot25/49,2\cdot25-4)\). It gives
\(2J/V+P^*/M<.964\). If \(N/r\ge6\), the same
common-denominator method at 10 using \(L=3r\), \(\rho\ge
7/70\) when \(6\le N/r\le7\), and \(L=4r,\rho>7/120\)
for \(7\le N/r<12\), gives a combination \(<.851\)
(the raw count, with neither neighbor discount, suffices).
These bounds are all strict after the prescribed gap
and gain charges.

## 4. Initial reserve and exact terminal independence surplus

Both initial deficiencies satisfy
\(D/V_0\ge ((r-1)/N)(2/3)^4\ge (9/10)(16/81)/12\),
using the four endpoint deletions at level \(r-2\) and
the \(\Lambda\) ratio \(\le1/2\). This exceeds
\(122(9/129958)\), so holds with the worst \(c+1\).
All pair/initial conditions of the whole-batch rule now apply.

For \(n\ge10\), keep one real middle label. We sharpen the
terminal independence-number calculation as follows. In an
actual exact mask with \(q_B=q_E+q_M\) chosen bridge
labels (\(q_M=0,1\) counts the literal middle), the two
contiguous end cuts cost at most \(2+\lceil q_E/2\rceil\)
in bridge independence number. Fixing the middle
costs at most \(1+q_M\): for a selected middle the
three removed consecutive points contain at most two
independent selections. On the marked arms, the
independence number loss is at most \(q_L+s\) where
\(q_L\) is the selected true leaf count and \(s\) the
actual selected hub count: an unselected-hub even arm
does not lose independence capacity by forbidding its
unchosen leaf alone. Thus for any nonempty mask, total
loss minus \(2(q_B+q_L+s)\) is at most two:
if \(q_B\ge1\), the bridge bound already saves at least
one from its base three; otherwise \(q_L+s\ge1\) saves
one on the arms. The parity gap
\(A/2-U+\lceil n/2\rceil-\lfloor n/3\rfloor\) is at
least three (a non-two even arm contributes at least
one, and \(n\ge9\) gives the bridge gap at least two).
Together with legality this proves \(B(H_S(Q))\ge
2(r-|Q|-s)-1\), giving true downward weights.

If \(n=9\), no additional middle sweep is needed after
both inward ports are formed: keep its three literal
middle labels \(x_4,x_5,x_6\), and the initial port
deficits alone pay the cap after saturation. The bridge
hidden domain has at most \(x_3,x_7\); its independence
loss versus the full bridge is at most \(3+q_E+q_M\):
initially both can remain; a selected end bit or a
selected extreme middle point can remove one of them
(each such choice costs at most one). Thus the same
nonempty-mask excess loss bound two applies with three
literal middle flags in this particular nine-point
case. The inherited initial opposite-port operation
preserves the first port flag, so additive saturation
gains are the only uncharged initial increases.

On either terminal board the nested-domain verification
is unchanged. The 00 virtual singleton uses at most
six deletions from \(G_2\), or eight for \(n=9\), with
downward ratio \(\le2/3\) or \(\le3/4\), respectively
(use \(\Lambda\ge4r-10\) or \(4r-12\) and \(r\ge10\)).
Even the latter singleton difference
\((1/4)(4/7)^8V_0\) is larger than \(E\).
Apply the true weighted singleton reductions in the
noncentered case and original/capped bounds in each
centered case. This gives the stated all-rank result.
