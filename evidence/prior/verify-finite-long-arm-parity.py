"""Exact scalar verification of a uniform finite double-fork parity result."""
from fractions import Fraction as F

q=F(41,45)
C=11*q**11
assert 10*q**10<C and 12*q**12<C
assert C*(F(12,5)*q**9+F(7,5)*q**12)<6
assert F(12,5)*C*q**9+F(7,5)*C*q**12>5

def usable(d,s,A,D):
    if d<=D+3*s:return F(0)
    h=(A-5-d)//4+1
    assert h>=4 and 8*h+9>=A
    return (d-D-3*s) * F(h+1+s,h+1)*F(A,A+h)**d
worst=(F(0),None)
cases=0
for A in range(38,70):
    mmax=min(23,A//2)
    L1=[F(0)]
    L2=[F(0)]
    for d in range(1,mmax+1):
        L1.append(max(L1[-1],usable(d,1,A,5)))
        L2.append(max(L2[-1],usable(d,2,A,5)))
    for a in range(2,mmax-1):
        for b in range(2,mmax-a+1):
            t=L1[a]+L1[b]+L2[a+b]
            assert t<5,(A,a,b,t)
            cases+=1
            if t>worst[0]:worst=(t,(A,a,b))
found=[]
for n in (9,10,11,12,13,14,15):
    b=n//3
    for U in range(2*n+4-b,3*b+15):
        for E in range(20):
            top=(U+b+2-int((n%3==0 and E<=1) or (n%3==1 and E==0)))//2
            D=2*U+E+1-3*top
            if top>=n+3:
                assert D>=5
                if D==5:found.append((n,U,E,top))
assert set(found)=={(9,20,0,12),(9,19,2,12),(10,21,1,13),(11,23,0,14)}
assert worst[0]<F(33,8)  # safe paper-friendly constant
print("exact scalar cases:",cases,"; maximum:",worst,float(worst[0]))
print("possible D=5 invariants:",found)
