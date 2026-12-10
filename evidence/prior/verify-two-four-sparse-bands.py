#!/usr/bin/env python3
"""Exact uniform sparse-band certificates and independent physical samples."""
from pathlib import Path
from fractions import Fraction as Q
g={}
exec(Path("verify-six-edge-uniform-bands.py").read_text().split("rngs=")[0],g)
mix=g["mixture"];coarse=g["coarse"]
from collections import Counter
checks=Counter()
def boxes(kind,lo0):
    bs=[x for x in map(Q,('5.75','5.85','6','6.25','6.5','6.55','6.6',
                         '6.65','6.75','7','7.25','7.5','8','9','10','12')) if x>=lo0]
    for R,H in ([(10,11),(12,13),(14,17),(18,24),(25,None)] if kind=="mixed"
                else [(7,8),(9,9),(10,13),(14,None)]):
        for lo,hi in zip(bs,bs[1:]):
            if H:
                J=mix(R,H,False,lo,hi);P=mix(R,H,True,lo,hi)
            else:
                rho=Q(R-3,R)/hi; L=((lo-3)*R).__floor__()
                J=coarse(R*hi/(hi+1),L,rho)
                P=coarse(R*(hi/(hi+1))**2,L,rho)
            c0=lo-4-Q(1,R) if R<10 else lo-4
            if kind=="mixed":c0=Q(3,5)*lo-2-Q(17,5*R)
            assert c0>1
            c=c0/(c0-1);z=lo-3
            if kind=="pure":
                E=(1+1/z)/(z*z+3*z+2+(z+2)/(1+1/z))
                zz=min(1/z,Q(H-2)/((lo-3)*H+3)) if H else 1/z
                assert (c+1)*(zz+zz**2)<1
                assert E<Q(2,3)*Q(3,4)**8
            else:
                z=lo-3+min(0,(lo-7)/(R-1))
                E=(1+1/z)/sum(q*z**(4-j) for j,q in enumerate((1,7,16,13,3)))
                D=(1-Q(1,R))/(hi-2+Q(3,R))/(1+1/(lo-3))**4
                assert (c+1)*E<D
                assert E<Q(3,5)*Q(5,7)**8
            assert 2*J+P+(4*c+1)*E<1
            checks[kind+" uniform sparse-box pair and actual reserve inequalities"]+=1
boxes("mixed",Q(23,4));boxes("pure",Q(13,2))
from math import comb
from random import Random
from functools import lru_cache
from itertools import product
v={};exec(Path("verify-balanced-batches-subquartic.py").read_text().split("for p,q in")[0],v)
graph=v["graph"];mu=v["mu"];independent=v["independent"]
rng=Random(601234306)
for kind,n,m in product((False,True),(9,10,12,15,59,105),(12,20,30)):
    A=(2,)*(m//2);B=(2,)*(m-m//2)
    if kind:A=(4,4)+A
    G,FIRST,LEAF,X=graph(A,B,n);N=len(G)-2;Vtx=set(range(len(G)))
    r=min(mu(G)//2, (N*Q(4,23) if kind else N*Q(2,13)).__floor__())
    if r<(10 if kind else 7) or N>=12*r:continue
    lo=Q(N,r)
    @lru_cache(maxsize=1024)
    def layer(ls,k):
        if k<0:return 0
        D=[1]+[0]*k
        for n in ls:
            A0=[comb(n+1-j,j) for j in range(min(k,(n+1)//2)+1)]
            E=[0]*(k+1)
            for i,a in enumerate(D):
                if a:
                    for j,b in enumerate(A0[:k+1-i]):E[i+j]+=a*b
            D=E
        return D[k]
    @lru_cache(maxsize=2048)
    def comps(Q0):
        res=[];U=set(Q0)
        while U:
            st=[U.pop()];l=1
            while st:
                near=G[st.pop()]&U
                U-=near;st.extend(near);l+=len(near)
            res.append(l)
        return tuple(sorted(res))
    def cnt(F,B):
        if F&B or not independent(G,F):return 0
        undecided={0,1}-F-B
        if undecided:
            y=min(undecided);return cnt(F|{y},B)+cnt(F,B|{y})
        rem=Vtx-F-B-set().union(*(G[i] for i in F))
        return layer(comps(frozenset(rem)),r-len(F))
    states=[]
    for s,t,a,b in product((False,True),repeat=4):
        S=({0} if s else set())|({1} if t else set())
        F=S|({X[0]} if a else set())|({X[-1]} if b else set())
        D=({0,1}-S)|({X[0]} if not a else set())|({X[-1]} if not b else set())
        le,re=X[1+a],X[-2-b]
        states.append((F,D,le,re))
    LE=LEAF[0][0];RI=LEAF[1][0]
    V=sum(cnt(F|{le},B) for F,B,le,re in states)
    V0=sum(cnt(F|{le},B) for F,B,le,re in states if F.isdisjoint({0,1}))
    E0=V-cnt({LE},set())
    if kind:
        z=(N-3*r-4)/Q(r-1)
        E=(1+1/z)/sum(q*z**(4-j) for j,q in enumerate((1,7,16,13,3)))
    else:
        z=lo-3;E=(1+1/z)/(z*z+3*z+2+(z+2)/(1+1/z))
    assert 0<=E0<=E*V0
    last=X[3:6] if n==9 else [X[n//2]]
    count=6+len(last)
    W=[0]*(1<<count);D=[0]*(1<<count)
    for F0,B0,le,re in states:
        marks=[LE,RI,X[0],X[-1],le,re]+last
        for q in range(len(W)):
            if (bool(q&4)!=(X[0] in F0)) or (bool(q&8)!=(X[-1] in F0)):continue
            F={v for j,v in enumerate(marks) if q>>j&1}|F0
            B=(set(marks)-F)|B0;T=cnt(F,B);W[q]+=T
            if F0.isdisjoint({0,1}):D[q]+=T
    for q in range(1,len(W)):
        for i in range(count):
            if not (q>>i&1):
                assert W[q]>=W[q|1<<i]
                checks["true exact sparse terminal equalities and monotonicities"]+=1
    for i in (4,5):
        assert sum(W[q] for q in range(len(W)) if q>>i&1)==V
        assert all(D[1<<i]-D[1<<i|1<<j]>=E0 for j in range(count) if j!=i)
    if n in (9,10,12):checks["small physical bridge rows"]+=1
    comps.cache_clear();layer.cache_clear()
for l,v in checks.items():print(l+":",v)
