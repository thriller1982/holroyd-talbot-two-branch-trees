# Literal cover size gives an exact all-rank order threshold

Let \(T\) have exactly two fork vertices of degrees \(D_1,D_2\)
and write \(N_0\) for its nonfork order. For an intersecting
independent rank-\(r\) family with a true cover of size at most
\(t\), \(2\le t\le r\), set \(B_t=\sum_{i=1}^{2}(D_i-t-2)_+\).
The family's size is at most the largest original actual star if
\[
             N_0\ge(t+3)r-3+B_t.                     \tag{1}
\]
If its cover consists entirely of actual leaves, the weaker
sufficient threshold is
\[
             N_0\ge(t+3)(r-1)+B_t.                  \tag{2}
\]
No condition on \(\mu(T)\) is needed in these implications. In
particular, under the displayed condition at the top legal rank,
one argument handles all smaller legal ranks for families of the
same covering bound (or take \(t\) smaller when \(r<t\)).
This is not a claim that arbitrary intersecting families have a
bounded cover. Using \(t=r\) supplies a simple finite square-root
range because any member covers its intersecting family.

## 1. Erase all labels outside the protected cover

Start with every actual vertex declared, and keep only the chosen
cover permanently. For each label \(y\) to be erased, color the
\(y\)-only overlap graph by one of the selected cover vertices.
In each bad component choose a heaviest color. Keep its old traces,
and preserve their other physical intersections by removing \(y\)
from every source and inserting a new eligible nonfork point not
in its designated bad neighbor's other actual labels. Choose a
bad neighbor for every trace in the nontrivial component. Exact
weights count true completions in \(T\), and saturating present
traces is allowed. All new objects are missing old objects.

Write \(S\) for the actual fork state after removing \(y\), \(s=|S|\).
If \(y\) is nonfork the fork state does not change; if it is a
fork it is deleted, and the remaining state is preserved.
The nonfork path forest available to the outputs has at least
\(N_0-\sum_{i\in S}D_i\) vertices. The retained nonfork part
has \(r-s-1\) vertices. Their closed neighborhoods cost at
most \(3(r-s-1)\) points, and the at most \(r\) additional
forbidden labels cover the old \(y\) and its bad neighbor.
This upper bound on forbidden points is valid also when \(y\)
itself no longer is an eligible nonfork point. Hence each input
has at least
\[
       N_0-4r+3+\sum_{i\in S}(3-D_i)
\]
distinct allowed targets. Each possible inverse is specified
by the last added nonfork point; there are at most \(r-s\)
inverses in this fixed target fork state. When \(y\) is a fork
the original state is reconstructed uniquely by restoring it.

Under (1) the displayed supply is at least \((t-1)(r-s)\).
For a leaf-colored group its fixed chosen actual leaf is
nonfork and has degree at most one in the available forest,
giving one saved closed-neighborhood point. It also cannot
be removed when inverting a replacement, so there are at
most \(r-s-1\) inverses. This denominator is positive
for genuine sources because the retained selection still has
both the protected leaf and one more eventual nonfork point.
Under (2) the saved supply is at least \((t-1)(r-s-1)\).
These inequalities follow on rewriting the per-state condition
using \(\sum_{i\in S}(D_i-t-2)\le B_t\).
Fractional Hall with integral demand \(t-1\) matches the
necessary number of outputs. All outputs meet at the chosen
color and preserve intersections with the retained traces as
in LITERAL-COVER-DOUBLE-EXPANSION; the old other colors weigh
at most \(t-1\) times the chosen one. This erases \(y\) without
losing weight and without any virtual or moved old label.

## 2. Compare the terminal actual weights

The declared vertices are now precisely the true cover \(C\)
or a subset of a given \(t\)-cover. Let a nonempty exact mask
choose \(q_0\) marked nonfork points and \(q_1\) marked forks.
Fix the actual selected hidden forks (\(s\) of them). For a
compatible exact mask, the hidden rank is \(k=r-q_0-q_1-s\).
After declaring at most \(t\) nonfork points, the remaining
nonfork graph has order at least
\[
       N_0-t-2q_0-\sum_{i\text{ chosen fork}}D_i.
\]
To reach \(4k-3\) sites it suffices to have
\(N_0\ge4r+t-3+B_2-2q_0\). Under (1) this follows from
\(B_2\le B_t+2(t-2)\) and
\((t-1)r\ge t+2(t-2)\) for \(r\ge t\ge2\).
A compatible added hub label is compared at the same hidden
hub choices; it selects a new marked hub and only deletes sites
from the actual auxiliary path forest. Thus no angular change
of state in an unmarked vertex is being hidden.

For the leaf-only case all forks are hidden and \(q_1=0\).
Each chosen leaf deletes at most one hidden neighbor (not two).
The analogous sufficient inequality is
\[
                 N_0\ge4r+t-3+B_2-3q_0.
\]
Using (2), \(q_0\ge1\), and \(B_2\le B_t+2(t-2)\),
it follows provided \((t-1)r\ge4t-7\). This holds for
all \(r\ge t\ge2\), since \(t(t-1)-(4t-7)=t^2-5t+7>0\).
There is no gap at \(t=3,r=3\); the latter bound gives
\(6\ge5\).

As usual the raw extension count makes the true completion
coefficients grow through degree \(k\) in each of these
forests, and adding a real mark only shrinks its domain and
lowers degree. The weighted Kleitman bound now compares the
intersecting family with an original actual star.
