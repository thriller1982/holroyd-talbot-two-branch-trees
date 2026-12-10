# The effective sparse threshold for two- and four-edge arms

Two additional uniform regions for residual double-fork trees:
- all arms of length two: every legal rank satisfying \(2N\ge13r\);
- at least one length four and all arms of length 2 or 4:
  every legal \(r\ge10\) with \(4N\ge23r\).

Here \(N\) excludes the two branch vertices. Odd, one-edge, short
bridge, long-arm, and \(12r\le N\) cases were already removed.
The proof uses the same true inward ports, rates and first-matching
deficit \(D=I_{r-2}(G_6)\). It gives the actual star bound, not
an asymptotic estimate. Ranks at most six already have the
standalone earlier answer; the mixed case leaves ranks seven
through nine outside this particular assertion.

## 1. Replacement mass improvements

Put \(\nu=N/r\), \(m\) actual arm count, and \(v\) the count of
four-edge arms, so \(\Lambda_A=2m+v=A-v\). Use
\(L_0=\max(\Lambda_A+n/2-2r-5/2,\Lambda_A+n-4r+3)\)
from the real independent bad-bridge bound. It gives the actual
state floor \(L_0+3s/2-\beta\), with true marked deficits
exactly as in the marked-arm reinsertion proof.

The rate \((L_0-3)/r>1\) works for \(r\ge10\) by that proof.
For \(r\ge7\), \((L_0-4)/r>1\) works with the following
slightly greater spare. Give ordinary 00 arcs mass
\(\gamma/L_0\), leaving \(4/L_0\ge1/(3r)\) since \(N<12r\).
The selected-hub source deficit is at most \(\beta-13/2\)
for one hub and \(\beta-9\) for two, divided by \(r-s\).
Use \(9/[100(r-1)]\) on each genuine two-mark backup
and \(2/[125(r-2)]\) on each three-mark backup.
For the former scalar the numerator becomes
\(9\beta^2-209\beta+1300>0\) (negative discriminant);
for the latter \((2/125)\binom{\beta}3\ge\beta-9\) at
\(\beta=9,10,11,12,13\), then by successive increments.
There are at most two one-hub inverse types and one
two-hub type; \(18/[100(r-1)]+2/[125(r-2)]<1/(3r)\)
for every \(r\ge7\). Thus the original exact Hall/exchange
account applies.

When \(v=0\) the raw floor gives \(\gamma\ge\nu-4\)
for \(r\ge10\) and \(\nu-4-1/r\) down to rank seven.
For \(v\ge1,r\ge10\), the two degree floors after there
is a spare of three are
\[
             L_1=N/2+m-2r-11/2,\qquad
             L_2=N-v-4r .
\]
As \(m\ge v\), their arithmetic mean bounds the maximum
below by \(3N/4-3r-11/4\). Also from both hubs selected
\(n\ge6r-3m-6\), so \(v\le(N-6r+m+6)/2\) by
\(N=n+2m+2v\). Substituting this in \(L_2\) and taking
a \(1/3,2/3\) mean of the two lower bounds gives
\(N/2-4r/3-23/6\). Taking the \(3/5,2/5\) mean of
these **last** bounds yields the useful single formula
\[
                    \gamma\ge (3/5)\nu-2-17/(5r).        \tag{1}
\]
It is greater than one throughout the asserted mixed
region. There is no assumption on the actual occupancy
of the arm/bridge split of a source.

## 2. Pure two-edge case: exact comparison of the two restored edges

Let \(H\) be the actual \(G_2\) forest without one marked
arm \(P_2\) and two bridge positions. The even leaf gap
is at most \(H_{r-3}+H_{r-4}\). Put \(z=\nu-3\) and
\(\lambda=1/z\). The low degree ratios there are at most
\(\lambda\), since \(H\) has order \(N-4\). The bridge
recurrence
\(P_{n-2}=(1+x)P_{n-4}+xP_{n-5}\) makes \(V_0\) contain
the factor \(1+3x+2x^2\) over \(H\) and the extra
\(x(1+2x)\) over the one-more-bridge-deletion forest.
That one-endpoint deletion loses at most \(1+\lambda\)
at degrees \(r-2,r-3\), by the raw bound in order \(N-5\).
Hence
\[
  E/V_0\le \frac{1+1/z}{z^2+3z+2+(z+2)/(1+1/z)} .       \tag{2}
\]
The right decreases with \(z\). Also
\(P_{n-4}\preceq P_2P_{n-6}\) by
\(P_{L+2}=(1+x)P_L+xP_{L-1}\).
The gap is therefore at most \(I_{r-3}(G_6)+I_{r-4}(G_6)\),
so \(E/D\le\lambda_D+\lambda_D^2\), with
\(\lambda_D\le\lambda\) or the sharper
\((H_*-2)/(z H_*+3)\) on a bounded rank band with
largest rank \(H_*\). At \(\nu\ge13/2,r\ge10\) we have
\(c+1\le 8/3\), and \((8/3)(2/7+4/49)<1\).
The bounded rank ratios pay the same reserve at \(7,8,9\).

