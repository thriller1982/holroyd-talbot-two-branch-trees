#include <algorithm>
#include <array>
#include <cassert>
#include <cfloat>
#include <cfenv>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

// The only floating operations are evaluation of nonnegative path/arm
// coefficients and their ratios. Integer envelopes inflate every ratio
// by much more than the rigorously discussed relative rounding budget.
using R=long double;
using I=std::int64_t;
using Big=__int128_t;
constexpr I U=1000000;
constexpr int K=420;
constexpr int MAX_N=2731; // n < (13/2)*(7*60) - 2m < 2730
using Pol=std::vector<R>;
std::array<std::array<R,K+1>,MAX_N+1> P{};
I lo(I a,I b){assert(a>=0&&b>0);return I(Big(a)*U/b);}
I hi(I a,I b){assert(a>=0&&b>0);return I((Big(a)*U+b-1)/b);}
I mulhi(I a,I b){return I((Big(a)*b+U-1)/U);}
I powhi(I a,int n){I z=U;for(int i=0;i<n;++i)z=mulhi(z,a);return z;}
int lam(int n){return n-n/3;}

Pol conv(const Pol &p,const Pol &q){
    Pol a(p.size()+q.size()-1);
    for(size_t i=0;i<p.size();++i)
        for(size_t j=0;j<q.size();++j)a[i+j]+=p[i]*q[j];
    return a;
}
R dot(const Pol &p,int n,int r){
    if(r<0)return 0;
    assert(0<=n&&n<=MAX_N&&r<=K);
    R z=0;
    for(int i=std::max(0,r-(n+1)/2);i<std::min(r+1,int(p.size()));++i)
        z+=p[i]*P[n][r-i];
    return z;
}
std::array<Pol,61> A,C;

