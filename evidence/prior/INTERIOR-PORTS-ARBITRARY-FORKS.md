# Interior virtual ports give an effective, unbounded-degree all-rank region

**Theorem.** Let \(T\) be a double-fork tree with \(m\) actual arms
in total, at least 150 arms on one side, and nonfork order \(N_0\).
At every legal rank \(r\ge100m\) the true Holroyd–Talbot bound holds.
In particular \(N_0\ge20000m\) suffices for **all** its legal ranks:
\(r<100m\) is then in the already proved finite sparse range
\(r\le N_0/200\). The fork degrees in this result are genuinely
unbounded. This is a new explicit bridge-dominated region, not
a solution for arbitrary size-to-arm geometry or arbitrary smaller
degrees. Use the existing exact odd-arm, one-edge-arm, short-bridge,
and arm-longer-than-bridge results for those cases.

The main change is to move **both** virtualizations one real position
inward, retaining the actual exterior endpoints. The physical initial
deficit then comes from two **hub-free** orientations and does not
lose first positions along every arm of a high-degree fork.

## 1. Initial ports with retained true predecessors

Keep \(L,R,x_1,x_n\) genuine throughout. On the left declare
\[
  \eta=x_2\ \text{if }x_1\text{ is absent},\qquad
  \eta=x_3\ \text{if }x_1\text{ is present}.
\]
Do the reflected operation on the right, with predecessor \(x_n\).
Apply the usual stable physical \(x_3\to x_2\) shift when
\(x_1\) is absent and then project to \(\eta\). The elementary
opposite-lift intersection argument for the old hub-dependent
alias applies equally with \(x_1\) as the predecessor (cf.
TWO-REAL-MARKER-QUOTA-THROUGH-MIDDLE-GAP and
WITNESS-PRESERVING-LONG-ARM-ENDGAME). Existing labels elsewhere
are unchanged. Prefix path recurrence in each actual hub state
gives the same marginal \(V\) as the old four-port virtual star:
when \(x_1\) exists, partition its first three path positions by
\(x_1\) absent with \(x_2\) chosen, or \(x_1\) chosen with \(x_3\)
chosen, obtaining \(xP_{L-3}+x^2P_{L-4}=xP_{L-2}\)
on a path of length \(L\). If its hub is selected, \(x_1\) is
unavailable and the new port is exactly first endpoint \(x_2\).
The right calculation is identical.

In the 00 state take the two true orientation pools
\(\{x_2,x_4\}\) and \(\{x_1,x_3\}\), with common tails
avoiding \(x_1,\ldots,x_5\). Both require the new left
virtual flag. The first cannot be created by the physical
shift (\(x_3,x_4\) are adjacent); the second is in the
unshiftable predecessor-present sector. Their common tail
families cross before virtualization. For the right port
formation, also forbid the **already declared opposite
real predecessor** \(x_1\) in both cohorts: its left virtual
representative is then the same actual point in both.
Matching disjointly in the common real path forest proves
that at least
\[
              D=I_{r-2}(G_6),\qquad
              G_j=(\text{all full arms})\sqcup P_{n-j},
\]
virtual-positive objects are missing at each port before
saturation. The matching rank is valid: all arms are even,
\(G_6\) has independence number
\(A/2+\lceil n/2\rceil-3=\alpha(T)-4\ge2r-4\).
That \(\alpha(T)=A/2+\lceil n/2\rceil+1\) follows by
selecting both actual forks and trimming one vertex from
each even arm; other hub states cannot exceed it.
The other port's formation preserves the already existing
marginal, except for counted actual saturation additions.

## 2. Two quantitative comparisons

Put \(t=r/N_0\). By \(N_0\ge6r-m-2\) and \(r\ge100m\),
\(t\le21/125\), and \(r\ge15200\). The nohub part \(V_0\)
of \(V\) is \(I_{r-1}(G_2)\). The other three hub
states trim endpoints, while their ranks fall by one
or two. Raw extension gives \(V\le(1+\lambda)^2V_0\)
with \(\lambda\le t/(1-3t)<.34\).
Also \(I_{r-2}(G_2)\ge(r-1)V_0/(N_0-2)\ge.99tV_0\)
by the upper extension count. Deleting four more actual
path endpoints to form \(G_6\) loses at most \(26/100\)
of each successive fixed layer. One elementary proof
removes an occupied position and inserts a different
real point into the unoccupied layer; in these
path forests the case of at most six prior deletions
gives occupation probability at most
\((r-1)/(N_0-2r-4)<.26\), even without using its
endpoint structure. Therefore
\[
          D/V\ge .99t(.74)^4/(1.34)^2>t/7.         \tag{1}
\]

