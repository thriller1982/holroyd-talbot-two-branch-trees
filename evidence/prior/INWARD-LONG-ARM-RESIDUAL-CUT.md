# A long actual arm closes every rank, including small total order

**Theorem.** A double-fork tree with at least one arm of length
at least sixteen satisfies the non-strict Holroyd–Talbot bound at
every legal rank. No restriction on the other arm lengths, the
two fork degrees, the bridge, or the rank. This removes all such
shapes from the residual finite core of the general problem.

By the already-established results, restrict to an unresolved shape:
\(m\le299\) arms, \(N<17940\) nonfork points,
\(r<1495\), all arms even with lengths between 2 and \(n\), and
\(n\ge9\). Also \(N<12r\); otherwise use the sparse theorem.
If the chosen marked arm length \(\ell\ge16\) has \(r\le\ell+1\),
the actual leaf attains the unrestricted outer virtual cap by the
exact parity formula: its gap contains \(x^\ell(A_0-C_0)\),
and \(A_0-C_0\) has zero constant term. Thus assume \(r\ge18\).
We use the existing two inward ports with actual predecessors and
keep at most **one** real middle position. The constants for this
smaller terminal board are derived below using a pair at distance
two whose members omit both inward ports.

## 1. Uniform amplified local ledger already at rank 18

Use the active interior, blocker profiles and genuine short-arm
marker refunds of INWARD-PORT-PREDECESSOR-REFUND-ALL-EVEN §2.
For an ordinary 00 source set the fractional weight to
\(1/(d+7/10)\), top up private targets only to
\(1-7/(10r+7)\), and let \(\delta=1/(5r)\).
If there is no free private neighbor, the floor \(r\) on choices
and \(d\le r-1\) give ratio at least \(r/(r-3/10)>1+\delta\).
With a free private neighbor one can pay at least
\(1-7/(10r+7)+(r-2)/(r+7/10)>1+\delta\), even without a
second. The 00 spare capacity per target is \(7/(10r+7)\).

In actual states selecting hubs use the previous main arcs and
private top-ups. The amount still owed is bounded by
\((\beta-(2s+1)+d\delta)_+/d\), where \(d\delta\le1/5\).
For \(s=1\) supply at most \(23/[100(r-3)]\) on each genuine
two-mark arc, and for \(s=2\) at most \(7/[100(r-4)]\)
on each genuine three-mark arc. The inequalities
\((23/100)\binom{\beta}2\ge\beta-3+1/5\) for \(\beta\ge3\)
and \((7/100)\binom{\beta}3\ge\beta-5+1/5\) for \(\beta\ge5\)
follow from the quadratic minimum near five and the two cubic
values five and six with increasing differences thereafter.
Because there are at most two one-hub inverse types and one
two-hub type, total extra 00 load is
\[
  46/[100(r-3)]+7/[100(r-4)]<7/(10r+7)\qquad(r\ge18).
\]
Check at 18, then after multiplication by \(r\) the left
decreases and right increases. This gives
\(\gamma=1+1/(5r), c=5r+1\), physically preserving each old
literal point and inward port except the erased middle point.
The actual capacity/Hall interpretation and bad-neighbor
avoidance are the same as the earlier detailed local proof.

## 2. Two inward-port labels absent in the common moved cohort

Let \(J\) be the actual joint inward-port count. Let \(P^*\)
bound the count with both real prospective sweep ends chosen
and both inward virtual flags absent, divided later by \(M\).
Two distinct ends can be adjacent, at distance two, or farther.
An adjacent pair has zero count. Throughout, conditioning in
an actual state with \(s\) chosen hubs and \(b\) arm firsts
deleted means the two **actual real predecessor bits** can be
conditioned separately. They do not determine virtual
representatives until the physical state is fixed.

For \(J\), condition on those bits and the first actual port.
If \(p\) of the real predecessors are chosen, the residual rank
after fixing the first point is \(k=r-s-p-1\). Before testing the
second point \(z\), with \(z\) deleted as in the odds computation,
the nonfork forest has lost at most \(b+5+p\) points. Indeed
hub-selected sides delete their adjacent bridge endpoints,
each other predecessor costs one deletion if absent and two
if present, the genuine first port is then a path endpoint
costing at most two, and \(z\) one more. The second representative
has a genuine next neighbor. Its conditional odds are thus
at most \(k q/(L-b)\) with \(q=N/(N+k-1)\) and
\(L=2r-3\) from \(\Lambda\) extensions, when \(L-b>0\).

