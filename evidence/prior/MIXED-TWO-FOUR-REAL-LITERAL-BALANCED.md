# Mixed two/four arms: a real-bridge, simultaneous-rank corridor

Assume \(n\ge1\) internal bridge vertices throughout this corridor.
When \(n=1\) the two endpoint bits coincide. The adjacent-hub
case \(n=0\) was disposed of in CHECKPOINT §14. For clarity,
at \(n=0\) write the two side factors at endpoint bit zero
as \(U_i+H_i\), with \(H_i\) the hub-selected summand including
its factor of \(x\). The joint factor is
\((U_1+H_1)(U_2+H_2)-H_1H_2\), since the hubs are adjacent.
For sides (2,4) and (2,2) with the marked leaves forbidden,
the degree-two coefficient is 36. The uncorrected 37 counts
the hub pair once.

For a double-fork tree with \(m\) actual arms of length two or
four, with \(v\ge1\) four-edge arms, define
\[
 R_0=\left\lfloor\frac{4m+3v+5-\mathbf1_{v=1}}6\right\rfloor.
\]
At every legal rank \(1\le r\le R_0\) the true maximum
star bound holds. In particular it holds throughout the legal
range whenever the actual \(r_*\) is at most \(R_0\).
The result for \(m\ge61\) is subsumed by the existing arbitrary
arm-length theorem, so only \(4\le m\le60\) is checked here.
This includes balanced and unbalanced forks and requires no
assumption about the family or about omitted bridge marks.

**Exact polynomial of a hidden side.** Retain the entire real
bridge and one true leaf on a longest arm per side. Use \(e\)
for its bridge endpoint's present bit and \(l\) for the
marked leaf's present bit. With marked arm length \(L\) and
the multiset \(\mathcal A\) of other arms, its hidden completion
polynomial is
\[
 S_{e,l}(x)=P_{L-1-l}(x)\prod_{a\in\mathcal A}P_a(x)
 +(1-e)x P_{\max(0,L-2-l)}(x)\prod_{a\in\mathcal A}P_{a-1}(x).
\]
Here \(P_i\) is the independent-set polynomial of the actual
\(i\)-vertex path. The two summands are the unselected and
selected hub sectors, respectively. If the chosen leaf
belongs to a two-edge arm, the two deletions can both hit its
one remaining parent, explaining the maximum with zero.
Choosing \(e\) or \(l\) can only decrease this polynomial
coefficientwise.

The verifier certifies that all eligible single-side
polynomials are log-concave with strictly positive support
until their degrees. This suffices for log-concavity of the
product: the upper Toeplitz matrix \(A_{ij}=a_{j-i}\) for a
coefficient sequence has nonnegative two-by-two minors
when successive positive ratios are nonincreasing and its
support is an interval. The corresponding convolution
matrix is the product of the two Toeplitz matrices, so its
two-by-two minors are nonnegative by Cauchy–Binet (restrict
to finite rows and columns containing their finite
nonzero terms). Thus only one adjacent-coefficient
comparison is required to certify growth all the way
through the target degree. At each pair of side types
and four actual bits \(e,l,f,t\), check the single
inequality at \(k=R_0-\max(1,e+l+f+t)\). This yields
nonincreasing completion weights as real nonempty traces
grow, and weighted Kleitman plus true arm erasure gives
the stated star bound. An empty trace cannot belong to
a nonempty intersecting projection. No intersecting
families or ranks are enumerated by this certificate.

Independent exact arithmetic replay checked 7,068 side
polynomial supports/log-concavities and 4,984,752 top
adjacent-coefficient inequalities; at most 512 MiB/25 CPU
seconds per shard. Replay with
\`python verify-mixed-real-literal-balanced.py LO HI\`
for (4,28), (29,40), (41,48), (49,54), (55,57), (58,60).
The added correction when \(v=1\) is necessary for this
particular sufficient envelope: \(m=13\), four arms on
the sole length-four side with its mark present, no other
marks, has a negative increment at the uncorrected top.
No Lean or global solution asserted.
