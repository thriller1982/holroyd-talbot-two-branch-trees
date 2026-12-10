# The bad neighbor has independent real bridge labels

**Theorem.** A double-fork tree with at least 61 arms in total
is non-strict Holroyd–Talbot at every legal rank, with arbitrary
arms and bridge and no balance condition. The constant 61 is
sufficient, not a threshold assertion. This closes all these
degrees by an actual finite proof. It is not a Lean acceptance
or the general double-fork theorem.

The central new structural lemma is much broader than this
numeric conclusion: in the inward-port exchange one gets a
factor \(1+U/(3r)\) whenever \(U\ge60\), \(r\ge8\), \(U<6r\),
where \(U=\sum_i\lceil(\ell_i-1)/3\rceil\). This removes the
\(1+O(1/r)\) bottleneck in many dense, middle-sized cases.
Its source is a real geometric constraint on a bad neighbor's
labels, not a stronger density assumption on the original family.

## 1. Do not charge \(r\) forbidden bridge positions

Use previous shape reductions, so all arms are even, each at least
two and at most \(n\), \(n\ge9\). The nonfork order is \(N=A+n\),
\(A\) total arm order. Let the two virtual ports be the inward
ports with their true predecessors \(x_1,x_n\), as in
INWARD-PORT-PREDECESSOR-REFUND-ALL-EVEN. Fix a bad pair of exact
traces meeting only at the current genuine bridge point \(y\),
and a source completion \(C\). Choose any actual completion of
its bad-neighbor trace \(D\). Fix the source's actual chosen hub
state \(S\), of size \(s\). Remove \(y\), keeping the remaining
\(r-s-1\) nonfork points, of which \(j\) are on the bridge.
This time no second-blocker profiles need be fixed. Insertion
of an absent real predecessor is allowed with the same per-source
one-candidate-per-bad-virtual-flag rule.

Let \(F\) be the actual free bridge graph after taking out the
\(s\) blocked ends and closed neighborhoods of the \(j\) held
points. It has at least \(n-s-3j\) vertices in at most \(j+1\)
true path components. The bad trace's **literal bridge labels
and its original two physical representatives**, together with
\(y\), form a subset of the actual independent bridge set of
\(D\). In the source's allowed-candidate space its forbidden
positions are contained in that independent set plus at most
two others, one for each virtual label (this includes the
case where inserting a previously absent predecessor would
create the label in the target state). There are thus at
least \(\sum_{P\subset F}\lfloor |P|/2\rfloor-2
\ge(n-s-4j-5)/2\) permitted real bridge insertions,
*including the prohibition on reinserting \(y\)*. In
particular, near a heavily occupied bad neighbor the many
potential forbiddances are not independent choices of arbitrary
positions; at least half the paired free slots are preserved.

On the real arms use the usual path-extension floor
\(\Lambda_A-2(r-s-1-j)-\beta-2\). Here \(\beta\) is the
number of genuine deficits at selected-side arms, refundable
by true arm marks (as before), and the last two are the
at most two retained actual leaf labels of \(D\).
Add these bounds: the coefficient of \(j\) cancels
*exactly*. The total real one-insertion degree is at least
\[
       \Lambda_A+n/2-2r+3s/2-\beta-5/2
       \ \ge\ r+U/2+3s/2-\beta-11/2.                    \tag{1}
\]
Indeed \(\Lambda_A=2U+E_1\) with \(E_1\) the count of
arms of length \(1\bmod3\), and choosing both actual forks
shows \(2r\le U+2+\lfloor n/3\rfloor\), so
\(3r\le3U/2+n/2+3\). The bound remains valid for any
actual arm/bridge split of the source; no canonical averaged
rank hypothesis is needed.

## 2. Bounded incoming load and substantial actual expansion

Let \(\gamma=1+U/(3r)\) with \(U\ge60\), \(U<6r\).
The 00 floor in (1) is at least \(r+2U/5\). Give each
ordinary arc mass \(\gamma/(r+2U/5)\). Its target has
at most \(r\) inverses, and hence available spare
\[
   \frac{U/15}{r+2U/5} > \frac{U}{51r}.
\]
In each \(s\ge1\) state use ordinary mass \(1/(r-s)\);
at most \(r-s\) inverses reach one such target.
Equation (1) gives remaining required amount at most
\((\beta-(U/6+5s/2-11/2))_+/(r-s)\), in particular
at most \(\beta/(r-s)\) and only needed for \(\beta>K=U/6-3\).
For a backup drop all chosen hubs and use \(s+1\) genuine
arm marks, with the original second-to-first decoding.
Do not touch the retained bridge positions, including any
actual predecessor. Every new completion avoids the bad
neighbor's remaining labels as before. At most one inverse
per actual hub subset is possible, since every selected
hub's actual arm firsts/seconds unambiguously record whether
a mark or shift occurred.

