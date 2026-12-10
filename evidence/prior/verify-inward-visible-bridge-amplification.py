#!/usr/bin/env python3
"""All-density exact scalar certificates and independent physical local audits."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random

checks=Counter();rng=Random(601234230)
def bd(A0,L0,rho):
    D=A0+L0;p=A0/D
    def dev(b):
        Z=Q(5,4)*(1-rho)**b
        return Z/(1+Z)*p*b/(D-b)
    checks["exact finite state-deletion coefficient envelope"]+=L0+1
    return p+max(dev(b) for b in range(L0+1))
def ceil(z):return -(-z.numerator//z.denominator)
def lam(t):return min(Q(1,2),t/(1-3*t))
bands=list(map(Q,("1/12",".09",".10",".11",".115",".12",".13",".15",
                   "1/6",".175",".18",".20",".23",".26")))
vals=[]
for l,h in zip(bands,bands[1:]):
    for typ,gg in enumerate((Q(4,3),Q(11,9),Q(8,7))):
        R=max(ceil((Q(5,2)*61-2)*l),(0,62,92)[typ])
        beta=1-Q(3,R)
        e=(lam(l)+lam(l)**2)/l*(1-beta*l)**31
        d=(1-Q(1,R))/(1-2*l+3*h/R)/(1+lam(h))**4
        G=max(gg,Q(3,5)/h-4);c=G/(G-1)
        if h<=Q(1,6): J=P=bd(R,(R*(1/h-3)).__floor__(),beta*l)
        else:
            J=bd(Q(6*R,7),2*R-3,beta*l)
            P=bd(Q(36*R,49),2*R-4,beta*l)
        assert d>(c+1)*e
        assert 2*J+P+(4*c+1)*e*h<1
        z=lam(h) if h<=Q(1,5) else Q(3,5)
        assert (1-z)/(1+z)**6>e*h
        vals.append((l,h,typ,J,P,e))
        checks["uniform density and rank/arm ratio bands"]+=1
assert Q(4,6*7)+Q(6,30*6)<Q(60,51*8)
assert 31*(1-Q(3,13))>15
assert min(Q((n+1)//2)-Q(n//3) for n in range(28,34))>=5

v={};exec(Path("verify-balanced-batches-subquartic.py").read_text().split("for p,q in")[0],v)
graph=v["graph"];mu=v["mu"];independent=v["independent"]
def arms_only(G,first):
    out=[]
    for s in (0,1):
        block=[]
        for i in first[s]:
            p=[i];prev=s
            while G[p[-1]]-{prev}:
                prev,j=p[-1],next(iter(G[p[-1]]-{prev}));p.append(j)
            block.append(p)
        out.append(block)
    return out
def greedy(G,F,B,r,preferred=()):
    A=set(F)
    if A&B or not independent(G,A):return None
    pool=list(set(range(len(G)))-A-B)
    rng.shuffle(pool);pool.sort(key=lambda i:i not in preferred)
    for p in pool:
        if len(A)==r:return A
        if not G[p]&A:A.add(p)
    return A if len(A)==r else None
def alpha_path(Q0,G):
    Q=set(Q0);a=0
    while Q:
        p=Q.pop();z=1;st=[p]
        while st:
            new=G[st.pop()]&Q
            Q-=new;st.extend(new);z+=len(new)
        a+=(z+1)//2
    return a
shapes=[
 ((2,)*30,(2,)*31,40),
 ((2,4,6)*11,(2,6,8)*11,53),
 ((6,)*17,(6,)*17,28),
 ((8,)*7,(2,)*42,56),
 ((2,)*2,(2,)*70,71),
 ((2,)*25,(2,)*42,470),
 ((2,4)*10,(2,4)*21,190),
]
for al,ar,n in shapes:
    G,FIRST,LEAF,X=graph(al,ar,n)
    arms=arms_only(G,FIRST);V=set(range(len(G)));bridge=set(X);N=len(G)-2
    U=sum((l+1)//3 for l in al+ar);m=len(al)+len(ar)
    rs=mu(G)//2
    for r in {rs,max(8,rs-1),max(8,(2*rs)//3)}:
      assert 2*r<=mu(G)
      if not 60<=U<6*r:continue
      gamma=1+Q(U,3*r)
      reserve=(Q(U,15))/(r+Q(2*U,5));mass0=gamma/(r+Q(2*U,5))
      K=Q(U,6)-3
      le=LEAF[0][al.index(max(al))]; re=LEAF[1][ar.index(max(ar))]
      active={le,re,X[0],X[-1]}|set(X[3:-3])
      eta,theta=-2,-3
      def ports(A):return X[2 if X[0] in A else 1],X[-3 if X[-1] in A else -2]
      def tag(A):
        z,w=ports(A)
        return (A&active)|({eta} if z in A else set())|({theta} if w in A else set())
      def forbidden(C,A):
        z,w=ports(A)
        return (C&active)|({z} if eta in C else set())|({w} if theta in C else set())
      def prep(A,S,y):
        P=set(A)-{y}-S;B=[]
        for s in S:
          for a in arms[s]:
            l=len(a);h=len(set(a)&P)
            free=[u for u in a[1:] if u not in P and not (G[u]&P)]
            lose=len(free)< l-l//3-2*h
            if l>2 and a[1] in P:
                assert not lose;P.remove(a[1]);P.add(a[0])
            if lose:B.append(a[0] if l==2 or a[2] in P else a[1])
        assert independent(G,P) and independent(G,set(B))
        assert not any(w in P or G[w]&P for w in B)
        return P,B
      def inverse(T,S,y):
        P=set(T)|S|{y}
        for s in S:
          for a in arms[s]:
            if len(a)==2:P.discard(a[0])
            elif a[1] in P:P.remove(a[1])
            elif a[0] in P:
                P.remove(a[0])
                if a[2] not in P:P.add(a[1])
        return P
      for j in (3,n//2,n-4):
        y=X[j];sources={}
        for g in range(34):
            S=({0,1} if g%4==3 else {0} if g%4==1 else {1} if g%4==2 else set())
            other={0,1}-S;DS=rng.choice((set(),{0},{1},{0,1}))
            forced={y}
            if g%5==1 and j==3 and 0 not in S:forced.add(X[0])
            if g%5==2 and j==n-4 and 1 not in S:forced.add(X[-1])
            A=greedy(G,S|forced,other,r,set(X) if g%3 else set())
            if A is None:continue
            bad_force={y}|DS
            if j==3 and X[0] in A and 0 not in DS:bad_force.add(X[1])
            if j==n-4 and X[-1] in A and 1 not in DS:bad_force.add(X[-2])
            B=greedy(G,bad_force,forbidden(tag(A)-{y},bad_force)|({0,1}-DS),r,set(X))
            if B is None or tag(A)&tag(B)!={y}:continue
            sources[frozenset(A)]=frozenset(B)
        normal=defaultdict(Q);refund=defaultdict(Q); invs=defaultdict(set)
        for A,B in sources.items():
            S=set(A)&{0,1};s=len(S)
            Q0=set(A)-{y}; src=tag(A)-{y};bad=tag(B)-{y}
            base,marks=prep(A,S,y);beta=len(marks)
            free={p for p in V-Q0-{0,1} if not(G[p]&Q0)}
            add=[]
            for p in free-{y}:
                T=Q0|{p}
                now=tag(T)
                assert src<=now
                if not now&bad:add.append(p)
            free_bridge=free&bridge
            actual=(B&bridge)
            assert independent(G,actual)
            assert len(free_bridge-set(add))<=alpha_path(free_bridge,G)+2
            j0=len(Q0&bridge)
            assert len(set(add)&bridge)>=Q(n-s-4*j0-5,2)
            lb=r+Q(U,2)+Q(3*s,2)-beta-Q(11,2)
            assert len(add)>=lb
            if not s:assert len(add)>=r+Q(2*U,5)
            mass=mass0 if not s else Q(1,r-s)
            for p in add:normal[frozenset(Q0|{p})]+=mass
            if s:
                required=max(0,gamma-Q(lb,r-s))
                assert max(0,gamma-len(add)*mass)<=required
                if required:
                    assert beta>K
                    each=required/comb(beta,s+1)
                    cap=Q(2,(K-1)*(r-1)) if s==1 else Q(6,(K-1)*(K-2)*(r-2))
                    assert each<=cap
                    combs=(list(combinations(marks,s+1)) if comb(beta,s+1)<=35 else
                           [tuple(sorted(rng.sample(marks,s+1))) for _ in range(35)])
                    for P in set(combs):
                        T=frozenset(base|set(P))
                        assert len(T)==r and independent(G,T) and tag(T)==src
                        assert inverse(T,S,y)==A
                        assert not(tag(T)&bad)
                        key=T,frozenset(S);invs[key].add(A)
                        refund[T]+=each
                    checks["positive bridge-amplified physical backup rows"]+=1
            checks["actual independent bad-bridge candidate floors"]+=1
        assert all(len(q)==1 for q in invs.values())
        for T in normal.keys()|refund.keys():
            assert normal[T]+refund[T]<=1
            if not T&{0,1}:assert normal[T]<=1-reserve and refund[T]<=reserve
            checks["real common target ledger"]+=1

# Test the improved exact h/N occupancy at intermediate deletion stages.
for a,b,n in [((2,2),(4,6,6),18),((2,6,8),(2,8,12),28),((2,)*15,(2,)*17,47),
              ((4,6)*10,(6,8)*10,20)]:
    G,FIRST,LEAF,X=graph(a,b,n);N=len(G)-2
    allv=set(range(len(G))); arms=arms_only(G,FIRST)
    @lru_cache(maxsize=1024)
    def I(f,k):
        if k<0:return 0
        S=set(f);D=[1]+[0]*k
        while S:
            p=S.pop();st=[p];l=1
            while st:
                new=G[st.pop()]&S;S-=new;st.extend(new);l+=len(new)
            z=[comb(l-i+1,i) for i in range(min(k,(l+1)//2)+1)]
            E=[0]*(k+1)
            for i,a0 in enumerate(D):
                if a0:
                    for j,b0 in enumerate(z[:k+1-i]):E[i+j]+=a0*b0
            D=E
        return D[k]
    for cut in ({0,1,X[0],X[1]},
                {0,1,X[len(X)//2-1],X[len(X)//2],X[len(X)//2+1]}):
      for s in (0,1):
        pool=allv-cut
        for arm in arms[s]:
            x=arm[0];B=pool-{x}|set() # no modification of original pool yet
            for k in (3,min(8,mu(G)//2-1),mu(G)//2-1):
                T=I(frozenset(pool),k)
                picked=I(frozenset(pool-{x}-G[x]),k-1)
                assert N*picked>=k*T
                checks["exact genuine h/N even-arm endpoint counts"]+=1
            pool=B
for l,v in checks.items():print(l+":",v)
