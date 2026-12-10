# Two-branch-vertex trees satisfy the non-strict Holroyd–Talbot bound

## Exact statement and scope

Let \(T\) be a finite simple tree with exactly two
vertices of degree at least three. Their unique bridge
may be a single edge; off-bridge arms have arbitrary
positive integer lengths. Set
\[
  \mu(T)=\min\{|S|: S\text{ is a maximal independent
  vertex set of }T\}.
\]
For every integer \(r\) with \(1\le r\le\lfloor\mu(T)/2\rfloor\)
and every pairwise intersecting family \(\mathcal F\) of
independent \(r\)-element vertex sets,
\[
    |\mathcal F|\le \max_{z\in V(T)}|\mathcal I_r(T;z)|,
    \qquad
    \mathcal I_r(T;z)=\{A\in\mathcal I_r(T):z\in A\}.
\]
This covers the critical equality case \(2r=\mu(T)\),
with arbitrary imbalance between the branch degrees.
It asserts neither that the center is a leaf, nor that
all maximizers are stars, nor a bound for trees with
three or more branch vertices.

This is a computer-assisted mathematical proof with
combinatorial reductions and auditable interval and
integer certificates. It is not a Lean theorem and no
publication or priority claim is made.

## Logical case cover

Read \(n\) as the number of **internal** bridge vertices
(\(n=0\) for adjacent branches), and \(m\) as the total
number of arms incident with the two branches. The
following dependencies deal with all shapes and ranks.

| Case used, in order | Previously proved input in this workspace |
|---|---|
| \(r=1,2,3,4\); adjacent branches; one-edge arm; \(n\le8\) | Original true-arm, true-leaf and bridge-endgame lemmas; CHECKPOINT §§1, 14–18, 21–22, and the exact short-board witness |
| Remaining \(r=5,6\) | RANK5-LONG-BRIDGE; RANK6-COVER-AMPLIFICATION, RANK6-ORDER32-HIGH-COVERS, RANK6-ORDER31-THREE-COVERS, RANK6-ORDER31-FOUR-COVERS and RANK6-SMALL-TRACE-PROOF |
| Any odd arm, any arm longer than \(n\), or \(r_*=\lfloor\mu/2\rfloor\ge n+3\) | FINITE-LONG-ARM-PARITY-AND-RANK-REGION |
| \(m\ge61\) | INWARD-VISIBLE-BRIDGE-AMPLIFICATION |
| Some arm at least six edges | SIX-EDGE-ARM-ALL-RANKS (compatible with the earlier eight-edge result) |
| Some four-edge arm and all arms now have two or four edges | FOUR-EDGE-ARM-ALL-RANKS |
| Every arm has two edges, \(r\le\lceil2m/3\rceil\) | PURE-TWO-REAL-LITERAL-BALANCED |
| Every arm has two edges, \(2N\ge13r\), where \(N=|V(T)|-2\) | TWO-FOUR-ARM-SPARSE-BANDS |
| Every arm has two edges, \(r\ge7m\) | PURE-TWO-EDGE-LONG-CORRIDOR-SEVEN and PURE-TWO-EDGE-LONG-CORRIDOR-EIGHT |
| Everything left | PURE-TWO-EDGE-ALL-RANKS, which proves this entire remaining corridor by the same rank-band Hall and trace argument |

The last row uses exact nonempty projected traces, actual
independent completions, three disjoint initial reserve
pools, the both-absent union version of the safe two-ended
sweep, and genuine terminal debits to both artificial
ports. The two-ended criterion has \((2c+1)E\), not the
older \((4c+1)E\). In the only arithmetic corner bands a
single rational hidden-arm bundle controls all ranks of
each accepted range. Integer verification replays
the actual Hall outflow/capacity inequalities, as well
as the actual star-gap and exact terminal bounds. The
broad coefficient scanner's checked intervals and the
witness intervals cover the full legal domain by the
explicit inequalities in PURE-TWO-EDGE-ALL-RANKS.
The rule is a graph-theoretic proof for a whole
parameter range, not a catalog of optimal families.

## Verification and literature boundaries

The conditional \(\alpha\)-level path-forest disjoint
matchings use path leaf/neighbor deletion and the
ordinary Hall matching in the edgeless base; no
unsupported independent-layer normalized matching
assumption is needed. The terminal weighted cube
result is the decreasing-weight star bound in
[Chang–Liu–Liu, Proposition 5.3](https://arxiv.org/html/2609.19123v1).
The auxiliary earlier small-rank reductions also
cited ordinary intersecting-family bounds including
[Zhang, Theorem 1.3](https://arxiv.org/html/2611.00149v1);
nothing in the new pure two-edge main proof requires
the special hypotheses of that ordinary-uniform theorem.

Relevant comparison: [Holroyd–Talbot](https://arxiv.org/abs/math/0307073)
is the original graph-independent-set formulation;
[Hurlbert–Kamat](https://arxiv.org/abs/1610.08153) discusses
locations of maximum star centers with two split
vertices, not the full rank inequality proved here;
[Frankl–Hurlbert](https://arxiv.org/abs/2207.01661)
addresses a square-root scale for a bounded number
of split vertices. These scope checks are not a
claim that the public bibliography was exhausted.
