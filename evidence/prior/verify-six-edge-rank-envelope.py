#!/usr/bin/env python3
"""Actual bridge-coefficient certificate for the tiny residual rank interval."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb

K=9
checks=Counter()
@lru_cache(None)
def path(n):
    assert n>=0
    return tuple(comb(n+1-j,j) if 2*j<=n+1 else 0 for j in range(K+1))
def times(a,b):
    return tuple(sum(a[i]*b[j-i] for i in range(j+1)) for j in range(K+1))
def dot(a,b,k):
    return sum(a[i]*b[k-i] for i in range(k+1)) if k>=0 else 0
@lru_cache(None)
def arm(a,b,c,cut):
    if not(a+b+c):return (1,)+(0,)*K
    if a:return times(arm(a-1,b,c,cut),path(2-cut))
    if b:return times(arm(a,b-1,c,cut),path(4-cut))
    return times(arm(a,b,c-1,cut),path(6-cut))

@lru_cache(None)
def residual_path(n,F,B):
    if F&B or F&(F<<1):return (0,)*(K+1)
    unavailable=(F|B|(F<<1)|(F>>1))&((1<<n)-1)
    prod0=(1,)+(0,)*K
    i=0
    while i<n:
        if unavailable>>i&1:i+=1;continue
        j=i+1
        while j<n and not(unavailable>>j&1): j+=1
        prod0=times(prod0,path(j-i));i=j
    return prod0
@lru_cache(None)
def near_pairs(n):
    result=[]
    # For n=9 no intermediate pair is compared.
    for y in range(3,n-3):
      for z in range(y+2,n-3):
        F=(1<<y)|(1<<z);states=[]
        for s,t in ((0,0),(0,1),(1,0),(1,1)):
          B=s|(t<<(n-1))
          pol=[0]*(K+1)
          for a,b in product((0,1),repeat=2):
            A=F|a|(b<<(n-1));
            bad=B|(1<<(1+a))|(1<<(n-2-b))|((1-a))|((1-b)<<(n-1))
            p=residual_path(n,A,bad)
            for k in range(a+b,K+1):pol[k]+=p[k-a-b]
          states.append(tuple(pol))
        result.append(tuple(states))
    return result

def types(k):
    for c in range(k//6+1):
      for b in range((k-6*c)//4+1):
        a=(k-6*c-4*b)//2
        if a+b+c>=2:yield (a,b,c)

def domination(n,A,B):
    U=sum(A)+A[2]+sum(B)+B[2]
    return U+min(s+t+(1-s)*A[1]+(1-t)*B[1]+
           (n-s-t+(1-s)*(A[0]+A[1]==0)+(1-t)*(B[0]+B[1]==0)+2)//3
           for s,t in product((0,1),repeat=2))

def maxlower(n,A,B,r,armfull):
    out=[]
    # Two real outer endpoints, same true rank in original tree.
    out.append(dot(armfull[0],path(n-2),r-1)+dot(armfull[1],path(n-3),r-2))
    out.append(dot(armfull[0],path(n-2),r-1)+dot(armfull[2],path(n-3),r-2))
    for side,C,O in ((0,A,B),(1,B,A)):
      for l in (2,1,0):
        if not C[l]:continue
        D=list(C);D[l]-=1
        ans=0
        for s,t in ((0,0),(0,1),(1,0),(1,1)):
            poly=times(arm(*D,s),arm(*O,t))
            poly=times(poly,path(max(0,(l+1)*2-2-s)))
            ans+=dot(poly,path(n-s-t),r-1-s-t)
        out.append(ans)
    return max(out)
worst=None
for r in (8,9):
    c=5*r+1
    for N in range(4*r-2,6*r+1):
      for n in range(9,N-11):
        if (N-n)%2:continue
        h=(N-n)//2
        for u in range(2,h-1):
          for A in types(2*u):
            for B in types(2*(h-u)):
              if A>B or not(A[2] or B[2]):continue
              if 2*r>domination(n,A,B):continue
              if r>=domination(n,A,B)//2+1 or domination(n,A,B)//2>=n+3:continue
              checks["actual residual rank/order/length profiles"]+=1
              packs=[times(arm(*A,s),arm(*B,t)) for s,t in ((0,0),(0,1),(1,0),(1,1))]
              V=sum(dot(a,path(n-2-s-t),r-1-s-t) for a,(s,t) in zip(packs,((0,0),(0,1),(1,0),(1,1))))
              J=sum(dot(a,path(n-4-s-t),r-2-s-t) for a,(s,t) in zip(packs,((0,0),(0,1),(1,0),(1,1))))
              M=maxlower(n,A,B,r,packs);E=max(0,V-M)
              P0=max((sum(dot(a,p,r-2-s-t) for a,p,(s,t) in zip(packs,b,((0,0),(0,1),(1,0),(1,1))))
                      for b in near_pairs(n)),default=0)
              T=2*J+P0+(4*c+1)*E
              if not worst or T*worst[1]>worst[0]*V:worst=(T,V,r,N,n,A,B,E)
              if n>9:assert T<V,("density",T,V,r,N,n,A,B,E)
              D=dot(packs[0],path(n-6),r-2)
              assert D>(c+1)*E
              checks["true gap and bridge comparisons"]+=1
print(worst)
for l,v in checks.items():print(l+":",v)