For a real pair \(y,z\), use the same bit conditioning, now with
the genuine first point costing at most three deletions. The
raw \(\Lambda\)-denominator is therefore at least \(L-b\)
with \(L=2r-4\). At distance at least three, both actual neighbors
of \(z\) survive and the odds are at most \(kq^2/(L-b)\).
At distance two the neighbor on the far side of \(z\) survives.
After both genuine points are chosen, at least one inward port
representative is still available and is an actual endpoint:
a choice can block the left rep only at \(x_4\), and the right
rep only at \(x_{n-3}\), which are more than two apart here
(\(n\ge16\)). This remains true under both predecessor bits.
Omitting that available representative costs at most \(q\)
in the exact \(k-1\) layer. Thus the relevant \(P^*\) conditional
probability is bounded by \(q\cdot kq/(L-b+kq)\), which is at
most \(kq^2/(L-b+kq^2)\). This is a true physical absence
condition on the common sources, not a bound asserted for all
unconditioned real pairs at distance two. Adding an outer real
predecessor while exchanging does not alter this reasoning:
the common moved cohort is measured *before* either proposed
batch. The two middle ends are consecutive if only two remain.

When \(N\le6r\), use \(A=6r/7\) and \(A=36r/49\) in the two
respective probability bounds \(A/(A+L-b)\).
Indeed \(k(N/(N+k-1))^j\) increases in \(k\le r-1\) for
\(j=1,2\), and at \(k=r-1,N=6r\) is at most the asserted
constant, by multiplication. When \(N\ge6r\) use the raw
denominator \(N-3r-b\ge3r-b\) after the same deletions,
so set \(A=r,L=3r\) for both.

## 3. Exact denominator-aware mixing certificate

In actual state \(s\ge1\), the ratio of its first-center count
to the respective 00 first-center count is at most
\[
   \tau_s\le 2^{-s}(1-\rho)^b,\qquad
   \rho=(r-3)/(N+r-3).
\]
This follows from genuine sequential arm-endpoint deletions
of a real \(r-1-s\) layer after the exact bridge cuts. The
actual 00 base forest has \(\Lambda\ge4r-5\), so advancement
one degree costs at most \(1/2\) in the downward ratio.
For an inward virtual first port use its exact statewise
path identity, which compares each chosen-hub state with
the respective 00 forest before the extra bridge trims.
For a true first \(y\) its closed neighborhood is on the
interior bridge and never affects an arm-endpoint deletion.

Fix a lower rank \(R\ge18\) and take constants \(a,l\) such
that \(A=ar,\ L\ge lr\) for all considered \(r\ge R\).
Put \(A_R=aR,L_R=lR,D_R=A_R+L_R,p_0=A_R/D_R\).
For \(b\le L_R\), the conditional excess above \(p_0\)
in either pair problem is at most
\(\epsilon_b=p_0b/(D_R-b)\); for \(b>L_R\) take
\(\epsilon_b=1-p_0\). This follows by scaling the
positive original lower \(L\) to \(lr\) and then
comparing \(D=(a+l)r\ge D_R\) at fixed \(p_0\).
Use \(l=2-3/R,2-4/R\) for dense J and P respectively,
or \(l=3\) for the sparser common bound. Both choices
have integral \(L_R\). Choose \(\rho_R=(R-3)/(7R-3)\)
in the dense case, \((R-3)/(13R-3)\) in the sparse case.

The **denominator after mixing** also includes the
chosen-hub states. Set \(t_b=(1-\rho_R)^b\) and
\[
 d_0=\max_{0\le b\le L_R,\ b\in\mathbb Z}
       \frac{(5/4)t_b\epsilon_b}{1+(5/4)t_b}.
\]
The term decreases for \(b\ge L_R\) when the trivial
excess is used, so this maximum covers all arm counts.
For each state, \(2^{-s}t_b(\epsilon_b-d_0)_+
\le (2^{-s}/(5/4))d_0\). Sum using \(1/2+1/2+1/4=5/4\).
The full conditional pair probability is thus
at most \(p_0+d_0\), after dividing by the full first-center
count. This is stronger than adding three independent
unconditional error terms. This finite scalar comparison
is over arm-deletion counts at *one lower-bound parameter*,
not over ranks or trees: once evaluated at \(R\), it certifies
all \(r\ge R\) by the displayed monotone scaling.

## 4. Gap, reserve, and the rank-uniform density bands

The exact marked-leaf formula gives
\(E\le I_{r-1-\ell}(G_2)+I_{r-2-\ell}(G_2)\)
by \(A_0-C_0\preceq A_0\) and the true far-state embedding,
including the one-term endpoint event \(\ell=n\).
In \(G_2\), \(\Lambda\ge4r-4\); the consecutive upper
ratio from degree \(r-1-i\) down one is at most
\((r-1-i)/(2r+2i)\le(1-i/r)/2\).
Consequently for any band upper endpoint \(H\) and \(\ell\ge16\),
\[
 E/V_0\le\frac{3}{2\cdot 2^{16}}
                 \prod_{i=0}^{15}(1-i/H).              \tag{1}
\]
For \(r\ge R\ge351\) one can instead use the raw ratio
\(\lambda=(R-1)/(3R-297)\), since
\(N\ge6r-m-2,\ m\le299\). Then \(E/V_0\le(1+\lambda)\lambda^{16}\).
If \(N\ge6r\), take \(\lambda=1/3\).
For the initial \(D\) the four path endpoint deletions
of \(G_2\to G_6\) at degree \(r-2\) have ratio at most
\(1/2\) because \(\Lambda\ge4r-8\). The upper extension
count on \(G_2\) gives
\(D/V_0\ge((r-1)/N)(2/3)^4\).
Thus \(D/V_0\ge(17/18)(2/3)^4/6\) in the dense band,
and at least half that when \(N\le12r\).

