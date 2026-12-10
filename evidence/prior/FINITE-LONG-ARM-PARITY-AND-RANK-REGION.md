# Finite all-rank reduction: eliminate odd arms, long arms, and high relative rank

**Theorem.** Let T be a double-fork tree, n its number of
actual internal bridge vertices, and r_* = floor(mu(T)/2).
The non-strict Holroyd–Talbot bound holds in T at **every**
legal rank whenever ANY of the following holds:

1. T has an odd arm;
2. T has an arm longer than n (of either parity);
3. r_* >= n+3.

There is no sufficiently-large requirement in these three
claims. The proof uses the earlier true arm erasure and
weighted Kleitman. It has at most a tiny scalar inequality
certificate, NOT a census of trees, ranks, or families.
In particular any unresolved T can be taken to have all
EVEN arms, each at most n, n>=9, r_*<=n+2. Its potentially
unresolved legal r also satisfies every arm length <=r-2,
by the exact virtual/real star equality in lower degrees.

## 1. Uniform 00 liquidity for r_* >= n+3

Cases n<=8 and one-edge arms have the prior complete short
bridge / short-leaf results. So take n>=9, all arms>=2.
Use A for number of arm vertices, m for number of arms,
U=sum_i ceil((ell_i-1)/3), E=number of lengths 1 mod3,
and b=floor(n/3). The standard independent domination
bound by choosing both real forks is mu<=U+b+2.
Our assumption gives U>=2n+4-b, hence U>=19 and A>=2U>=38.
After true arm erasure retain all bridge vertices literally
and the two preferred actual leaves, as in ARM-DOMINATED-
TRUE-BOARD. No bridge is virtually labeled.

Put D=2U+E+1-3r_* (the earlier B_2 slack). Always
 D >= (U-3b)/2 + E - 2 >= n-2b+E.
If n=3b and E<=1, use the sharper one-fork bound mu<=U+b+1
(choose the E side if needed, dominate the remaining
bridge by b points with the far endpoint). If n=3b+1
and E=0, use the no-fork optimum-bridge upper bound
mu<=U+b+1 (the two endpoints of the bridge are selected).
Either improves the preceding real lower bound on D by
3/2. These bounds are enough to ensure D>=5.
Moreover D=5 is possible only in these invariant tuples
(n,U,E,r_*):
```
 (9,20,0,12), (9,19,2,12), (10,21,1,13), (11,23,0,14).
```
To verify exhaustion: for n>=16 the base n-2b is at
least 6; n=12,15 are multiples of three handled by E>=2
or the sharper bound, n=14 has base 6, and n=13 either
E>=1 or the sharper bound. For n=9,10,11 use the stated
lower bound on U and the integer upper bound on r_* (with
the sharper mu bounds when indicated); increasing U by two
increases the lower bound on D by one. The displayed
tuples are only numerical candidates, not an assertion
that each is realizable.

## 2. Bound only actual negative increments

For a fixed nonempty exact trace Q set j=r-|Q|-1<=r_*-2.
When comparing the same tail forest's layers at h=j-s and
h+1 in a hub state of size s, let d be its number of actually
deleted path endpoints relative to 00. There are at most
a left, b_right right, a+b_right=m in both states. Do not
confuse b_right with b=floor(n/3). In particular d<=m<=A/2.
As in ARM-DOMINATED §2, the positive 00 increment is at
least D I_j/(j+1), with I_j on the 00 forest. A state's
possible negative increment (absolute size) is at most
```
 (d-D-3s)_+ I_h(H_S)/(h+1).
```
If a loss is actually possible, raw vertex extension
also forces 4h>|H_S|-1>=A-5-d; otherwise its next layer
would be at least as large. Thus
 h >= h_min(A,d) = floor((A-5-d)/4)+1.
In particular 8h>A-10, i.e. A<=8h+9, and A>=38 gives h>=4.
Sequential true endpoint deletion at exact layer h bounds
`I_h(H_S)<= (A/(A+h))^d I_h(H_00)<= (A/(A+h))^d I_j`.
(Available degree-one endpoint occupancy >= h/(A+h);
the 00 increasing coefficients up to j come from D>=5.)

Dividing the loss by I_j/(j+1), its coefficient is at most
```
 (d-D-3s)_+ * (1+s/(h+1)) * (A/(A+h))^d.            (2)
```
For D>=6 set q=41/45. Indeed A/(A+h)<= (8h+9)/(9h+9)
<=41/45 for h>=4. Let C=max_{i>=0} i q^i, attained at i=11
by the consecutive ratios. The sum of both one-hub and
the single two-hub loss bounds in (2) is at most
```
      C [ (12/5) q^(D+3) + (7/5) q^(D+6)] < D.
```
The rational check at D=6 suffices (the left decreases).
Thus 00 pays all possible declines.

For D=5, the four invariant tuples above give U<=23,
m<=U<=23, 38<=A<=3U+E<=69 (A=3U+E-#lengths_2mod3).
Use (2) with h=h_min(A,d), which can only increase the
bound because both h factors decrease. For either chosen
side capped at a arms use max over 0<=d<=a; similarly
other side and both. The enclosed finite scalar audit
checks every integer 38<=A<=69 and pair a,b_right>=2,
a+b_right<=min(23,floor(A/2)), using no tree or rank
enumeration. This uniform bound is also strictly below 5.
If desired the resulting worst scalar fraction can be
used as a single coarse constant in the paper.

Therefore the true exact trace weights are decreasing
under nonempty inclusion, throughout all legal ranks;
nesting forests and losing one rank unit is the same
as in the earlier arm-dominated argument. Assign the
empty mask at least the largest nonempty weight.
Weighted Kleitman bounds the full intersecting trace
family by a true real star. This proves case 3.

## 3. Recover the odd-or-long finite cases

If any odd arm has length <=n, its true leaf star
already dominates the exact common virtual cap by the
coefficient parity formula in ALL-RANK-FOUR-PORT.
If there is an arm of length ell>n, and r_*>=n+3,
case 3 applies. Otherwise r<=n+2, and the same exact
comparison for ell>n gives equality of that leaf star
to the virtual cap through rank n+2: after omitting the
selected factor, the signed difference contains x^n
and two factors with zero constant terms. Thus the
virtual upper bound is actually achieved by a real
star for every legal rank in that case as well. This
proves cases 1 and 2, and the stated residual reduction.
