# The long marked-arm region: preserve an entire genuine witness

This is an unconditional whole-family result (no covering assumption)
on an infinite parameter region. Let each fork have degree three
(exactly two genuine arms), and let r>=131 be legal. Let n be the
number of internal bridge vertices, and let ell be the length of one
of the two preferred marked arms, under the preference in CHECKPOINT
§16. If

    min(ell,n) >= r/2,

then the non-strict Holroyd--Talbot bound holds for every intersecting
family at this rank. This can apply to four even arms, and includes
critical ranks. This is not a claim for arbitrary shorter arms or
for higher fork degree. The transport step uses the published
Kleitman theorem (Chang--Liu--Liu Prop. 5.3); there is no Lean claim.

## 1. Preserve one actual witness while sweeping every gap

Use the real arm reduction of CHECKPOINT §§15--16 with two preferred
leaf labels and all bridge vertices still real. Pick any actual
completion of any surviving trace. Let Z be all of its chosen bridge
vertices; |Z|<=r. If Z is empty, the unrestricted real-member
criterion in GENERAL-TRUE-STAR-ENDGAME already applies. Otherwise
keep every point of Z literal until the end.

Partition the unretained bridge vertices into open gaps between Z
and the two exterior intervals. Sweep the exterior intervals first,
as in DISTANT-DUAL-FORK-TWO-COVER §1: the left port depends on u,
the right on v, and the opposite hub is fixed in each sweep. If the
outside interval contains no vertex, retain no extra label. If its
only vertex is not in Z, keep it literally. The exterior flows
already have the four state counts with two arms on the far side;
deleting a selected far degree-three fork's actual neighbors trims
at most three in the independently proved Lambda budget. No
internal virtual predecessor has yet been introduced.

For a gap after predecessor z_i=x_i and before its next retained
point, keep its sole vertex literally if length one and use no
label if length zero. If length at least two, use the standard
virtual port equal to x_(i+1) when z_i is absent and x_(i+2)
when z_i is present. The same initial shift as DISTANT §1
preserves intersection even with the other already-formed labels:
the moved physical point is inside just this gap and changes no
other virtual representative. In a subsequent shift towards the
port, the run of hidden points moves one step entirely within that
gap, preserving all other labels, both actual hubs, and Z.

For the bad-component replacements, keep both actual hubs fixed.
In a fixed hub state with s chosen hubs, the actual available
path forest retains Lambda>=4r-2-3s. Removing the active real
point y leaves r-1-s selected nonhub points. Excluding y and the
bad neighbor's other labels costs at most r addable locations.
This last count remains true with arbitrarily many previously
introduced virtual predecessors:
- if addition of a literal predecessor z is legal, its old
  physical successor is absent, so no already-occupied port
  is lost when its representative switches;
- if it would newly create a forbidden port, the old forbidden
  representative was already unaddable (adjacent to the already
  occupied new representative). Swap that unused exclusion for
  excluding z. One new predecessor has only one such port, and
  different gaps use disjoint old representatives, so there is
  no duplicate charge.
Thus r-s addable locations remain. Inverses are at most r-s
because the added actual point and target reconstruct the original
source. The usual heavier-side replacement and trace erasure
therefore apply in every gap. Removing a lighter bad component
only deletes y-traces; shifts only move y-traces. The selected
witness, which meets no swept point or newly introduced port,
remains in the trace family. Its presence prohibits a virtual
common center. There are at most 2r+3 declared labels, including
the two marked leaves.

## 2. Statewise decreasing weights on the larger board

Fix a true hub state with s selected hubs and a legal nonempty
exact trace of q labels. Hidden completions are independent layers
in a path forest H. If T has D vertices, then

    N(H) >= D-2-(2r+3)-2q-3s.

The board declares at most 2r+3 vertices at the fixed choices
of predecessors. Each chosen literal/virtual flag adds at most
two extra deletions. A chosen predecessor moving a port one
position farther only blocks its old representative or retains
that same deletion and blocks a further neighbor. Adding flags
therefore only shrinks the residual forest at fixed hubs, and
cannot repair a previously inconsistent mask: in particular a
port switching forward moves toward the next real retained point,
not away from it. Hub selection additionally costs at most 3s.

CHECKPOINT §2 gives Lambda(T-{u,v})>=4r-2. This forest has at
most five paths and Lambda<= (2(D-2)+10)/3, so D>=6r-6.
Put j=r-q-s-1 (where j>=0). Then

    N(H) >= 4r-11-2q-3s >= 4j-7+2q+s.

