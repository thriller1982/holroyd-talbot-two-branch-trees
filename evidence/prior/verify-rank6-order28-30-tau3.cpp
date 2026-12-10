#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <unordered_map>
#include <vector>

#ifndef ORDER
#define ORDER 30
#endif
constexpr int N=ORDER;
static_assert(N>=28 && N<=30);

using Mask=std::uint64_t;
using Vec=std::vector<int>;
constexpr Mask b(int v){return Mask(1)<<v;}
int pc(Mask x){return __builtin_popcountll(x);}
int pop(Mask& x){int v=__builtin_ctzll(x);x^=b(v);return v;}
int bin[35][7];
int C(int n,int k){return n>=0&&k>=0&&k<=n?bin[n][k]:0;}

struct Tree{
  int n;
  std::vector<Mask> adj;
  Tree(int interior,const Vec& A,const Vec& B): n(interior),adj(n+2) {
    for(int v=0;v<=n;++v)add(v,v+1);
    for(auto z:{0,n+1})for(int l:(z==0?A:B)){
      int p=z;
      for(int j=0;j<l;++j){int q=static_cast<int>(adj.size());adj.push_back(0);add(p,q);p=q;}
    }
    assert(adj.size()==N);
  }
  void add(int v,int w){adj[v]|=b(w);adj[w]|=b(v);}
  int min_dom()const{
    auto rec=[&](auto&& self,int v,int p)->std::array<int,3>{
      Mask scan=adj[v];int taken=1,no=0,needs=0,best=10000;
      bool child=false;
      while(scan){
        int w=pop(scan);if(w==p)continue;
        child=true;
        auto t=self(self,w,v);
        taken+=std::min(t[1],t[2]);
        no+=std::min(t[0],t[1]);
        needs+=t[1];
        best=std::min(best,t[0]-std::min(t[0],t[1]));
      }
      return {taken,child?no+best:10000,needs};
    };
    auto t=rec(rec,0,-1);
    return std::min(t[0],t[1]);
  }
  int i(Mask X,int k)const {
    int m=pc(X),e=0,a=0;
    std::array<int,N> deg{};
    Mask scan=X;
    while(scan){int u=pop(scan);deg[u]=pc(adj[u]&X);e+=deg[u];a+=C(deg[u],2);}
    e/=2;
    if(k==3) return C(m,3)-e*(m-2)+a;
    int t4=0,t5=0,t5tree=0;
    scan=X;
    while(scan){
      int u=pop(scan);
      t4+=C(deg[u],3);
      if(k==5)t5tree+=C(deg[u],4);
      Mask nbs=adj[u]&X;
      while(nbs){
        int v=pop(nbs);
        if(u<v){
          t4+=(deg[u]-1)*(deg[v]-1);
          if(k==5)t5tree+=C(deg[u]-1,2)*(deg[v]-1)+C(deg[v]-1,2)*(deg[u]-1);
        }
        if(k==5){
          Mask q=nbs;
          while(q){int w=pop(q);t5+=e-deg[u]-deg[v]-deg[w]+2;
                   t5tree+=(deg[v]-1)*(deg[w]-1);}
        }
      }
    }
    if(k==4)return C(m,4)-e*C(m-2,2)+(C(e,2)-a)+a*(m-3)-t4;
    assert(k==5);
    return C(m,5)-e*C(m-2,3)+(C(e,2)-a)*(m-4)+a*C(m-3,2)-t4*(m-4)-t5+t5tree;
  }
  int brute(Mask X,int k)const {
    if(k==0)return 1;
    int v=0;
    while(pc(X)>=k){int u=pop(X);v+=brute(X&~adj[u],k-1);}
    return v;
  }
};

