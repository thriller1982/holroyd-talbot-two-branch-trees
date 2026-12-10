"""Independent controls for the order-32 high-cover proof."""
from itertools import combinations
from functools import lru_cache
from math import comb as C

def bit(v):
    return 1 << v

def bits(mask):
    while mask:
        q = mask & -mask
        mask ^= q
        yield q.bit_length()-1

def mask(s):
    return sum(map(bit,s))

def branch_bound(t):
    return sum(5**p * 6**(t-1-p)
               for i in range(1,7)
               for p in (min(t-1,max(0,i+t-7)),))

assert branch_bound(4)==1103 and branch_bound(5)==5947
L=C(26,5)
g1=C(31,5)-3*C(25,5)+C(24,5)+C(20,5)+3
g2=g1-C(23,3)+1
qz=C(31,5)-3*C(25,5)+C(23,5)+C(21,5)+3
assert (L,g1,g2,qz)==(65780,68532,66762,64522)
budget=g2-L
assert 6*branch_bound(5)+21*budget < L
assert 36*branch_bound(4)*97+2529*budget < L*97
assert 21*97<=2529

# Test the local forbidden-extension incidence inequality in every simple
# graph on six labelled vertices (so this is stronger than forests only).
edges=tuple(mask(e) for e in combinations(range(6),2))
quads=tuple(mask(s) for s in combinations(range(6),4))
pents=tuple(mask(s) for s in combinations(range(6),5))
cases=0
for g in range(1,1<<len(edges)):
    E=[edges[i] for i in bits(g)]
    def ind(P):
        return all(P&e!=e for e in E)
    A=[Q for Q in quads if ind(Q)]
    B=[P for P in pents if ind(P)]
    for h in range(len(B)+1):
        for P in combinations(B,h):
            a=sum(all(Q&s!=Q for s in P) for Q in A)
            assert 2*a+9*h<=18
            cases+=1

# Test the sharpened branching on explicit ordinary r=6 families.
def cover(mask_,F):
    return all(mask_&A for A in F)
for t in (4,5):
    n=13
    core=(1<<(2*t-1))-1
    F=tuple(mask(a) for a in combinations(range(n),6)
            if (mask(a)&core).bit_count()>=t)
    assert not any(cover(mask(a),F) for a in combinations(range(n),t-1))
    assert cover((1<<t)-1,F)
    E=F[0]
    Eord=tuple(bits(E))
    @lru_cache(None)
    def witness(B):
        return next(A for A in F if not A&B)
    out=set()
    for A in F:
        first=next(j for j,v in enumerate(Eord) if A&bit(v))
        poison=mask(Eord[:first])
        S=bit(Eord[first])
        for j in range(1,t):
            assert S&A==S and S.bit_count()==j
            if (first+1)>=j+7-t:
                s=(S&~E).bit_count()
                U=mask(Eord[:s+7-t])
                assert U&poison==U
                D=(E&~U)|(S&~E)
                assert D.bit_count()==t-1 and S&D==S
                W=witness(D)
                assert W&U
                assert (W&~poison).bit_count()<=5
            else:
                W=witness(S)
            new=A&W
            assert new and not W&S
            S|=new&-new
        out.add(S)
    assert len(out)<=branch_bound(t)

def tree(n,L,R):
    E=[(i,i+1) for i in range(n+1)]
    N=n+2
    for z,arms in [(0,L),(n+1,R)]:
        for l in arms:
            e=[]
            for _ in range(l):
                E.append((z if not e else e[-1],N))
                e.append(N)
                N+=1
    adj=[0 for _ in range(N)]
    for v,w in E:
        adj[v]|=bit(w);adj[w]|=bit(v)
    return adj

controls=[(10,[3,3]+[2]*5,[2,2]),(22,[2,2],[2,4]),(13,[2,3,4],[2,2,4]),
          (11,[2,3]+[2]*3,[2,2,4]),(18,[2,2],[2,2,2,2]),(24,[2,2],[2,2])]
geometries=low=0
for n,Lft,Rgt in controls:
    adj=tree(n,Lft,Rgt)
    if len(adj)!=32:
        continue
    E=tuple(bit(v)|bit(w) for v,nb in enumerate(adj) for w in bits(nb) if v<w)
    V=(1<<len(adj))-1
    for Q in combinations(range(len(adj)),4):
        S=mask(Q)
        N_S=0
        for v in Q:
            N_S|=adj[v]
        if N_S&S:
            continue
        b=N_S.bit_count()
        assert b>=3
        H=V&~(S|N_S)
        e=sum(T&H==T for T in E) if b==3 else 0
        if b==3:
            assert e>=19
            low+=1
        val=C(H.bit_count(),2)-e
        assert val<=281
        geometries+=1
assert low and geometries
print(f"Verified {cases} forbidden-six-set incidence cases, both prefix bounds, "
      f"and {geometries} geometric four-covers ({low} with the deficit boundary).")