The true virtual excess satisfies \(E/V<t/22\).
For \(t\le1/26\), the actual marked-leaf gap formula
embeds the deficit into the old virtual-star event
with near hub absent, actual \(x_1,x_3\), the
marked leaf, and at least one of its other arm firsts
selected (as in BALANCED-BATCHES-SUBQUARTIC-DOUBLE-FORKS).
To compare coefficients, split \(A_0-C_0\) by the
first selected other-arm first. Then at most \(m+8\)
more positions are removed from the fixed hub state's
available forest, and \(N_0\ge6r-m-2,\ r\ge100m\)
give raw nondecrease through the needed residual rank.
Ignoring the at-least-one event afterward and applying
the ordinary conditional replacement inequality twice
gives \(E/V\le(t/(1-2.01t))^2<t/22\).
Here the actual fork-state loss beyond three per hub
is at most \(m-4\le r/100\). The small endpoint case
\(n=\ell\) uses the \(C_{\rm far}\) coefficient as before.

If \(t\ge1/26\), use instead the existing physical
endpoint deficit on the side with at least 150 arms:
\(E\) is no larger than the virtual-star contribution
actually selecting that fork. Its two possible states
have nohub layer bounds \(\lambda V_0\) and
\(\lambda^2V_0\) before deleting the at least 150
physical arm-first endpoints. Sequential fixed-layer
endpoint occupancy is at least
\((r-3)/(N_0+r-3)\ge .85t\). Hence
\(E/V\le(\lambda+\lambda^2)(1-.85t)^{150}
       < 3t(503/520)^{150}<t/22\).
These are rational inequalities, not a limiting
argument. In particular with \(c=99/49\) one has
\(D>(1+c)E\).

## 3. Balanced actual sweeps with both predecessors locked

The active strip is \(x_4,\ldots,x_{n-3}\). Shifts from
the leftmost remaining point to eta, or from the rightmost
remaining point to theta, use the standard within-hidden-
prefix shift with the two actual predecessor choices fixed.
They preserve the opposite flag. For a bad-component
exchange hold the real hub state fixed and **do not add
either predecessor if it is absent**. Existing selected
predecessors are retained. The candidate representatives
of all current virtual flags therefore remain physically
fixed, even when the bad neighbor had different
predecessor bits. Removing the active middle point and
inserting one real vertex costs at most \(r+2\)
forbidden choices (the old point, bad neighbor's
other labels, and the two locked absent predecessors).
With \(B=\sum(d_i-3)=m-4\) the raw degree is at least
\(N_0-4r+1-B\ge2r-2m+3\), with at most \(r\)
ordinary inverses. Thus take ratio \(\gamma=99/50\)
and net growth charge \(c=\gamma/(\gamma-1)=99/49\).

For either the two-port joint or any pair of distinct true
middle points, condition on the exact hub and predecessor
choices and on the first flag. Remove the second physical
flag and add another actual allowed point keeping the
predecessors fixed. At most three further exclusions are
needed (the second point itself and up to two absent
predecessors), so its occupation probability is at most
\(r/(N_0-2r-B)\le.26\). This gives \(J\le .26V\) and
\(P\le .26 M\) after summing the states. With (1)–(2),
\[
             2J/V+P/M+(4c+1)E/V
                 \le .78+(4c+1)(21/125)/22<1 .
\]
Thus the same whole-batch comparison used for degree three
applies while at least two middle points remain, with
\(T(w)=M-c(V-w)\) and actual capped marginals. The
initial shift of the second port preserves the first
flag, so its physical deficit is charged separately.
Any intermediate state can still be swept to the actual
six-label board; the terminal calculation below applies
also with zero middle points and gives its upper cap \(V\).
This supplies the \(w\le V\) comparison in the invariant.
The proof of strict progress/integer boundedness is the
same as in the four-arm proof.

## 4. At most seven symbols, including both real predecessors