// Hilton lex lemma: the k=4 or 5 tails cross-intersecting with
// the first a five-sets in lex order are those whose least disjoint
// five-set has zero-based lex rank at least a.
Vec compat(int k){
  constexpr int m=N-3;
  Vec ret(C(m,5)+1);
  auto gen=[&](auto&& self,int first,int remaining,Mask s)->void{
    if(!remaining){
      Mask complement=((Mask(1)<<m)-1)^s;
      int rank=0,last=-1;
      for(int i=0;i<5;++i){
        int x=pop(complement);
        for(int p=last+1;p<x;++p)rank+=C(m-p-1,4-i);
        last=x;
      }
      ++ret[rank];
    }else{
      for(int v=first;v<=m-remaining;++v)self(self,v+1,remaining-1,s|b(v));
    }
  };
  gen(gen,0,k,0);
  for(int a=C(m,5)-1;a>=0;--a)ret[a]+=ret[a+1];
  assert(ret[0]==C(m,k));
  return ret;
}
Vec p4,p5;
int q,L,M,Small,cap4,sym_a,asym_a,asym_b,higher_a,higher_b;
constexpr int Bin=128;
struct Curve {
  Vec pref;
  // kind 0=independent cover; 1=zero complementary pair for largest
  // singleton; 2=zero complementary pair for another singleton.
  Curve(int cap,int kind):pref(M+1){
    Vec Z(Small+1),U(Small+1);
    for(int a=1;a<=Small;++a){Z[a]=a+std::min(p4[a],cap);U[a]=std::max(U[a-1],Z[a]);}
    std::unordered_map<int,int> memo;
    auto joint=[&](int s,int d)->int {
      if(s<1||2*s<d)return -1000000;
      if(d<=2)return kind==2?s+U[s]:2*U[s];
      if(kind==2){ // choose the zero-pair side of size s
        int start=std::max(1,d-s), ans=0;
        for(int y=start;y<=s;++y)ans=std::max(ans,Z[y]+s);
        return ans;
      }
      const int key=s*4096+d;
      if(auto it=memo.find(key);it!=memo.end())return it->second;
      Vec suff(s+2);
      for(int i=s;i>0;--i)suff[i]=std::max(suff[i+1],Z[i]);
      int ans=0;
      for(int i=1;i<=s;++i)if(d-i<=s)ans=std::max(ans,Z[i]+suff[std::max(1,d-i)]);
      memo[key]=ans;
      return ans;
    };
    const int centered_limit=Small;
    for(int a=1;a<=M;++a){
      pref[a]=pref[a-1];
      if(a<=centered_limit)continue;
      int b1=kind==1?0:std::min(p4[a],cap4);
      int limit=Small;
      if(kind==0 && a>sym_a)limit=std::min(limit,sym_a-1);
      if(kind==0 && a>=asym_a)limit=std::min(limit,asym_b);
      if(kind==0 && a>=higher_a)limit=std::min(limit,higher_b);
      int s=std::min({a,limit,p5[a]});
      int v=joint(s,std::max(0,q-b1));
      if(v>=0)pref[a]=std::max(pref[a],a+b1+v);
    }
  }
};

// For an envelope not settled by the rounded coarse curve, retain the
// three distinct caps and maximize over compatible-run endpoints.
struct Tight {
  std::unordered_map<std::uint64_t,int> memo;
  Vec ae, xe;
  Tight(){
    for(int a=Small+1;a<M;++a)
      if(p4[a]!=p4[a+1]||p5[a]!=p5[a+1]||a==asym_a-1||a==sym_a||a==higher_a-1)ae.push_back(a);
    ae.push_back(M);
    for(int i=1;i<Small;++i)if(p4[i]!=p4[i+1])xe.push_back(i);
  }
  int eval(int acap,std::array<int,3> cc,bool ind){
    cc[0]=std::min(cc[0],cap4);
    if(cc[1]>cc[2])std::swap(cc[1],cc[2]);
    for(int i:{1,2})cc[i]=std::min(cc[i],p4[1]);
    std::uint64_t key=acap*2+ind;
    for(int c:cc) key=key*32768+c;
    if(auto it=memo.find(key);it!=memo.end())return it->second;
    if(acap<=Small)return 0;
    int ans=0;
    for(int e:ae){
      int a=std::min(e,acap);
      int b1=std::min(p4[a],cc[0]);
      int s=std::min({a,Small,p5[a]});
      if(ind&&a>sym_a)s=std::min(s,sym_a-1);
      if(ind&&a>=asym_a)s=std::min(s,asym_b);
      if(ind&&a>=higher_a)s=std::min(s,higher_b);
      int d=std::max(0,q-b1);
      if(s>0&&2*s>=d){
        Vec xs, l, r;
        for(int x:xe){if(x>=s)break;xs.push_back(x);}
        xs.push_back(s);
        for(int x:xs){l.push_back(x+std::min(p4[x],cc[1]));r.push_back(x+std::min(p4[x],cc[2]));}
        for(int i=static_cast<int>(r.size())-2;i>=0;--i)r[i]=std::max(r[i+1],r[i]);
        for(int i=0;i<static_cast<int>(xs.size());++i){
          auto j=std::lower_bound(xs.begin(),xs.end(),d-xs[i]);
          if(j!=xs.end())ans=std::max(ans,a+b1+l[i]+r[j-xs.begin()]);
        }
      }
      if(e>=acap)break;
    }
    memo[key]=ans;
    return ans;
  }
};

void part(int n,int a,Vec& cur,std::vector<Vec>& out){
  if(n==0){if(cur.size()>=2)out.push_back(cur);return;}
  for(int x=a;x<=n;++x){
    cur.push_back(x);part(n-x,x,cur,out);cur.pop_back();
  }
}
std::vector<Vec> tab[21];
constexpr int Full=(1u<<N)-1u;

