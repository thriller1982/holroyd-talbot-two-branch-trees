# Two-branch-vertex trees and the non-strict Holroyd–Talbot bound

**Research preprint v1.1.0 · 12 December 2026 · thriller1982.** This computer-assisted proof uses the supporting files in this release. The corrected bridge calculation appears in [§F](01-REAL-EXCHANGES.md) and CHECKPOINT §17. See the [verification record](../BUILD-RESULTS.md) for the scope of the replays. No peer review or formal verification is claimed.

## 1. Statement

Let \(T\) be a finite simple tree with exactly two vertices \(u,v\) of degree at least three. Their unique bridge has \(n\ge0\) internal vertices \(x_1,\ldots,x_n\), in order from \(u\). Its length in edges is \(n+1\). Each component outside this path is an arm of positive integral length; there are at least two arms at each hub. Define \(\mathcal I_r(T)=\{A\subseteq V(T):|A|=r,\ A\text{ is independent}\}\) and \(\mu(T)=\min\{|A|:A\text{ is a maximal independent set of }T\}\).

**Full statement addressed in this preprint.** For every \(1\le r\le\lfloor\mu(T)/2\rfloor\) and pairwise intersecting \(\mathcal F\subseteq\mathcal I_r(T)\),
\[
|\mathcal F|\le M_r(T),\qquad M_r(T)=\max_{z\in V(T)}|\{A\in\mathcal I_r(T):z\in A\}|.
\]
This includes \(2r=\mu(T)\), an arbitrary split of arm counts and adjacent hubs. The bound is attained by definition of the maximum; it does not locate the maximizing vertex or assert uniqueness. It does not concern trees with three branch vertices.

## 2. Objects, counts and proof order

Apply compaction to exact traces while counting **actual independent \(r\)-sets of the original tree**. A trace is the subset of the current labels a set uses. Its weight is the size of its fibre; replacing the family by the union of the fibres of an intersecting support cannot decrease its size. A hidden hub may still be selected. A virtual port is an explicitly defined label, not a vertex of \(T\); a real-label marginal is exactly the corresponding original vertex-star size.

First apply [the actual exchange proof](01-REAL-EXCHANGES.md) and its arm-erasure interface. For the residual even-arm board, declare the inward ports with actual predecessors. [The sweep and endgame](02-SWEEP-AND-TERMINAL.md) separate the proof obligations into (i) an unrestricted virtual cap, (ii) an initial deficiency and safe whole batches with shared capacity, and (iii) two terminal singleton debits. This order matters: a cap via unrestricted moves must be justified without assuming the later quota; artificial marginals do not themselves bound \(M_r(T)\).

The shape/rank case partition, original inputs, and certificate search versus verification are in [the replay and dependency ledger](03-INPUTS-AND-REPLAY.md). The remaining pure two-edge corridor has a single proof scheme for whole rank bands. The case splitting is not a change to the theorem's domain and does not rely on testing individual candidate intersecting families.

## 3. Conventions for finite counts

For \(d\ge0\) put \(P_d(x)=\sum_{k\ge0}\binom{d+1-k}{k}x^k\) with out-of-range binomials zero. This counts independent sets on a path of \(d\) vertices by writing each increasing independent placement \(p_1<\cdots<p_k\) as \((p_1,p_2-1,\ldots,p_k-k+1)\). Use \(P_{-1}=1\) only in the explicitly designated one-end recurrence; it does not denote a path of negative order. Products count disjoint unions. All rank/bridge cutoffs use edges or vertices explicitly.

