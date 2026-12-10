# The full Holroyd–Talbot interval for two degree-three forks

**Theorem.** A finite tree whose only degree-at-least-three vertices
both have degree three satisfies the non-strict Holroyd–Talbot
conclusion at **every** \(1\le r\le\lfloor\mu(T)/2\rfloor\).
The current proof for the residual shapes is uniform across all
ranks \(r\ge4\), including the critical rank, with no restriction
on covering number, arm lengths, bridge length, or tree order
besides earlier already solved shape/rank cases. This is not a
claim for arbitrary fork degrees, strict uniqueness, or a Lean
formalization. The small-rank and short-bridge results referenced
below use their previously audited finite reductions.

## 1. Scope and original actual sizes

Use the elementary \(r\le3\), one-edge-arm, short-bridge
(\(n\le8\)), odd-arm, and arm-longer-than-bridge results recorded in
STATUS.md / CHECKPOINT.md / FINITE-LONG-ARM-PARITY-AND-RANK-REGION.
It suffices to take four even arms of length between 2 and \(n\),
\(n\ge9\) internal bridge points, and legal \(r\ge4\). Write
\(N_0=|V(T)|-2\). The domination calculation in
LITERAL-COVER-DOUBLE-EXPANSION gives \(N_0\ge6r-6\).
Let \(M=\max_z |I_r(T;z)|\) be the true maximum, \(V\) the exact
common four-port virtual star, \(E=(V-M)_+\). If \(E=0\) the
original four-port bound suffices.

Keep the preferred real leaves \(L,R\), choosing a longest even arm
on its side. Perform the standard true arm reduction, which leaves
all bridge labels real. Declare both exterior virtual ports *before*
the middle sweep, in either fixed order. They are
\(\eta=x_1\) if \(u\) is omitted, \(x_2\) otherwise, and
\(\theta=x_n\) if \(v\) is omitted, \(x_{n-1}\) otherwise.
Use the physical within-unselected-hub endpoint shifts of
ALL-RANK-FOUR-PORT-BRIDGE. The standard opposite-lift trace
argument permits both formations: the right formation preserves
whatever labels already exist on the left. We do not assume the
two shifts commute. Keep actual completions (of the original graph
at original rank) underlying every accepted trace. Formation,
merging, and shifts may saturate the new trace classes, but every
added actual object is counted as a gain. At the start of each
middle step the current trace support is saturated.

## 2. Three quantitative facts

These factorizations are included to isolate every capacity
and numerical inequality used by the new algorithm.

### 2.1 Fixed-position conditional probabilities

Condition on an exact actual pair of fork choices and on \(q\)
selected nonfork points. Within this sector bound the fraction
also choosing one extra physical point \(z\); \(z\) may represent
a port because its state has been fixed. Remove \(z\), add any
eligible nonfork point except \(z\) itself, leaving the other
prescribed points fixed. There are at least
\[
  L_0=N_0-3r+2\ge3r-4
\]
choices, by the nonfork order at least \(N_0-3s\) and the
\(r-s-1\) held nonfork points when \(s\) hubs are selected.
At most \(r-q\) inverses arrive at any target: the newly
added nonfork point determines the source and is not one
of the prescribed points. This compares the z-present pool
with the separate z-absent pool, so the upper conditional
fraction is
\[
      p_q=(r-q)/(L_0+r-q).
\]
The bound holds in each state and after summing states. A
nonexistent or forbidden choice simply has fraction zero.

In particular the union-of-states exact joint virtual marginal
\(J=|I_r(T;\eta,\theta)|\) is at most \(p_1 V\), with
\(p_1\le(r-1)/(4r-5)\). The two-real-point star at any distinct nonfork
vertices \(y,z\) is at most \(p_1|I_r(T;y)|\le p_1M\).
These facts refer to the ambient actual family, not to an
independence approximation or a bound on a small exact trace.

### 2.2 The true/virtual excess is small even for two-edge arms