For dense \(N\le6r\), use simultaneous joint bounds from
§3 at the rank lower endpoints \(R\) in the table;
the exact checker uses fractions, not the following
rounded explanatory values. Charge visibility of the
gap using \(c=5r+1\). Both the upper total
\(2J/V+P^*/M+(4c+1)E/V\) and
the \((c+1)E\) initial reserve compare strictly.
\[
\begin{array}{c|c|c|c}
 [R,H]&2J/V+P^*/M\text{ upper}&(4c+1)E/V_0\text{ upper}
                   &(c+1)E/V_0\text{ upper}\\\hline
 [18,19]&.995479&.000001&.000001\\
 [20,25]&.977993&.000022&.000006\\
 [26,49]&.946605&.001430&.000359\\
 [50,149]&.905371&.029648&.007420\\
 [150,350]&.880191&.113207&.028314\\
 [351,499]&.873508&.065062&.016271\\
 [500,1494]&.872051&.032472&.008119
\end{array}
\]
The dense reserve is \(>(.031)\,V_0\). For \(6r\le N<12r\),
use the one certificate at \(R=18\) with \(A=r,L=3r\);
the pair combination is below \(0.827\).
With \(\lambda=1/3\), \((20r+5)E/V_0\) and
\((5r+2)E/V_0\) are less than \(0.001\) through \(r=1494\).
Both flow and scalar arguments are uniform on the inclusive
bands, including their common critical ranks.

## 5. Tighter literal-end geometry and weighted endgame

Keep at most one literal middle vertex, so the two ends of
the bridge have only the two actual literal predecessors
and two inward flags. In an exact physical mask the
deleted **prefix** and **suffix** have length \(2+q_{E,i}\)
at the respective end, where \(q_{E,i}\) is the number of
its two selected labels. This follows by checking their
four possible presence bits: lengths 2,3,3,4. A selected
hub's bridge endpoint deletion is included in that prefix,
not additional. Thus after the two end halos, the one
remaining path loses at most \(2+q_E\) in independence
number; if the middle point is forbidden or selected
the further loss is at most \(1+2q_M\), with \(q_M=0,1\).
Each marked true leaf and its possible neighbor remove at
most one arm independence number, even after its hub
truncation. Therefore the exact hidden \(B(H)=\sum
\lceil L_i/2\rceil\) is at least
\(A/2+\lceil n/2\rceil-5-2q_B\), with \(q_B=q_E+q_M\).
Since \(\ell\ge16\) even contributes at least three to
\(A/2-U\), while \(n\ge16\) gives
\(\lceil n/2\rceil-\lceil(n-2)/3\rceil\ge3\), legality
\(2r\le U+2+\lceil(n-2)/3\rceil\) implies
\(B(H)\ge2r-2q_B-1\). The true Boolean path decomposition
gives increasing layers up to the fill rank in each state.
The actual hidden domains are nested under inclusion by
the predecessor/representative analysis of the previous
inward endgame. This gives decreasing exact nonempty
weights, hence the unrestricted cap \(V\) on the terminal
board and on intermediate weights (finish with legal
nondecreasing moves). No unproved monotonicity of the
occupation itself is required.

For virtual singleton comparison choose the 00 sector with
its own actual predecessor absent. Relative to \(G_2\)
there are at most six physical deletions: one to move
the center in, two opposite flags, two leaf labels, one
middle point. In all these nested forests the consecutive
ratio through degree \(r-1\) is at most \(3/5\) from
\(\Lambda\ge4r-10\) and \(r\ge18\).
Thus the singleton difference to every proper superset is
at least \((2/5)(5/8)^6V_0>E\), even from the coarser
bound \(E/V_0\le (3/2)2^{-16}\).
A real common center is bounded by the true original \(M\);
a virtual one by the maintained occupied cap.
Otherwise the two virtual singleton weights can each
be reduced by \(E\) while preserving nonnegative decreasing
weights and leaving every occupied mask weight unchanged.
Weighted Kleitman now makes the actual total at most \(M\).
This closes the stated long-arm class, not the full
double-fork conjecture, and is not a Lean acceptance.