The exact path-product inequality in INTERIOR-QUOTA §4 is

    (j+1) I_(j+1)/I_j >= N-3j + j^2/(N-j+c),

where c is the number of nonempty path components and I_j is
the j-th independent-set count. If N>=4j+1 the conclusion
I_(j+1)>=I_j is immediate. Otherwise N<=4j, c<=N, and the
bonus is at least j/7. In this case 2q+s<=7, and r>=131
implies j/7>=8-2q-s (indeed r>=57-13q-6s suffices).
This proves nonempty inclusion monotonicity at fixed hubs,
then after summing the states. Negative residual degrees or
illegal supersets have zero weight.

## 3. A singleton deficit beats the virtual excess even on this board

Each genuine label's ordinary unrestricted marginal is its
original actual star size (the other labels just partition it).
Each virtual marginal is the same V as in the two-end sweep.
For an interior port after x_i the star polynomial is

    F_L(i-1)F_R(n-i-2) + x F_L(i-2)F_R(n-i-3).

Split by x_i being absent/selected, then expand the two true
hub states. The path split identity
P_a P_b+x P_(a-1) P_(b-1)=P_(a+b+1) shows this is V.
At i=1 use F_L(-1)=A_L: choosing x_1 forbids u.
The same identity works with P_(-2)=0 and P_(-1)=1 for
that boundary. Literal short-gap labels are ordinary real
vertices, not assigned V.

For a legal pair containing any virtual flag, let H be its
00 hidden forest and put j=r-2. The singleton's 00 forest
contains H, hence its difference from the pair is at least
I_(j+1)(H)-I_j(H). Here N>=D-2r-9>=4j-7. If
N>=(33/8)j+1 the bare N-3j bound implies a ratio at
least 17/16. Otherwise c<=N gives N-j+c<=8j (j>=3),
hence the Cauchy term is at least j/8. Since j>=129,
(9j/8-7)/(j+1)>=17/16. Therefore every such singleton
difference is at least

    (1/16) binom(D-3r-6, r-2)

by the path lower bound on I_j(H). If the pair is illegal
use any legal comparison or directly the singleton: its
00-hub-state forest has at least as many available vertices
as the lower bound above and its relevant layer is higher by
one, so it also exceeds that bound.

Writing a_*=min(ell,n), GENERAL-TRUE-STAR-ENDGAME §2 gives
E=(V-S_T^r(z))_+ <= [x^(r-1-a_*)](1+x)^2 U for that marked z.
The polynomial on the right is coefficientwise dominated by
(1+x)^D; in fact U omits two vertices on each marked arm and
three bridge positions. Since a_*>=r/2, E<=binom(D,floor(r/2)).
This is below the preceding singleton difference. Indeed the
ratio binom(D-3r-6,r-2)/binom(D,floor(r/2)) increases with D:
compare the log derivatives of the two products, matching each
denominator factor to the corresponding smaller numerator factor
(the numerator also has more factors). At D=6r-6 the numerator
is at least binom(3r,r)/(2*3^12), since
r(r-1)(2r)_10/(3r)_12 >=1/(2*3^12) for r>=12.
A binomial mode bound gives binom(3r,r)>=(27/4)^r/(3r+1).
Evaluating the denominator's binomial generating sum at x=1/11
bounds it by (12^6/11^(11/2))^r. The ratio of the two exponential
bases exceeds 6/5, and (6/5)^131 >
32*3^12*(3*131+1); the exponential/polynomial ratio then
increases. Hence the singleton slack exceeds E uniformly.

## 4. Recover a genuine maximum star

If the final family is centered at a real label, its weight
is at most that true star. Otherwise it has no common label
(there is a retained witness avoiding every virtual flag).
Its maximal abstract intersecting extension cannot contain
a singleton. By the Kleitman transport verified in
WEIGHTED-TRACE-TRANSPORT-LITERATURE, every source can be
split among its subsets with convex-combination star
capacities. For every virtual singleton its capacity is
either unused or supplied only by proper supersets; in
either event save E per unit of that singleton capacity
because of §3. Summing these disjoint singleton savings
lowers each virtual reference cap from V to V-E, which
is at most the true maximum. Each real reference cap is
already a true star. Thus the original family has the required
bound. No assumption of small covering number or about the
dual-fork population was used.

## 5. Stronger criterion using actual witness length and path excess

