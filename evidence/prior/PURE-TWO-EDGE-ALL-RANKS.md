# The remaining all-two-edge-arm case, for the entire legal rank range

Let \(T\) have exactly two vertices of degree at least three,
and suppose all edges outside their connecting bridge occur
in arms of two edges each. Then every intersecting family of
independent \(r\)-sets has size at most the largest **actual**
vertex star, simultaneously for
\(1\le r\le\lfloor\mu(T)/2\rfloor\). No regularity of the two
degrees or location of the largest actual star is asserted.
This is a computer-assisted mathematical proof. It does not
assert Lean verification, strict EKR, or priority.

## 1. Common proof and reduction

Write \(a,b\ge2\) for the arm counts, \(m=a+b\), \(n\) for the
internal bridge order and \(N=2m+n\). Here
\(\mu(T)=m+\lceil n/3\rceil\): without choosing either hub,
one point per arm independently dominates the arms and the
hubs, and a minimum independent dominating set of the bridge
has size \(\lceil n/3\rceil\); each chosen hub costs one and
reduces the remaining bridge domination cost by at most one.
The old degree/shape/short-rank results, the literal-trace
bound through \(\lceil2m/3\rceil\), sparse case
\(2N\ge13r\), and uniform \(r\ge7m\) theorem reduce the task
to the following inclusive profiles:
\[
 4\le m\le60,\quad 2\le a\le b,\quad
 r_*\le n+2,\quad
 L=\max\{7,\lceil2m/3\rceil+1,\lfloor2N/13\rfloor+1\}
 \le r\le H=\min\{r_*,7m-1\}.
\]
The remaining profiles all have \(n\ge13\), by the same
integer inequalities for \(9\le n\le12\); \(n\le8\) was
already solved. Also \(n<43.5m\), giving the explicit
coefficient scan's larger \(46m\) upper limit with margin.

Use the true arm erasure, preserving a literal marked leaf
per side, then form the two inward ports with actual outer
predecessors, sweeping until exactly one real middle point
remains. Their whole-batch comparison is
BALANCED-BATCHES-DUAL-UNION-CHARGE. Unilateral moves using
the same replacement rule also give an **unrestricted**
virtual cap \(V\) at any stage, by completing to the same
terminal board and using weighted Kleitman. For \(n\ge13\)
the exact terminal Boolean independence surplus is enough
for nonincreasing weights; see §4 of
INWARD-MARKED-ARM-POLYNOMIAL-REINSERTION and §4 here.
There is no assumed centeredness of a family. Both terminal
singletons are debited only if no common port is occupied by
the whole family. A real common center is bounded by the
original true maximum \(M\).

## 2. A whole rank band's bridge-to-arm Hall bundle

For an actual bad contact at a current point \(y\),
select a completion of the bad neighbor. The contact is
only \(y\) on the current retained trace. Fix the two
literal marked leaf bits \(l,t\), and let \(S\) be the actual
subset of chosen hubs, of size \(s\). A source chooses
\(j\ge1\) **actual** bridge vertices including \(y\), even
if some of these are currently hidden. Let
\(k=r-l-t-s-j\), and write \(W(S,k)\) for its genuine hidden
arm completion count. The polynomial for this count is
\((1+2x)^p(1+x)^q\) with
\[
 p=m-2-(a-1)\mathbf 1_{u\in S}-(b-1)\mathbf 1_{v\in S},\qquad
 q=m-2-p+(1-l)\mathbf 1_{u\notin S}
               +(1-t)\mathbf 1_{v\notin S}.
\]
In particular these weights depend on **arm rank** \(k\)
and not on \(r\).

There are three physical streams after dropping \(y\).

1. **Bridge**: keep both original hub and arm selections,
   and insert an allowed actual bridge point. The raw
   order lower bound and the bound exploiting physically
   independent bad labels respectively give
   \[
    \beta=\max\{0,n-s-3(j-1)-r,\lceil(n-s-4(j-1)-5)/2\rceil\}.
   \]
   The first removes at most \(s\) blocked ends, \(3(j-1)\)
   neighbors of still chosen points, and \(r\) distinct
   forbidden insertions. For the second, the free bridge
   has at least \(n-s-3(j-1)\) points and at most \(j\)
   components. Disjoint pairs of consecutive vertices in
   each free component contain at most one of the true
   independent bad bridge selections. Only two extra
   exclusions can arise from changing port representatives.
   This yields the asserted bound. Use the genuine
   predecessor legality of INWARD-PORT-PREDECESSOR-
   REFUND-ALL-EVEN, never substitute a fake bridge label.