In the unresolved arm case the even-arm parity formula gives
\[
  E\le [x^{r-\ell-2}]
         P_{\ell_0-2}(x) F_R(n-\ell-2;x),
\]
where \(\ell\) is the marked longest arm on the active side,
\(\ell_0\) is its other arm, and \(F_R\) is the actual far
fork transfer factor. Reflect if the longest marked arm is
on the other side. If \(n\le\ell+1\), the bound
\(\mu\le (5\ell+11)/3\) and the endpoint parity formula give
\(r\le\ell+1\) and \(E=0\); thus assume \(n\ge\ell+2\).

Inside the eta-star with \(u\) omitted, require the real
\(x_1,x_3\), the marked left leaf, and the first vertex of the
other left arm. These four physical selections are independent.
The exact residual polynomial is
\(P_{\ell-2}P_{\ell_0-2}F_R(n-4)\).
The gap polynomial's residual forest embeds in it in
each true far-fork state. The latter residues have
order at least \(N_0-8-3s\ge4(r-4-s)-3\) for \(s=0,1\)
far forks selected. Hence their coefficients increase
through the necessary degree, by simple one-point extensions.
The degree \(r-\ell-2\) may therefore be increased to
\(r-4\), and the gap is bounded by the count of this
four-fixed-point subfamily. Starting with \(x_1=\eta\),
three additional true selections have relative weight
at most \(p_1p_2p_3\) in the \(u=0\) sector, and that
sector weighs at most \(V\). Direct arithmetic gives
\[
         E\le p_1p_2p_3V\le V/64.
\]
Indeed \(L_0\ge3r-4\) gives \(p_1p_2\le1/16\) and
\(p_3\le1/4\). Neither bound uses assumed sparsity of
the intersecting family.

### 2.3 Each initial port pays its full gain reserve

At the left formation consider two disjoint pools:
require \(x_1,x_3\) with both forks omitted, or \(u,x_2\)
with \(v\) omitted. Allow remaining rank \(r-2\) points
in the same true path forest, obtained from the nonfork
forest by removing \(x_1,x_2,x_3,x_4\) and the two left
arm first positions. There are at least \(N_0-6\)
remaining vertices and independence number at least
\(2(r-2)\). The occupied tails of the two types cross in
actual sets before formation: their fixed selections do
not overlap, or hit the other's tails; actual trace
intersection implies actual intersection. On this path
forest a same-rank disjoint permutation exists by the
leaf-compression/Hall bound, with the independence-number
allowance (ALPHA-PAIRING-PATHS-WITH-TWIGS).
Therefore at least the full one-layer count is missing
among the two pools. None of those missing objects can
be generated by the physical formation shift: \(x_2\)
is incompatible with \(x_3\) in the first pool, and
\(u\) is selected in the second. Both pools belong to
the new virtual star. For the other end use the reflected
argument; its two pools both keep the opposite hub
omitted, so any existing other virtual flag represents
the same physical point in both pools, and cannot fake an
intersection of physically disjoint tails.

Path-minimality in any forest (leaf-deletion/Pascal
recurrence) gives a deficit \(D_{\rm port}\) at least
\[
   \binom{N_0-r-3}{r-2} > (c+1) E,\qquad c=\frac{2r-3}{r-3}.
\]
For the last inequality, put \(H=N_0-r+3,k=r-2\). Relative
to \(\binom Hk\) the displayed deficit loses six factors,
each at least \(3/4\), while the exact parity gap is at most
\(\binom{H-\ell}{k-\ell}\le5^{-\ell}\binom Hk\), as in
LAST-SHIFT-REAL-ORIENTATION-DEFICIT. This holds since
\(N_0\ge6r-6\). For \(r\ge6\), \(c+1\le4\) and \((3/4)^6>4/25\).
For \(4\le r\le5\) use the same gap ratio with
\(k/H\le3/22<1/6\) and \(c+1\le6\), so the ratio needed
is at most \(6/36<(3/4)^6\).
The deficit applies before saturation. Forming the opposite
port by the actual shift preserves this first marginal;
only saturation can increase it, and that costs actual gain.

## 3. A safe end always exists: compare the two *whole* batches

