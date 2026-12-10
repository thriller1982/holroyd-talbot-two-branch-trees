"""Independent raw bridge geometry and fixed-polynomial envelope checks."""
from functools import lru_cache
from itertools import product
from math import comb
from random import Random

def legal(B):return not (B & (B<<1))

def trace(n,B,retained):
    a=1 if B&1 else 0
    b=1 if B&(1<<(n-1)) else 0
    return (B & retained) | (((B>>(1+a))&1)<<n) | (((B>>(n-2-b))&1)<<(n+1))

@lru_cache(maxsize=256)
def independent(n):
    if n==0:return (0,)
    if n==1:return (0,1)
    return independent(n-1)+tuple(x|(1<<(n-1)) for x in independent(n-2))

COUNT=0;PRIV=0;ALIASES=0
def check(n,B,D,y,s,t,mask):
    global COUNT,PRIV,ALIASES
    assert (B&D)&(1<<y)
    assert legal(B) and legal(D)
    S=s|(t<<(n-1))
    is_y=1<<y
    assert not (B&S) and (mask&is_y)
    QB=trace(n,B,mask);QD=trace(n,D,mask)
    if QB&QD!=is_y:return
    PRE=B^is_y
    block=PRE|(PRE<<1)|(PRE>>1)|S
    opts=priv=0
    for z in range(n):
        bz=1<<z
        if (block|is_y)&bz:continue
        Qt=trace(n,PRE|bz,mask)
        if ((QB^is_y)&Qt)!=(QB^is_y):continue  # protects ALL prior literal flags
        if Qt&QD:continue                     # actual bad-neighbor avoidance
        opts+=1
        if abs(z-y)==1:priv+=1
    j=B.bit_count()
    sizeD=D.bit_count()
    beta=max(0,n-s-t-3*(j-1)-sizeD,(n-s-t-4*(j-1)-4)//2)
    assert opts>=beta,(n,y,s,t,B,D,opts,beta)
    assert priv>=max(0,3-j),(n,y,s,t,B,D,priv)
    COUNT+=1
    PRIV+=j<=2
    ALIASES+=(B^D)&((1<<(n-1))|1)!=0

def arc_check():
  for n in range(9,12):
    universe=independent(n)
    full=((1<<n)-1)^((1<<1)|(1<<2)|(1<<(n-3))|(1<<(n-2)))
    for y in range(3,n-3):
      cy=[b for b in universe if b&(1<<y)]
      for s,t in product((0,1),repeat=2):
       for B in cy:
        if B&(s|(t<<(n-1))):continue
        for D in cy:
         check(n,B,D,y,s,t,full)
  rng=Random(601234431)
  for n in range(12,101):
    for it in range(450):
      y=rng.randrange(3,n-3)
      i,j=sorted((rng.randrange(3,y+1),rng.randrange(y,n-3)))
      mask=1|(1<<(n-1))
      mask|=((1<<(j-i+1))-1)<<i
      def bgen():
        B=1<<y
        for z in rng.sample(list(range(n)),rng.randint(0,n)):
          bz=1<<z
          if not ((B|(B<<1)|(B>>1))&bz):B|=bz
        return B
      B,D=bgen(),bgen()
      s=rng.randint(0,1) if B&1==0 else 0
      t=rng.randint(0,1) if B&(1<<(n-1))==0 else 0
      check(n,B,D,y,s,t,mask)
  print(COUNT,"physical bad-pair patterns,",PRIV,"private-neighbor controls,",ALIASES,"switched predecessors")

def con(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b):
        c[i+j]+=x*y
    return tuple(c)

def path(n):return tuple(comb(n+1-j,j) for j in range((n+1)//2+1))

def dom(a,b):
    return all(x<=y for x,y in zip(a,b+ (0,)*max(0,len(a)-len(b))))

def exact_pair_segments():
    checks=0
    for n in range(13,62):
      for s,t in product((0,1),repeat=2):
        G=path(n-8-s-t)
        P=con((1,1),G)
        P3=con((1,2,1),path(n-10-s-t))
        for y in range(3,n-3):
          for z in range(y+2,n-3):
            c=con(con(path(y-2-s),path(max(0,z-y-3))),path(n-z-3-t))
            assert dom(c,P)
            if z-y>=3:assert dom(c,P3)
            checks+=1
    print(checks,"literal three-segment coefficient envelopes")

if __name__=="__main__":
    arc_check()
    exact_pair_segments()