2. **Private**: if \(j=1\), both actual neighbors of \(y\)
   are available; if \(j=2\), at least one is available.
   A neighbor is blocked only by its actual second neighbor
   or by the single possible virtual mismatch next to one
   bridge end. This mismatch requires that the source
   currently choose its actual outer predecessor, using a
   second bridge position. With \(j=2\) that point cannot
   at the same time block the opposite neighbor. Each
   chosen private target has a unique insertion inverse
   among all bridge arcs and is inaccessible to the arm
   stream (a source containing \(y\) has neither of its
   actual neighbors). It can receive unit mass privately.
3. **Arm**: keep the actual bridge set \(B-\{y\}\), drop any
   subset of the chosen hubs, and distribute the source's
   prescribed arm-stream mass *uniformly* across all genuine
   hidden-arm completions in the target state \(S'\subseteq S\).
   The target hidden-arm degree is \(k+1+s-s'\).
   All literal leaf bits and old retained bridge flags
   besides \(y\) are unchanged; dropping a hub only opens
   an endpoint and does not change the actual predecessor
   bit. An empty target bucket takes no such arc.
   The new trace has no remaining common flag with the
   chosen bad neighbor; it was absent in the old support,
   so all these slots were missing.

For a fixed state \(S\) and arm rank \(k\) over an integer
rank band \([L,H]\), take the largest possible bridge
rank
\[
 j_+=\min\{H-s-l-t-k,\lceil(n-s)/2\rceil\}.
\]
Include every bucket whose permitted bridge-rank interval
is nonempty, and a source whenever it includes a positive
bridge rank. Use \(r=H,j=j_+\) in \(\beta\) and use only
\(\pi=(3-j_+)_+\) private arcs; then \((\beta-\pi)_+\)
ordinary bridge arcs are guaranteed for every eligible
rank in the band. Even if a particular source has more
private choices, assign unit capacity to only \(\pi\).
The inverse bound on an ordinary bridge arc is \(j_+\):
a target determines its old arm selection and potential
inverse by choosing one of its actual \(j\) bridge
vertices to erase. An arm stream into a fixed actual target
bridge set determines at most one original bridge set
(restore \(y\)) for each original state \(S\); its
per-completion load is at most the stream weight times
\(W(S,k)/W(S',k+1+s-s')\). Different marked-leaf masks
never contend. If a target is reached by a designated
private arc, its unique bridge inverse excludes all
ordinary arcs and its neighbor of \(y\) excludes arm arcs.

Thus nonnegative rational rates \(x\) on ordinary arcs and
\(y_{S,S'}\) on arm streams need only satisfy the finite
integer inequalities
\[
\pi+(\beta-\pi)_+x+\sum_{S'}y_{S,S'}\ge\gamma,\quad
j_+ x W_{\rm target}+\sum y_{S,S'}W_{\rm source}
   \le W_{\rm target}.
\]
All rates in the actual witness divide \(10^6\).
The second sum is over possible original hub states
at the corresponding arm rank, not over graph objects.
The actual capacity proof stays valid if some eligible
heavier-side sources were missing: ignoring them can
only decrease target load. Fractional Hall, then integral
matching on actual slots, gives the required \(\gamma\)
expansion in the chosen stable bad component. The
argument is one simultaneous family proof over the whole
rank band.

## 3. Exact mass expressions and the single pair envelope

Let \(A=1+2x,\ C=1+x,\ P_d=I(P_d;x)\) for a \(d\)-vertex
path, and \(W_0=A^m,\ W_u=C^aA^b,\ W_v=A^aC^b,\ W_{uv}=C^m\).
For \(s=|S|\) sum the \(W_S\) bridge factors over states.
The common virtual size \(V\) and both-port \(J\) have
terms \([x^{r-1-s}]W_SP_{n-2-s}\) and
\([x^{r-2-s}]W_SP_{n-4-s}\). These follow by summing
the two actual predecessor modes (INWARD-LITERAL-
ENDPOINT-OMISSIONS). The excess \((V-M)_+\) is bounded
by the least of the two true endpoint gaps and the
two true leaf gaps. Endpoint gaps are simply the
corresponding selected-near-hub terms of \(V\). The
left-leaf gap is
\[
 [x^{r-3}](A^{a-1}-C^{a-1})(A^bP_{n-4}+xC^bP_{n-5})
\]
and the right one is reflected. The difference factor
has nonnegative explicit coefficients
\(\binom{a-1}{k}(2^k-1)\).
Use the three distinct true matching pools of
PURE-TWO-THIRD-ACTUAL-INITIAL-POOL for \(D\).

For a common moved cohort both genuine proposed sweep
points are occupied but neither virtual port is present.
Adjacent points give zero. After their neighborhoods
and both outer virtual endpoint absences, the residual
bridge in a fixed hub state consists of:
- at distance two, two path pieces totaling \(n-7-s\);
- at distance at least three, up to three path pieces
  totaling \(n-8-s\).
For two lengths \(g,h\) with total \(d\ge1\),
\(P_gP_h\preceq P_1P_{d-1}\) coefficientwise. For
\(g,h\ge2\), cutting the joining edge incurs the
excess \(x^2P_{g-2}P_{h-2}\), bounded by \(x^2P_{d-3}\)
using a one-point spacer, and that is the excess
of \(P_1P_{d-1}\). If a length is zero, simply remove the
joining path edge; if a length is one, equality holds.
Applying this twice for three pieces gives
\(P_1^2P_{n-10-s}\preceq P_1P_{n-8-s}\) by another
spacer. Thus \(P^*\) is bounded by a **single whole
polynomial**, \(\sum_S[x^{r-2-s}]W_SP_1P_{n-8-s}\), regardless
of both chosen physical positions. Use the proved actual
\(M\ge V-E\) to normalize this bound.

## 4. Terminal reserve and finite verification

On the exact terminal seven-label board, literal predecessor
and flag bits together cut a prefix and suffix of lengths
\(2+q_{E,i}\). Adding a chosen bit either enlarges the cut
or leaves it unchanged. For example, adding a selected
predecessor when its virtual flag is present replaces
the chosen second position by the chosen third and cuts
one more prefix vertex, so the hidden graph shrinks.
Adding a true marked leaf or the surviving true middle
bit also only shrinks its residual forest. Newly incompatible
masks have zero weight. The one-middle independent-capacity
loss net of twice the chosen count is at most two by the
physical prefix/suffix argument. This is paid since
\(n\ge13\) gives \(\lceil n/2\rceil-\lfloor n/3\rfloor\ge3\).
The Boolean interval path decomposition then proves
nonempty downward weights in each fixed hub state.
Both inward virtual singleton differences can be paid by
the base 00 singleton reserve with at most six extra cuts.
The scalar bound uses the better of the actual
\(\Lambda\) and raw extension ratios; the 42 profiles
exported for terminal review are rechecked with exact
rational scalars, and when necessary directly at all
possible surviving real middle positions, in both port
orientations with the original physical masks.
Unoccupied virtual singletons may then each lose \(E\)
without violating monotonicity or altering any used weight.

The scan first tries the earlier explicit raw/visible
one-insertion gains (including the low-rank repair in
INWARD-LOCAL-GAIN-SEVEN-REDTEAM) on each whole rank interval, bounding
its allowable \(c\) by the minimum over the coefficients
of the positive polynomials in §3. It splits a band at
most twice before exporting a corner. These are **tests
of coefficient inequalities for the single common proof**,
not searches for intersecting families or separate
rank-dependent proof strategies. At 1,884 corner bands
the integer Hall bundle witnesses in
PURE-TWO-BUNDLE-WITNESSES.jsonl.gz cover the precise
exported intervals. The checker recomputes all positive
counts and rational load inequalities from complete integer
coefficients; SciPy proposes the rational witnesses but
is not part of the proof checker. All open inequalities
are strict except the allowed terminal singleton equality.

For the broad scanner, all computations of coefficients
and ratios use positive additions, products and divisions
in round-to-nearest IEEE arithmetic. Preconditions are
checked: mantissa at least 53 bits, exponent at least
4096, and current rounding mode to nearest. Every
nonzero intermediate coefficient is between 1 and
\(2^{3000}\), with products covered by the same bound;
the recurrence depth plus every convolution, dot product,
state sum and ratio uses fewer than 4,000 relative
rounding factors. For example a \(P_n\) coefficient
uses at most \(n\) factors and a dot convolution at most
61 additions after its product terms. With per-operation
error at most \(2^{-52}\), even an upper budget
\((1+2^{-52})^{8000}-1<2^{-38}\) including denominator
and fixed-point scaling is much smaller than one unit
at scale \(10^6\) on the ratios used here (bounded by 5).
Exact zeros stay zero. Every upper integer endpoint adds
at least one full unit beyond truncation; every positive
lower endpoint subtracts one. After the ratio enclosure,
all decision inequalities are integer comparisons with
outward rounding; no unstable floating subtraction of
large nearby coefficients is used. Compile without
fast-math. All corner counts are also checked separately
by exact Python integer arithmetic. This is an auditable
numeric certificate, not a proof assistant kernel run.

Execution replay (with project RAM / per-process caps):
- \`verify-pure-two-coefficient-corridors.cpp\` over the
  successive degree shards, export failed rank bands.
- \`verify-pure-two-bundle-corridors.py check
  PURE-TWO-BUNDLE-WITNESSES.jsonl.gz ignored\`, no SciPy.
- \`verify-pure-two-physical-bundles.py\` independently
  checks actual bad-bridge alternatives and exact
  three-path pair comparisons. It is an adversarial
  check of the geometric lemmas, not the proof by sampling.
