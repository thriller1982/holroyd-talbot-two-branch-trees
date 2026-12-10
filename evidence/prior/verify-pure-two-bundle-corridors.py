#!/usr/bin/env python3
"""Uniform hidden-arm Hall bundles; floating optimizer only proposes integer witnesses."""
import argparse
import gzip
import json
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path

U=1_000_000
ST=list(product((0,1),repeat=2))
def choose(n,k):return comb(n,k) if 0<=k<=n else 0
@lru_cache(maxsize=8192)
def arm(a,b):
    if b==0:return tuple(choose(a,k)*2**k for k in range(a+1))
    v=arm(a,b-1)
    return (v[0],)+tuple(x+y for x,y in zip(v[1:],v))+(v[-1],)
@lru_cache(maxsize=16000)
def F(n,k,a,b):
    if k<0:return 0
    return sum(c*choose(n+1-(k-i),k-i) for i,c in enumerate(arm(a,b)) if i<=k)

def masses(a,b,n,r):
    m=a+b
    v0=F(n-2,r-1,m,0)
    v1=F(n-3,r-2,a,b)
    v2=F(n-3,r-2,b,a)
    v3=F(n-4,r-3,0,m)
    V=v0+v1+v2+v3
    J=(F(n-4,r-2,m,0)+F(n-5,r-3,a,b)+F(n-5,r-3,b,a)+F(n-6,r-4,0,m))
    E=min(v1+v3,v2+v3)
    for x,y in ((a,b),(b,a)):
        ev=(F(n-4,r-3,m-1,0)-F(n-4,r-3,y,x-1)
            +F(n-5,r-4,x-1,y)-F(n-5,r-4,0,m-1))
        E=min(E,ev)
    assert 0<=E<V
    D=F(n-6,r-2,m,0)+F(n-9,r-3,m,0)+F(max(0,n-11),r-4,m,0)
    P0=0
    for g,x,y in ((0,m,0),(1,a,b),(1,b,a),(2,0,m)):
        d=n-8-g;k=r-2-g
        P0+=F(d,k,x,y)+F(d,k-1,x,y)
    return V,J,E,D,P0,v0

