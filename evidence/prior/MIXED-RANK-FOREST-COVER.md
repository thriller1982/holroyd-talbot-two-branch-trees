# Mixed-rank forest injection and two further physical-cover classes

## 1. Sharp rank-sum allowance for a forest

For any finite forest \(H\), if \(0\le s\le t\) and
\(s+t\le \mu(H)\), there is an injective disjoint assignment
\(I_s(H)\longrightarrow I_t(H)\). This improves the
\(2t\le\mu(H)\) sufficient condition used in BRIDGE-HALL-CHARGING.
The argument is the unequal-rank application of Kamat's
leaf compression, and is complete here.

If \(s=0\), match the empty set to any independent \(t\)-set.
If \(H\) is edgeless, the corresponding disjoint-subset graph
is nonempty and biregular. The target layer is at least the
source layer by \(s\le t\le |V(H)|-s\), so Hall proves the
claim. Otherwise let \(z\) be a leaf with neighbor \(p\).
For arbitrary cross-intersecting \(A\subseteq I_s(H)\),
\(B\subseteq I_t(H)\), apply the leaf shift \(p\to z\) to
each side and split into main images on \(H-p\) and duplicate
tails on \(H-N[p]\).
The main images cross-intersect: if both acquire \(z\) they
meet there, otherwise one lacks both \(p,z\) and its original
intersection with the other survives. Duplicate tails
cross-intersect by taking opposite lifts (one with \(p\),
one with \(z\)) in the two original families. Apply induction
to the main layers at ranks \(s,t\) and the tail layers at
ranks \(s-1,t-1\); the latter ranks are between zero and
\(\mu(H-N[p])\), since \(\mu(H-N[p])\ge\mu(H)-1\), and
\(\mu(H-p)\ge\mu(H)\) because \(z\) is isolated there.
The target ambient sizes add exactly to \(|I_t(H)|\), by the
same shift decomposition of the whole ambient layer. Thus
\(|A|+|B|\le |I_t(H)|\) for any such cross-intersecting pair.
Hall follows by taking \(B\) to be the complement of the
disjoint neighbor set of an arbitrary source subfamily \(A\).

## 2. A real depth-two leaf and a non-endpoint bridge point

In any of the double-fork trees under consideration, let \(L\)
be a genuine leaf at distance two from its fork \(u\), and
let \(b=x_j,\ 2\le j\le n-1\). Every intersecting rank-\(r\)
family covered by \(\{L,b\}\), at any legal rank, is bounded
by the actual \(L\)-star. The other arms need not have length
two. We match the exclusive \(b\)-star into the exclusive
\(L\)-star, leaving the shared two-center pool untouched.

Let \(a_L\) be the parent of \(L\) and \(J=T-N[L]-N[b]\).
Then \(\mu(J)\ge\mu(T)-2\), by extending with the two
nonadjacent centers. Both exclusive stars have a common
rank-\((r-1)\) tail layer in \(J\), which is paired disjointly.
The remaining source tails have \(a_L\) chosen, and hence
the residual rank \(k=r-2\) is in \(S=J-u\), with
\(\mu(S)\ge2k+1\). The remaining target tails can use one
or both of the private \(b\)-neighbors \(\alpha=x_{j-1}\),
\(\beta=x_{j+1}\), which are independent. In \(S\) each has
at most a single neighbor, respectively \(e=x_{j-2}\),
\(f=x_{j+2}\), and these neighbors are distinct if both
exist. If one does not exist in \(S\), add that private
marker and use a rank-\(k\) disjoint matching in \(S\).

If both exist, use the following disjoint target pools:
- Source lacks \(e\): target includes \(\alpha\) only and
  match in \(S-e\) at rank \(k\to k\).
- Source contains \(e\) but lacks \(f\): target includes
  \(\beta\) only, and match in \(S-\{e,f\}\) at
  rank \(k-1\to k\).
- Source contains \(e,f\): target includes both markers,
  and match in \(S-\{e,f\}\) at rank \(k-2\to k-1\).

In the last two rows the originally present \(e,f\) are
removed before matching and forbidden in the target;
their neighbors need not be forbidden because adjacency
between the two compared sets is harmless. The capacity
bounds are \(2k\) for the first row and \(2k-1\) for the
others, exactly enough under §1. The target markers sit
outside \(S\) and cannot overlap the source. Their distinct
patterns keep the rows injective. For \(r=1\) immediate;
negative residual ranks are empty cases.

The same argument covers the pair \(\{L,x_1\}\) when the
side of \(L\) has exactly two arms, both length two.
Here \(u\) itself is the left private marker, with only the
first point of the other arm adjacent to it in \(S=J\).
The right private marker is \(x_2\), adjoining \(x_3\) in
the core. The two marker neighbors are distinct and the
capacity bound is even stronger: \(a_L\) already forces
\(u\) absent in the common core because \(x_1\) forced it.
This last endpoint extension is not claimed for arbitrary
left arm counts.

## 3. Two genuine leaves on opposite sides in an all-two-edge tree