Suppose an original family of size \(f>M\) exists. After
the arm reduction, both formations, and every intermediate
step, its actual trace completion count \(w\) satisfies
\(f\le w\le V\). The second inequality holds because from
any intermediate state one could finish the remaining strip
in any unilateral direction, using the ordinary legal
trace proof, and the final four-port bound is \(V\)
when \(E>0\). Saturation is always permitted. Put
\[
    m=V-w<E,\qquad T(w)=M-cm,
\]
and maintain the invariant that each of the two exact
currently occupied port marginals \(a,b\) is at most \(T(w)\).
The initial invariant follows from §2.3: if a port
formation was followed by additions of total at most \(g\),
its occupied marginal is at most \(V-D_{\rm port}+g\).
The gain after either formation satisfies \(m+g<E\)
(because the count before those additions was at least \(f\)).
Thus \(D_{\rm port}>(c+1)E\) suffices for both inequalities
\(V-D_{\rm port}+g\le M-cm\).

While at least two true middle labels remain, let \(y\)
be the smallest-index remaining and \(z\ne y\) the largest.
Consider independently the *entire* usual simultaneous
eligible trace shift \(y\to\eta\), and the reflected
simultaneous shift \(z\to\theta\), on the same present
state. Only a source lacking the target port whose
replacement trace is absent is moved. In a fixed physical
hub state its exact independent completions inject into
the replacement trace by the usual already-hidden-prefix
sliding. Moving all eligible traces of one direction is
the ordinary intersecting-trace shift; do not move a
single member of a component while leaving its y-only
neighbors. Test each full shift **before saturation**.
It preserves the count \(w\), preserves the opposite
port marginal, and increases the receiving marginal
exactly by the weight of the full moved cohort.

If both shifts were unsafe, i.e. each would bring its
receiving marginal above \(T=T(w)\), after either shift
the sum of marginals is at most \(w+J\) (each is a
count in the same actual \(w\) objects and the double
count is at most the ambient two-port count). Thus before
shifting,
\(a\le w+J-T\) from the right prospect, and
\(b\le w+J-T\) from the left prospect. Each moved
cohort would have weight greater than \(2T-w-J\).
Their intersection in the **one same physical old
family** would therefore have size greater than
\[
       4T-3w-2J=V-4E-(4c-3)m
                       \ge V-(4c+1)E-2J > p_1 V.
\]
To see the last strict inequality without a small-rank case
split, raise the \(p_q\)'s to their allowed upper values
\((r-q)/(4r-q-4)\). This gives
\[
  1-3p_1-(4c+1)p_1p_2p_3
 \;\ge\;
 \frac{r-2}{4r-5}
 \left[1-\frac{(9r-15)(r-1)}{(4r-6)(4r-7)}\right]>0.
\]
The remaining numerator difference is \(7(r-2)^2-1\).
Use \(E\le p_1p_2p_3 V\) and \(J\le p_1V\).
But every object in both cohorts contains the two
distinct actual vertices \(y,z\); their actual joint
count is at most \(p_1M\le p_1V\) by §2.1.
This is the contradiction. At least one entire batch
is safe. **There is no bound on a single batch
postulated from bounds on its individual traces.**

## 4. Safe progress and the gain ledger

Choose a safe end. If its eligible batch is nonempty,
execute it simultaneously and then saturate. The neutral
step kept the invariant. A saturation gain \(\Delta\)
adds at most \(\Delta\) to either marginal, while
\(T(w+\Delta)=T(w)+c\Delta\), so it too keeps the
invariant. If a direction has empty eligible batch,
it is automatically safe, and stable with respect
to that direction. Its y-only contact graph is then
bipartite by presence of the target port: two
port-absent y-only neighbors would have each other's
contradictory replacement trace present, and two
port-present traces already meet at that port.
If such a graph has a bad component, exchange a
heavier side with outputs as in
LAST-SHIFT-REAL-ORIENTATION-DEFICIT §1, here with
both fork states held fixed. This works unchanged
when both outer virtual ports are present: their
actual representatives are fixed in the target state,
and excluding a bad neighbor's other labels plus
\(y\) costs at most \(r\) distinct nonfork exclusions.
At least \(2r-3\) actual choices and at most \(r\)
inverses give output ratio \(\gamma=(2r-3)/r>1\).
A heavier side of weight \(W\) creates \(K\ge\gamma W\)
distinct missing outputs while removing at most \(W\)
objects. The operation's net gain \(\Delta\) therefore
satisfies \(K\le c\Delta\), and its increase to
either marginal is at most \(K\). This preserves the
invariant, including subsequent saturation. If the
stable direction has no bad overlap, just erase its
true middle label; reaggregation only adds objects
through exact saturation, and the same gain accounting
applies.

