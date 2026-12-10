# The last neutral sweep shift pays a true orientation deficit

**Theorem.** Suppose a double-fork tree has degree three at both
forks, four even arms of length at least two, and \(n\ge9\) internal
bridge vertices. Let \(\ell\) be its longest actual arm and \(N_0\)
its nonfork order. At a legal rank \(r\ge7\), let \(V\) be the
common exact virtual star count in the four-port relaxation, \(M\)
the genuine largest star, and \(E=(V-M)_+\). Write
\[
           C_0=\binom{N_0-2r-2}{r-2}.
\]
If \(C_0\ge4E\), the actual Holroyd–Talbot bound holds for
**every** intersecting family at this rank, with no covering number
or concentration hypothesis. An explicit sufficient condition is
\[
       \ell\ge\lceil r/5\rceil+2.
\]
In particular, when it holds at the top legal rank, the same
argument proves all legal ranks of the tree, including critical.
The old short-arm, long-arm, short-bridge and order-free low-rank
results may separately be used. The residual short-relative-arm
band on degree-three forks, and arbitrary fork degrees, are not
claimed solved by this result.

## 1. Treat saturation as a counted gain, not an unrestricted lift

Use the genuine arm reduction of CHECKPOINT §§15–16, keeping
\(L,R\) and all actual bridge labels. Take the longest preferred
leaf as one of the marked leaves. Perform the standard left
virtual projection \(\eta=x_1\) if \(u\) is omitted, \(x_2\)
otherwise. Sweep \(y=x_3,\ldots,x_{n-2}\), left to right with
the standard weight-preserving-or-increasing trace shifts
\(y\to\eta\), and then perform the right virtual projection
\(\theta=x_n\) if \(v\) omitted, \(x_{n-1}\) otherwise.
Keep a literal list of actual completions (of the original graph
at original rank) underlying each accepted exact trace.
Saturating a larger trace class or replacing a trace with an
image of larger weight adds actual objects, and those additions
are recorded in the gain in overall cardinality. A shift itself
is a genuine injective map of actual completions, not permission
to treat two representatives as physically equal before the
declared projection.

For this proof the bad-component exchanges during the bridge
sweep can be strengthened, preserving both actual fork states.
Remove \(y\) from a source, avoid \(y\) and the other labels of
its chosen bad neighbor, and add an actual nonfork vertex. With
\(s\) selected forks and \(r-1-s\) retained nonfork points,
the raw out-degree is at least
\[
     N_0-3s-3(r-1-s)-r \ge 2r-3
\]
by LITERAL-COVER-DOUBLE-EXPANSION §1. The left virtual
representative is fixed in a fixed hub state, so forbidding
a trace label forbids at most one possible physical point.
Each target has at most \(r-s\le r\) inverses, identified
by its last insertion. Fractional Hall now produces at least
\(\gamma W\) distinct missing outputs from a kept heavier
side of weight \(W\), with \(\gamma=(2r-3)/r>3/2\).
Use the same bipartite bad-overlap graph after the standard
stable shifts, so all outputs preserve the necessary trace
intersections. At most \(W\) old objects are dropped.
If \(K\) new objects were inserted and the exchange gains \(G\),
then
\[
              K\le \frac{\gamma}{\gamma-1}G<3G
\]
when \(W>0\). One may obtain the requisite integer total from
integral max flow; the proof does not assign a nonintegral
number of objects to a physical source. Any extra saturation
also consumes gain one-for-one. Thus total actual objects
created by these exchanges and saturations are at most
**three times** the total gain they use. Other neutral
one-for-one injective shifts are not claimed to have that
property; they will be handled separately.

Assume for contradiction that the original family has
\(f>M\). Four-port weights bound every intermediate total by
\(V\), because the remaining operations can always still be
performed without loss. The total allowed gain is at most
\(V-f<E\). By GENERAL-TRUE-STAR-ENDGAME the final support
is centered at a virtual port. Its true completion count is
at least \(f\), and its shortfall from the entire corresponding
virtual star is at most \(V-f<E\). Both virtual centers must
be separately checked.

## 2. A physical deficit at either initial port appearance

At the left port, before projection the relevant \(x_1,x_2\)
are still distinct actual labels. Take a pool \(P\) of actual
completions with neither fork selected and \(x_1,x_3\) both
selected (also omit \(L,R\), if desired). These are left-port
positive after projection. None is created by the actual
\(x_2\to x_1\) shift, since \(x_2\) cannot coexist with \(x_3\).
If no such object was present, the entire pool is missing
immediately after the physical shift, before saturation.
If there is such an object \(A\), take instead the pool of
objects with precisely \(u\) selected among the forks, \(x_2\)
selected, and avoiding every actual retained label of \(A\).
All were absent in the preprojection trace family by
intersection. No one of them can be created by the
\(u\)-omitted-only shift. These again are left-port positive,
and are all missing immediately after the physical shift.