Give mass at most \(2/((K-1)(r-1))\) per 2-mark arc and
\(6/((K-1)(K-2)(r-2))\) per 3-mark arc. Since
\(\binom{\beta}2\ge\beta(K-1)/2\) and
\(\binom{\beta}3\ge\beta(K-1)(K-2)/6\), these furnish the
required outgoing mass whenever positive. At most two
one-hub and one two-hub inverse types reach a 00 target.
Since \(K\ge7,r\ge8\), incoming backup load is at most
\[
  \frac4{6(r-1)}+\frac6{30(r-2)}
        \le \frac{36/35}{r}<\frac{60}{51r}.
\]
Thus both streams fit together. Fractional Hall gives the
claimed true expansion, using the established rule for
the heavier part and outside slots. (Choose the desired
number of distinct outputs; keep the heavy sources, remove
the light side.) No conclusion follows for hypothetical
replacement source traces with an empty retained set;
if such a trace occurs the family is already centered at
the true \(y\), which immediately gives \(M\).

For completeness \(U\le A/2\) on even arms, so \(U<6r\)
holds whenever \(12r>N\); other ranks are already proved.
The fixed-hub raw degree bound from the earlier inward
proof also gives expansion at least \(2-2m/r\) whenever
this exceeds one. Compare this with \(1+U/(3r)\ge
1+m/(3r)\): their maximum is always at least \(8/7\).
Thus the gain charge \(c=\gamma/(\gamma-1)\) can be taken
\(\le8\). If \(r\le m\) then \(c\le4\), and if \(r\le3m/2\)
then \(c\le11/2\).

## 3. Stronger true endpoint disappearance along even arms

In the original 00 first-center layer for a single virtual
port, the actual tail forest is \(G_2\): full even arms and one
path after two true bridge deletions. For a first genuine bridge
point \(y\) on the active strip, the 00 forest deletes exactly
three bridge vertices, leaving at most two bridge paths.
Sequentially delete \(b\) distinct firsts, one from each
designated full even arm. Before a given deletion, starting
order plus number of odd components in the forest is at most
\(N-1\): deleting \(t\) arm firsts loses \(t\) vertices and
makes at most \(t\) odd arms, and the original bridge contributes
at most one odd component after two bridge deletions or two
after three. Any independent \(j\)-set closes at least
\(2j-o\) vertices if there are \(o\) odd path components:
partition each path's selected points into blocks of spacing
two. Each block closes at least twice its selection size,
except an alternating block spanning a full odd path (loss one).
Different blocks have disjoint closed intervals.

For a genuine untouched even-arm endpoint \(z\) and its next
point \(w\), count the \(h\)-sets choosing \(z\). Each \(h\)-set
choosing \(w\) instead can swap \(w\) to \(z\) injectively.
From a set omitting both, replace any one of its \(h\) points
by \(z\). In a \(z\)-target, the old point has at most
\(N-2h\) choices: removing \(z\) leaves \(h-1\) selections,
and at least \(2(h-1)-o\) locations are blocked, with
\(z\) itself additionally excluded from the inverse.
Summing these two sources shows that an actual untouched
endpoint has conditional occupation at least **\(h/N\)**.
This is valid at every step of the stated even-arm-first
deletions; no assumption on an entire class of arbitrary
conditional vertices is made.

As before, comparing lower ranks of either original full
00 first-center forest costs at most \(2^{-s}\) when moving
down \(s\) degrees. It follows that for each exact chosen-
hub state with \(b\) associated arm firsts removed, its
relative first-center count is at most
\(2^{-s}(1-\rho)^b\), now with \(\rho=(r-3)/N\).
No actual old bridge endpoints need be deleted to prove this
upper bound on the selected-state ratio; the selected
state's extra bridge truncations can be ignored.
This improved physical deletion lemma applies to any even
arm lengths, not merely two-edge arms.

## 4. General all-rank arm count at least 61

Use the prior finite proof for \(12r\le N\), for the short,
one-edge, odd-arm and longer-than-bridge shapes, and when
\(\lfloor\mu/2\rfloor\ge n+3\). The remaining graphs have
\(m\ge61,\ n\ge\lfloor m/2\rfloor-2\ge28\) (each arm
requires an independent dominating point in its final two
actual positions), hence \(N\ge(5/2)m-2\).
Thus \(r\ge13\) in the remaining region, and \(t=r/N\)
is in \((1/12,13/50]\) by \(4r\le N+2\).
Use the two inward ports; their 00 layer is \(V_0\),
their common marginal \(V\), and \(E=V-M\).
Keep only one real middle position, applying the true
distance-two pair bound requiring both virtual flags absent
from INWARD-LONG-ARM-RESIDUAL-CUT §2. Here \(n\ge28\)
so that argument's far available representative is valid.

