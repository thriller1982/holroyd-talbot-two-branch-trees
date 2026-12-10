#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <vector>

// Fixed-point interval arithmetic, with explicit outward rounding.
// Product of values below 1e8 uses at most 1e16.
using I=std::int64_t;
constexpr I U=1000000;
I ceildiv(I a,I b){return (a+b-1)/b;}
I up(I a,I b){assert(a>=0&&b>0);return ceildiv(a*U,b);}
I down(I a,I b){assert(a>=0&&b>0);return a*U/b;}
I mulhi(I a,I b){return ceildiv(a*b,U);}
I mullo(I a,I b){return a*b/U;}
I pwrhi(I a,int j){I z=U;for(int i=0;i<j;++i)z=mulhi(z,a);return z;}
int lam(int n){return n-n/3;}
struct Result{I pair,deficit; bool terminal;};

Result bound(int m,int v,int n,int lo,int hi){
    int N=n+2*m+2*v, arms=2*m+v, Lm=arms+lam(n), H=hi;
    std::array<I,5> g;
    for(int i=0;i<=4;++i){
        int d=H-2-i;
        g[i]=down(std::max(arms-3+lam(n-6)-2*d,N-10-3*d), d+1);
    }
    I a0=mullo(g[0],g[1]), a2=mullo(g[2],g[3]);
    I d=mullo(g[1],a2)+4*a2+3*g[3];
    I f=mullo(a0,a2)+7*mullo(g[1],a2)+16*a2+13*g[3]+3*U;
    I top=U+up(U,g[4]), E_V=up(top,f), E_D=up(top,d);
    // Floors: one all-rank exchange and one scaled exact board gain.
    I gamma=U+down(1,5*H);
    I twice=std::max(2*arms+n-4*H-5,2*(arms+n-4*H+3));
    int spare=lo<10?4:3;
    if(twice>2*spare)gamma=std::max(gamma,down(twice-2*spare,2*H));
    // Same-state raw floor, including the actual worst possible selected arm count.
    // N - 4r + 3 + 2s - b, at most r-s inverse completions.
    for(int s=0;s<3;++s){
        int b=s==0?0:s==1?m-2:m;
        if(s==0)twice=down(std::max(0,N-4*H+3),H);
        else twice=std::min<I>(twice,down(std::max(0,N-4*H+3+2*s-b),H-s));
    }
    gamma=std::max(gamma,twice);
    I c=up(gamma,gamma-U);
    std::array<I,3> cap{0,up(H-1,Lm-3-2*(H-2)),0};
    cap[2]=mulhi(cap[1],up(H-2,Lm-3-2*(H-3)));
    auto mix=[&](int degree,int cut){
        std::array<I,3> an{};
        std::array<int,3> ln{};
        for(int s=0;s<3;++s){
            I k=H-1-s;
            an[s]=k*pwrhi(U-down(k-1,N),degree);
            ln[s]=std::max(Lm-s-cut-2*(k-1),N-s-cut-3*(k-1));
        }
        auto p=[&](int s,int b){
            return up(an[s],an[s]+std::max(0,ln[s]-b)*U);
        };
        I base=p(0,0);
        std::vector<std::pair<I,I>> one;
        I decline=U-down(lo-2,N), w=mulhi(cap[1],mulhi(decline,decline));
        for(int b=2;b<=m-2;++b,w=mulhi(w,decline))
            one.push_back({w,p(1,b)});
        I wb=mulhi(cap[2],pwrhi(U-down(lo-3,N),m)), pb=p(2,m);
        I l=base,h=U;
        while(h-l>5){
            I z=(h+l)/2;
            I maxplus=0;
            for(int j=0;j<=(int(one.size())-1)/2 && !one.empty();++j){
                auto [wt,pr]=one[j];
                auto [wq,pq]=one[one.size()-1-j];
                maxplus=std::max(maxplus,mulhi(wt,std::max(I(0),pr-z))
                                        +mulhi(wq,std::max(I(0),pq-z)));
            }
            I t=maxplus+mulhi(wb,std::max(I(0),pb-z));
            if(t<=z-base)h=z;
            else l=z;
        }
        return h;
    };
    I pair=n==9?0:2*mix(1,3)+mix(3,4)+mulhi(4*c+U,E_V);
    int dcut=n==9?8:6;
    int Z=arms+lam(n-2)-dcut-2*(H-2);
    I ratio=Z>0?up(H-1,Z):U;
    I terminal=ratio>=U?0:down(U-ratio,pwrhi(U+ratio,dcut));
    return {pair,mulhi(c+U,E_D), E_V<terminal};
}
int main(int argc,char** argv){
    int a=argc>1?std::stoi(argv[1]):4;
    int b=argc>2?std::stoi(argv[2]):60;
    if(a<4||b>60||a>b)return 2;
    I covered=0, corners=0;
    for(int m=a;m<=b;++m){
        I ok=0,bad=0,two=0,all=0,maxp=0,maxd=0;
        std::tuple<int,int,int,int> worst{};
        for(int v=1;v<=m;++v){
            int R=(4*m+3*v+5-(v==1))/6;
            // n>=9; r<5m; for r>=10 already proved if 4N>=23r.
            // From H<= (m+2+n/3)/2 the latter residual entails
            // n<21m+138-48v.  Ranks below 10 imply N<12r<120.
            for(int n=9;n<std::max(120,21*m+138-48*v);++n){
                int N=n+2*m+2*v;
                int H=std::min({(m+2+n/3)/2,5*m-1,n+2,
                    (m+v+1-(v+1)/2+(n+1)/3)/2});
                int LL=std::max({7,R+1,N/12+1});
                std::array<std::pair<int,int>,2> ranges{{
                    {LL,std::min(H,9)}, {std::max({LL,10,4*N/23+1}),H}
                }};
                for(auto [L,Q]:ranges){
                    if(L>Q)continue;
                    all+=Q-L+1;
                    auto u=bound(m,v,n,L,Q);
                    bool pass=u.pair<U&&u.deficit<U&&u.terminal;
                    if(!pass && Q-L>=4){
                        int h=(L+Q)/2;
                        auto p=bound(m,v,n,L,h),q=bound(m,v,n,h+1,Q);
                        u={std::max(p.pair,q.pair),std::max(p.deficit,q.deficit),p.terminal&&q.terminal};
                        pass=u.pair<U&&u.deficit<U&&u.terminal;
                        ++two;
                    }
                    if(pass) ++ok;
                    else {
                        ++bad;
                        if(argc>3)std::cerr<<m<<" "<<v<<" "<<n<<" "<<L<<" "<<Q<<"\n";
                    }
                    if(u.pair>maxp){maxp=u.pair;worst={v,n,L,Q};}
                    maxd=std::max(maxd,u.deficit);
                }
            }
        }
        covered+=ok;corners+=bad;
        auto [v,n,L,Q]=worst;
        std::cout<<m<<" pass "<<ok<<" failed "<<bad<<" splits "<<two<<" ranks "<<all
             <<" max pair "<<maxp<<" max deficit "<<maxd<<" worst "<<v<<","<<n<<","<<L<<","<<Q<<"\n";
    }
    std::cout<<"covered intervals "<<covered<<" dense corners "<<corners<<"\n";
}