Either pool has at least \(C_0\) true members. Indeed \(P\)
fills rank \(r-2\) in a forest of order at least \(N_0-6\).
The second map fixes \(u,x_2\), trims at most three points
for \(u\), at most two additional points for \(x_2\) (its
other neighbor \(x_1\) was already trimmed), and avoids
at most \(r\) nonfork labels of \(A\). Its extension
forest therefore has order at least \(N_0-r-5\).
For a forest of order \(a\), a leaf-deletion recurrence
gives \(I_k\ge\binom{a-k+1}k\), as in
FOREST-PATH-FLOOR-SWITCH-DEBIT. Both pools have the stated
lower bound. Hence after the initial physical projection
the actual eta-positive count is at most \(V-C_0\), before
gains due to saturation.

For the right port, immediately before the final projection
both \(x_n,x_{n-1}\) remain real. Use the same two pools with
\(x_n,x_{n-2}\) in state 00 and \(v,x_{n-1}\) in state 01,
respectively. Both pools may omit \(L,R,\eta\) (choose \(u\)
absent and forbid \(x_1\)). Their old exact traces are
respectively \(\{x_n\}\) and \(\{x_{n-1}\}\); both cannot be
present. The first cannot be created by the last physical
shift because \(x_{n-2}\), though now hidden, cannot coexist
with \(x_{n-1}\). The second is outside that shift's
\(v\)-omitted domain. For each pool the actual residual
forest has order at least \(N_0-9\ge N_0-r-5\), so missing
one loses at least \(C_0\) actual theta-positive objects.
Only the final saturation can fill them; its allowed gain
is below \(E\). Thus a theta-centered result of weight
greater than \(V-E\) is impossible if \(C_0\ge4E\).

## 3. Go back only to the last shift that created eta membership

It remains to exclude an eta-centered final support. The
final right port's one-for-one physical shift preserves
whether an actual object selects \(\eta\). The bridge
shifts \(y\to\eta\) are the only other neutral operations
after the first port appearance that can increase the
eta-positive count. Physical bad-component outputs and
the saturation of images or projected traces can change
this count, but all their newly created actual objects
are covered by the gain budget of §1.

If there is no actual \(y\to\eta\) shift in the bridge sweep,
the shortage \(C_0\) from the left port of §2 can be repaired
by at most \(3(V-f)<3E\) new counted objects. Thus the
final eta-positive count is at most \(V-C_0+3(V-f)\).
Otherwise use the **last** bridge shift that sends any
actual \(y\)-containing noneta trace to its eta image.
Just before it, choose one such real-containing trace \(P\).
The next position \(y+1\) is still literal, and is absent
from every \(y\)-containing trace, since it is a physical
neighbor of \(y\).

Consider eta-positive completions in state 00 that select
\(x_1\) and \(y+1\) and avoid all actual other labels in
\(P-\{y\}\). They are physically feasible: the two required
points are independent, and none of their labels is in
\(P-\{y\}\). Excluding the two real closed neighborhoods
costs at most five points in the nonfork forest, and the
other trace labels exclude at most \(r-1\). Their rank
\(r-2\) extension forest has order at least \(N_0-r-4\),
so this forbidden pool contains at least \(C_0\) objects.
All were absent from the accepted trace family since their
current trace is disjoint from \(P\). The current neutral
shift cannot create any of them: it preserves the actual
\(y+1\) label, absent from every moved source. Even if
many traces shift simultaneously, none can create this
pool. Any added saturation counts toward gain. By choice
of the last such shift, the shortage after its injective
moves can only be repaired by counted new objects, and
the eventual right port's physical shift keeps the count
of eta-positive objects invariant. Again
\[
                  f\le V-C_0+3(V-f).
\]
Since \(V-f<E\), this is inconsistent with \(C_0\ge4E\).
This use of the most recent neutral transfer is essential:
individual empty slots need not survive all later sweeps or
the right projection, whereas the total eta-positive count
has only the stated increases.

## 4. A single uniform inequality for the marked arm

Assume \(E>0\). The previous long-arm and parity arguments
allow us to take all arms at most \(n\). If \(n\le\ell+1\),
the elementary upper bound
\(\mu\le U+\lfloor n/3\rfloor+2\le(5\ell+11)/3\)
and the endpoint parity formula give \(r\le\ell+1\) and
zero virtual gap. Thus take \(n\ge\ell+2\).
For the marked leaf on the longest arm the genuine parity
identity yields
\[
  E\le [x^{r-\ell-2}]
            P_{\ell_{\rm other}-2}(x)\,F_R(n-\ell-2;x)
     \le \binom{N_0-r+3-\ell}{r-2-\ell}.
\]
For the last bound, dominate the far-tail factor by
\(A_RP_{n-\ell-1}\). The actual residual product comprises
at most four paths with total order \(N_0-2\ell-3\) or
less; embed in a single path by adding one unused separator
per gap. The binomial displayed is exactly the resulting
path-layer upper bound (equivalently WITNESS-PRESERVING-
LONG-ARM-ENDGAME §5, now using no witness marks).
A negative lower entry means zero.

