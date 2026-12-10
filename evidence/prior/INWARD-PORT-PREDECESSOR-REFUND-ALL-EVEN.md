# Inward ports without locking absent predecessors

**Theorem.** For a double-fork tree with at least 300 arms in
total, the non-strict Holroyd–Talbot bound holds simultaneously
at every legal rank. Arm and bridge lengths are arbitrary and
the forks need not have comparable sizes. In particular there
is no bridge-to-arm or rank-to-arm ratio assumption in this
large-arm class. This does not yet settle finitely many smaller
arm counts uniformly, and is not a Lean acceptance claim.

The important general lemma is independent of the 300
cutoff: for every residual even-arm tree and legal \(r\ge8\),
the local inward-port exchange expands by at least
\(1+1/(100r)\), even at \(\Lambda(T-\{u,v\})=4r-2\). The
previous large-degree approach required \(r\ge5m\); in the
medium/dense region we can now use a deliberately smaller
growth factor against the exponentially small true-star gap.

## 1. Physical set-up and the new local freedom

Use the established odd-, short-, one-edge-, and longer-than-
bridge reductions. Take all remaining arms even and at least
two, and \(n\ge9\) internal bridge positions \(x_1,\dots,x_n\).
Write \(m\) for the total arm count and \(N\) for the nonfork
order. First perform true arm erasure, retaining \(L,R\) and
the whole real bridge. Declare both inward ports as in
INTERIOR-PORTS-ARBITRARY-FORKS: keep \(x_1,x_n\) as true
predecessors and use \(\eta=x_2\) if \(x_1\) is absent and
\(\eta=x_3\) if \(x_1\) is present, and reflect for \(\theta\).
The common virtual star is \(V\); its exact 00 contribution
is \(V_0=I_{r-1}(G_2)\), where \(G_j\) is the union of all full
arms with \(P_{n-j}\). Each initial real deficit is at least
\(D=I_{r-2}(G_6)\) by the true 00 disjoint matching of that
proof. A matched pair at the second formation fixes the
already-declared opposite predecessor absent, so the existing
opposite label uses the same physical representative.

The remaining strip is \(x_4,\dots,x_{n-3}\). Standard legal
neutral shifts keep the literal predecessors fixed. In a bad
exchange, **allow insertion of a previously absent predecessor**.
If its virtual flag was present it already blocked such an
insertion (it used the adjacent \(x_2\), or its reflection).
If the flag was absent and the bad neighbor uses that port,
there is still only **one** competing exclusion: when actual
\(x_3\) is chosen, \(x_2\) is physically blocked and the
forbidden insertion is \(x_1\); when actual \(x_3\) is absent,
inserting \(x_1\) is safe for that flag and the only forbidden
representative is \(x_2\). An actual literal predecessor of the
bad neighbor is counted separately if present. The opposite
end acts independently. This is a per-source statement after
removing \(y\); adding a predecessor does not remove any
previously chosen literal point or virtual flag.

## 2. Uniform fractional local expansion, including the tight case

Let \(y\) be the current genuine sweep point. Fix each source's
actual selected hub subset \(S\) of size \(s\) and the actual
selected/unselected statuses of the two second neighbors of \(y\).
Let \(q\) be their selected count, \(a\) the number of absent
ones that are physically addable after removal of \(y\)
(before the bad label exclusions), and \(d=r-s-q\).
After dropping only \(y\), add one nonfork vertex preserving
the recorded blocker profile, avoiding \(y\) and every other
bad label. The rule in §1 costs at most one candidate per
bad label also under starting-state changes, so including
\(y\) costs at most \(r\). At most \(d\) such sources can hit
a target in the same actual hub/blocker stratum. Each chosen
immediate neighbor is private: a source containing \(y\)
could not already contain it, so it identifies its unique
insertion inverse.

A physical immediate neighbor can fail only through a chosen
true second neighbor or mismatching virtual label. The latter
is possible only at \(y=x_4\), for \(w=x_3\), with true
\(x_1\) selected in the source and absent in the bad neighbor
(whose virtual flag uses \(x_2\)); or the reflected case.
Its own second neighbor, \(x_2\), then is already physically
blocked by \(x_1\). Two such mismatches are impossible.
Consequently if no immediate neighbor is free, \(q\ge1,a=0\);
if just one is free, \(a\le1\). An immediate neighbor is not
a predecessor and is distinct from both second neighbors.

