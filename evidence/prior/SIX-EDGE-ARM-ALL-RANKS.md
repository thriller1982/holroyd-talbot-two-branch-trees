# A true arm of length at least six gives all legal ranks

**Theorem.** A double-fork tree with an arm of length at least six
satisfies the non-strict Holroyd–Talbot bound simultaneously for every
legal rank. This is a combinatorial proof, not a Lean acceptance
claim. For longer arms, odd arms and the other standard shape
reductions use the previous theorems. In the actual residual it
suffices to take even arms of lengths 2, 4 and 6, at least one
length six, and \(n\ge9\). The exact parity formula gives the true
leaf attainment for \(r\le7\). The proof below treats \(r\ge10\)
uniformly by simultaneous order/rank bands and uses a finite
independent path-coefficient certificate for the two exceptional
small ranks, **not an enumeration of intersecting families**.

## 1. Real gap and initial reserve

Take the inward ports as before. Let \(H\) be the actual path
forest of all full arms except the marked length-six arm and
a bridge \(P_{n-8}\). The original nohub virtual-star forest
\(G_2\) contains \(H\), the actual removed \(P_6\), and a
disjoint \(P_5\) restored from the bridge with a spacer.
Consequently
\[
 V_0\ge[x^{r-1}]I(H;x)P_6P_5 .
\]
The product's coefficients are \(1,11,46,91,86,34,4\).
The old exact even-arm gap is bounded by the \(r-7\) layer
of \(H\) and its \(r-8\) layer in the far-hub-present case;
the latter also loses at least the two remote first endpoints.
Use \(\Lambda(H)\ge4r-12\) since the two removals cost at most
four each. Those two layers may be empty (negative ranks use
zero). In the \(r\ge10,N\le6r\) case the optional layer
factor is at most \((1-(r-8)/(6r))^2\): this is the true
even-arm swap lemma at rank \(r-8\) in \(H\) as it loses
intact even-arm endpoints. The shortened bridge and removed
marked arm only lower the order-plus-odd-component budget.
No rank shift is made when applying the endpoint deletion.

For a band \(R\le r\le T\), use the minimum endpoint value
\(g_i=\min\{(2R-8+2i)/(R-1-i),(2T-8+2i)/(T-1-i)\}\) as
the growth bound downwards from \(r-1-i\).
For \(r\ge50\) use the minimum of 2 and its \(r=50\) value
for each \(i\). Divide \(1+[(T-7)/(2T+4)]\) by
\(\sum_j Q_j\prod_{i=j}^5g_i\), including the optional
factor on just the second summand in the dense band.
Here \((T-7)/(2T+4)\) is precisely the uniform upper
\(I_{r-8}(H)/I_{r-7}(H)\). For an unbounded band use 1/2
instead of that ratio (maximum limit). These are upper
bounds on \(E/V_0\), \(E=V-M\); \(M\) is the true maximum.

The initial real matching deficit is \(D=I_{r-2}(G_6)\).
In \(G_2\) each independent \(r-2\)-set closes at least
\(2(r-2)-1\) real points (all intact arms even, at most
one odd bridge path). Thus its extension degree is at
most \(N-2r+3\), giving
\[
 D/V_0\ge\frac{r-1}{N-2r+3}(1+\lambda(t))^{-4},\qquad
 \lambda(t)=\min(1/2,t/(1-3t)),\quad t=r/N .
\]
Even ignoring the improvement over \((r-1)/N\), this is at
least \((1-1/r)(1/5)(2/3)^4\) on the non-sparse interval
\(1/12<t\le r/(4r-2)\).
Indeed \(t((1-3t)/(1-2t))^4\) on \([1/12,1/5]\)
has its minimum at an endpoint, by derivative sign
\(1-9t+6t^2\), and thereafter the half-ratio cap gives
an increasing expression. The scalar certificates give
\(D>(c+1)E\), both ends, with the same exact charge
\(c=5r+1\) for \(r\le23\) or \(c=1+3r/(r-23)\) for
\(r\ge24\). These charges come from the already proved
tight exchange (re-audited down to seven in
INWARD-LOCAL-GAIN-SEVEN-REDTEAM) and the visible-bridge
exchange, and are not an assumption
about physical cover numbers.

## 2. Uniform rank bands for the actual pair criteria

Use the physical bound for a near pair *with both virtual
flags absent*, and the already established state-specific
expectations on the old available 00 forest. The underlying
mixture kernels \(p_s(b)\) (numerator \(A\), denom base \(L\))
are exactly as in the marked-arm reinsertion proof. Improve
the sum by retaining the exact state-mixture denominator:
for any candidate excess \(\delta\) to \(p_0\), if
\[
 \sum_{s\ne0}\max_b
       \tau_s(b)(p_s(b)-p_0-\delta)_+ \le\delta ,
\]
then the whole probability is at most \(p_0+\delta\).
The compute loop simply picks a feasible rational
\(\delta\) by bisection and **checks the feasibility
inequality at the actual chosen upper endpoint**. This does
not use predicted histogram frequencies of families.
The finite arm-deletion scalar \(b\) is checked only up to
its largest threshold, as beyond both possible kernels are
one and the weight tail decreases.

