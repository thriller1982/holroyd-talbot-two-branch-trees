"""Exact bridge/leaf coefficient reserve for finite dense corner. No family search."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
from sys import argv

ST=list(product((0,1),repeat=2))
K=27 # all structural corner caps validated before coefficient calculation
def lam(n):return n-n//3
@lru_cache(maxsize=256)
def path(n):return tuple(comb(n+1-j,j) for j in range(min(K,(n+1)//2)+1))
def times(a,b):
    ans=[0]*min(K+1,len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b[:len(ans)-i]):
            ans[i+j]+=x*y
    return tuple(ans)
def dot(a,b,k):
    return sum(a[i]*b[k-i] for i in range(max(0,k+1-len(b)),min(len(a),k+1)))
@lru_cache(maxsize=4096)
def arm(a,b,cut):
    if not(a+b):return (1,)
    if a:return times(arm(a-1,b,cut),path(2-cut))
    return times(arm(a,b-1,cut),path(4-cut))

def actual_mu(n,A,B):
    m=sum(A)+sum(B);v=A[1]+B[1]
    return min(m+v+s+t-s*A[1]-t*B[1]+(n-s-t+2)//3 for s,t in ST)

def maxlower(n,A,B,r,packs):
    out=[]
    out.append(dot(packs[0],path(n-2),r-1)+dot(packs[1],path(n-3),r-2))
    out.append(dot(packs[0],path(n-2),r-1)+dot(packs[2],path(n-3),r-2))
    for C,O in ((A,B),(B,A)):
      for l in (1,0):
        if not C[l]:continue
        D=list(C);D[l]-=1
        ans=0
        for s,t in ST:
            poly=times(arm(*D,s),arm(*O,t))
            poly=times(poly,path(max(0,2*l-s)))
            ans+=dot(poly,path(n-s-t),r-1-s-t)
        out.append(ans)
    return max(out)

@lru_cache(maxsize=8000)
def pairs_poly(u,d,w):
    return times(times(path(u),path(d)),path(w))

def pair_cap(n,r,A,B,packs,M):
    ps=[Q(0)]*4;ts=[0]*4
    N=n+2*sum(A)+2*sum(B)+2*(A[1]+B[1])
    S=(sum(A),sum(B))
    la=2*(sum(A)+sum(B))+A[1]+B[1]+lam(n)
    for z,((s,t),p) in enumerate(zip(ST,packs)):
        k=r-1-s-t
        x=(s+t);b=s*S[0]+t*S[1]
        q=1-Q(k-1,N)
        u=k*q**3
        L=max(la-x-b-4-2*(k-1),N-x-b-4-3*(k-1))
        ps[z]=u/(u+L) if L>0 else Q(1)
        if z:
            ts[z]=Q(r-1,la-3-2*(r-2))*(1-Q(k,N))**b
            if z==3:ts[z]*=Q(r-2,la-3-2*(r-3))
    def enough(z):
        return z>=ps[0]+sum(w*max(0,p-z) for w,p in zip(ts,ps))
    hi=Q(1);lo=ps[0]
    for _ in range(12):
        md=(hi+lo)/2
        if enough(md):hi=md
        else:lo=md
    assert enough(hi)
    return hi*M

def exact_pair(n,r,packs):
    val=0
    for y in range(3,n-3):
      for z in range(y+2,n-3):
        term=0
        for (s,t),p in zip(ST,packs):
            p1=tuple(sorted((y-2-s,max(0,z-y-3),n-z-3-t)))
            term+=dot(p,pairs_poly(*p1),r-2-s-t)
        val=max(val,term)
    return val

def main():
    intervals=cases=failed=eprec=marker=more=0
    rows=Path(argv[1] if len(argv)>1 else ".four-edge-residual.txt").read_text().splitlines()
    for line in rows:
        m,v,n,L,H=map(int,line.split())
        assert H<=K
        for a in range(2,m//2+1):
            b=m-a
            for u in range(max(0,v-b),min(v,a)+1):
                w=v-u;A=(a-u,u);B=(b-w,w)
                if a==b and u>w:continue
                hi=min(H,actual_mu(n,A,B)//2)
                if L>hi:continue
                intervals+=1
                packs=[times(arm(*A,s),arm(*B,t)) for s,t in ST]
                N=n+2*m+2*v;la=2*m+v
                for r in range(L,hi+1):
                    cases+=1
                    V=sum(dot(p,path(n-2-s-t),r-1-s-t) for p,(s,t) in zip(packs,ST))
                    J=sum(dot(p,path(n-4-s-t),r-2-s-t) for p,(s,t) in zip(packs,ST))
                    M=maxlower(n,A,B,r,packs)
                    E=max(0,V-M);D=dot(packs[0],path(n-6),r-2)
                    V0=dot(packs[0],path(n-2),r-1)
                    dcut=8 if n==9 else 6
                    RR=la+lam(n-2)-dcut-2*(r-2)
                    assert RR>0
                    rr=Q(r-1,RR)
                    assert rr<1 and Q(E,V0)<(1-rr)/(1+rr)**dcut,(m,v,n,A,B,r)

                    if E==0:marker+=1
                    gamma=max(1+Q(1,5*r),(max(Q(2*la+n-4*r-5,2),la+n-4*r+3)-(3 if r>=10 else 4))/r,
                              min(Q(N-4*r+3+2*(s+t)-a*s-b*t,r-s-t) for s,t in ST))
                    c=gamma/(gamma-1)
                    if not D>(c+1)*E:
                        failed+=1
                        if failed<12:print("deficit",m,v,n,A,B,r,c,float(Q(E,D)),flush=True)
                        continue
                    if n==9:continue
                    upper=pair_cap(n,r,A,B,packs,M)
                    # M is merely a lower bound on the actual maximum. Compare
                    # conditional P*/M_actual to upper/M, the proved uniform bound.
                    if 2*Q(J,V)+upper/M+(4*c+1)*Q(E,V) < 1:
                        continue
                    eprec+=1
                    P=exact_pair(n,r,packs)
                    if 2*Q(J,V)+Q(P,M)+(4*c+1)*Q(E,V)>=1:
                        failed+=1
                        if failed<12:print("pair",m,v,n,A,B,r,c,float(Q(E,D)),flush=True)
                    else:more+=1
    print("ranges",intervals,"coefficients",cases,"zero excess",marker,"exact-pair calls",eprec,"saved",more,"failed",failed)
    assert failed==0

if __name__=="__main__":
    main()