## 3. Mixed case: reinsert the true marked P4 and P3

With a marked arm of length four, take \(H\) to be the
nohub forest of all other arms and \(P_{n-6}\). The
true \(V_0\) includes \(H\) and the marked \(P_4\), plus
a disjoint \(P_3\) restored from the bridge with a spacer.
The even gap is at most \(H_{r-5}+H_{r-6}\).
Raw growth throughout these layers gives the lower rate
\(g=\nu-3+\min(0,(\nu-7)/(R-1))\) for \(r\ge R\):
the residual order is \(N-10\), and the smallest
growth bound is \((N-3r-4)/(r-1)\) at the highest
layer. Therefore
\[
    E/V_0\le \frac{1+1/g}{g^4+7g^3+16g^2+13g+3}.       \tag{3}
\]
The \(D\) bound from the six-edge proof gives, on
\(\nu\in[l,h]\) at \(r\ge R\),
\[
   D/V_0\ge \frac{1-1/R}{h-2+3/R}
                  (1+1/(l-3))^{-4}.
\]

## 4. Actual pair criteria and terminal boards

Use the state-specific numerator/denominator bands of the
marked-arm proof on each low-rank small box, and the simpler
normalized mixture on the unbounded rank range with the
fixed ratio upper edge \(h\) giving the numerator
\(R(h/(h+1))^j\) for \(j=1,2\), lower raw denominator
\(\lfloor R(l-3)\rfloor\) and endpoint rarity
\((R-3)/(hR)\). These numerator estimates follow from
monotonicity in \(k\), and
\((r-1)/r\cdot(hr/((h+1)r-2))^j\le(h/(h+1))^j\).
In the pair case use the true two-factor bound (for distance
two, one neighbor and one surviving excluded virtual port),
not an alleged unrestricted near-pair bound.
The implemented exact table uses common cutpoints
\(5.75,5.85,6,6.25,6.5,6.55,6.6,6.65,6.75,7,7.25,7.5,
8,9,10,12\), restricted to the indicated domain, and proves
\(2J+P^*+(4c+1)E<V\) and \(D>(c+1)E\).
It also checks the terminal singleton gap.
The smallest rank bands for pure two-edge graphs are
[7,8], then [9,9], [10,13], then \(r\ge14\);
for mixed graphs [10,11], [12,13], [14,17], [18,24], then
\(r\ge25\). All expressions are uniform bounds over the
entire corresponding boxes, not tuned to sample graphs.

For an arm of length four the terminal independence gap
\((A/2-U)+\lceil n/2\rceil-\lfloor n/3\rfloor\) is at
least three, so the exact nonempty-mask net loss at most
two suffices. Pure two-edge graphs have that gap for
\(n=11\) and \(n\ge13\). If \(n=10,12\), their true
one-middle-board net loss is at most one: the only
potential failure of the general bound is a single
bridge mark and no leaf or hub selected. If a single
end bit is chosen, the total end cut has length five
from an even path, hence costs exactly two independence
units, and excluding the middle costs at most one.
If the single interior mark is chosen, the length-four
end cuts leave an even path; removing its three consecutive
closed points leaves two path pieces of odd total length,
so costs just one independence unit. If there are no bridge
marks, the absent middle splits an even path at loss zero,
and the net leaf/hub charge already saves one.
Thus the net loss at most one holds. If \(n=9\),
keeping all three genuine middle labels after formation
causes no issue in pure two-edge here: \(\nu\ge13/2\)
implies \(m-2\ge2r\) for \(r\ge7\), so the untouched
arms alone give the needed Boolean capacity. Mixed
graphs use the existing exact nine-point analysis.
The terminal reserve is enough from the smaller
six/eight additional-location singleton comparison,
with \(\lambda\le1/3\) (pure) or \(\lambda\le2/5\)
(mixed) by raw order. The initialized/marginal-capped
whole-batch argument and ordered weighted Kleitman
debits now conclude both assertions.
