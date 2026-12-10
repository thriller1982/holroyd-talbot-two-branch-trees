# A finite, all-rank true-label theorem for arm-dominated double forks

Let the two forks have any numbers (at least two each) of arms,
all of length at least two; let n>=2 be the number of internal
bridge vertices, m the total number of arms, and A the number of
vertices on the arms (not counting either fork). Write
r_* = floor(mu(T)/2). Use either c=2 or c=3 and set

   B_2 = sum_a (ell_a-floor(ell_a/3)),  B_3 = A,
   D_* = B_c + 2c-3 - (c+1)r_*.

Either D_*>=m, or A>=160 and D_*>=6, suffices for the
maximum true star to bound every intersecting independent-r
family at **every** 1<=r<=r_*. Arm lengths and fork degrees
can be unequal and unbounded. This is a finite inequality,
not an asymptotic rank conclusion. It uses no product coupling
or diversity theorem. Cases n<2 or with a one-edge arm are
handled separately in CHECKPOINT. There is no claim for
all other graphs.

The two-edge consequence is especially simple: for m>=80
the whole legal rank interval is proved whenever n<=m-12
(previous estimate required a gap of order log m).
For wholly general arm lengths and A>=160, either of these
practical sufficient conditions works:

   A >= 2m+2n+21, or n <= U+2E-16,
   U=sum_a ceil((ell_a-1)/3), E=#{a : ell_a=1 mod 3}.

## 1. Reduce to exact, completely literal traces

Use the weighted arm erasure in CHECKPOINT §§15–16. It applies
for arbitrary branch degrees, retains two genuinely present
preferred leaves plus all genuine bridge vertices, and yields
an intersecting weighted trace family without losing weight.
Do not compress the bridge or introduce virtual labels.
Write W(Q) for the number of completions of an exact trace Q,
so that all forbidden marked leaves are explicitly excluded.
If Q is not an independent mask or |Q|>r, W(Q)=0 and all
its supersets also have zero weight.

For an independent trace Q, let B_Q be the disjoint path
forest on the available true arm vertices with no hub selected.
An unselected marked leaf is removed, whereas a selected one
and its parent are removed (its selected unit is in |Q|).
Hence |B_Q|>=A-4. For a state S of selected actual hubs,
write s=|S|. Such a state must be allowed by the fixed bridge
trace; the allowed state subsets can only decrease when Q
increases. The residual forest B_(Q,S) is obtained from B_Q
by deleting d<=m arm-first endpoints, at most one per arm,
with empties discarded. Its contribution to W(Q) is the
coefficient of degree r-|Q|-s of its independence polynomial.
These are exact counts on path forests, including empty paths.

If Q is increased by one allowed label, the available forests
only shrink and the remaining rank falls by one. Thus it suffices
to show, for j=r-|Q|-1 (so j<=r-2 for nonempty Q), that
   sum_S I_(j+1-s)(B_(Q,S)) >= sum_S I_(j-s)(B_(Q,S)).
This comparison keeps the old Q and all its old hub states
on both sides. Terms at negative ranks are zero.
For j<0 the inequality holds immediately.

## 2. Positive 00 growth and a *fractional* bound on negative increments

For a path forest H let B_2(H) be its Lambda (sum over its
components), and B_3(H)=|H|. Every independent h-set of H
has at least B_c(H)-c h extensions by one point (CHECKPOINT §2
for c=2, closed-neighborhood counting for c=3). Each extension
has exactly h+1 inverse deletions. Removing a path endpoint
decreases either B_c by at most one. Set
D=B_c+2c-3-(c+1)r>=D_*.

For all j<=r-2 the 00 coefficient increment is at least
   (B_c(B_Q)-(c+1)j-1)/(j+1) I_j(B_Q)
   >= D/(j+1) I_j(B_Q).
In a nonzero state S with s>=1, at h=j-s>=0 the old
coefficient's possible relative loss is at most
   (d-D-(c+1)s)_+/(h+1),
by the same extension count after deleting d endpoints.
Thus every state with d<=D is nondecreasing. This suffices
alone if D>=m. Negative h is harmless by the zero convention.

For the other condition, all states are nondecreasing if
j<A/8-2 by the raw vertex extension bound: their forests
have order >=A-4-m>=A/2-4>4h+1. For j>=A/8-2 any state
that might decline has h=j-s>=A/8-4>=A/10>=16. Hence
(j+1)/(h+1)<=1+2/17<9/8.

In a path forest on b vertices, under the uniform independent
h-layer the probability a specified endpoint (including an
isolate) is occupied is at least h/(b+h). To see this,
partition the layer into C containing the point, V containing
its unique neighbor, and U containing neither. The neighbor
swap injects V into C. For U one may drop any member and put
in the endpoint; each target in C has at most b-h preimages
under that operation. Thus |V|<=|C| and h|U|<=(b-h)|C|.

Delete the d endpoints one at a time; each remains an endpoint
until deleted, and the conditional law of sets avoiding the
already deleted points is the uniform exact h-layer of the
remaining forest. If that layer vanishes the desired upper
bound is automatic. Since b<=A, a deletion loses at least
1/11 of every surviving layer count. Writing q=10/11,
   I_h(B_(Q,S)) <= q^d I_h(B_Q) <= q^d I_j(B_Q).
The last comparison uses the 00 growth at all steps up to j.

The point is to pay only the *negative increment*, not the
whole old coefficient. For each positive integer t, t q^t<4:
the successive ratios are greater than one for t<10 and at
most one afterward, and 10q^10<4. With t=d-D-(c+1)s
and (c+1)s>=3, a state's loss is therefore bounded above by
   (9/8) 4 q^(D+3)/(j+1) I_j(B_Q).
The sum across at most three such states is at most
   (27/2) q^(D+3)/(j+1) I_j(B_Q).
For D>=6, (27/2)q^(D+3)<6<=D (check at D=6);
hence the positive 00 increment pays for every state at once.
This proves the exact inequalities without logarithmic slack.

## 3. Consequence for intersecting families

The true exact trace weight is nonincreasing under inclusion
on nonempty masks; assign the empty mask the maximum weight
if desired, as neither a star nor the intersecting family
contains it. Apply the weighted Kleitman bound (Chang–Liu–Liu,
arXiv:2609.19123v1, Prop. 5.3). Each star on this board is
a real original vertex star with exactly its original count.
There is no virtual-centre correction. This proves the
stated conclusion simultaneously for every legal rank.

To get simpler sufficient conditions, select both forks and
independently dominate each remaining arm and the bridge:
   mu(T) <= 2+U+ceil((n-2)/3) <= 2+U+n/3 (n>=2).
Since U<=(A+m)/3, D_* for c=3 is at least
(A-2m-2n)/3-1. For c=2 use B_2=2U+E to get D_*
at least (U+2E-n)/2-2. For all two-edge arms use the
exact mu(T)=m+ceil(n/3) (see ALL-DEPTH-TWO notes), giving
D_* for c=2 at least (m-n)/2. A=2m there.

## 4. Why this need not apply to a very long bridge

The real-label weight need not in general be nonincreasing.
Take exactly two two-edge arms at each fork and n=40, where
mu(T)=4+ceil(40/3)=18. At the legal r=9 the trace
Q={x1,x3,x5,x40} excludes both hubs; its arm layer has rank 5
and capacity only 4, so W(Q)=0. Adding the real flag x7 leaves
a rank-4 arm layer of positive weight. Thus even a clean
compressed true board requires a different inequality when
the bridge can carry much of the rank. This is a failure of
a method, not a counterexample to Holroyd–Talbot.