void seed(int right){
    assert(std::fegetround()==FE_TONEAREST);
    assert(std::numeric_limits<R>::is_iec559&&LDBL_MANT_DIG>=53&&LDBL_MAX_EXP>=4096);
    P[0][0]=P[1][0]=P[1][1]=1;
    for(int n=2;n<=MAX_N;++n){
        P[n][0]=1;
        for(int k=1;k<=std::min(K,(n+1)/2);++k)
            P[n][k]=P[n-1][k]+P[n-2][k-1];
    }
    A[0]=C[0]={1};
    for(int m=1;m<=right;++m){
        A[m]=conv(A[m-1],{1,2});
        C[m]=conv(C[m-1],{1,1});
    }
}
Pol marker(int d){
    Pol p(d+1);
    for(int k=1;k<=d;++k){
        // Exact representability is not needed: this is a single cast
        // of a positive integer less than 2^60, with bounded rounding.
        auto v=(std::uint64_t(1)<<k)-1;
        p[k]=C[d][k]*R(v);
    }
    return p;
}
struct Pos {
    Pol t10,t01,t11,L0,L1,R0,R1;
    Pos(int a,int b):t10(conv(C[a],A[b])),t01(conv(A[a],C[b])),
                    t11(C[a+b]),L0(conv(marker(a-1),A[b])),
                    L1(conv(marker(a-1),C[b])),R0(conv(marker(b-1),A[a])),
                    R1(conv(marker(b-1),C[a])){}
};
// Overflow-safe after scaling: ratios here are nonnegative and below 5.
// Values round *away* from the desired certificate, by >10^{-6}.
I upval(R x){assert(x>=0&&x<5);return I(x*U)+2;}
I downval(R x){assert(x>=0&&x<5);return std::max(I(0),I(x*U)-1);}
struct Need{I cmax; bool terminal;};
Need need(int a,int b,int n,int r,const Pos &p){
    int m=a+b;int N=n+2*m;
    R v0=dot(A[m],n-2,r-1),v1=dot(p.t10,n-3,r-2),v2=dot(p.t01,n-3,r-2),v3=dot(p.t11,n-4,r-3);
    R V=v0+v1+v2+v3;
    R j=dot(A[m],n-4,r-2)+dot(p.t10,n-5,r-3)+dot(p.t01,n-5,r-3)+dot(p.t11,n-6,r-4);
    R D=dot(A[m],n-6,r-2)+dot(A[m],n-9,r-3)+dot(A[m],std::max(0,n-11),r-4);
    R E=std::min({v1+v3,v2+v3,
                 dot(p.L0,n-4,r-3)+dot(p.L1,n-5,r-4),
                 dot(p.R0,n-4,r-3)+dot(p.R1,n-5,r-4)});
    auto PP=[&](const Pol &v,int s){
        int tot=n-7-s, k=r-2-s;
        assert(tot>=1);
        return dot(v,tot-1,k)+dot(v,tot-1,k-1);
    };
    R pv=PP(A[m],0)+PP(p.t10,1)+PP(p.t01,1)+PP(p.t11,2);
    I eu=upval(E/V),jl=upval(j/V),du=downval(D/V),pv0=upval(pv/V);
    I E00=upval(E/v0);
    int D0=std::max(2*m+lam(n-2)-6-2*(r-2),N-8-3*(r-2));
    I rr=D0>0?hi(r-1,D0):U;
    I tg=rr<U?lo(U-rr,powhi(U+rr,6)):0;
    bool terminal=E00<tg;
    I c1=du>eu?lo(du-eu,eu):0;
    I Y=I(Big(U-2*jl)*(U-eu)-Big(U)*pv0-Big(U-eu)*eu);
    I c2=(Y>0 && eu<U)?lo(Y,2*(U-eu)*eu):0;
    return {std::min(c1,c2),terminal};
}
I rawgamma(int a,int b,int n,int L,int H){
    int m=a+b;int N=n+2*m;int r=H;
    I z=U+lo(1,5*r);
    int twice=std::max(4*m+n-4*r-5,2*(N-4*r+3))-2*(L<10?4:3);
    if(twice>0)z=std::max(z,lo(twice,2*r));
    I f=std::min({lo(std::max(0,N-4*r+3),r),
                 lo(std::max(0,N-4*r+5-a),r-1),
                 lo(std::max(0,N-4*r+5-b),r-1),
                 lo(std::max(0,N-4*r+7-m),r-2)});
    return std::max(z,f);
}
int main(int argc,char**argv){
    int first=argc>1?std::stoi(argv[1]):4;
    int last=argc>2?std::stoi(argv[2]):60;
    if(first<4||last>60||first>last)return 2;
    seed(last);
    I good=0,bad=0,allr=0,badr=0,terminal=0,maxg=0;
    for(int m=first;m<=last;++m){
      I g=0,z=0,gr=0,zr=0,mt=0,mg=0;
      for(int a=2;a<=m/2;++a){
        int b=m-a;
        Pos p(a,b);
        for(int n=9;n<=std::min(MAX_N,46*m-1);++n){
          int N=n+2*m;
          int top=(m+(n+2)/3)/2;
          int from=std::max({7,(2*m+2)/3+1, 2*N/13+1}), to=std::min(top,7*m-1);
          if(top>n+2||from>to)continue;
          assert(n>=13); // the remaining nine-to-twelve profiles are empty
          std::vector<Need> rows;
          for(int r=from;r<=to;++r) rows.push_back(need(a,b,n,r,p));
          auto solve=[&](auto &self,int L,int H,int depth)->void {
              I c=hi(rawgamma(a,b,n,L,H),rawgamma(a,b,n,L,H)-U);
              I cmax=std::numeric_limits<I>::max();bool tr=true;
              for(int r=L;r<=H;++r){cmax=std::min(cmax,rows[r-from].cmax);tr &= rows[r-from].terminal;}
              if(tr&&c<cmax){++g;gr+=H-L+1;return;}
              // Small partition of rank intervals; no per-rank fallback
              // in this scanner. Failed intervals go to a uniform bundle test.
              if(depth<2 && H-L>=4){
                  int mid=(L+H)/2;self(self,L,mid,depth+1);self(self,mid+1,H,depth+1);return;
              }
              ++z;zr+=H-L+1;
              if(!tr)++mt;
              I y=cmax>U?hi(cmax,cmax-U):100*U;
              mg=std::max(mg,y);
              if(argc>3)std::cerr<<m<<" "<<a<<" "<<n<<" "<<L<<" "<<H<<" "<<(!tr)<<" "<<cmax<<"\n";
          };
          solve(solve,from,to,0);
        }
      }
      good+=g;bad+=z;allr+=gr;badr+=zr;terminal+=mt;maxg=std::max(maxg,mg);
      std::cout<<m<<" intervals "<<g<<" "<<z<<" layers "<<gr<<" "<<zr<<" terminal "<<mt<<" max-g "<<mg<<std::endl;
    }
    std::cout<<"certified "<<good<<" unclosed "<<bad<<" layers "<<allr<<" "<<badr
             <<" terminal "<<terminal<<" max-g "<<maxg<<"\n";
}
