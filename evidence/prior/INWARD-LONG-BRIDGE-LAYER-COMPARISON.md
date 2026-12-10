# Five-times-arm strip and an explicit all-rank long-board band

**Theorem.** A double-fork tree with \(m\) arms satisfies the
true non-strict Holroyd–Talbot bound at every legal \(r\ge5m\)
if either it has an arm of length other than two, or at least
one side has at least 35 arms in the all-two-edge case. Consequently the entire legal
rank interval holds under \(N\ge60m\) for the same graph
classes, where \(N\) is nonfork order. There is no lower
bound on \(m\) in the arm-length alternative. For the all-two-
edge class \(m\ge69\) suffices for the large-side alternative.
This substantially improves the earlier 160-arm, \(N\ge1000m\)
long-board strip. It is not a statement about shorter boards
of moderate degrees that lack either sufficient hypothesis.

Use previous exact shape reductions, so all arms are even
with lengths at least two and at most \(n\), \(n\ge9\).
If the first alternative applies, one can take an even arm
of length at least four. If \(12r\le N\) use the preceding
new sparse result. Otherwise write \(t=r/N>1/12\), and use
the same physical two inward ports, with all notation as in
INWARD-PORT-PREDECESSOR-REFUND-ALL-EVEN. In particular
\(V_0=I_{r-1}(G_2)\), and \(D=I_{r-2}(G_6)\) is a real
initial missing count for either port. The other assumptions
give \(r\ge5m\ge20\) and \(N\ge6r-m-2\ge29r/5-2\).

## 1. Growth and joint count

Use fixed actual hub state one-insertion flows, allowing
insertion of empty real predecessors as in the main inward
proof (the one-label-one-exclusion argument applies). Their
degree is at least \(N-4r+3+2s-a_S\), at most \(r\) inverses,
with \(a_S-2s\le m-4\). Indeed if \(s=2\) equality holds; if
\(s=1\) the opposite fork has at least two arms; for \(s=0\)
it follows from \(m\ge4\). Hence choose \(\gamma=8/5\),
\(c=8/3\), since the degree is at least \(2r-2m+5\).
No extra terms or backups are needed here.

For the conditional joint comparison use the deletion
counts of the main inward proof: after fixing actual hub
state, both predecessors and first virtual port, the raw
denominator for the odds of the second point is at least
\(N-a_S-3r+1\), and the post-conditioning rank \(k\)
satisfies \(r-5\le k\le r-1\). There is one genuine available
neighbor of that representative. For an actual pair of
real sweep ends with separation at least three, the same
growth bound applies and \(r-3\le k\le r-1\), with two
genuine neighbors. Use the actual endpoint absence factor
\(N/(N+k-1)\) for each of the neighbors. The raw denominator
is at least \((13/5)r-1\), so the coefficient-ratio part
of the odds is at most \(5/13\).
When \(N\le7r\), the endpoint factors are at most \(10/11\)
for one neighbor in the virtual case, or \(35/39\) each
in the real two-neighbor case, using \(r\ge20\).
When \(N\ge7r\), the raw denominator already gives odds
at most \(5/19\), without using the neighbor factor.
It follows that \(J/V\le13/50\) and \(P/M\le6/25\)
for the true joint and pair counts used by whole-batch
invariance.

## 2. Exact ratio advantage in a collection of paths