Take \(L,R\) to be actual leaves on distinct sides. In the
all-two-edge case every true cover \(\{L,R\}\) has the actual
larger-star bound. Let \(J=T-N[L]-N[R]\). Its rank-\((r-1)\)
common pool in both exclusive stars is paired disjointly.
Each remaining exclusive tail takes the parent of the
opposite leaf, which deletes its fork, \(u\) or \(v\).
Compare these two layers at rank \(r-2\). Their common
part in \(J-\{u,v\}\) has \(\mu\ge2r-4\), so it too
admits a disjoint permutation. The remaining pools take
one of \(u,v\) and forbid the left or right arm firsts
and the adjacent bridge endpoint, respectively.

After removing the chosen fork, their tails at rank \(l=r-3\)
are exactly the complementary signed arm boards of
TWO-BRIDGE-POINT-COVER §3 (now \(p-1,q-1\) arms)
together with the shifted path pair of length \(a=n-1\).
The capacity for that board proof holds because
\[
  2l\le p+q+\lceil n/3\rceil-6
      \le (p-1)+(q-1)+\lceil(n-1)/3\rceil-3.
\]
Use that disjoint board matching and reassemble the common
pools. If the remaining fork-containing pools are empty
at small ranks, the common pools suffice. This proves
the cross-side leaf pair case at every legal rank, not
just among arms of the same count.

## 4. One more mixed-rank unit if the forest is not well covered

In §1 the condition can be improved to
\[
  0\le s\le t,\qquad s+t\le \min\{\mu(H)+1,\alpha(H)\}.
                                                               \tag{4}
\]
Here \(\alpha\) is the size of a largest independent set.
For a forest with \(\alpha>\mu\), this adds the entire
rank-sum boundary \(\mu+1\), not merely equal-rank cases.
It is an elementary refinement of the [Kamat leaf
compression](https://arxiv.org/abs/1010.0947); this note
does not assert literature priority.

Use exactly the two-child cross-intersecting sum induction
of §1. The main child \(H-p\) keeps \(\alpha\) as well as
not decreasing \(\mu\): a maximum independent set using
\(p\) can instead use its leaf \(z\), with no conflicts.
If a maximum set already omits \(p\) nothing changes.
The duplicate-tail child \(H-N[p]\) has the *usual*
allowance, because
\[
  (s-1)+(t-1)\le\mu(H)-1\le\mu(H-N[p]).
\]
Hence it may use §1 without any requirement on preservation
of \(\alpha\) after deleting the closed neighborhood.
The edgeless base of (4) has \(\mu=\alpha\) and is exactly
the old base; the case of rank zero is immediate. The exact
ambient counts, cross-intersection and Hall argument are
unchanged. This is not a statement that every forest has
two disjoint maximum independent sets.

**Sliding path version.** In TWO-BRIDGE-POINT-COVER §1,
for same-rank transfers in a common forest \(H\) and a
unit-sliding length-\(a\) path, replace the hypothesis by
\[
  2k\le\min\{\mu(H)+\lceil a/2\rceil+1,
              \alpha(H)+\lceil a/2\rceil\}.
                                                               \tag{5}
\]
Apply the same induction in \(H\). The duplicate-tail branch
uses the original (unstrengthened) allowance because two rank
units have been freed and at most one \(\mu\)-unit was lost.
The main branch preserves \(\alpha\); in the edgeless base
(5) reduces to the old hypothesis, so the existing
sliding-Boolean matching applies without changes.
This strengthens only the same-rank claim; for mixed ranks
on a sliding domain do not silently replace (5) with
\(s+t\) without a separate proof.

## 5. Direct Boolean proof, including mixed ranks on a unit-sliding domain

There is a shorter proof of the sliding statement and a full
mixed-rank version. Identify the abstract linear order of
the two slid paths and partition its independent sets into
Boolean intervals as in TWO-BRIDGE-POINT-COVER §1. In one
interval, write \(f,b\) for the fixed and free counts, so
\(2f+b\ge\lceil a/2\rceil\). The **top set of the interval
is independent**. Consequently *any two* path sets in that
same interval (not just nested path sets) are physically
disjoint after one of them is slid by one vertex:
an overlap would imply two consecutive positions in the
independent top set.

For source/target ranks \(s\le t\), in each interval match
the layers \(s-f,t-f\) of the forest \(H\) together with \(b\)
isolates representing the free positions. An interval with
\(f>s\) has no source. Apply (4) to that ordinary
forest, which has parameters \(\mu(H)+b,\alpha(H)+b\).
Matching its free positions disjointly is more than
needed on the slid path, and matching in \(H\) gives the
required actual exterior disjointness. The condition
\[
  s+t\le\min\{\mu(H)+\lceil a/2\rceil+1,
                  \alpha(H)+\lceil a/2\rceil\}
\]
implies the two ordinary conditions after subtracting
\(2f\). Distinct intervals have disjoint target layers.
This proves mixed-rank sliding and recovers (5) without
any extra induction in the common exterior. Both physical
directions work. Where \(H\) belongs to the twig class of
ALPHA-PAIRING-PATHS-WITH-TWIGS, its ordinary \(\alpha\)
bound immediately replaces this minimum by
\(\alpha(H)+\lceil a/2\rceil\).