Put \(H=N_0-r+3,\ k=r-2\), so \(C_0=\binom{H-r-5}{k}\)
and \(H\ge5r-3\). Relative to \(\binom Hk\), the lower
count \(C_0\) loses at most \(r+5\) factors, each at least
\(3/4\): writing them as \(1-k/(H-i)\), the smallest
denominator is \(H-r-4\ge4r-7\). The upper gap ratio
is at most \((k/H)^\ell\le5^{-\ell}\).
It is therefore sufficient to have
\(5^\ell(3/4)^{r+5}\ge4\). If
\(\ell\ge\lceil r/5\rceil+2\), use \(5(3/4)^5>1\) to
bound this product below by \(25(3/4)^5>4\).
The condition is monotone across the entire legal interval.
No near-star decomposition, size asymptotics, or fixed-rank
census plays a role. No Lean certificate is claimed.

## 5. Stronger simple sufficient condition: one sixth plus two

One can replace the displayed one-fifth constant by **one sixth**.
Among the \(r+5\) factors in \(C_0/\binom Hk\), take the first
\(m=\lfloor(r+5)/3\rfloor\) factors at least \(11/14\), the next
\(m\) at least \(10/13\), and the rest at least \(3/4\). Indeed
their denominators \(H-i\) are respectively at least
\((14r-13)/3\), \((13r-17)/3\), and \(4r-7\), and
\(k=r-2\). Put \(b=165/364=(11/14)(10/13)(3/4)\) and
\(t=r+5-3m\in\{0,1,2\}\). Then \(5b^2>1\) and
\((3/4)^3<b\). Consequently
\[
  5^{r/6} b^m(3/4)^t
    \ge b^{(5-t)/3}(3/4)^t
    \ge b(3/4)^2.
\]
Combining with the previous \(5^{-\ell}\) bound, if
\(\ell\ge\lceil r/6\rceil+2\) the gap ratio is at least
\(25b(3/4)^2>4\). This is likewise one condition at the top
legal rank of a tree, not a separate verification over the ranks.
The exact binomial criterion can be appreciably better still.

## 6. The same orientation argument on arbitrary-degree forks

There is a rank-uniform *conditional order version* not restricted
to four arms. Suppose the two fork degrees are \(d_u,d_v\),
all arms have length at least two, \(n\ge9\), and \(r\ge4\)
is legal. Put \(D=\max(d_u,d_v)\) and
\(B=(d_u-3)+(d_v-3)\). The full upper bound follows at this
rank if
\[
  2(N_0-4r+3-B)\ \ge\ 3r,\qquad
  \binom{N_0-2r-D+1}{r-2}\ \ge\ 4E.                \tag{2}
\]
Here \(E\) is the same exact common virtual excess (one may
overestimate it using the true marked leaf rather than the
largest true star). This is not a degree census or an assumption
about the original family. It is not asserted that every legal
tree meets (2).

The legal arm-reduction and terminal four-port arguments work
for arbitrary fork degrees. For the modified fixed-state
bridge exchange the nonfork board loses at most
\(\sum_{i\in S}d_i\) sites, in place of \(3s\), so its
out-degree is at least \(N_0-4r+3-B\). The first inequality of
(2) ensures output/input factor at least \(3/2\), still paying
all output additions from at most triple net growth. For the
virtual-positive pool at either physical orientation collision,
choosing the actual fork and its second bridge point now trims
\(d_i\) points plus at most two more from its second point.
After avoiding the original \(r\) labels the remaining order
is at least \(N_0-r-D-2\). The complementary forced unchanged
pool needs at most six total deletions at left, or seven at
right; the other right pool trims at most \(D+5\). Both are
within the same lower order bound at \(r\ge4,D\ge3\).
For the last neutral shift, use state 00 as before; its
lower order \(N_0-r-4\) is also sufficient. Thus the binomial
in (2) replaces \(C_0\) in the same gain contradiction.

When all arms are even, the longest marked arm length
\(\ell\) satisfies \(n\ge\ell+2\), and there are \(m\) arms
in total, the gap bound can also be taken as
\[
     E\le (d_{\rm marked\ side}-2)
                \binom{N_0-r-\ell+m-1}{r-\ell-2}.
\]
Indeed in \(A_0-C_0\) classify by the first chosen other
arm-first, contributing one selected point and its following
position removed. Dropping later or earlier restrictions
upper-bounds the polynomial by one term per other arm.
For each term its actual residual board (using
\(F_R(n-\ell-2)\preceq A_RP_{n-\ell-1}\)) is a product of
at most \(m\) paths and total order \(N_0-2\ell-3\).
Embed them with at most \(m-1\) unused separators and use
the exact path coefficient at degree \(r-\ell-2\).
This gives an explicit computable all-rank lead for
higher-degree graphs with enough real bridge room.

Regardless of whether the sufficient gap test holds, the argument
actually bounds the original optimum by
\[
  \max\{M,\,V-\lceil C/4\rceil\},
\]
where \(C=C_0\) in degree three and is the binomial in (2) when
its first inequality holds. For an original family of size
\(f>M\), the eta alternative gave \(4(V-f)\ge C\); the theta
alternative gave the stronger \(2(V-f)\ge C\). In particular
\(C>0\) rules out attaining the full virtual maximum with a
physical family on a graph with \(V>M\), even in the part of
the parameter space still not proved to have true-star optimum.