For a path forest of order \(U\) with at most \(b\) nonempty
paths, the mean number of extensions of an independent
\(j\)-set to the next layer is at least
\[
           U-3j+j^2/(U-j+b).
\]
Indeed conditional on all component ranks \(j_i\), the
mean on path \(i\) of order \(U_i\) is
\(U_i-3j_i+j_i(j_i+1)/(U_i-j_i+1)\), by the path binomial
formula. Cauchy lower bounds the sum of last terms by the
displayed quadratic fraction. The bound increases with
\(U\ge2j\) and decreases with \(j\le U/2\) at fixed order
(the last fraction's derivative in \(j\) is at most three).
Consequently the upper consecutive ratios of \(G_2\)
through rank \(r-1\), and of its up-to-four-endpoint
deletions through rank \(r-2\), are at most \(1/3\):
- In \(G_2\) use \(j=r-2,\ U\ge29r/5-4,\ b\le r/5+1\);
  the lower extension bound is at least
  \(14r/5+2+(r-2)^2/(5r)>3(r-1)\).
- With up to four endpoints deleted use \(j=r-3\),
  \(U\ge29r/5-8,\ b\le r/5+1\); the bound is at least
  \(14r/5+1+(r-3)^2/(5r)>3(r-2)\).
The earlier terms also have these ratio bounds, including
path rank zero. For deletions the previous depth-\(r-2\)
counts thus each lose at most a factor \(4/3\).

An upper bound on the same mean extension count is
\(U-2j+b\): every selected position not last in its path
has its distinct unselected immediate successor, so at
least \(2j-b\) positions in total are closed. Consequently
\[
   D/V_0\ge \frac{r-1}{N-9r/5+3}(3/4)^4.                \tag{1}
\]
For \(N\le13r/2\) this is at least \((19/97)(3/4)^4\).
The simpler alternative \(D/V_0\ge ((r-1)/N)(3/4)^4\)
follows also from the raw upward count.

## 3. Gap comparison when an arm has length at least four

Let \(\ell\ge4\) be such an even arm. By its exact true leaf
comparison, the same \(A_0-C_0\preceq A_0\) bound as in
the \(12r\le N\) proof gives
\[
   E/V_0\le \lambda^\ell(1+\lambda)
          \le\lambda^4(1+\lambda),\qquad \lambda\le1/3 .
\]
This covers \(\ell=n\) using only its one endpoint term.
If \(N\le13r/2\), then (1) is bigger than
\((11/3)(4/243)\ge(c+1)E/V_0\). For \(N\ge13r/2\),
use the smaller raw growth ratio \(\lambda=t/(1-3t)\le2/7\)
both in \(G_2\) and through rank \(r-2\) after deleting
each of the four further endpoints. Then
\[
 D/V_0\ge (19/20)t(7/9)^4
  > (11/3)\frac{(2/7)^4(1+2/7)}{2/13}\,t
  \ge(c+1)E/V_0.
\]
We used that \(\lambda^4(1+\lambda)/t\) increases with \(t\).
Also \(2J/V+P/M+(4c+1)E/V\le19/25+(35/3)(4/243)<1\).
Thus the exact balanced-batches conditions hold.

## 4. Gap comparison when one side has at least 35 arms in the all-two-edge case

The only case the preceding section did not handle is when
all arms are two-edge. Now \(r\ge185,\ 1/12<t<.173\).
The true outer endpoint gap is the sum of its two selected-hub
components. Compare each to the lower layer of \(G_2\), with
\(\lambda=t/(1-3t)\), and delete the arm-first endpoints
of the larger actual side there. Each is a true member of
an undeleted \(P_2\); the two-choice endpoint occupancy
bound \(h/(N+m+3)\) of the all-two-edge long-board proof
applies at either degree \(h=r-2,r-3\) (other arm-first
deletions do not affect its edge). With \(r\ge185\) and
\(m\le r/5\), this is at least \((947/1000)t\):
\((1-3/185)/(1+(1/5+3/185)(173/1000))>947/1000\).
Thus if \(a\ge35\) is the larger arm count,
\[
  \frac{E}{tV_0}\le
    \frac{1-2t}{(1-3t)^2}(1-(947/1000)t)^a
       \le (40/27)(11053/12000)^{35}.
\]
The right bound uses \(t>1/12\) and actual monotonicity:
the log derivative of the middle expression is
\(-2/(1-2t)+6/(1-3t)-a(947/1000)/(1-(947/1000)t)<0\)
in the whole interval. The simpler \(D\) bound of §2
is at least \((184/185)(3/4)^4 tV_0\), strictly exceeding
\((c+1)E\) by this estimate. Also
\[
  2J/V+P/M+(4c+1)E/V
     \le 19/25+(35/3)(40/27)(.173)(11053/12000)^{35}<1 .
\]
This covers all two-edge arm counts in the stated graph
class, with no side balance assumption.

## 5. Finish on the actual board

Stop with at most three literal middle points. At fixed hub
state, a mask of \(q\ge1\) choices leaves order at least
\(N-a_S-s-9-2q\), which is at least \(4(r-q-s)-3\) since
\(N\ge6r-m-2\) and \(m\le r/5\). The statewise domains are
nested under inclusion exactly as in the inward proof.
Thus completion weights decrease on nonempty masks and
the real/unrestricted virtual star comparison bounds all
intermediate totals by \(V\). For the noncentered case,
a 00 virtual singleton is the \(G_2\) layer restricted by
at most ten deletions. Its raw upper consecutive ratio
through degree \(r-1\), on all these forests, is at most
\((r-1)/(14r/5-8)\le2/5\). Therefore its difference
to any proper superset is at least
\((3/5)(5/7)^{10}V_0\), exceeding either \(4V_0/243\)
or \((40/27)(.173)(11053/12000)^{35}V_0\). This allows the separate
virtual singleton debits in weighted Kleitman. The true
and virtual centered cases obey the existing \(M\) and
occupied-port caps. For the claimed all-rank consequence,
if \(N\ge60m\) but \(r<5m\) then \(12r\le N\), covered
by the new sparse theorem. All counts concern the original
rank rather than an inadmissible contracted child.
