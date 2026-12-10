"""Exact arithmetic and graph controls for forbidden cover extensions."""
from math import comb as C
from itertools import combinations
from functools import lru_cache

def c(n,k):
    return C(n,k) if 0<=k<=n else 0
def cap(n):
    return c(n-1,5)-c(n-4,5)+c(n-4,3)
def fw(n):
    return c(n-1,5)-c(n-6,5)-c(n-7,5)+c(n-12,5)+c(n-8,3)+3
def B(n,b):
    return c(n-2,4)-c(n-2-b,4)
def g(m,e,a):
    return e*c(m-2,2)-c(e,2)-a*(m-4)
for N in (31,32,33,34):
    for j in range(6):
        assert c(N-16,5-j)>=c(N-4,3-j)
        assert c(N-7,4-j)>=c(N-4,3-j)
for N,expected in [(33,(78561,77518)),(34,(90335,87263))]:
    assert (cap(N)-B(N,2),fw(N))==expected
    assert max(expected)<c(N-6,5)
assert cap(32)-B(32,3)==65052<c(26,5)
assert cap(32)-B(32,2)-(7*c(26,2)-c(7,2))==65723<c(26,5)
assert fw(32)-c(23,3)+1==66762
hz_q=c(31,5)-3*c(25,5)+c(23,5)+c(21,5)+3
assert hz_q<66762 and 66762-(c(29,3)-c(26,3))==65708<c(26,5)
assert cap(31)-B(31,5)<c(25,5)
assert cap(31)-B(31,4)-(5*c(23,2)-c(5,2))<c(25,5)
assert (g(26,16,61),g(26,23,96))==(2954,3983)
assert cap(31)-B(31,3)-min(2954,3983)<c(25,5)
assert min(g(27,27-p,27-2*p+c(9-p,2)) for p in range(2,8))==5488
assert cap(31)-B(31,2)-min(5488,g(27,26,54))<c(25,5)

# Direct enumeration of rejected and allowed extensions in representative
# geometries, including a fork deleted by the closed neighborhood.
def tree(n,L,R):
    E=[(i,i+1) for i in range(n+1)]
    N=n+2;groups=[]
    for z,arms in [(0,L),(n+1,R)]:
        for l in arms:
            e=[]
            for _ in range(l):
                E.append((z if not e else e[-1],N))
                e.append(N)
                N+=1
            groups.append(e)
    adj=[set() for _ in range(N)]
    for v,w in E:
        adj[v].add(w);adj[w].add(v)
    return adj,groups

figures=[(10,[3]+[2]*6,[2,2]),(11,[2]*5,[2]*4),
         (15,[2]*4,[2]*3),(10,[2]*4,[2]*6)]
seen=set()
tests=0
for n,L,R in figures:
    T,arms=tree(n,L,R)
    N=len(T)
    if N not in {31,32}:
        continue
    E=tuple((u,v) for u,nb in enumerate(T) for v in nb if u<v)
    @lru_cache(None)
    def counts(absent):
        m=N-len(absent)
        d={u:len(nb-absent) for u,nb in enumerate(T) if u not in absent}
        edges=[(u,v) for u,v in E if u in d and v in d]
        e=len(edges)
        a=sum(c(du,2) for du in d.values())
        tri=sum(c(du,3) for du in d.values())
        paths=sum((d[u]-1)*(d[v]-1) for u,v in edges)
        forbidden=g(m,e,a)+tri+paths
        return c(m,4)-forbidden,forbidden
    for u,v in combinations(range(N),2):
        X={u,v}
        if v in T[u]:
            unable=c(N-2,4)
        else:
            Y=T[u]|T[v]
            b=len(Y)
            assert b>=2
            val,e=counts(frozenset(X|Y))
            assert 0<=val<=c(N-2-b,4)
            assert cap(N)-B(N,b)-e<c(N-6,5)
            able=c(N-2,4)-B(N,b)-e
            assert able==val
            unable=c(N-2,4)-able
            forks=sum(len(T[z])>=3 for z in X|Y)
            if (N,b,forks) not in seen:
                # A pair of independently computed counts, not dependent on
                # optimal sizes of intersecting families.
                valid=sum(not any(i in S and j in S for i,j in E)
                          for W in combinations(sorted(set(range(N))-X),4)
                          if (S:=X|set(W)) is not None)
                assert valid==able
                seen.add((N,b,forks))
        assert cap(N)-unable<c(N-6,5)
        tests+=1
assert (31,2,1) in seen and (31,2,0) in seen
print(f"Verified arithmetic and {tests} actual cover geometries; {len(seen)} independently enumerated forbidden layers.")
