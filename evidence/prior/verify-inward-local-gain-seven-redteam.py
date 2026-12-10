"""Reproduce the exact local backup scalar proof and its boundary."""
from fractions import Fraction as Q
from math import comb

for s,d,k,pos,W in ((1,3,2,5,None),(2,5,3,7,None),
                     (1,4,2,7,Q(16,105)),(2,6,3,8,Q(11,280))):
    for h in (Q(0),Q(1,5)):
      scores=[(max(0,b-d+h)/comb(b,k),b) for b in range(k,101)]
      got=max(x for x,b in scores)
      assert got==(Q(pos-d)+h)/comb(pos,k)
      if W is not None:assert got<=W
      # For beta at least pos, cross-multiplying consecutive scores
      # gives (k-1)*beta - (k*d + 1 - k - k*h) >=0.
      assert (k-1)*pos-(k*d+1-k-k*h)>=0

for r in range(7,501):
    delta=Q(1,5*r)
    w1=Q(1,5*(r-2))+Q(1,50*r)
    w2=Q(2,35*(r-3))+Q(1,175*r)
    assert 2*w1+w2<Q(4,5*r+4)
    assert r/(Q(r)-Q(1,5))>1+delta
    assert (2*r-2)/(Q(r)+Q(4,5))>1+delta
    assert Q(16,105)/(r-3)<=w1
    assert Q(11,280)/(r-4)<=w2
    for s,w in ((1,w1),(2,w2)):
        for q in (1,2):
            d=r-s-q
            for b in range(62):
                out=(w*comb(b,s+1) if b>=s+1 else 0)
                assert out>=max(0,Q(b-2*s-q,d)+delta),(r,s,q,b)
        for q in (0,1):
            d=r-s-q
            for b in range(62):
                out=(w*comb(b,s+1) if b>=s+1 else 0)
                assert out>=max(0,Q(b-r-s+2,d)+delta),(r,s,q,b)
print("All exact low-rank local-flow scalar and backup constraints passed.")
