"""A single rank-density certificate for 7m<=r<8m, pure two-edge arms."""
from fractions import Fraction as Q
from sys import argv

def main(K=7,first=4,last=60):
    assert K==7
    checks=0
    worst=Q(0)
    for m in range(first,last+1):
      H=K*m
      umin=Q(2,11)
      umax=1/(5-Q(3,K)-Q(2,H))
      for a in range(2,m//2+1):
        b=m-a
        for ix in range(int(umin*800),int(umax*800)+1):
          l=max(umin,Q(ix,800));h=min(umax,Q(ix+1,800))
          if h<=l:continue
          Nhi=1+1/l+Q(2,K)
          rho=(1-Q(3,H))/Nhi
          sig=lambda d:h/(1-h)*(1-rho)**d
          sig2=(h/(1-h))**2*(1-rho)**m
          f=h*h/(1+h*h)
          p=h/(1+h*h)
          F=lambda d:f*(1-(1-p)**(d-1))
          ub=lambda d: (sig(d)+sig2)/(1+sig(d)+sig2)
          ev=min(ub(a),ub(b),F(a)/(1+F(a)),F(b)/(1+F(b)))
          e=min(sig(a)+sig2,sig(b)+sig2,F(a)*(1+sig(b)),F(b)*(1+sig(a)))
          j=1-Q(1,H)-(2*p)/K
          j2=j-Q(1,H)
          j3=j2-Q(1,H)
          D=(l*j/(1+l*(2*p)/K))*(1-h)**2+(l*j2/(1+l*(2*p)/K))**2*(1-h)**3+(l*j3/(1+l*(2*p)/K))**3*(1-h)**3
          ga=max(2-Q(2,K),1/h-3-Q(1,K))
          c=ga/(ga-1)
          q=1-(1-Q(4,H))/Nhi
          def pcap(d):
           num=q**3
           dom=max((1/h)-2-Q(d,H),2-Q(d+2,H))
           return num/(num+dom) if dom>0 else Q(1)
          p0=pcap(0);p1a=pcap(a);p1b=pcap(b);p2=pcap(m)
          T1=(1-rho)**a/2;T2=(1-rho)**b/2;T3=(1-rho)**m/4
          P=p0+T1*max(0,p1a-p0)+T2*max(0,p1b-p0)+T3*max(0,p2-p0)
          J=h-Q(1,8)*(1-Q(3,H))/((1+1/l)*(1+1/l+Q(2,K)))
          tot=2*J+P+(2*c+1)*ev
          rr=1/(1/h-2-Q(2,H))
          terminal=(1-rr)/(1+rr)**6
          score=max(tot,(c+1)*e/D,e/terminal)
          assert score<1,(m,a,l,h,tot,(c+1)*e/D,e/terminal)
          worst=max(worst,score)
          checks+=1
    print(K,first,last,checks, "worst outward ceiling", -((-1000000*worst).__floor__()), flush=True)

if __name__=="__main__":
    main(*map(int,argv[1:]))