### Certified estimates on density and rank-to-arm ratio
For a band \(l\le t\le h\), take
\(R=\lceil((5/2)61-2)l\rceil\).
Use three broad subregions \(r\le m,\ m<r\le3m/2,\ r>3m/2\).
In the latter two increase \(R\) to at least 62 or 92,
respectively. Let \(\beta_*=1-3/R\), so \(\rho\ge\beta_* t\).
Comparing the two real selected-hub portions of the larger
fork's outer endpoint deficit with \(V_0\) gives
\[
   E/(tV_0)\le \Phi(l)=
       \frac{\lambda(l)+\lambda(l)^2}{l}(1-\beta_*l)^{31},
  \qquad \lambda(t)=\min(1/2,t/(1-3t)).
\]
Indeed the raw \(\Lambda\) or order growth gives the
downward ratios \(\lambda(t)\) on \(G_2\), and (3) above
deletes at least 31 arm endpoints. The right comparison
is monotone: for \(t\le1/5\), the logarithmic derivative
of \((1-2t)/(1-3t)^2\) is at most 15, less than
\(31\beta_*\); beyond \(1/5\) use the decreasing \(3/(4t)\).
The initial matching deficit \(D=I_{r-2}(G_6)\) gets a
stronger upper-extension comparison in \(G_2\): at rank
\(r-2\) each independent set closes at least \(2(r-2)-1\)
by the even-arm lemma, so \(I_{r-2}(G_2)/V_0\ge
(r-1)/(N-2r+3)\). The four extra endpoint deletions have
downward ratios through rank \(r-2\) at most \(\lambda(t)\).
Thus
\[
     D/(tV_0)\ge
       \frac{1-1/R}{(1-2l+3h/R)(1+\lambda(h))^4}.
\]

Also \(m\le(2N+4)/5\), so the raw degree bound improves
the gain ratio to at least \(3/(5t)-4\). For each subregion
take the maximum of \(3/(5h)-4\) and its guaranteed
\(4/3,11/9,8/7\), respectively. This supplies \(c\).

For the two scalar pair mixtures, use the exact
denominator-aware bound of INWARD-LONG-ARM-RESIDUAL-CUT §3
with \(\rho_R=\beta_*l\) (instead of its weaker simple
\(\rho_R\)). In the sparse bands \(h\le1/6\) use
\(A_R=R,L_R=\lfloor R(1/h-3)\rfloor\) for both,
by simple raw order. In the dense bands use
\((A_R,L_R)=(6R/7,2R-3)\) for \(J/V\) and
\((36R/49,2R-4)\) for \(P^*/M\), with one genuine
neighbor and the spare-port absence argument as appropriate.
All these use exact physically attainable state mixtures
as upper bounds; no product basis for an arbitrary family
is assumed. The proof evaluates only the finite scalar
deletion variable between 0 and \(L_R\) at the band's
fixed lower endpoint, then applies the monotone scaling
in \(r\) from that lemma.

The following common density cutpoints suffice on all three
ratio subregions:
\[
 1/12,\ .09,\ .10,\ .11,\ .115,\ .12,\ .13,\ .15,\
 1/6,\ .175,\ .18,\ .20,\ .23,\ .26.
\]
Treat these as exact rationals. The independent integer
checker verifies strict \(D>(c+1)E\) and
\(2J/V+P^*/M+(4c+1)E/V<1\) for every combined band,
applying the conservative upper \(E/V_0\le h\Phi(l)\).
It also verifies the terminal singleton margin below.
These are uniform covers of all shapes/ranks in each
band, not a sample of ranks: no upper limit on \(r\)
or component order is used anywhere in these estimates.

### Terminal with one genuine middle point
Use the actual contiguous prefix/suffix deletion sizes and
statewise nesting from the one-middle endgame. Total loss
against \(A/2+\lceil n/2\rceil\) in the hidden forest's
path independence number is at most \(5+2q_B\), with
\(q_B\) the chosen count of bridge labels, including
predecessors and virtual ports. Legal \(2r\le U+2+
\lceil(n-2)/3\rceil\). The true bridge contribution gap is
at least five at \(n\ge28\). If some even arm has length
at least four, \(A/2-U\ge1\), so the hidden independence
number is at least \(2r-2(q+s)-1\), where \(q\) is the
total number of selected flags and \(s\) the actual hub
count. For all-two-edge arms this bound still holds:
if a hub or marked leaf is selected, the target rank
already loses an extra unit; otherwise both marked leaves
are unchosen in 00 and their deletion does not cost any
arm independence number, saving two in that case.
Thus the Boolean path decomposition supplies downward
nonempty weights in every actual state.

The 00 virtual singleton has at most six physical deletions
from \(G_2\); upper consecutive ratios there are bounded by
\(\lambda(h)\) if \(h\le1/5\) (use the raw denominator
\(N-3r-2\) and \(N\ge5r\)), and by \(3/5\) otherwise (use
\(\Lambda\ge4r-10,r\ge13\)). If that bound is \(u\),
the singleton difference to every proper superset is at
least \((1-u)(1+u)^{-6}V_0\). The band checker gives
\((1-u)(1+u)^{-6}>h\Phi(l)\).
This is the strict singleton debit needed by weighted
Kleitman's [consequence of Chang–Liu–Liu, Prop. 5.3]
(https://arxiv.org/html/2609.19123v1).
A common real center is bounded by the original \(M\);
a common virtual one by the maintained occupied cap.
Otherwise reduce each of the two unoccupied virtual singleton
weights by \(E\), preserving decreasing weights, and conclude
the original actual bound.