Repeat, choosing an end afresh after every batch or
exchange. There is no assumption that one chosen
direction remains safe indefinitely. Every positive
gain increases an integer bounded by \(V\).
Between gains, a nonempty neutral shift strictly
reduces the number of selections of current true
middle labels across the physical family (by the
number moved), and erasing a label reduces the number
of labels. This guarantees termination. Stop when one
middle true label remains; we never compare two
batches at the same actual \(y\).

## 5. Endgame with at most one protected real middle point

The terminal labels are the two virtual ports, the
two predetermined actual leaves, and at most one
additional **real** bridge point. A real common
center already bounds \(w\) by \(M\). A virtual
common center would make its marginal equal \(w>M\),
contrary to the invariant.

For completeness the genuine completion weights on
this at-most-five-label board are decreasing under
nonempty inclusion. In a fixed state \(S\) of
\(s\) hubs, a mask of size \(q\ge1\) leaves a
path forest of order at least \(N_0-5-2q-3s\);
its fill rank \(k=r-q-s\) satisfies the raw growth
condition \(|H|\ge4k-3\) if \(k\ge1\).
Adding a flag only trims a nested true forest and
lowers degree (an impossible exact mask stays
impossible under addition). The declared physical
representative for a virtual flag is fixed in
\(S\); it does not switch on addition of the real
middle label. Set the unused empty weight high.

Every virtual singleton has a uniform strict
singleton-to-pair difference sufficient to pay \(E\).
Fixing its chosen port, successively omit the at
most four other retained labels. In any fixed
state the adjustment to §2.1 is at most three
extra prohibitions on the last insertion, because
the previous omitted flags must stay omitted.
The probability of selecting the new mark before
omitting it is therefore at most
\[
     (r-1)/(N_0-3r-1+(r-1))
           \le (r-1)/(4r-8)\le 3/8.
\]
The resulting singleton weight is at least
\((5/8)^4 V\) after summing states. For a pair
extending it, its fixed-state polynomial is
a subforest of the singleton's forest, with
rank \(k-1\) rather than \(k=r-1-s\).
The raw growth bound in the singleton's own
forest (order at least \(N_0-7-3s\)) gives
\[
   W(\{p,z\})\le\frac{r-1}{N_0-3r-1}W(\{p\})
               \le\frac35 W(\{p\}) .
\]
If one universe/rank is empty it contributes zero
in the comparison; the inequality is not a
division by an unavailable layer. Thus the loss
from a singleton to any proper superset is at
least \((2/5)(5/8)^4 V>E\), by §2.2.

Now apply weighted Kleitman in its transport form
([Chang–Liu–Liu, Prop. 5.3](https://arxiv.org/html/2609.19123v1);
see WEIGHTED-TRACE-TRANSPORT-LITERATURE). A maximal
intersecting Boolean extension of the terminal
support cannot include a virtual singleton, since
that would give the support a common virtual
label. The singleton capacity at a virtual
coordinate is either unused or supplied only by
a proper superset, so saves the required \(E\)
per unit of this capacity. Subtract this separately
from each virtual star term in the convex combination.
All real-coordinate terms were bounded by the true
maximum before this adjustment. Thus \(w\le M\),
contrary to \(w\ge f>M\), completing the proof.

The essential new point is the two **distinct
physical** sweep ends in §3. Comparing two batches
from the same last literal point would not give
the true joint-star upper bound, which is why the
proof deliberately keeps one real center at the
terminal board. No statement about arbitrary
higher degrees follows by replacing the degree-three
order estimates without proof.
