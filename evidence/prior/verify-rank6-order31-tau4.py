#!/usr/bin/env python3
"""Integer envelope for a minimum four-cover at N=31, r=6.

No graph census. Audit the reduction in RANK6-ORDER31-FOUR-COVERS.md.
"""
from itertools import combinations
from math import comb

N, n = 31, 27                         # graph, outside a four-point cover
L, Q = comb(25, 5), comb(27, 3)        # universal leaf bound; high diversity
M = comb(n, 5)

def lex_rank(z):
    return M - 1 - sum(comb(n-1-v, 5-i) for i, v in enumerate(z))

def compat(k):
    tail = [0]*(M+1)
    universe = tuple(range(n))
    for z in combinations(universe,k):
        complement = [v for v in universe if v not in z]
        tail[lex_rank(complement[:5])] += 1
    for a in range(M-1,-1,-1):
        tail[a] += tail[a+1]
    assert tail[0] == comb(n,k)
    return tail

def controls(arrays):
    # Check lex order independently, then check actual intersections against
    # a boundary prefix by direct enumeration (not another formula for rank).
    five = list(combinations(range(n),5))
    assert all(lex_rank(s)==i for i,s in enumerate(five))
    for k,array in zip((3,4,5),arrays):
        for a in (1,3):
            sets = [set(five[i]) for i in range(a)]
            actual = sum(all(not x.isdisjoint(w) for x in sets)
                         for w in combinations(range(n),k))
            assert actual == array[a]
    assert comb(26,4)-comb(21,4)+1 == 8966
    assert comb(26,4)-comb(21,4)+comb(22,21) == 8987
    assert comb(26,4)-comb(22,4)+1 == 7636
    assert comb(26,3)-comb(21,3)+1 == 1271
    assert comb(26,2)-comb(21,2)+1 == 116
    assert all(comb(m,4)-comb(m-5,4) < 7636 for m in range(5,25))
    assert comb(25,4)-comb(20,4)-5*(comb(23,2)-comb(18,2))+comb(5,2)==7315

def right_endpoints(limit,*arrays):
    return [i for i in range(1,limit)
            if any(f[i] != f[i+1] for f in arrays)] + [limit]

def solve():
    p3,p4,p5 = (compat(k) for k in (3,4,5))
    controls((p3,p4,p5))
    cap = 8966
    pair = max(comb(n,4)-comb(n-4,4)+1, p4[3])
    grid = right_endpoints(cap,p3,p4)
    tops = sorted(set(right_endpoints(M,p3,p4,p5) + [cap,8987]))
    small = [0]*(cap+1)
    for x in range(1,cap+1):
        small[x] = max(small[x-1], x+p3[x])

    profiles = 0
    bounds = []
    for edge in [None]+list(combinations(range(4),2)):
        best = (0,)
        for a in tops:
            lim = 7635 if edge is None and a >= 8988 else cap
            w = min(a,lim,p5[a])
            if not w:
                continue
            pa = min(p4[a],1271) if a > cap else p4[a]
            ta = min(p3[a],116) if a > cap else p3[a]
            for b in [j for j in grid if j<w]+[w]:
                for c in [j for j in grid if j<b]+[b]:
                    if b+2*c+3*pa+ta < Q:
                        continue
                    d_and_t = c if edge and 3 not in edge else small[c]
                    upper = a+b+c+d_and_t
                    upper += ta if edge is None or 0 in edge else 0
                    upper += p3[b] if edge is None or 1 in edge else 0
                    upper += p3[c] if edge is None or 2 in edge else 0
                    upper += comb(n,2) if edge is None else 0
                    for x,y,u in (((0,1),(2,3),p4[c]),
                                  ((0,2),(1,3),p4[b]),
                                  ((0,3),(1,2),p4[b])):
                        upper += min(pair,(u if edge!=x else 0)
                                          +(pa if edge!=y else 0))
                    best = max(best,(upper,a,b,c))
                    profiles += 1
        bounds.append(best[0])
        print(f"cover edge={edge}: bound; a,b,c = {best}")
    assert bounds == [53115,51302,51302,51302,52840,52840,52840]
    assert max(bounds) < L
    print(f"{profiles} integer profiles; max {max(bounds)} < {L}")

if __name__ == "__main__":
    solve()