Here are details needed because expanding a mask can change
a physical representative. At a fixed real hub state,
adding predecessor \(x_1\) if eta absent deletes the new
representative \(x_3\) and leaves its old \(x_2\) blocked.
If eta was present, selection moves \(x_2\to x_3\) while
adding \(x_1\): \(x_2\) is now blocked, \(x_3\) was already
blocked before and is now selected, and \(x_4\) is further
blocked. Every old excluded physical position remains
unavailable. The case \(u\) selected becomes infeasible.
Infeasibility does not become feasible: the only earlier
literal neighbor of \(x_2\) would be \(x_1\), which was
absent, and \(x_3\) is never literal on this terminal
board. Reflect for the other end. Thus statewise nesting
holds; impossible masks remain zero on supersets.

With \(q\ge1\) marks selected, the hidden forest has order
at least \(N_0-7-2q-3s-B\). This gives raw growth through
rank \(r-q-s\) (use \(N_0\ge6r-m-2,\ r\ge100m\)).
So exact weights are decreasing on nonempty masks; with
zero real middle points weighted Kleitman already bounds
the unrestricted terminal family by \(V\).

For a virtual singleton, choose 00 and its predecessor
absent. The representative is \(x_2\) (or \(x_{n-1}\)).
To omit every other flag, its residual forest starts with
the nohub single-port path product, deleting at most six
actual locations total from \(G_2\): one for moving the
center one position inward, two opposite port labels,
one possible middle label, and two marked leaves. The
same simple uniform insertion ratio as in §2 bounds the
probability of any such location by \(.26\) after prior
deletions, even if it is an interior point. Thus singleton
weight is at least \((.74)^6V_0\ge(.74)^6V/(1.34)^2\).
Each pair's corresponding nested subset, one rank lower,
has weight at most
\((r-1)/(N_0-3r-3-B)<.35\) times the singleton.
The resulting strict singleton savings exceed \(E<tV/22\).
Apply weighted Kleitman transport with virtual singleton
savings, as in the other balanced proofs. If the family
is centered at a real label it is bounded by the true
maximum, and if at a virtual label use its occupied cap.
Otherwise two virtual singleton deficits in the star-mixture
transport pay \(E\) separately. This establishes the
assertion for arbitrary original families in the stated
unbounded-degree region.

## 5. Sharper explicit strip: five times the arm count

The same argument also gives every legal rank \(r\ge5m\)
when the larger fork has at least **160** arms. Thus
\(\boxed{N_0\ge1000m}\) suffices for **all** legal ranks under
this arm-count condition, using the same \(r\le N_0/200\)
sparse theorem for \(r<5m\). The preceding 150-arm theorem
remains valid at its stated parameters.

Here are all changes of constants; the physical labels,
matchings and whole-batch rule are unchanged.
Now \(r\ge810\), \(t=r/N_0\le.173\), \(B\le r/5\). The
raw one-insertion ratio is \(\gamma\ge8/5\), so take
\(c=8/3\). We have \(\lambda<.36\); the deletion upper
probability on any of the true nohub boards with at
most six extra positions deleted is \(<.27\), using
\(t/(1-2.004t)\). Thus
\[
   D/V\ge .99\,t(.73)^4/(1.36)^2>3t/20.
\]
If \(t\le1/30\) the gap event bound gives
\(E/V\le(t/(1-2.2t))^2<t/25\). Otherwise use
the actual high-hub occupancy deficit, with
\((r-3)/(N_0+r-3)\ge .84t\) and
\(\lambda+\lambda^2<3t\). This gives
\(E/V\le3t(.972)^{160}<t/25\).
Consequently \(D>(c+1)E\).
The conditioned two-port/true-pair upper ratio is
\(t/(1-2.2t)<.28\); hence
\(2J/V+P/M+(4c+1)E/V\le3(.28)+(35/3)(.173)/25<1\).
The terminal singleton lower ratio is now
\((.73)^6/(1.36)^2\), and the pair-to-singleton
bound is below .4 by the raw denominator
\(N_0-3r-3-B\). Thus the strict singleton
reserve still exceeds \(E\). All depth-from-rank
growth premises used in the gap event and terminal
weight arguments remain valid since
\(N_0\ge6r-m-2,\ m\le r/5\) and \(r\ge810\).
