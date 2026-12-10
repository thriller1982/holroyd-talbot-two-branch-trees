# Rank six, order 31: the last cover case

For order 31 with no one-edge arms and at least nine internal
bridge vertices, rank six at a minimum four-cover is settled.
Combined with RANK6-COVER-AMPLIFICATION.md,
RANK6-ORDER31-THREE-COVERS.md, RANK6-ORDER32-HIGH-COVERS.md
and COVER-DECODING-LYM.md, this completes rank six for all
orders at least 31, besides all inherited short-bridge or
short-arm cases. Orders at most 30 are not asserted here. No
Lean certification.

## 1. Four-cover sections and centered-size cuts

Let (Q={u_0,u_1,u_2,u_3}) be a minimum ordinary cover.
Write (A_i) for the five-tail family from the exact trace
({u_i}), (B_{ij}) for the four-tail family from exact
trace ({u_i,u_j}), (D_i) for the three-tail family
from the complementary triple (Q-{u_i}), and (H)
for the two-tails from trace (Q). Every (A_i) is nonempty.
Sections with disjoint cover traces are cross-intersecting
on the common 27-point outside ground set. Set
(a=|A_0|ge b=|A_1|ge c=|A_2|ge d=|A_3|\ge 1).
Let (p_k(x)), (k=3,4,5), be the maximum compatible-size
lex bound defined as in the three-cover proof, now on 27
vertices. Hilton's lemma gives that any (k)-tail family
crossing a five-tail family of cardinality (x) has at most
(p_k(x)) members.

**No centered (A_i) exceeds 8966.** If the common outside
point is (x), then because (\tau(F)=4) there is a member
avoiding (x,u_i). It has at most five points outside (Q);
all (A_i) tails must hit those points. With (x) fixed,
the ordinary remaining four-sets hitting such a witness
number at most (\binom{26}4-\binom{21}4=8965).
For two distinct (A_i,A_j) both of size greater than 8966,
the Frankl–Kupavskii
[Theorem 1.5 in Huang–Kupavskii](https://arxiv.org/html/2606.20085v1)
on the 27-point ground, with (a=b=u=v=5) in its notation,
would force both to be centered. Therefore (b \le 8966).
When (a>8966) the largest section is not centered, and every
crossing four-tail and three-tail section has size at most
1271 and 116 respectively: use the same theorem with
((a,b,u,v)=(5,4,5,4)) or ((5,3,5,3)), whose
thresholds for the five-tail family are both below 8966.
Write (P) and (R) for (p_4(a),p_3(a)) cut down by
these bounds when (a>8966); then (P) caps
(B_{12},B_{13},B_{23}) and (R) caps (D_0).

**Additional cut for an independent cover.** If
(a \ge 8988) and (b \ge 7636), use the same theorem for two
five-tail families with (u=4,v=5), whose thresholds are
8987 and 7636. The *second* diversity is then (<1):
(A_1) is centered at (x). All original sets counted by
(A_1) contain (x,u_1) and hence avoid (Q-{u_1})
and (N(u_1)). Since (Q) is independent, a neighbor of
(u_1) lies outside (Q); it is not (x) because (A_1)
is nonempty. The remaining four points are selected from at
most 25 vertices. There is a witness avoiding (x,u_1),
so, as above, they must hit a set of at most five vertices.
If there are at most 24 available vertices the ordinary bound
is already below 7636 (enlarge the domain to 24 and the
witness to five for the upper bound). If there are 25,
at least five disjoint tree edges survive: the original
matching has size at least 11 (RANK6-COVER-AMPLIFICATION §4)
and only six vertices were removed. Pad the witness
arbitrarily to five points of this domain for an upper bound.
Each surviving edge excludes at least
(\binom{23}2-\binom{18}2=100) four-sets hitting the witness;
two disjoint edges share at most one such forbidden set.
Thus (ble\binom{25}4-\binom{20}4-5(100)+\binom52=7315),
a contradiction. We use only (b \le 7635) in this region.

## 2. Bound on every sum of complementary pair sections

For disjoint complementary pairs (X,Ysubset Q), if
both (B_X,B_Y) are nonempty, their sum is at most
(\binom{27}4-\binom{23}4+1), by the nonempty same-layer
ordinary cross-sum bound (CHECKPOINT §22).
If (B_Y) is empty, the entire part of (F) avoiding (X)
consists of the two singleton sections for (Y). The union
of the two corresponding five-tail families must have empty
common intersection: otherwise a common tail point together
with (X) would be a three-cover. The union has at least
three distinct members, since the two nonempty families cross
(and a union of one or two sets with empty common intersection
cannot be obtained in this way). Now (B_X) crosses the
union, not just each part in isolation, giving
(|B_X|le p_4(3)). Swap (X,Y) for the symmetric case.
Thus use the minimum of the two numerical pair caps summed
and the absolute bound
(\max{\binom{27}4-\binom{23}4+1,p_4(3)}).

## 3. Integer comparison

Ranks 6 at order 31 and diversity less than 2925 were already
settled in RANK6-COVER-AMPLIFICATION §1. Otherwise at least
2925 members avoid (u_0). Necessarily (b+2c+3P+R \ge 2925),
using (dle c). Also
\[
 ble w=\m \in {a,p_5(a),8966},\qquad 1le dle cle b;
\]
for the independent-cover case cut (w) by 7635 when
(a \ge 8988). The upper bound on the three pairs containing
(u_0) is respectively (p_4(c),p_4(b),p_4(b)); for the
three not containing (u_0) it is (P) each. Sum the
three complementary pair bounds from §2. Sum the four
triple caps (R,p_3(b),p_3(c),p_3(d)), and add the singleton
sum and the crude bound (\binom{27}2) for (H). Maximize
(d+p_3(d)) over (1le dle c); the diversity test has
already relaxed (d) up to (c). If the cover spans an
edge, choose one of its six possible positions and zero
out all exact sections using both its endpoints (including
(H)); ignoring any additional edges only raises this
bound.

The comparison requires no enumeration of the trees or
intersecting families. For (a), take the right endpoints
of constant runs in ((p_3,p_4,p_5)), with extra boundaries
8966 and 8987. Within any such run the bound grows with
(a) and the upper range for (b) only expands. For (b,c),
similarly take right endpoints of constant runs of ((p_3,p_4)),
including the last allowed point of each restricted range.
The diversity filter only becomes weaker as one increases
either coordinate inside a run. The same holds for the cap
on (d+p_3(d)), a cumulative maximum. Thus endpoints give
a safe upper bound on every integer choice.

The independent-cover integer bound is 53,115; with a pair
edge in the cover it is at most 52,840. Both are less than
the universal leaf lower bound (\binom{25}5=53,130).
The dependency-free verifier is
`verify-rank6-order31-tau4.py`. It also independently checks
every computed lex rank against list order and verifies the
direct intersection counts for the first one and three
five-sets at all three relevant tail ranks.