int main(){
  for(int n=0;n<35;++n){
    bin[n][0]=1;
    for(int k=1;k<=std::min(n,6);++k)bin[n][k]=C(n-1,k)+C(n-1,k-1);
  }
  const int n0=N-3;
  M=C(n0,5);q=C(N-4,3);L=C(N-6,5);
  Small=C(n0-1,4)-C(n0-6,4)+1;
  cap4=C(n0-1,3)-C(n0-6,3)+1;
  asym_b=C(n0-1,4)-C(n0-5,4);
  sym_a=asym_b+n0-5;
  asym_a=Small+n0-5;
  // At least ten original matching edges: after cutting the two
  // forks the arm/bridge paths lose at most seven odd vertices.
  // Delete C, the star point, and one additional neighbor.
  // Five disjoint matching edges survive in each permitted order.
  const int m=n0-2;
  const int gbound=C(m,4)-C(m-5,4)-5*(C(m-2,2)-C(m-7,2))+C(5,2);
  assert(gbound<=asym_b);
  higher_a=Small-1+C(n0-4,2)+1;
  higher_b=std::max(gbound,C(n0-1,4)-C(n0-4,4));
  p4=compat(4);p5=compat(5);
  auto maxima=[&](int limit){
    int bound=0;
    for(int a=1;a<=limit;++a)bound=std::max(bound,a+p4[a]);
    return bound;
  };
  int full=maxima(Small), small=maxima(sym_a);
  int lo_i=full+2*small+C(n0-3,3), lo_ni=2*full+Small;
  assert(lo_i<L && lo_ni<L);
  std::cout<<"ordinary low centered="<<lo_i<<" nonindependent="<<lo_ni<<"\n";
  std::vector<Curve> curve[3];
  for(int kind=0;kind<3;++kind)
    for(int u=0;u<=((p4[1]+Bin-1)/Bin);++u)
      curve[kind].emplace_back(Bin*u,kind);

  for(int a=4;a<=20;++a){Vec d;part(a,2,d,tab[a]);}
  Tight tight;int cert2=0;
  int total=0,check=0,unk=0,badtrees=0,global=0;
  for(int n=9;n<=N-10;++n){
    int subtotal=0,un=0,hi=0;
    for(int s=4;s<=N-6-n;++s)for(auto A:tab[s])for(auto B:tab[N-2-n-s]){
      if(A>B)continue;
      Tree t(n,A,B);
      if(t.min_dom()<12)continue;
      ++total;
      ++subtotal;
      int mstar=0;
      for(int u=0;u<N;++u) {
        Mask X=Mask(Full)&~(b(u)|t.adj[u]);
        mstar=std::max(mstar,t.i(X,5));
        if((total<=2)&&(u<4)){for(int k=3;k<=5;++k)assert(t.i(X,k)==t.brute(X,k));}
      }
      assert(mstar>=L);
      int mm=0, uc=0;std::array<int,7> worst{};
      for(int u=0;u<N;++u)for(int v=u+1;v<N;++v)for(int w=v+1;w<N;++w){
        std::array<int,3> Z{u,v,w};
        Mask cover=b(u)|b(v)|b(w);
        std::array<bool,3> zero{}; // B[i] is the other two cover vertices
        for(int i=0;i<3;++i)zero[i]=bool(t.adj[Z[(i+1)%3]]&b(Z[(i+2)%3]));
        bool ind=!zero[0]&&!zero[1]&&!zero[2];
        Mask out=Mask(Full)&~cover;
        int triple=ind?t.i(out&~(t.adj[u]|t.adj[v]|t.adj[w]),3):0;
        std::array<int,3> caps{};
        for(int i=0;i<3;++i)if(!zero[i])
          caps[i]=t.i(out&~(t.adj[Z[(i+1)%3]]|t.adj[Z[(i+2)%3]]),4);
        for(int i=0;i<3;++i){
          int j=(i+1)%3,k=(i+2)%3,kind=ind?0:zero[i]?1:2;
          int cap=std::min(p4[1],std::max(caps[j],caps[k]));
          Mask domain=out&~t.adj[Z[i]];
          int m=pc(domain);
          int acap=std::min(M,t.i(domain,5)-C(m-9,5));
          assert(acap>=0);
          int bound=triple+curve[kind][(cap+Bin-1)/Bin].pref[acap];
          if(bound>mstar){++cert2; bound=triple+tight.eval(acap,{caps[i],caps[j],caps[k]},ind);}
          ++check;
          if(bound>mm){mm=bound;worst={u,v,w,i,acap,cap,triple};}
          if(bound>mstar)++uc;
        }
      }
      hi=std::max(hi,mm);
      global=std::max(global,mm);
      if(uc){
        ++badtrees;
        un+=uc;unk+=uc;
        if(badtrees<=20){
          std::cerr<<"inconclusive n="<<n<<", A=";
          for(int l:A)std::cerr<<l<<',';
          std::cerr<<" B=";
          for(int l:B)std::cerr<<l<<',';
          std::cerr<<" total="<<uc<<" bound="<<mm<<" star="<<mstar<<" caps ";
          for(int k:worst)std::cerr<<k<<',';
          std::cerr<<"\n";
        }
      }
    }
    std::cout<<"n="<<n<<", legal="<<subtotal<<", inconclusive orientations="<<un
             <<", largest profile bound="<<hi<<"\n";
  }
  std::cout<<"legal "<<total<<" tested "<<check<<" tightened "<<cert2<<" unresolved "
           <<unk<<" shapes "<<badtrees<<" maxprofile="<<global<<"\n";
  assert(total==(N==30?136:N==29?29:3));
  return unk?2:0;
}