The checked dense rank bands are
\([10,11],[12,13],[14,17],[18,19],[20,21],[22,23],[24,24],
[25,27],[28,29],[30,39],[40,49]\), then all \(r\ge50\) with
the fixed generic even-arm mixture lower endpoint 50. The
density endpoints for the dense checks are
\(3.75,4,4.25,4.5,4.6,4.65,4.7,4.75,4.8,4.85,4.9,4.95,
5,5.25,5.5,6\) for the ratio \(N/r\).
The same formulas apply simultaneously on the actual
inequality boxes, not merely to sample ranks or graphs.
For \(N/r\ge6\), divide at 7 and use the exact coarse
denominator mixtures with lower \(L=3r\) or \(4r\) and
the improved even-arm endpoint rate. Both
\(2J+P^*+(4c+1)E<V\) and the initial reserve hold in all
the indicated ranges. The terminal board monotonicity,
including the three-real-middle exception at \(n=9\),
uses the exact nonempty-mask net loss at most two and the
real independence surplus from the distinguished arm
(\(A/2-U\ge1\)). Its virtual singleton gap dominates the
small \(E\). Retain the usual real/capped center bounds
or subtract \(E\) from both unoccupied virtual singletons
in the noncentered case.

## 3. Exact small-rank bridge envelope, with no family enumeration

It remains only \(r=8,9\). Keep the same physical pair
and gain definitions, now \(c=5r+1\) (the real refunds
with this charge hold from rank seven). The sparse
range \(12r\le N\) was already solved. For \(6r\le N<12r\),
use the state-specific raw/order mixtures of §2 on the
order/rank bands [6,7], [7,8], [8,9], [9,10], [10,12],
with rank band [8,9]. Each gives
\(2J+P^*+(4c+1)E<V\) even with the gap bound from \(H\)
without lowering its second term.
For \(N\le6r\), the interval \(4r-2\le N\le6r\) contains
all possible orders. One need only use the following
explicit finite polynomial envelope.

For each \(N,n\) in this zone, the two sides are specified
by the counts of lengths 2,4,6, each with at least two
arms, at least one length six. Write their arrays
\(A=(a,b,c),B=(d,e,f)\), use \(A\le B\) lexicographically
to break the reflection, and impose precisely
\(N=n+2(a+d)+4(b+e)+6(c+f)\). The original exact \(\mu\)
formula is
\[
 U+\min_{s,t\in\{0,1\}}\left(
  s+t+(1-s)b+(1-t)e+
  \left\lceil(n-s-t+(1-s)[a+b=0]+(1-t)[d+e=0])/3\right\rceil
 \right),\quad U=a+b+2c+d+e+2f .
\]
This follows from the actual arm domination costs and
forcing at most two true bridge endpoints, as previously
proved. Filter \(2r\le\mu\) and the already resolved
\(r_*\ge n+3\) shapes. The checker uses only polys of
actual path components \(P_\ell\), substituting
\(P_{\ell-1}\) when its hub is selected.

Compute \(V,J\) with the true path factors
\(P_{n-2-s-t},P_{n-4-s-t}\) respectively and corresponding
rank \(r-1-s-t,r-2-s-t\). Compute a true **lower** bound
\(M_0\) on the actual maximum by the two true bridge-
endpoint stars and the actual leaf star of each present
arm length on each side. Its arm residue for a chosen
true leaf on a length-\(\ell\) arm is
\(P_{\max(0,\ell-2-s)}\), where \(s\) is its actual hub
selection. These are all original \(T\)-stars.
Set \(E_0=(V-M_0)_+\ge E\).
For each nonadjacent prospective real pair
\(x_i,x_j\), \(4\le i<j\le n-3\), form the true bridge
path mask: choose both, enforce the two actual predecessor
bits, remove the hub-blocked end positions and forbid
the two inward representations associated to these bits.
Remove the closed neighborhoods of all forced selections
and multiply the remaining true path polynomials.
Combine all hub/pred sectors and let \(P_0\) be the maximum
actual count (adjacent pairs count zero). This is precisely
the common bare cohort count upper, before either batch.
Then verify on these physical coefficient rows
\[
            2J+P_0+(4c+1)E_0<V,\quad
            I_{r-2}(G_6)>(c+1)E_0 .
\]
At \(n=9\), no further middle comparison is needed:
retaining all three gives the earlier true terminal board
and only the second inequality is required. The exact
certificate checks 50,872 original order/length profiles.
No families are generated. Its worst ratio of the first
left side to \(V\) (among the tested shapes, including
the optional n=9 ratio) is less than .575.

Finally the 00 singleton loss is still above \(E\) in
these two ranks. For one retained real middle use the
\(r-1\) ratio after six true deletions, at most \(7/10\)
when \(r\ge8\). For \(n=9\) use eight true deletions and
ratio at most \(7/8\); even
\((1/8)(8/15)^8V_0\) exceeds the gap upper of the exact
restored-path calculation over [8,9]. Combined with
the actual inherited endgame, this completes all legal
ranks for the six-edge case and hence the theorem.
