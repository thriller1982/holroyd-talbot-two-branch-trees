#!/usr/bin/env python3
"""Six-edge reinsertion, denominator-aware mixture, and actual bridge/terminal replay."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb,prod
from pathlib import Path
from random import Random
checks=Counter();rng=Random(601234254)
coeff=(1,11,46,91,86,34,4)
def gap(R,H=None,dense=False):
    g=[Q(2*R-8+2*i,R-1-i) for i in range(6)]
    if H is None:
        g=[min(a,2) for a in g]
        num=Q(3,2)
    else:
        g=[min(a,Q(2*H-8+2*i,H-1-i)) for i,a in enumerate(g)]
        num=1+Q(H-7,2*H+4)*((1-Q(R-8,6*R))**2 if dense else 1)
    return num/sum(q*prod(g[j:]) for j,q in enumerate(coeff))
def coarse(A,L,ro):
    q=A/(A+L)
    zz=[]
    for b in range(L+1):
        a=Q(5,4)*(1-ro)**b
        zz.append(a/(1+a)*q*b/(A+L-b))
    checks["simple normalized conditional deletion inequalities"]+=L+1
    return q+max(zz)
def mixture(R,H,isP,lo,hi):
    A=[];L=[]
    for s in (0,1,2):
        ex=[(3,4,0),(2,3,1)] if isP else [(1,3,0)]
        a=[];l=[]
        for j,d,p in ex:
            a.append(Q((H-1-s-p)*R,H)*(hi*R/(hi*R+R-2-s-p))**j)
            K=-d+2*s+p
            ans=max(2*R+min(K,Q(K*R,H)),(lo-3)*R+Q((3*s+2*p+(not isP))*R,H))
            l.append(ans.__floor__())
        A.append(a);L.append(l)
    def p(s,b):
        return max(a/(a+l-b) if b<l else Q(1) for a,l in zip(A[s],L[s]))
    p0=p(0,0)
    u=Q(H-1,2*H-1)
    cap=[0,u,u*Q(H-2,2*H+1)]
    terms=[None]+[[((1-Q(R-1-s)/(hi*R))**b*cap[s],p(s,b)-p0)
                       for b in range(2*s,max(L[s])+1)] for s in (1,2)]
    low=Q(0);high=1-p0
    for _ in range(18):
        d=(low+high)/2
        q=sum((3-s)*max(w*max(0,pq-d) for w,pq in terms[s]) for s in (1,2))
        if q>d:low=d
        else:high=d
    assert sum((3-s)*max(w*max(0,pq-high) for w,pq in terms[s]) for s in (1,2))<=high
    checks["normalized finite state-envelope inequalities"]+=sum(map(len,terms[1:]))
    return p0+high
rngs=((10,11),(12,13),(14,17),(18,19),(20,21),(22,23),(24,24),(25,27),
      (28,29),(30,39),(40,49))
bins=list(map(Q,("3.75","4","4.25","4.5","4.6","4.65","4.7","4.75","4.8","4.85",
                  "4.9","4.95","5","5.25","5.5","6")))
bounds={}
for R,H in rngs:
    C=5*H+1 if R<24 else 1+Q(3*R,R-23)
    Z=gap(R,H,True)
    assert (1-Q(1,R))*Q(1,5)*Q(2,3)**4>(C+1)*Z
    for lo,hi in zip(bins,bins[1:]):
        J=mixture(R,H,False,lo,hi);P=mixture(R,H,True,lo,hi)
        assert 2*J+P+(4*C+1)*Z<1,(R,H,lo,hi)
        bounds[R,H,lo,hi]=J,P
        checks["dense rank and order ratio boxes"]+=1
JL=coarse(Q(6*50,7),2*50-3,Q(47,300))
PL=coarse(Q(36*50,49),2*50-4,Q(47,300))
E=gap(50)
assert 2*JL+PL+(5+Q(600,27))*E<1
for d in (7,12):
 for R,H in ((10,17),(18,23),(24,24),(25,49),(50,70)):
    C=5*H+1 if R<24 else 1+Q(3*R,R-23)
    S=coarse(Q(R),3*R if d==7 else 4*R,Q(R-3,R*d))
    Z=gap(R,H) if R<50 else E
    assert 3*S+(4*C+1)*Z<1
    assert (C+1)*Z<(1-Q(1,R))*Q(1,5)*Q(2,3)**4
assert E<Q(1,4)*Q(4,7)**8
# Two lowest ranks in the raw-but-not-already-sparse region.
EL=gap(8,9)
assert EL<Q(1,8)*Q(8,15)**8
assert 47*EL<Q(7,8*12)*Q(2,3)**4
for lo,hi in ((6,7),(7,8),(8,9),(9,10),(10,12)):
    J=mixture(8,9,False,Q(lo),Q(hi))
    P=mixture(8,9,True,Q(lo),Q(hi))
    assert 2*J+P+185*EL<1
    checks["two lowest ranks, joint raw order-ratio slabs"]+=1

# Test actual objects, not the structural scalar envelopes, on mixed arms
# and the nine-point bridge where all three middle coordinates stay real.
vv={};exec(Path("verify-balanced-batches-subquartic.py").read_text().split("for p,q in")[0],vv)
graph=vv["graph"];mu=vv["mu"];independent=vv["independent"]
cases=[]
for n in (9,10,12,13,16,24,28,37):
 for a,b in ((5,5),(11,4),(2,11),(10,9)):
    al=(6,)+(2,)*a; ar=tuple(rng.choice((2,2,4,6)) for _ in range(b))
    G=graph(al,ar,n)[0]
    if mu(G)>=20:cases.append((al,ar,n,max(10,mu(G)//2-1)))
for al,ar,n,r in cases:
    G,FIRST,LEAF,X=graph(al,ar,n);N=len(G)-2;Vtx=set(range(len(G)))
    assert 2*r<=mu(G)
    LE=LEAF[0][0];RI=LEAF[1][ar.index(max(ar))]
    @lru_cache(maxsize=4096)
    def layer(ls,k):
        if k<0:return 0
        D=[1]+[0]*k
        for n in ls:
            A=[comb(n+1-j,j) for j in range(min(k,(n+1)//2)+1)]
            E=[0]*(k+1)
            for i,a in enumerate(D):
                if a:
                    for j,b in enumerate(A[:k+1-i]):E[i+j]+=a*b
            D=E
        return D[k]
    @lru_cache(maxsize=4096)
    def components(Q0):
        Q1=set(Q0);ls=[]
        while Q1:
            st=[Q1.pop()];l=1
            while st:
                ne=G[st.pop()]&Q1
                Q1-=ne;st.extend(ne);l+=len(ne)
            ls.append(l)
        return tuple(sorted(ls))
    def cnt(F,B):
        if F&B or not independent(G,F):return 0
        H0={0,1}-F-B
        if H0:
            s=min(H0)
            return cnt(F|{s},B)+cnt(F,B|{s})
        forb=F|B|set().union(*(G[i] for i in F))
        return layer(components(frozenset(Vtx-forb)),r-len(F))
    states=[]
    for s,t,a,b in product((False,True),repeat=4):
        S={0} if s else set()
        if t:S.add(1)
        F=S|({X[0]} if a else set())|({X[-1]} if b else set())
        B=({0,1}-S)|({X[0]} if not a else set())|({X[-1]} if not b else set())
        le,re=X[2 if a else 1],X[-3 if b else -2]
        states.append((F,B,le,re))
    V=sum(cnt(F|{le},B) for F,B,le,re in states)
    V0=sum(cnt(F|{le},B) for F,B,le,re in states if F.isdisjoint({0,1}))
    J=sum(cnt(F|{le,re},B) for F,B,le,re in states)
    M=max(cnt({i},set()) for i in Vtx);E0=V-M
    base=next((x for x in rngs if x[0]<=r<=x[1]),None)
    capgap=gap(*base,N<6*r) if base else E
    assert 0<=E0<=V-cnt({LE},set())<=capgap*V0
    # True reconstructed H: remove eight actual marked-arm points and
    # eight available bridge positions, compare its real coefficient.
    z=FIRST[0][0];p0=z;arm=[z];prev=0
    while G[z]-{prev}:
        prev,z=z,next(iter(G[z]-{prev}));arm.append(z)
    assert len(arm)==6
    Hv=(Vtx-{0,1}-set(arm)-set(X[:2]))-set(X[-6:])
    H=components(frozenset(Hv))
    assert sum(coeff[j]*layer(H,r-1-j) for j in range(7))<=V0
    checks["actual two chunk reinsertion polynomial comparisons"]+=1
    c=5*r+1 if r<24 else 1+Q(3*r,r-23)
    if n>=10 and 6*r>N:
        if r>=50:JJ,PP=JL,PL
        else:
            JJ,PP=next(val for (k,h,lo,hi),val in bounds.items()
                       if k<=r<=h and lo<=Q(N,r)<=hi)
        assert J<=JJ*V
        for i,j in [(3,5),(3,n-4),(n-6,n-4)]:
            if i>=j:continue
            val=sum(cnt(F|{X[i],X[j]},B|{le,re}) for F,B,le,re in states)
            assert val<=PP*M
            checks["actual both-virtual-absent pair counts"]+=1
    last=X[3:6] if n==9 else [X[n//2]]
    count=6+len(last)
    W=[0]*(1<<count);D=[0]*(1<<count)
    for F0,B0,le,re in states:
        marks=[LE,RI,X[0],X[-1],le,re]+last
        for q in range(len(W)):
            if (bool(q&4)!=(X[0] in F0)) or (bool(q&8)!=(X[-1] in F0)):continue
            F={v for j,v in enumerate(marks) if q>>j&1}|F0
            B=(set(marks)-F)|B0
            T=cnt(F,B);W[q]+=T
            if F0.isdisjoint({0,1}):D[q]+=T
    for q in range(1,len(W)):
        for i in range(count):
            if not (q>>i&1):
                assert W[q]>=W[q|1<<i]
                checks["literal near-end exact terminal monotonic comparisons"]+=1
    for i in (4,5):
        assert sum(W[q] for q in range(len(W)) if q>>i&1)==V
        assert all(D[1<<i]-D[1<<i|1<<j]>=E0 for j in range(count) if j!=i)
    if n==9:checks["all three middle marks on the actual nine-point bridge"]+=1
    components.cache_clear();layer.cache_clear()
for l,v in checks.items():print(l+":",v)