def gamma_needed(a,b,n,L,H):
    cmax=None
    for r in range(L,H+1):
        V,J,E,D,P,_=masses(a,b,n,r)
        if E==0:continue
        # Both homogeneous inequalities impose one strict charge cap.
        X=(V-E)*(V-2*J-E)-V*P
        if X<=0 or D<=E:return None
        c=min((D-E)*U//E,X*U//(2*E*(V-E)))
        cmax=c if cmax is None else min(cmax,c)
    if cmax is None:return U+1
    if cmax<=U:return None
    return cmax*U//(cmax-U)+1

def old_raw(a,b,n,L,H):
    r=H;N=n+2*(a+b)
    G=max(U+U//(5*r), 
          (max(4*(a+b)+n-4*r-5,2*(N-4*r+3))-2*(3 if L>=10 else 4))*U//(2*r))
    f=min((N-4*r+3)*U//r,(N-4*r+5-a)*U//(r-1),
          (N-4*r+5-b)*U//(r-1),(N-4*r+7-a-b)*U//(r-2))
    return max(G,f)

def bundle(a,b,n,L,H,l,t):
    """Integer data for ALL ranks in [L,H], indexed by actual arm rank."""
    m=a+b
    W={}; source={}; targets={}
    for i,(s,w) in enumerate(ST):
        p=m-2-(a-1)*s-(b-1)*w
        q=(a-1)*s+(b-1)*w+(1-l)*(1-s)+(1-t)*(1-w)
        for k,wt in enumerate(arm(p,q)):
            jlo=L-s-w-l-t-k
            jhi=min(H-s-w-l-t-k,(n-s-w+1)//2)
            if jhi<max(jlo,0):continue
            R=(i,k)
            W[R]=wt
            targets[R]=jhi
            if jhi>=max(1,jlo):
                private=max(0,3-jhi)
                choices=max(0,n-s-w-3*(jhi-1)-H,(n-s-w-4*(jhi-1)-4)//2)
                source[R]=(private,max(0,choices-private),jhi)
    cols=[]
    for S,(priv,choices,j) in source.items():
        i,k=S;s,w=ST[i]
        if choices:
            cols.append((S,S,choices,j)) # weight per ordinary bridge arc
        for h,(x,y) in enumerate(ST):
            if x>s or y>w:continue
            T=(h,k+1+(s+w)-(x+y))
            if T in W:
                cols.append((S,T,1,1)) # arm bucket; distribute uniformly
    return W,source,targets,cols

def check(W,source,targets,cols,g,vector):
    out={S:priv*U for S,(priv,_,_) in source.items()}
    incoming=dict.fromkeys(targets,0)
    last=-1
    for i,w in vector:
        assert isinstance(i,int) and isinstance(w,int) and last<i<len(cols) and 0<w<=2*U
        last=i
        S,T,degree,indegree=cols[i]
        out[S]+=degree*w
        incoming[T]+=indegree*w*W[S]
    return (all(x>=g for x in out.values()) and
            all(x<=U*W[T] for T,x in incoming.items()))

def optimize(W,source,targets,cols,g):
    # This can only propose. The checker below discards floats after rounding.
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix
    u={S:i for i,S in enumerate(source)}
    v={T:i+len(u) for i,T in enumerate(targets)}
    if not u:return []
    for pad in (0.001,0.0005,0.00006,0.000006,0.0000008):
      rhs=np.zeros(len(u)+len(v),dtype=float)
      M=lil_matrix((len(rhs),len(cols)),dtype=float)
      for S,(p,_,_) in source.items():rhs[u[S]]=p-(g/U)-pad
      for T in targets:rhs[v[T]]=1-pad
      for i,(S,T,d,j) in enumerate(cols):
        M[u[S],i]=-d
        M[v[T],i]=j*(W[S]/W[T])
      sol=linprog(np.zeros(len(cols)),A_ub=M.tocsr(),b_ub=rhs,bounds=(0,2),
                  method="highs",options={"threads":1})
      if sol.success:
        z=[[i,int(w*U)] for i,w in enumerate(sol.x) if int(w*U)>0]
        if check(W,source,targets,cols,g,z):return z
    return None

def pathforest(n,F0,B):
    if F0&B or any(z+1 in F0 for z in F0):return None
    C=F0|B|{w for z in F0 for w in (z-1,z+1) if 0<=w<n}
    sizes=[];i=0
    while i<n:
      if i in C:i+=1;continue
      j=i+1
      while j<n and j not in C:j+=1
      sizes.append(j-i);i=j
    return sizes

@lru_cache(maxsize=4096)
def pathscoef(ls,k):
    if k<0:return 0
    if not ls:return int(k==0)
    return sum(choose(ls[0]+1-j,j)*pathscoef(ls[1:],k-j)
               for j in range(min(k,(ls[0]+1)//2)+1))

def exact_terminal(a,b,n,r,E):
    for mid in range(3,n-3):
      def weight(mask):
        l,t,aa,bb,eta,theta,yy=map(int,[(mask>>i)&1 for i in range(7)])
        M=[0,n-1,1+aa,n-2-bb,mid]
        MM=[aa,bb,eta,theta,yy]
        F0={q for q,w in zip(M,MM) if w}
        knot={q for q,w in zip(M,MM) if not w}
        result=0
        for s,w in ST:
            cuts=( {0} if s else set())|( {n-1} if w else set())
            ls=pathforest(n,F0,knot|cuts)
            if ls is None:continue
            k=r-mask.bit_count()-s-w
            p=a+b-2-(a-1)*s-(b-1)*w
            q=(a-1)*s+(b-1)*w+(1-l)*(1-s)+(1-t)*(1-w)
            ans=sum(v*pathscoef(tuple(sorted(ls)),k-h) for h,v in enumerate(arm(p,q)) if h<=k)
            result+=ans
        return result
      for vh in (4,5):
        e=weight(1<<vh)
        for i in range(7):
          if i==vh:continue
          if e-weight((1<<vh)|(1<<i))<E:
              return False,(mid,vh,i,e,weight((1<<vh)|(1<<i)),E)
    return True,None

def exact_terminal_bound(a,b,n,r):
    V,J,E,D,P,V0=masses(a,b,n,r)
    N=n+2*(a+b);B=2*(a+b)+(n-2)-(n-2)//3
    X=max(B-6-2*(r-2),N-8-3*(r-2))
    if X>r-1 and E*(X+r-1)**6 < V0*(X-r+1)*X**5:
        return True,None
    return exact_terminal(a,b,n,r,E)

def positive_checks(a,b,n,L,H,g):
    assert g>U
    # Compare exact unscaled counts. No numeric optimizer or floats.
    for r in range(L,H+1):
        V,J,E,D,P,V0=masses(a,b,n,r)
        if (g-U)*D<=(2*g-U)*E:
            return False,("D",r)
        if (V-E)*((g-U)*(V-2*J-E)-2*g*E)<=(g-U)*V*P:
            return False,("pair",r)
        ok,reason=exact_terminal_bound(a,b,n,r)
        if not ok:return False,("terminal",r,reason)
    return True,None

def generate(a,b,n,L,H):
    G=gamma_needed(a,b,n,L,H)
    if G is None:
        return None,("gap",L,H)
    if old_raw(a,b,n,L,H)>=G:
        return ["old",a,b,n,L,H,G],None
    # Rational certificate exists for one common gain across this rank band.
    packets=[]
    for l,t in ST:
        W,src,tgt,cols=bundle(a,b,n,L,H,l,t)
        z=optimize(W,src,tgt,cols,G)
        if z is None:return None,("flow",L,H,l,t,G)
        packets.append(z)
    return ["bundle",a,b,n,L,H,G,packets],None

def check_one(row):
    how,a,b,n,L,H,G,*vals=row
    ok,reason=positive_checks(a,b,n,L,H,G)
    if not ok:return False,reason
    if how=="old":
        return old_raw(a,b,n,L,H)>=G,"old-raw"
    assert how=="bundle" and len(vals)==1 and len(vals[0])==4
    for (l,t),z in zip(ST,vals[0]):
        W,src,tgt,cols=bundle(a,b,n,L,H,l,t)
        if not check(W,src,tgt,cols,G,z):
            return False,("witness",l,t)
    return True,None

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("action",choices=("generate","check"))
    parser.add_argument("inpath");parser.add_argument("outpath")
    parser.add_argument("--first",type=int,default=0);parser.add_argument("--last",type=int,default=10**9)
    parser.add_argument("--no-split",action="store_true")
    args=parser.parse_args()
    if args.action=="check":
        N=0;fr=0
        with gzip.open(args.inpath,"rt") as G:
            for text in G:
                row=json.loads(text)
                good,reason=check_one(row)
                assert good,(row[:7],reason)
                N+=1;fr+=row[5]-row[4]+1
        print("checked",N,"rank intervals",fr,"layers",flush=True)
        return
    import warnings
    from scipy.optimize import OptimizeWarning
    warnings.filterwarnings("ignore",category=OptimizeWarning)
    lines=Path(args.inpath).read_text().splitlines()
    N=0;bad=0;term=0;fr=0;raw=0;failures=[];badrows=[]
    with gzip.open(args.outpath,"wt") as G:
        def method(a,b,n,L,H,depth):
            nonlocal N,bad,term,fr,raw
            row,why=generate(a,b,n,L,H)
            if row:
                good,reason=check_one(row)
                if good:
                    N+=1;fr+=H-L+1
                    raw+=row[0]=="old"
                    G.write(json.dumps(row,separators=(",",":"))+"\n")
                    return
                why=reason
                if isinstance(why,tuple) and why[0]=="terminal":
                    term+=1
            if L<H and depth<5 and not args.no_split and (not why or why[0]!="terminal"):
                h=(L+H)//2
                method(a,b,n,L,h,depth+1)
                method(a,b,n,h+1,H,depth+1)
                return
            bad+=1
            item=[a,b,n,L,H,why]
            badrows.append(item)
        for text in lines[args.first:args.last]:
            m,a,n,L,H,term0,c=map(int,text.split())
            method(a,m-a,n,L,H,0)
    Path(args.outpath+".failed").write_text("".join(json.dumps(row)+"\n" for row in badrows))
    print("verified-generation",N,"intervals",fr,"layers",raw,"raw",bad,"failed",term,"terminal",
          badrows[:4],flush=True)

if __name__=="__main__":
    main()