Let \(A(x)=1+2x\) and \(C(x)=1+x\) on pure two-edge arms. For \(a\) arms on the left, its hidden polynomial with actual bridge-end bit \(e\) and actual marked-leaf bit \(l\) is
\[
F_{a,e,l}=A^{a-1} C^{1-l}+(1-e)x C^{a-1}.
\]
It counts the hub-absent contribution (all unmarked arms are edges; the marked parent is permitted iff \(l=0\)) and the hub-present contribution (requires \(e=0\); every unmarked far endpoint is isolated). For **\(n\ge1\)** the two completion factors multiply after the bridge trace is fixed: if \(n=1\) the two endpoint bits are the *same* real bit, so they cannot be specified independently. For \(n=0\) there is no endpoint bit and the product \(F_{a,0,l}F_{b,0,t}\) must lose \(x^2 C^{a+b-2}\), the mutually adjacent double-hub class. For \(a=b=r=2\) and neither marked leaf taken the corrected coefficient is \(21\), not \(22\). The adjacent-hub proof is a separate earlier branch.

At high ranks in the pure two-edge corridor, the one-sided gap bounds must use the **same side's actual hub state**. Write \(V=B+(V-B)\), where \(B\) is the exact weight of the virtual star selecting the hub on that side. The real endpoint star shows \(E=(V-M)_+\le B\); the real leaf comparison shows \(E\le F_a(V-B)\). Thus \(E/V\le F_a/(1+F_a)\) for \(V>0\). One cannot substitute an upper bound for \(B\) in the complement \(V-B\).

Here let \(u_0=r/(n-r)\), \(p=u_0/(1+u_0^2)\), and \(F_a=u_0^2(1-(1-p)^{a-1})/(1+u_0^2)\), for the long-board range and positive \(n-r\). To see the first factor, fix the far hub state \(t\in\{0,1\}\) and all actual choices on arms other than the marked arm. Put \(L=n-2-t\) and let \(j\) be the unfilled bridge rank when that arm is empty. With \(Q=L+1-j\), the local unmarked gap relative to the corresponding denominator layer is
\[
\frac{\binom Q{j-2}}{\binom Qj+2\binom{Q+1}{j-1}}
=\frac{j(j-1)}{(Q-j+1)(Q-j+2)+2j(Q+1)}
\le\frac{u_0^2}{1+u_0^2}.
\]
Use zero in the gap at \(j<2\) and \(j/Q\le u_0\) because \(j\le r-1-t\) and \(Q\ge n-r\). In the gap layer fixing all other choices makes the occupancy probability of one specified physical first point of the remaining two-edge arm at most \(p\): its odds against the entire empty-edge term are bounded using \(I_{j'-1}/I_{j'}\le u_0/(1-u_0)^2\) on the relevant bridge interval, and there are two equipotent physical ways to occupy that edge. The exact ratio before bounding is \(j'(Q'+1)/[(Q'-j'+1)(Q'-j'+2)]\); its comparison to \((j'/Q')/(1-j'/Q')^2\) follows on multiplying positive denominators. In the shorter gap path \(n-4-t\), \(j'\le r-3-t\), hence \(j'/Q'\le u_0\) there as well. This bound survives conditioning on earlier distinct first points being absent, by conditioning further on other arm choices and averaging. At least one of the \(a-1\) first points is mandatory for \(A^{a-1}-C^{a-1}\), which gives the second factor.

## 4. Reference boundaries

The conjecture is about independent vertex sets in [Holroyd–Talbot](https://arxiv.org/abs/math/0307073). We call the decreasing-weight star bound from [Chang–Liu–Liu, Proposition 5.3](https://arxiv.org/html/2609.19123v1) only **after** verifying nonnegative decreasing weights on a Boolean label board. The ordinary uniform-family bound of [Zhang, Theorem 1.3](https://arxiv.org/html/2611.00149v1) is only a small-rank input; retain the exceptional \(\mathcal G_1\) case, \(n_{\rm ground}>2k\), \(k\ge4\), ordinary maximality and \(\tau\ge3\) in that application. The equality-classification hypotheses of Zhang's Theorem 1.4 are not hypotheses of the numerical inequality. No priority claim is made here.

Supplementary review chapters: [arm substitutions](04-ARM-SUBSTITUTIONS.md), [recent literature and claim boundaries](05-LITERATURE-BOUNDARY.md), [broad-scan gain and arithmetic inputs](06-BROAD-SCAN-INPUTS.md), and [fresh Windows replay](LOCAL-MATH-REPLAY.md).
