"""Independent range bookkeeping and arithmetic controls for the final pure corridor."""
from collections import Counter, defaultdict
from functools import lru_cache
from gzip import open as gzopen
from json import loads
from math import comb
from pathlib import Path
from random import Random
from runpy import run_path

P=run_path("verify-pure-two-bundle-corridors.py")
masses=P["masses"]; raw=P["old_raw"]; positive=P["positive_checks"]
DIR=((4,25),(26,31),(32,36),(37,41),(42,46),(47,50),(51,54),(55,57),(58,60))
U=10**6
def exact_domain(m,n):
    r0=(m+(n+2)//3)//2
    if n<9 or r0>n+2:return 0,-1
    return max(7,(2*m+2)//3+1,(2*(n+2*m))//13+1),min(r0,7*m-1)

def main():
    report=Counter()
    for l,h in DIR:
        shard="m"+str(l)+"-"+str(h)
        exact_by_m={}
        for m in range(l,h+1):
            layers=0; shapes=0
            for n in range(9,46*m):
                lo,hi=exact_domain(m,n)
                if lo<=hi:
                    assert n>=13 and 2*n<87*m
                    shapes+=1
                    layers+=hi-lo+1
            shape_splits=m//2-1
            exact_by_m[m]=(shapes*shape_splits,layers*shape_splits)
        logged=Path(".pure-corridors-"+shard+".log").read_text().splitlines()
        assert len(logged)==h-l+2
        for line in logged[:-1]:
            c=line.split()
            m=int(c[0]);assert l<=m<=h
            yes,no,rest_ok,rest_bad=int(c[2]),int(c[3]),int(c[5]),int(c[6])
            shapes,layers=exact_by_m[m]
            assert shapes<=yes+no and rest_ok+rest_bad==layers,(m,shapes,layers,c)
            report["coefficient ranges accepted"]+=yes
            report["coefficient ranks accepted"]+=rest_ok
            report["bundle ranges exported"]+=no
            report["bundle ranks exported"]+=rest_bad
            report["terminal fallback exported"]+=int(c[8])
        exported=Path(".pure-corridors-"+shard+".txt").read_text().splitlines()
        assert str(len(exported))==logged[-1].split()[3]
        if l>4:assert not exported
        else:assert exported==Path("PURE-TWO-BUNDLE-INTERVALS.txt").read_text().splitlines()
    expected=defaultdict(set); owned=defaultdict(set)
    for line in Path("PURE-TWO-BUNDLE-INTERVALS.txt").read_text().splitlines():
        m,a,n,l,h,_,_=map(int,line.split()); a0,a1=exact_domain(m,n)
        assert a0<=l<=h<=a1 and 2<=a<=m-a
        key=(m,a,n)
        part=set(range(l,h+1))
        assert not(expected[key]&part)
        expected[key]|=part
    with gzopen("PURE-TWO-BUNDLE-WITNESSES.jsonl.gz","rt") as s:
        for line in s:
            mode,a,b,n,l,h,g,*v=loads(line)
            q=(a+b,a,n);part=set(range(l,h+1))
            assert q in expected and part <= expected[q]
            assert not(owned[q]&part)
            owned[q]|=part
            report[mode+" witness intervals"]+=1
    assert owned==expected
    rng=Random(601234477)
    # Independent arbitrary-precision controls in large and small n and a
    # distributed range. Close calls and exported bands are already exact.
    for m in (23,24,25,26,29,30,35,40,47,51,55,59,60):
        keep=0
        while keep<160:
            n=rng.randrange(9,46*m)
            lo,hi=exact_domain(m,n)
            if lo>hi:continue
            r=rng.choice((lo,hi,rng.randrange(lo,hi+1)))
            a=rng.randrange(2,m//2+1);b=m-a
            g=raw(a,b,n,lo,hi)
            # Interval splitting can improve the available raw gamma.
            ok,reason=positive(a,b,n,r,r,g)
            if not ok:
                left,right=lo,hi
                for _ in range(2):
                    mid=(left+right)//2
                    if right-left<4:break
                    if r<=mid:right=mid
                    else:left=mid+1
                    g=raw(a,b,n,left,right)
                    ok,reason=positive(a,b,n,r,r,g)
                    if ok:break
            assert ok,(m,a,n,r,reason)
            keep+=1;report["independent exact sampled corridor controls"]+=1
    for s,x in report.items():print(s+":",x,flush=True)

if __name__=="__main__":
    main()