Write \(\Lambda(P_h)=h-\lfloor h/3\rfloor\), additive over
paths. The true domination bound gives
\(\Lambda(T-\{u,v\})\ge4r-2\). A \(j\)-set in a path
has at least \(\Lambda(P_h)-2j\) insertions: if \(j\le
\lfloor h/3\rfloor\) use the ordinary \(h-3j\) bound,
and otherwise the asserted lower bound is nonpositive.
In a selected-hub state the bridge truncation loses at most
\(s\) in \(\Lambda\). An arm loses at most **one** in its
extension lower bound upon truncation, and incurs that
loss only when it supplies an identifiable actual marker on
dropping the hub. Let \(\beta\) be the number of these
deficit arms across the selected hubs. Thus the main degree
is at least
\[
  (4r-2)-2(r-s-1)-s-r-\beta-a = r+s-\beta-a.       \tag{1}
\]
To see the marker precisely, for a two-edge arm the deficit
requires its leaf absent; the first point is the marker.
For a longer arm the deficit can occur only at lengths
\(3j+1\) or \(3j+2\), when exactly \(j\) selected points
in the shortened path cover \(3j\) distinct closed
neighborhood locations. This follows by comparing its
actual raw \(h'-3k\) bound to the full \(\Lambda-2k\)
for \(k<j\), and nonpositivity when \(k>j\).
In the deficit case the actual second vertex is unselected
(otherwise one of the \(j\) closed neighborhoods has only
two positions). When dropping that hub, shift all selected
second points of its longer arms to the first positions.
In a deficit arm, mark the first point if the third point
is chosen, and otherwise mark the second. These are valid,
distinct, simultaneously available nonleaf additions.
A created first point together with a chosen third, or a
created second point, identifies a mark. A first without a
third on a longer arm identifies a shifted original second.
On a two-edge arm the first is always a mark. No shifted
point or mark is a retained leaf.

Set \(\delta=1/(100r)\), \(\gamma=1+\delta\).
In state 00 give weight \(1/(d+9/10)\) to each main arc
and top up a private neighbor's sole arc, if needed, to at
most \(1-9/(10r+9)\). A nonprivate target also has incoming
at most \(1-9/(10r+9)\). Without a free neighbor (1) gives
at least \(r/(r-1/10)>\gamma\). With one free neighbor, the
lower mass is \(1-9/(10r+9)+(r-2)/(r+9/10)>\gamma\);
with two free neighbors their two private arcs suffice.
Thus every 00 target keeps \(9/(10r+9)\) available for backups.

For \(s\ge1\) give the main arcs weight \(1/d\), with each
free neighbor top-up to one when needed. The mass still
needed is at most \((\beta-(2s+1)+d\delta)_+/d\):
use (1) directly if neither neighbor is free; if one is
free the available main mass is at least
\(1+(r+s-\beta-2)/d\ge 1+(2s+1-\beta)/d\);
if both are free they already pay \(\gamma\). Only a
positive remainder requires backups.

In a backup remove \(y\) and **all** selected hubs, shift the
arm seconds as above, and choose \(s+1\) different genuine
arm marks. Leave every other actual bridge point unchanged:
in particular an absent predecessor adjacent to a removed
hub remains absent, so neither inward representative changes.
This preserves all old labels except \(y\), and introduces
none of the bad neighbor's labels. Both actual blocker
statuses also remain. Use at most \(21/[100(r-3)]\) on each
two-mark arc from \(s=1\), and at most \(3/[50(r-4)]\) on
each three-mark arc from \(s=2\). This supplies the remaining
amount: \(d\ge r-s-2\) and \(d\delta\le1/100\), and
\[
  (21/100){\beta\choose2}\ge\beta-3+1/100
       \quad(\beta\ge3),\qquad
  (3/50){\beta\choose3}\ge\beta-5+1/100
       \quad(\beta\ge5).
\]
The two-mark inequality is the positive quadratic
\(21\beta^2-221\beta+598>0\). The three-mark inequality
is \(\beta^3-3\beta^2-98\beta+499>0\); check 5 and 6
and use that it is positive and increasing for \(\beta\ge7\).
When \(\beta\) is below the respective threshold, no
backup mass is required.

Given the original selected hub subset, the true arm decoding
and reinsertion of \(y\) give at most one inverse per target.
There are at most two one-hub inverse types and at most one
two-hub type; there is no bridge marker ambiguity. Their total
load is at most
\[
  42/[100(r-3)]+3/[50(r-4)]<9/(10r+9)\qquad(r\ge8).
\]
Indeed the difference is positive at \(r=8\); after
multiplication by \(r\), the left side decreases and
the right side increases thereafter.
Thus the 00 spare capacity suffices. Distinct states and
ordinary blocker strata do not otherwise compete. Fractional
Hall gives at least \(\gamma W\) genuine outputs from the
chosen heavier side of weight \(W\). As usual keep that
side, replace the lighter side (weight at most \(W\)), and
retain \(P-y\) in every output for its source trace \(P\).
If \(P-y\) were empty the whole old family was centered
at real \(y\), so need not be swept. The outside-new-slot
argument and bipartite bad components are unchanged. The
gain charge is \(c=\gamma/(\gamma-1)=100r+1\).

For the high-arm application we can improve the expansion
when \(r\ge50\). Use \(\delta=3/(10r)\), \(1/(d+3/5)\)
on ordinary 00 arcs, and private caps \(1-3/(5r+3)\).
The proof is the same: no free neighbor gives at least
\(r/(r-2/5)>\gamma\); with one free the bound is
\(1-3/(5r+3)+(r-2)/(r+3/5)>\gamma\).
In the states selecting hubs use the previous main arcs
and cap the backup arcs by \(24/[100(r-3)]\) and
\(7/[100(r-4)]\). Here \(d\delta\le3/10\).
The inequalities
\((24/100)\binom{\beta}2\ge\beta-3+3/10\)
for \(\beta\ge3\), and
\((7/100)\binom{\beta}3\ge\beta-5+3/10\)
for \(\beta\ge5\), follow by checking the quadratic minimum
near \(\beta=5\), and checking 5 and 6 for the cubic
(successive increments are positive thereafter).
The combined backup indegree is
\(48/[100(r-3)]+7/[100(r-4)]<3/(5r+3)\):
it holds at 50, and after multiplying by \(r\) the left
decreases and the right increases. Hence the gain charge
in this range is \(c=10r/3+1\).

## 3. New uniform sparse region: \(12r\le N\), for every arm count

Ranks at most six and nonresidual shapes have the earlier proofs.
Suppose \(r\ge7\), \(t=r/N\le1/12\). Use the same freely
augmentable predecessors. At any fixed hub state the elementary
one-insertion floor, without fixing blocker statuses, is
\(N-a_S-s-3(r-s-1)-r\), where \(a_S\) is the arm count on
the selected sides. Since \(a_S\le m\le N/2\), this is at
least \(2r+3\). There are at most \(r\) inverses. Thus we have
growth \(\gamma=2,c=2\) by this simpler argument, even at rank
seven where §2 is not needed.

Write \(\lambda=t/(1-3t)\le1/9\). The exact parity formula
for an even arm of length \(\ell\ge2\) bounds \(E\) by the
sum of the \(r-1-\ell\) and \(r-2-\ell\) layers of \(G_2\):
use \(A_0-C_0\preceq A_0\) and embed each far state in \(G_2\).
At \(\ell=n\) omit the second term and use the exact end
formula. Negative degrees are empty. Ordinary raw extension
in \(G_2\) gives consecutive upper ratios at most \(\lambda\)
up through degree \(r-1\). Hence
\(E/V_0\le \lambda^\ell(1+\lambda)\le\lambda^2(1+\lambda)\).
For the initial deficits, deleting four further points from
\(G_2\) loses at most \(1+\lambda\) each time at degree \(r-2\)
(the raw denominator is at least \(N-3r+3\)). The upper
extension count for the last degree on \(G_2\) then yields
\[
  D/V_0\ge ((r-1)/N)(1+\lambda)^{-4}
       \ge (6/7)(9/10)^4t > (40/81)t \ge 3E/V_0 .
\]

Joint count conditioning can be done without any rare-state
argument. For the virtual second port, fix the actual hub
state and both actual predecessor bits, and the actual first
port. If \(p\) predecessors are chosen and \(s\) hubs chosen,
the remaining rank is \(k=r-s-p-1\). The actual deletions
from the nonfork forest to \(H-z\), for the second physical
point \(z\), number at most \(a_S+5+p\): selected hubs cut an
arm first for each of their \(a_S\) arms and a bridge end
each; for the remaining \(2-s\) bridge ends a predecessor
costs one if absent and two if selected. The first chosen
port then costs two points (it is a real available endpoint),
and \(z\) costs one. The raw denominator for the additional
point's odds is at least \(N-a_S-3r+1+3s+2p\ge3r\).
For a pair of genuine real strip points, just fix the first
point and actual hub state; its closed neighborhood and the
second point remove at most four, giving the same denominator.
Thus both conditional probabilities are at most \(1/4\).
The real pair bound applies at any separation (zero for an
adjacent pair). Hence the whole-batch test succeeds with
\(2J/V+P/M+9E/V\le3/4+90/729<1\).

Keep one literal middle point. In a fixed hub state after
setting a mask with \(q\ge1\) declared labels, the remaining
order is at least \(N-a_S-s-7-2q\). This is at least
\(4(r-q-s)-3\) because \(N\ge12r\) and \(a_S\le N/2\).
So with the nested-mask argument of §5, real completion
weights decrease on nonempty masks, giving the unrestricted
terminal cap \(V\). In the 00 singleton comparison there
are at most six deletions from \(G_2\); the raw consecutive
ratio through \(r-1\) in each such forest is at most \(\lambda\)
(the denominator is at least \(N-3r-2\), and \(N-3r\ge2r\)).
Thus the singleton difference to any proper superset is
at least \((1-\lambda)(1+\lambda)^{-6}V_0>E\).
The centered and weighted-transport cases of §5 apply.
This proves the finite sparse result for all double forks,
not just those with at least 300 arms.

## 4. All remaining ranks when \(m\ge300\)

Use the new §3 when \(r\le N/12\), the new five-times-arm strip when
\(r\ge5m\) (one side has at least 150 arms),
and the previous reduction when \(\lfloor\mu/2\rfloor\ge n+3\).
Thus assume
\[
  m\ge300,\quad r>N/12,\quad r<5m,\quad
  \lfloor\mu/2\rfloor\le n+2 .
\]
Then \(r\ge50\) from \(N\ge2m\), and \(n\ge148\):
\(\mu\ge m\) since any independent dominating set must
meet the last two vertices of every arm. Use the amplified
tight exchange of §2 with \(c=10r/3+1\).

In \(G_2\) after at most ten extra deletions, consecutive
ratios through degree \(r-1\) are at most \(3/5\):
\(\Lambda\ge4r-14\), and the ratio at \(j\) is at most
\(j/(\Lambda-2(j-1))\). Each deletion thus loses at most
\(1+3/5\) in these layers. If \(N\ge9r\), use the stronger
raw ratio \((r-1)/(N-3r-6)\le1/6\) in these same forests.
The actual initial loss satisfies \(D/V_0>1/80\) whenever
\(N\le9r\), by the upper extension count on \(G_2\)
followed by four deletions:
\(((r-1)/N)(5/8)^4\ge(49/450)(5/8)^4\).
For \(9r\le N<12r\) the loss is even more:
\(((r-1)/N)(6/7)^4>1/25\).

Let \(M\) be the true maximum, \(E=V-M\); it is nonnegative
by the unrestricted cap (from §5 and the legal exchanges),
and if zero the cap itself suffices. The exact actual
endpoint-star difference at the larger hub bounds \(E\)
by the sum of its two selected-hub strata. Each is a
subforest of \(G_2\) at one or two lower ranks, with
at least \(m/2\) genuine arm endpoints deleted. Deleting
those endpoints costs the factor \(\exp(-\rho m/2)\),
with \(\rho=(r-3)/(N+r-3)\) by exact sequential lower
occupancy. Advancing the lower rank layers in \(G_2\)
costs at most \(\lambda+\lambda^2\), where we can use
\(\lambda=1/2\) from its \(\Lambda\) or \(\lambda=1/6\)
if \(N\ge9r\). Thus
\[
 E/V_0 \le
 \begin{cases}
  (3/4)e^{-m/16}, & N\le6r,\\
  (3/4)e^{-m/22}, & 6r\le N\le9r,\\
  (7/36)e^{-m/28},& 9r\le N<12r.
 \end{cases}                                             \tag{2}
\]
Here \(\rho>1/8,1/11,1/14\) respectively, since \(r\ge50\).
Use \(c+1<50m/3+2\), \(4c+1<200m/3+5\), the decrease
of \(m e^{-m/d}\) for each displayed \(d\), and bounds
\(e^{300/16}>10^8\), \(e^{300/22}>750000\),
\(e^{300/28}>44000\) by finite Taylor sums. The
resulting rational test gives \((c+1)E<D\) in all cases;
it gives \((4c+1)E/V_0<1/100\) in the dense \(N\le6r\)
case and \(<9/100\) in either other case.
The singleton margin below also exceeds \(E\).

### Joint count: linear correction times actual hub-state rarity

Keep three consecutive live middle points; the two
prospective real ends then have distance at least three.
Let \(J\) be the actual joint inward-port count, \(P\) an
upper bound on the actual pair count at the two real ends.
For each exact hub state whose selected sides have \(b\)
arms, its contribution to the first-center layer is at most
\(2^{-s}e^{-\rho b}\) times that layer, for \(s\ge1\), where
\(\rho=(r-3)/(N+r-3)\). In fact compare to the 00 forest
(\(G_2\) for the first virtual port, or the nonfork forest
with the first actual real closed neighborhood deleted).
The selected-hub state's lower-degree tail loses \(b\)
actual arm endpoints. Each sequential deletion has
occupation at least \(\rho\); and the lower degree can be
advanced in the underlying 00 forest at cost at most
\(2^{-s}\) because its \(\Lambda\) is at least \(4r-5\).
For the real pair, the first point is in the actual active
interior strip, so its neighborhood never touched any
arm endpoints (nor did it remove the hub-adjacent bridge
endpoints). For the virtual first port use the exact
statewise identity for its size.

In each actual hub state, condition on the true first center
and, for the virtual pair, both predecessor bits. As in §3,
after evaluating the second representative's closed
neighborhood, its forbidden-neighbor factors can be
computed on \(H-z\). For the virtual pair use one true
neighbor: the genuine endpoint \(z\) has its next physical
path position available. Its closed halo is far from the
first port and both predecessor choices. For a real pair
at distance at least three, **both** true neighbors are
available and are endpoints after removal of \(z\).
The odds bound is
\[
   \frac{I_{k-1}(H-z)}{I_k(H-z)}
               \left(\frac{N}{N+k-1}\right)^j ,
\]
where \(j=1\) (virtual pair, \(k\ge r-5\)) or \(j=2\)
(real pair, \(k\ge r-3\)). In the latter case the two
neighbor absences are taken successively on genuine
path forests. The insertion ratio with \(\Lambda\) and
the removal counts of §3 bounds the denominator of its
first factor by \(2r-b-3\) (virtual case) or \(2r-b-2\)
(real case), whenever positive. In detail the
\(a_S+5+p\) count there here is \(b+5+p\), and the
real pair removes at most \(b+s+4\).

For any resulting bound of the form
\(p_b\le A/(A+L-b)\) for \(b<L\), extend it to
\(p_b\le A/(A+L)+b/(A+L)\) for all \(b\ge0\), using
the trivial bound one for \(b\ge L\).
This permits a base bound and a **single summed correction**
\((5/4)/(e\rho(A+L))\) for all states; \(5/4=1/2+1/2+1/4\)
and \(\max b e^{-\rho b}=1/(e\rho)\). Thus no arbitrary
cutoff on the selected-side arm count is needed.

- If \(N\le6r\), then \(\rho>1/8\).
  In the virtual case use \(A/r=75/86\) (from
  \(6r/(7r-6)\)), \(L/r=97/50\). In the real case
  use \(A/r=(150/173)^2\) (from \(6r/(7r-4)\)),
  \(L/r=49/25\). These rational constants use \(r\ge50\).
  The correction is at most \((15/4)/(A+L)\), since
  \(e>8/3\).
- If \(N\ge6r\), the raw insertion ratio gives \(A=r,L=3r\)
  for both cases: the denominator is at least \(N-3r-b\).
  Now \(\rho>1/14\), and the correction is at most
  \((105/16)/(4r)\).

The stated bounds give \(J/V<17/50\), \(P/M<31/100\)
in the dense case, and each is \(<283/1000\) in the
sparse case. These hold after summing exact predecessor
states, and use \(M\) which bounds the actual first real
star. Thus \(2J/V+P/M+(4c+1)E/V<1\), by (2):
the dense bound is \(99/100+1/100\) with strict
inequalities, and the sparse bound \(849/1000+9/100<1\).
With \(D>(c+1)E\), the same simultaneous whole-batch rule
keeps both occupied port marginals below their caps while
erasing down to three literal middle points.

## 5. True endgame with at most nine labels

The labels are the two actual leaves, the two real
predecessors, the two inward ports, and at most three true
middle points. In each fixed actual hub state changes of the
predecessor bits under inclusion lead to nested hidden
domains. On addition of \(x_1\), the old representative
\(x_2\) becomes blocked, and the new representative \(x_3\)
is deleted from the hidden domain whether it is chosen or
forbidden. If eta was chosen, it moves from \(x_2\) to
\(x_3\), also blocking \(x_4\) (incompatibility with an
old label makes the enlarged mask zero). If eta was absent,
the old hidden domain is simply restricted. The only possible
conflict of an old chosen \(x_2\) with an old literal was the
previously absent predecessor, so enlarging masks cannot
resurrect an impossible state at this end. Reflect at the
other end; all other label additions are ordinary deletions.
The selected cardinality rises and the genuine hidden layer
drops by one per added symbol.

Before fixing labels, each even arm's \(\alpha\) is unchanged
by the selected-hub first deletion; the bridge loses at
most one in \(\alpha\). For \(q_B\) selected bridge marks,
the at-most-seven bridge labels cost at most \(7+2q_B\)
locations. Each of the two marked leaf arms loses at most
one in \(\alpha\) by its real endpoint and possible neighbor
deletion. Thus the remaining forest has
\(B(H)=\sum\lceil|P_i|/2\rceil\ge
 A/2+\lceil n/2\rceil-10-2q_B\).
Using \(2r\le U+2+\lceil(n-2)/3\rceil\), \(A/2\ge U\)
and \(n\ge148\), this is at least \(2r-2q_B-1\).
Hence the standard path polynomial Boolean-cube decomposition
from ALL-RANK-FOUR-PORT-BRIDGE §4 gives nondecreasing layers
through \(r-q-s\) (the actual fill rank, \(q\ge q_B\)).
State weights decrease on nonempty masks, and weighted
Kleitman gives the unrestricted cap \(V\). Any intermediate
state could be finished by the same legally nondecreasing
local operations, so its physical weight is at most \(V\).
The balance has real centered and virtual centered cases
exactly as in the four-arm proof.

For noncentered endgame, choose the 00 copy of a virtual
singleton with its own predecessor absent. Comparing its
completion forest to \(G_2\) deletes at most ten real
locations: move the center one step in, forbid the opposite
predecessor and its port, two real leaves and up to three
middle positions. Thus singleton weight in 00 is at least
\((5/8)^{10}V_0\). Each proper superset is a nested forest at
least one rank lower, so its 00 weight is at most \(3/5\)
times the singleton. Other states are nonincreasing. The
loss exceeds \(E\) by (2), allowing the same singleton
transport debit separately for both virtual centers. This
proves \(w\le M\) in every final case and concludes the
large-arm theorem with arbitrary arm and bridge lengths.
