#!/usr/bin/env python3
"""Replay compact trace search proofs with independent polynomial counts."""
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import runpy
import sys

g = runpy.run_path(str(Path(__file__).with_name('verify-rank6-small-census.py')))
parts, graph, mu, stars = (g[k] for k in ('parts','graph','mu','stars'))

def conv(a,b,k=6):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(k+1))

@lru_cache(None)
def path(m):
    return tuple(comb(m-i+1,i) if m-i+1>=i else 0 for i in range(7))

def favorite(a):
    return next((i for i,l in enumerate(a) if l%2),len(a)-1)

def sidepoly(a, leaf, center):
    f=favorite(a)
    out=(1,0,0,0,0,0,0)
    for i,l in enumerate(a):
        m=l-center
        if i==f:
            m-=2 if leaf else 1
        out=conv(out,path(max(0,m)))
    return out

def weights(n,A,B):
    tab={}
    left=[sidepoly(A,l,z) for l,z in product(range(2),repeat=2)]
    right=[sidepoly(B,l,z) for l,z in product(range(2),repeat=2)]
    for pl,pr,l,r in product(range(2),repeat=4):
        coeff=[0]*7
        for z,w in product(range(2),repeat=2):
            if (pl and z) or (pr and w):
                continue
            p=conv(left[2*l+z],right[2*r+w])
            for k in range(z+w,7):
                coeff[k]+=p[k-z-w]
        tab[pl,pr,l,r]=coeff
    result={}
    for bridge in range(1<<n):
        if bridge&(bridge>>1):
            continue
        p=bridge.bit_count()
        if p>6:
            continue
        pl,pr=bridge&1,(bridge>>(n-1))&1
        for l,r in product(range(2),repeat=2):
            q=p+l+r
            if 2<=q<=6:
                w=tab[pl,pr,l,r][6-q]
                if w:
                    result[bridge+(l<<n)+(r<<(n+1))]=w
    return result

def bits(x):
    while x:
        b=x&-x
        yield b.bit_length()-1
        x^=b

def coloring(available,order,W,nlab):
    # Independent first-fit implementation. For each trace-label store
    # a bitset of the classes whose union already uses that label.
    used=[0]*nlab
    maxima=[]
    for f in order:
        if f not in available:
            continue
        blocked=0
        for z in bits(f):
            blocked|=used[z]
        first=~blocked
        bit=first&-first
        i=bit.bit_length()-1
        assert i<=len(maxima)
        for z in bits(f):
            assert not used[z]&bit
            used[z]|=bit
        if i==len(maxima):
            maxima.append(W[f])
        else:
            maxima[i]=max(maxima[i],W[f])
    return sum(maxima)

def replay(n,W,bound,lines):
    orders=(sorted(W,key=lambda z:(-W[z],z.bit_count(),z)),
            sorted(W,key=lambda z:(z.bit_count(),-W[z],z)))
    seen=[0]*4
    def visit(P,earned):
        assert earned<=bound
        letter,*v=next(lines).split()
        if letter=='S':
            seen[0]+=1
            assert not v and earned+sum(map(W.__getitem__,P))<=bound
            return
        assert len(v)==1
        x,=map(int,v)
        if letter=='C':
            seen[1]+=1
            assert x in (0,1) and earned+coloring(P,orders[x],W,n+2)<=bound
            return
        assert letter in ('B','F') and x in P
        supers={f for f in P if f&x==x}
        rem={f for f in P if f&x and f not in supers}
        cost=sum(map(W.__getitem__,supers))
        if letter=='F':
            seen[2]+=1
            assert len(supers)+len(rem)==len(P)
            visit(rem,earned+cost)
        else:
            seen[3]+=1
            visit(rem,earned+cost)
            visit({f for f in P if f&x!=f},earned)
    visit(set(W),0)
    assert next(lines)=='E'
    return seen

def main(N,only=0):
    expected=set()
    for n in range(9,N-9):
        if only and n!=only:
            continue
        for l in range(4,N-n-5):
            for A,B in product(parts(l),parts(N-n-2-l)):
                if A<=B and mu(graph(n,A,B))>=12:
                    expected.add((n,A,B))
    allcounts=[0]*4
    completed=0
    p=Path(__file__).with_name(f'rank6-trace-{N}.cert')
    def cert_lines():
        with p.open() as f:
            for ln in f:
                ln=ln.strip()
                if ln and ln[0] in 'TSCFBE':
                    yield ln
    data=iter(cert_lines())
    for line in data:
        letter,*numbers=line.split()
        assert letter=='T'
        order,n,M,pop,a,*ls=map(int,numbers)
        A,B=tuple(ls[:a]),tuple(ls[a:])
        if only and only!=n:
            while next(data)!='E':
                pass
            continue
        assert order==N and (n,A,B) in expected
        expected.remove((n,A,B))
        G=graph(n,A,B)
        assert M==max(stars(G,5))
        W=weights(n,A,B)
        assert len(W)==pop
        count=replay(n,W,M,data)
        allcounts=[a+b for a,b in zip(count,allcounts)]
        completed+=1
    assert not expected
    print(f'N={N}, n_filter={only}, trees={completed}, caps={allcounts}, nodes={sum(allcounts)}')

if __name__=='__main__':
    # Independent basic colors and path coefficient controls.
    w={3:11,6:7,12:5}
    assert coloring(set(w),list(w),w,4)==18
    assert path(3)==(1,3,1,0,0,0,0)
    assert path(4)==(1,4,3,0,0,0,0)
    main(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 0)
