"""Checks for remembered-witness branching and forbidden-set antichains."""
from collections import Counter
from itertools import combinations
from functools import lru_cache
from math import comb as C, lcm
from random import Random

def bits(m):
    while m:
        u=m&-m
        yield u.bit_length()-1
        m^=u

def mask(X):
    return sum(1<<x for x in X)

def bound(r,t):
    D={0:1}
    for j in range(t):
        R=Counter()
        for a,w in D.items():
            cut=int(j>0 and a>=j+r-t)
            for p in range(r-cut):
                R[max(a,cut+p)]+=w
        D=R
    return sum(D.values())
assert [bound(6,t) for t in (3,4,5,6)]==[194,1007,4884,22493]

# Decode every member of two explicit intersecting families, with independent
# checks for every chosen witness and all remembered absent sets.
for t in (4,5):
    n=13
    cm=(1<<(2*t-1))-1
    F=tuple(mask(f) for f in combinations(range(n),6) if (mask(f)&cm).bit_count()>=t)
    @lru_cache(None)
    def witness(D):
        return next(f for f in F if not f&D)
    E=F[0]
    ord_=tuple(bits(E))
    prefixes=set()
    for A in F:
        first=next(j for j,v in enumerate(ord_) if A&(1<<v))
        H=E
        absent=mask(ord_[:first])
        S=1<<ord_[first]
        for j in range(1,t):
            assert H&S and not absent&A and absent&H==absent
            assert S.bit_count()==j
            if absent.bit_count()>=j+6-t:
                s=(S&~H).bit_count()
                U=mask(tuple(bits(absent))[:s+7-t])
                D=(H&~U)|(S&~H)
                assert D.bit_count()==t-1 and D&S==S
                W=witness(D)
                assert W&U
                forced=(W&U)&-(W&U)
            else:
                W=witness(S)
                forced=0
            assert W&A and not W&S
            choices=tuple(bits(W&~forced))
            p=next(i for i,v in enumerate(choices) if A&(1<<v))
            S|=1<<choices[p]
            new=forced|mask(choices[:p])
            if new.bit_count()>absent.bit_count():
                H,absent=W,new
        prefixes.add(S)
    assert len(prefixes)<=bound(6,t)

rng=Random(2611)
checked=0
mixed=0
# Project actual minimal covers, not arbitrary combinatorial antichains.
# The definition requires independent members, but not intersection of F.
for _ in range(700):
    n=rng.randrange(7,11)
    E=[mask(e) for e in combinations(range(n),2) if rng.random()<0.13]
    v=tuple(range(n))
    F=[mask(f) for f in combinations(v,3) if not any(mask(f)&z==z for z in E)]
    if not F or not E:
        continue
    chosen=tuple(rng.sample(F,min(len(F),rng.randint(2,9))))
    @lru_cache(None)
    def cov(S):
        return all(A&S for A in chosen)
    for seq in rng.sample(list(combinations(v,6)),min(C(n,6),4)):
        B=mask(seq)
        bad=next((e for e in E if e&B==e),0)
        if not bad:
            continue
        covers=[]
        X=B
        while X:
            X=(X-1)&B
            if not X or not cov(X) or any(X&e==e for e in E):
                continue
            if not any(cov(X^(1<<i)) for i in bits(X)):
                covers.append(X)
        projections=[(X&~bad)|(bool(X&bad)<<n) for X in covers]
        assert len(projections)==len(set(projections))
        assert not any(a&b in (a,b) for a,b in combinations(projections,2))
        D=lcm(*(C(5,p.bit_count()) for p in projections))
        assert sum(D//C(5,p.bit_count()) for p in projections)<=D
        mixed+=len({p.bit_count() for p in projections})>1
        checked+=1
assert checked and mixed

def tree(n,L,R):
    E=[(i,i+1) for i in range(n+1)]
    N=n+2
    for z,arms in ((0,L),(n+1,R)):
        for l in arms:
            e=[]
            for _ in range(l):
                E.append((z if not e else e[-1],N))
                e.append(N)
                N+=1
    adj=[0 for _ in range(N)]
    for v,w in E:
        adj[v]|=1<<w
        adj[w]|=1<<v
    return adj

controls=[
    (9,[3,3,2,2,2,2,2],[2,2]),
    (9,[3,3,3,3,3],[3,2]),
    (9,[3,5,3,5],[2,2]),
    (12,[2,3,4],[2,2,4]),
    (19,[2,2],[2,2,2]),
    (21,[2,2],[2,2])
]
# In these checks we also count N's actual deficient independent sets.
geometry=0
min_bad=0
for n,L,R in controls:
    adj=tree(n,L,R)
    assert len(adj)==31, (n,L,R,len(adj))
    bad=0
    for f in combinations(range(31),5):
        S=mask(f)
        N_S=0
        for v in f:
            N_S|=adj[v]
        if N_S&S:
            continue
        b=N_S.bit_count()
        assert b>=4
        if b==4:
            bad+=1
        geometry+=1
    assert bad<=219
    min_bad+=bad
assert min_bad
print("Remembered-witness counts 194, 1007, 4884, 22493 verified.")
print(f"{checked} illegal-host antichains ({mixed} mixed-rank); "
      f"{geometry} actual five-set boundaries ({min_bad} deficient) verified.")
