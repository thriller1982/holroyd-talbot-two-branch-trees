# Rank six: two-point covers at the remaining small orders

See RANK6-SMALL-ORDER-REDUCTION.md for the long-bridge region
with no one-edge arms and (28le N \le 30). The rank number
is (r=6). A minimum one-point cover is already a star.
We work with original graph vertices, not projected traces.

## Positive certificates rather than treating solver failure as proof

For any two vertices (u,v) covering a family, let (L,R)
be the independent five-sets in the residual domains
(T-N[u]-{v}), (T-N[v]-{u}). The original exclusive
sections are cross-intersecting in these domains. Let (B)
count actual independent six-sets through both points, zero
when they are adjacent, and let (M) be the maximum actual
six-star. A matching of size at least (|L|+|R|+B-M) in
the bipartite disjointness graph on (L,R) suffices: for
each matched pair at most one side can occur in the two
chosen sections. Negative or zero targets need no matching.
We check every pair's endpoints are different from all
other endpoints on its respective side, are genuinely in
the direction's graph independent layer, and are disjoint.
Greedy matching with an alternating-path repair is used
only to search for such explicit pairs.

For 29 and 30 points we first use the high-diversity
ordinary bound (f=\binom{N-1}5-\binom{N-4}5+\binom{N-4}3).
Adjoin all ordinary six-sets containing the two-cover: they
meet the whole family, and do not reduce its diversity.
Of these added sets exactly (\binom{N-2}4-B) contain a
graph edge. They could not have been present to begin with.
Thus the high-diversity case follows without matching if
(f-\binom{N-2}4+Ble M). Low diversity was already settled
in RANK6-SMALL-ORDER-REDUCTION.md. At 28 points we verify
all pairs by matching regardless of diversity.

## Verified counts

- N=28: exactly the three trees proved in the small-order
  reduction. All 1,134 actual two-covers pass, with
  18,048,431 verified disjoint matching pairs. The maximum
  stars for splits 2+6, 3+5, 4+4 are 28,344, 27,872, 27,637.
- N=30: 136 legal trees, 59,160 instances of unordered
  pairs across them. The ordinary illegal-completion bound
  handles 58,573. The last 587 pass by verified matching
  with 19,650,688 disjoint pairs. This whole run used one
  bounded C++ process and took 2.59 seconds after compile.
- Tools: `verify-rank6-order28-two-covers.cpp`,
  `verify-rank6-order29-30-two-covers.cpp`, and the separately
  implemented Python forest-polynomial census
  `verify-rank6-small-census.py`.
- N=29 (separate bounded run, 8.16 seconds): 29 legal
  trees, 11,774 instances of pairs. Of these 4,481 follow
  from the ordinary bound with exact illegal-completion
  subtraction. The remaining 7,293 pass matching, with
  162,737,544 checked disjoint pairs, no inconclusive cases.
