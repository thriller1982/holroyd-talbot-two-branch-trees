"""Generate and independently validate the finite low-order rank-five cases."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb

@lru_cache(maxsize=None)
def partitions(n, least=2):
    if n == 0:
        return ((),)
    return tuple((a,)+rest for a in range(least,n+1)
                 for rest in partitions(n-a,a))

def fixture(n,left,right):
    adj=[set() for _ in range(n+2)]
    def edge(v,w):
        adj[v].add(w)
        adj[w].add(v)
    for v in range(n+1):
        edge(v,v+1)
    for point,arms in [(0,left),(n+1,right)]:
        for length in arms:
            v=point
            for _ in range(length):
                u=len(adj)
                adj.append(set())
                edge(v,u)
                v=u
    return tuple(adj)

def independent_domination(adj):
    # Return an actual minimum witness, not just an objective number.
    def shortest(x):
        return min(x,key=len,default=None)
    def combine(parts):
        if any(s is None for s in parts):
            return None
        return frozenset().union(*parts)
    def rooted(v,p):
        c=[rooted(w,v) for w in adj[v]-{p}]
        # (take v; do not take v, covered below; need parent).
        take=combine([{v}]+[shortest(s for s in [hit,need]
                                      if s is not None) for _,hit,need in c])
        hit=shortest(S for j in range(len(c))
             if (S:=combine([c[j][0]]+
                  [shortest(s for s in [a,b] if s is not None)
                   for i,(a,b,_) in enumerate(c) if i!=j])) is not None)
        need=combine([hit for _,hit,_ in c])
        return take,hit,need
    taken,hit,_=rooted(0,-1)
    answer=shortest(s for s in (taken,hit) if s is not None)
    assert answer is not None
    assert all(not adj[v]&answer for v in answer)
    assert all(v in answer or adj[v]&answer for v in range(len(adj)))
    return answer

admissible=[]
rejected=Counter()
total=Counter()
for N in range(19,25):
    for n in range(9,N-9):
        arms=N-n-2
        for left_sum in range(4,arms-3):
            for left in partitions(left_sum):
                for right in partitions(arms-left_sum):
                    if min(len(left),len(right))<2 or left>right:
                        continue
                    assert sum(left)+sum(right)==arms
                    T=fixture(n,left,right)
                    assert len(T)==N and sum(len(nb) for nb in T)==2*(N-1)
                    assert {v for v,nb in enumerate(T) if len(nb)>=3}=={0,n+1}
                    I=independent_domination(T)
                    total[N]+=1
                    if len(I)<10:
                        assert len(I)<=9
                        rejected[N]+=1
                    else:
                        admissible.append((N,n,left,right,len(I)))
assert admissible==[(24,10,(2,2),(2,2,2,2),10),
                    (24,10,(2,2,2),(2,2,2),10)],admissible

def c(n,k):
    return comb(n,k) if 0<=k<=n else 0
for N in range(25,301):
    base=c(N-5,4)
    if N>=26:
        f=c(N-1,4)-c(N-4,4)+c(N-4,2)
        assert base>=f
    d=(N-13)//2
    assert c(N-9-d,4)>=c(N-4,2)
for N in (23,24,25):
    cap=c(N-1,4)-c(N-5,4)-c(N-6,4)+c(N-10,4)+c(N-7,2)+3
    assert 2*cap==21*N*N-295*N+1102 and cap<c(N-5,4)
assert c(25-5,4)+14>c(24,4)-c(21,4)+c(21,2)

# Independent exact count of the path-surplus calculation on tripods.
def triples_and_quads(n,edges):
    o=[]
    for k in (3,4):
        o.append(sum(not any(i in S and j in S for i,j in edges)
                     for S in combinations(range(n),k)))
    return tuple(o)
# A less redundant large-order stress family suffices to exercise the
# positive surplus, which is vacuous below order ten.
for m in range(10,25):
    for L in range(1,m-3):
        others=m-1-L
        lens=[L,1,others-1]
        edges=[]
        v=1
        for l in lens:
            u=0
            for _ in range(l):
                edges.append((u,v))
                u,v=v,v+1
        _,q=triples_and_quads(m,edges)
        assert q>=c(m-3,4)+m-9
print("Low-order classes:",sorted(total.items()))
print("Explicit independent domination witnesses of size at most nine:",sorted(rejected.items()))
print("Only survivors:",admissible)
print("Diversity/forest surplus arithmetic and independent tripod controls passed.")
