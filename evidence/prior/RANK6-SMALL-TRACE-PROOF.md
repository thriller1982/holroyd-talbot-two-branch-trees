# Rank six: final finite endgame, orders 28–30

**Result.** With the previously proved geometric cases, this
closes rank six on every admissible double-fork tree. Combined
with the preceding rank-five result, this gives every admissible
rank (1le r \le 6). It does not settle rank seven or the
unrestricted conjecture. The proof here is independently
checked by finite certificates, not Lean.

## Reduction to weighted actual traces

Outside the already closed one-edge-arm and short-bridge cases,
each side has at least two arms of length at least two and the
bridge has at least nine internal vertices. No graph of order
less than 28 is legal at rank six in this region; the complete
census at 28–30 is in RANK6-SMALL-ORDER-REDUCTION.md. At order 31
and above rank six is already handled by RANK6-COVER-AMPLIFICATION,
RANK6-ORDER32-HIGH-COVERS, RANK6-ORDER31-THREE-COVERS and
RANK6-ORDER31-FOUR-COVERS. Those arguments explicitly name their
dependencies on ordinary cross-intersection results and,
in the small-cover amplification, a 2026 preprint.

Use the earlier proved compression in CHECKPOINT §§15–16:
erase the two splits as trace labels; since there are no one-edge
arms, retain only the preferred leaf of each side and every
internal bridge point. The preferred leaf is from a shortest odd
arm if present, or a longest even arm otherwise. This reduction
allows one to bound the maximum actual family by the maximum
total completion weight of an intersecting trace family. Its
trace ground consists entirely of actual vertices. Its weight
(w(P)) is the number of actual independent six-sets with exact
trace (P), not the number of such sets in a compressed graph.
Zero-weight masks can be dropped. A family containing a singleton
trace is immediately bounded by the actual star at that label,
so the certificates only use masks with at least two labels.
Empty traces cannot belong to a nonempty intersecting trace family.

For fixed trace (P), the two preferred-leaf statuses and the
two bridge-end statuses determine which fork selection states
are possible and the intervals left on the arms. Each selected
fork excludes the first point on each of its arms, and is
forbidden if the adjacent bridge point is in (P).
A selected preferred leaf excludes its predecessor and both
are omitted from the free interval; an unselected preferred
leaf is just deleted. Account for the selected forks in the
remaining rank. The free vertices are path components, so
weights are coefficients of products of
(sum_j\binom{m-j+1}{j}x^j) for the corresponding orders (m).
The C++ generator instead enumerates actual independent six-sets
to compute each weight. It evaluates a real maximum six-star
(M), never a sum of maxima from separate subgraphs.

## Compact proof of each upper bound

Weights are positive, so an optimal intersecting trace family
can be assumed upward closed within the positive support:
including (P) never prevents adding a positive superset
(Qsupseteq P), since every other chosen face already meets (P).

The decision tree maintains a set of possible remaining masks
and the already earned weight. A branch on a possible mask (P)
has two children. If (P) is included, add the weights of all
still-possible supersets, and remove those supersets and every
mask disjoint from (P) from the next search state. This is safe
because the added supersets impose no further intersection
condition. If (P) is excluded, discard it and all its subsets,
by upward closure. When no possible mask is disjoint from (P),
only the first child is needed: including (P) costs nothing
and increases weight. These rules ensure the proof covers all
optimal choices, even if they have no small cover.

At a pruning leaf partition candidates into classes of pairwise
disjoint masks. An intersecting choice takes at most one member
from any class, so the sum of maximum class weights bounds all
remaining weight. Either of two deterministic first-fit orderings
may supply the partition. No optimizer's answer or floating-point
bound is assumed. The class condition and all integer bounds are
rechecked by the standalone replay. The certificate format also
supports a direct total-weight bound, which was not used here.

## Files and audited outcome

- `verify-rank6-small-trace.cpp` writes branch proofs
  `rank6-trace-28.cert`, `rank6-trace-29.cert`, and
  `rank6-trace-30.cert`. In certificate mode no prior two-cover
  theorem or cover pruning is used at any node.
- `verify-rank6-trace-certificate.py` independently enumerates the
  census through `verify-rank6-small-census.py`, computes trace
  weights by path polynomials (not graph-six-set enumeration),
  computes (M) by forest polynomial recursion at every actual
  vertex, independently reconstructs candidate domains, and
  rechecks the first-fit disjoint classes through label incidence.
- Replayed **3, 29, and 136 trees** at 28, 29, and 30 vertices,
  respectively. Counts of verified branch/search nodes were
  **66, 686, and 3,755**; counts of coloring leaves were 29, 302,
  and 1,691. All passed, including every legal critical case.
  The three certificate files total 32,407 bytes. Separate single
  Python processes under a 512 MiB virtual-memory bound took
  about 0.15, 0.81 and 9.32 seconds; no cached objects are required.
- To regenerate on a C++17 GCC-compatible system, compile
  `verify-rank6-small-trace.cpp` with `g++ -O3 -std=c++17`.
  Run the executable with `28 0 certificate`, `29 0 certificate`,
  and `30 0 certificate` and redirect each standard output to the
  matching certificate file. Replay with
  `python verify-rank6-trace-certificate.py 30` (or 28/29).