The condition min(ell,n)>=r/2 can be weakened:
if there is a genuine post-arm-reduction witness with a chosen
bridge vertices, it suffices that

    a_* = min(ell,n) >= 2a/5 + 4,                         (A)

still for every legal r>=131. In particular a_*>=2r/5+4
works for every family without any witness assumption.

In §2 the count of declared vertices is at most 2a+3 instead
of 2r+3, so all monotonicity arguments still apply. In §3 the
singleton slack is at least (1/16) binom(D-2a-r-6,r-2).
For the positive virtual excess, use that the chosen side
has only one other genuine arm of length ell_0, so its
A_0-C_0 factor is x P_(ell_0-2). The exact star differences
yield

    E <= [x^(r-a_*-2)] P_(D-2a_*-2)
       = binom(D-a_*-r+1,r-a_*-2).                       (B)

When the lower coefficient is negative, E=0 and there is
nothing to compare. For ell<n, after the explicit
x^(ell+1) factor, dominate the transfer F_R(n-ell-2)
by A_R P_(n-ell-1). The actual residual path product has
at most four paths and D-2ell-5 vertices; embedding it in a
single path by inserting one absent separator between each
pair of its paths gives the envelope in (B). For ell=n,
the comparison uses P_(ell_0-2) C_R on D-2n-6 vertices
and at most three paths. For ell>n, keep the positive one
of P_(ell_0-2) A_R P_(ell-n-2) and
P_(ell_0-2) C_R P_(ell-n-1) after the x^(n+1)
factor in the signed difference. Each product has at most
four components and D-2n-5 vertices or fewer, including
the ell=n+1 convention P_(-1)=1.

Let M=D-r+1 and k=r-2. Divide both binomial bounds by
binom(M,k). As D>=6r-6, k/M<=1/5, and (B)'s ratio is
at most (1/5)^a_*. For the slack numerator the ratio is
the product of the first 2a+7 factors

    L_i=(M-k-i)/(M-i)    (0<=i<2a+7).

The first seven are each at least 37/50. The remaining
2a factors have mean log at least the mean log of the
first 2r factors starting at i=7, by monotonicity in i.
Take M=5r-5 for a lower bound. Since the summand is
decreasing in i, a right-shifted integral from i=7
to 2r+7 lower bounds the latter sum. Set i=7+rt,
0<=t<=2. Then

    L_(7+rt) >= (4-t-10/r)/(5-t-12/r)
              >= (126/127)*(4-t)/(5-t)

for r>=131. For the last inequality the fractional error
is (2+2t)/(r(4-t)(5-t-12/r)), at most 1/(r-4)<=1/127.
Exponentiating the integral gives

    product_(i=7..2a+6) L_i
      >= ((126/127)^2 * 1728/3125)^a
      >= 5^(-2a/5).

Indeed the continuously integrated log of (4-t)/(5-t)
on [0,2] is log(1728/3125), and raising the last rational
inequality to the fifth power verifies it exactly.
Also (37/50)^7 >= 16/5^4. Thus the singleton slack
divided by binom(M,k) is at least 5^(-4-2a/5), which
dominates (B)'s ratio under (A). The witness transport
then proves the genuine full-family bound as before.

## 6. Short-arm negative control for the same single-mask debit

Take the critical all-two-edge symmetric graph with n=6r-12.
Retain the r genuine positions x_1,x_4,...,x_(3r-2) of a real
independent r-set; every interior gap contains exactly two
positions and hence one virtual label. There is also the right
exterior virtual port. The board declares exactly 2r+2 labels
including L,R. For a virtual singleton, its exact hidden
weight in each of four hub states is bounded above by
binom(4r,r-1), ignoring edges and the extra exclusions of
selected flags. Hence its full weight is at most four times
this bound. But the true virtual excess is
[x^(r-4)]F_R(n-4)>=binom(5r-11,r-4), exponentially larger
than the entire singleton weight for large r. This follows
from the binomial exponential bases 4^4/3^3 < 5^5/4^4.
Thus even an *unused* virtual singleton cannot pay all of E
on such a large board. This falsifies that one-slot extension
of the proof to short arms, not any original-graph inequality.

The most promising remaining target is to charge the same
E across multiple masks using genuine parent-free and
parent-containing slot families. The known arbitrary-board
Kleitman transport supplies existence but does not stipulate
how much of each non-singleton target is unused; in that
step one must retain actual lifted tail restrictions.
