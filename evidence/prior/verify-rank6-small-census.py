#!/usr/bin/env python3
"""Census of the remaining small rank-six long-bridge/no-short-arm trees."""
from collections import Counter
from itertools import product,combinations
from math import comb

def parts(a,b=2,p=()):
    if not a:
        if len(p)>=2:
            yield p
    for i in range(b,a+1):
        yield from parts(a-i,i,p+(i,))

def graph(n,A,B):
    ed=[(i,i+1) for i in range(n+1)]
    j=n+2
    for hub,arms in ((0,A),(n+1,B)):
        for l in arms:
            ed.append((hub,j))
            ed.extend((k,k+1) for k in range(j,j+l-1))
            j+=l
    G=[set() for _ in range(j)]
    for v,w in ed:
        G[v].add(w); G[w].add(v)
    return G

def mu(G):
    def go(v,parent):
        T=[go(w,v) for w in G[v]-{parent}]
        yes=1+sum(min(b,c) for a,b,c in T)
        no=min(
            (sum(min(a,b) if i!=k else a
                 for i,(a,b,c) in enumerate(T)) for k in range(len(T))),
            default=10**5)
        need=sum(b for a,b,c in T)
        return yes,no,need
    return min(mu0 for mu0 in go(0,-1)[:2])

def layer(T,k,X):
    def prod(a,b):
        return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(k+1)]
    def coefs(X):
        seen=set()
        def visit(v):
            seen.add(v)
            a,b=[1]+[0]*k,[0,1]+[0]*(k-1)
            for w in (T[v]&X)-seen:
                if w not in seen:
                    c,d=visit(w)
                    a=prod(a,[q+r for q,r in zip(c,d)])
                    b=prod(b,c)
            return a,b
        p=[1]+[0]*k
        for v in X:
            if v not in seen:
                a,b=visit(v)
                p=prod(p,[q+r for q,r in zip(a,b)])
        return p[k]
    return coefs(X)

def stars(T,k):
    return [layer(T,k,set(range(len(T)))-{z}-T[z]) for z in range(len(T))]

def main():
    for N in range(24,32):
        cnt=Counter()
        lo=None
        hi=None
        counts=[0,0]
        fa=comb(N-1,5)-comb(N-4,5)+comb(N-4,3)
        for n in range(9,N-9):
            for s in range(4,N-n-5):
                for A,B in product(parts(s),parts(N-n-2-s)):
                    if A>B:
                        continue
                    G=graph(n,A,B)
                    assert len(G)==N
                    m=mu(G)
                    assert m<=(N-n-2)//2+(n+2)//3
                    if m<12:
                        continue
                    cnt[n]+=1
                    if N==28: assert n==10 and A+B==(2,)*8
                    allstars=stars(G,5)
                    M=max(allstars)
                    lo=M if lo is None else min(lo,M)
                    hi=M if hi is None else max(hi,M)
                    if N <= 30:
                        V=set(range(N))
                        for u,v in combinations(V,2):
                            ext=0 if v in G[u] else layer(G,4,V-{u,v}-G[u]-G[v])
                            val=fa-comb(N-2,4)+ext
                            counts[val>M]+=1
                    for z in (0,n+1):
                        assert allstars[z]+comb(N-8,4)<=M
        print(N,sum(cnt.values()),sorted(cnt.items()),lo,hi, "two-cover bounds proved/inconclusive", counts)
        if N<=27: assert not cnt
        if N==28: assert cnt=={10:3}
        if N==31: assert sum(cnt.values())==469
    for N in range(28,32):
        assert comb(N-8,4)>=comb(N-4,3)
        assert comb(N-13,5)>=comb(N-4,3)
        assert 22493<comb(N-6,5)

if __name__=="__main__":
    main()
