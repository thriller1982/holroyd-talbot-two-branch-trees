# A finite exact true-trace bound through D=0 for two-edge arms

**Theorem.** Suppose all arms of the double-fork tree have
length two, and m is their total count. If the top legal rank
r_* satisfies `3r_*<=2m+2`, the true maximum-star bound
holds at **all** its legal ranks. No size, symmetry, or
covering restriction. In particular it holds whenever the
internal bridge order n is <=m+3, improving the earlier
m>=80, n<=m-12 arm-dominated sufficient condition.

The fix is to count negative state increments jointly on
literal traces using two exact pieces of extra slack: a
matching partition's sharper endpoint deletion estimate,
and the contribution of the already existing true
single-slot arms to one-point extensions. No bridge label
is virtualized. The small parameter exceptions are checked
by invariant coefficient arithmetic, NOT enumeration of
intersecting families or of tree models.

## 1. Endpoint occupancy from pair capacity (general lemma)

Let H be any path forest, and M=sum ceil(L_i/2), the
number of slots in a partition into actual adjacent pairs
plus at most one singleton per component. For an available
physical endpoint v of a component, pair it with its unique
neighbor (if it has one); choose the other pairs arbitrarily
along the remaining paths. In the exact independent h-layer,
C consists of sets containing v, V of those containing its
partner, U of those containing neither. Swapping the partner
to v is valid, so |V|<=|C|. From each U member drop any of
its h points then add v. For each resulting C member an
inverse is chosen from at most 2(M-h) actual vertices
because every occupied pair slot forbids any other rank
point in the same slot. Thus h|U|<=2(M-h)|C| and
`Pr(v present)>=h/(2M)`. For an isolate the same
argument leaves no V and gives the stronger h/|H| bound
using unpaired sites for inverse moves.
This is finite, including truncated path components.
Every arm in the two-edge tree has one slot; after any
endpoint deletions within the arms M<=m. Consequently
d sequential actual endpoint deletions at a fixed h-layer
cost a factor at most `(1-h/(2m))^d`.

## 2. Literal trace and exact increments

Use the usual true arm erasure, retaining both marked
physical leaves and the entire bridge. For nonempty Q put
q=|Q|, l=# marked leaves in Q and j=r-q-1. Let H_0 be the
00 tail forest on the arms; it has m-2 two-vertex paths
and 2-l isolates. For fixed chosen hub state of size s,
suppose d endpoints were deleted, w of them marked
parent isolates. The remaining forest has
```
   e=m-2-(d-w) edge slots and i=2-l+d-2w isolates.
```
Here w<=s. Once a true bridge endpoint is selected,
s containing its neighboring hub is inadmissible;
no previously inadmissible state becomes admissible under
trace inclusion. For a compatible state h=j-s and
```
 (h+1) I_(h+1)(H_s)/I_h(H_s)
     = 2m-2-l-d-2h + E_h[# selected isolates].             (1)
```
Each rank h independent set closes two vertices per
occupied edge and one per occupied isolate. The equality
is by counting one-point extensions and their h+1 deletions
when I_h>0; otherwise its increment is nonnegative.

Put D=2m+2-3r_* and D_Q=2m-3r+3q-l. For nonempty Q,
D_Q>=D. The 00 coefficient increment is at least
((D_Q+E_j[# selected isolates])I_j(H_0)/(j+1)).
This also yields nondecreasing 00 coefficients at all
earlier nonnegative ranks; handle j<0 directly. For a hub
state with possible negative increment the bound on its
loss in units I_j(H_0)/(j+1) is
```
 (d-D_Q-3s-E_h[#iso])_+ * (1+s/(h+1))*(1-h/(2m))^d .       (2)
```
Use I_h(H_0)<=I_j(H_0) and the true sequential endpoint
deletion lemma. The isolate term is at least i*h/|H_s|.
An additional necessary condition for a loss is
```
 h > mean_(x=1)(|I(H_s)|)-1
   = (4m-8-3l-d-2w)/6 .
```
This follows from Darroch and coefficient log concavity:
a strict decline forces every mode to be <=h. The mean is
2e/3+i/2. If desired the use of Darroch can be replaced
by the exact finite coefficients for the small scalar cases;
the large-case implication applies uniformly in rank.

## 3. Pay the deficits for D_Q>=2

In a losing state h>m/2-3 by l<=2,w<=s<=2,d<=m.
For m>=30 this gives h/(2m)>=1/5 and h+1>=14.
Drop the favorable isolate expectation in (2). Let
q0=4/5, C=max_t t q0^t=4 q0^4, also attained at 5.
The combined loss coefficient is at most
```
    C[(15/7)q0^(D_Q+3)+(8/7)q0^(D_Q+6)] < D_Q
```
by checking D_Q=2, with LHS decreasing afterward.
For m<30, w and l are worst bounded by s and 2, so put
h_min=max(0,floor((4m-14-d-2s)/6)+1). Maximize (2)
with no isolate correction over 0<=d<=a or b for the
one-hub sectors, and over 0<=d<=m for the double
sector. The exact small invariant check in the script
bounds total by <2, for D_Q=2 which is worst. Values
h<0 have no negative increments and do not enter.

## 4. Pay D_Q=0 or 1 at the only eligible masks

If D>=0 but D_Q<=1, necessarily r=r_* and q=1.
When D=1 the only such mask is a single marked leaf
(D_Q=1). When D=0, q=1 and l=1 or 0 give respectively
D_Q=0 or 1. Thus this critical case is an exact
singleton calculation, not a rank-by-rank proof.
The corresponding top ranks obey
```
    D=0: m=3k+2,r_*=2k+2,j=2k;
    D=1: m=3k+1,r_*=2k+1,j=2k-1.
```
For m>=64, in these cases h/(2m)>=5/16 for a one-hub
state, >=3/10 in a two-hub state. In (2), a one-hub
state's expectation is at least (d-1)*5/16, so its
loss is at most
```
    (37/36)*((11d-43)/16)_+ * (11/16)^d.
```
The maximum is attained at the integer d=7 by successive
ratios. In a double-hub state d>=m-2>=62, so bound
its loss by (53/50)*62*(7/10)^62 (the product d*(7/10)^d
is decreasing in this range). Combined these three losses
are <.33. In the D=0,l=1 case the SINGLE remaining 00
isolate has expected occupation >= j/(2m-3)>.33.
In the other two cases D_Q=1 already suffices. For m<64
the two possible singleton types and selected sides are
checked by direct exact coefficients of
(1+2x)^e(1+x)^i at this *single symbolic top-rank
formula*. This is a small table of invariant inequalities,
not a separate enumeration and proof at each rank.
All possible allowed hub masks are covered (if a
bridge singleton, either all states, or the two states
excluding one hub; leaf singleton allows all).

We have therefore proved the full decreasing-weight
criterion for every nonempty trace. Apply weighted
Kleitman and obtain a genuinely real maximum star bound.
The conclusion n<=m+3 follows directly from
mu=m+ceil(n/3), considering m mod 3.
