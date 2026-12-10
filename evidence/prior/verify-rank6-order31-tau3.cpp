#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <tuple>
#include <unordered_map>
#include <vector>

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
    assert(adj.size()==31);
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
    std::array<int,31> deg{};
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
  constexpr int m=28;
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
constexpr int q=2925, L=53130, M=98280;
constexpr int Small=10236, Bin=128;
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
    const int centered_limit=kind?15471:13309;
    for(int a=1;a<=M;++a){
      pref[a]=pref[a-1];
      if(a<=centered_limit)continue;
      int b1=kind==1?0:p4[a];
      int s=std::min({a,Small,p5[a]});
      int v=joint(s,std::max(0,q-b1));
      if(v>=0)pref[a]=std::max(pref[a],a+b1+v);
    }
  }
};
void part(int n,int a,Vec& cur,std::vector<Vec>& out){
  if(n==0){if(cur.size()>=2)out.push_back(cur);return;}
  for(int x=a;x<=n;++x){
    cur.push_back(x);part(n-x,x,cur,out);cur.pop_back();
  }
}
std::vector<Vec> tab[21];
constexpr int Full=(1u<<31)-1u;

int main(int argc,char** argv){
  for(int n=0;n<35;++n){
    bin[n][0]=1;
    for(int k=1;k<=std::min(n,6);++k)bin[n][k]=C(n-1,k)+C(n-1,k-1);
  }
  p4=compat(4);p5=compat(5);
  assert(C(27,4)-C(22,4)+1==Small);
  assert(14950-6*C(24,2)+C(6,2)==13309);
  assert(17550-7*C(25,2)+C(7,2)==15471);
  for(int kind:{0,1}){
    int lim=kind?15471:13309;
    int Z=0;
    for(int a=1;a<=lim;++a)Z=std::max(Z,a+p4[a]);
    if(kind)assert(2*Z+lim<L);
    else assert(3*Z+C(25,3)<L);
    std::cout<<"low "<<kind<<" max-single "<<Z<<"\n";
  }
  std::vector<Curve> curve[3];
  for(int kind=0;kind<3;++kind)
    for(int u=0;u<=((p4[1]+Bin-1)/Bin);++u)
      curve[kind].emplace_back(Bin*u,kind);

  for(int a=4;a<=20;++a){Vec d;part(a,2,d,tab[a]);}
  int total=0,check=0,unk=0,badtrees=0,global=0;
  bool debug=argc>1;
  for(int n=9;n<=21;++n){
    if(debug&&n!=19)continue;
    int subtotal=0,un=0,hi=0;
    for(int s=4;s<=25-n;++s)for(auto A:tab[s])for(auto B:tab[29-n-s]){
      if(A>B)continue;
      Tree t(n,A,B);
      if(t.min_dom()<12)continue;
      ++total;
      ++subtotal;
      int mstar=0;
      for(int u=0;u<31;++u) {
        Mask X=Mask(Full)&~(b(u)|t.adj[u]);
        mstar=std::max(mstar,t.i(X,5));
        if((total<=2)&&(u<4)){for(int k=3;k<=5;++k)assert(t.i(X,k)==t.brute(X,k));}
      }
      assert(mstar>=L);
      int mm=0, uc=0;std::array<int,7> worst{};
      for(int u=0;u<31;++u)for(int v=u+1;v<31;++v)for(int w=v+1;w<31;++w){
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
  std::cout<<"legal "<<total<<" tested "<<check<<" unresolved "
           <<unk<<" shapes "<<badtrees<<" maxprofile="<<global<<"\n";
  if(!debug)assert(total==469);
  return unk?2:0;
}
