#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <bitset>

constexpr int SZ=8000;
using Bits=std::bitset<SZ>;
struct Solver {
  std::vector<int> F,W;
  std::vector<Bits> yes,no,up,down;
  std::vector<Bits> avoids;
  std::vector<int> order,small;
  std::uint64_t nodes=0, cuts=0, colorcuts=0, sumcuts=0;
  bool found=false,out=false,cert=false;
  int maxstar=0, lab=0;
  void seal(){
    int n=F.size();
    yes.resize(n); no.resize(n); up.resize(n); down.resize(n);
    for(int i=0;i<n;++i)for(int j=0;j<n;++j){
      if(F[i]&F[j])yes[i].set(j); else no[i].set(j);
      if((F[i]&F[j])==F[i])up[i].set(j);
      if((F[i]&F[j])==F[j])down[i].set(j);
    }
    for(int u=0;u<lab;++u)for(int v=u+1;v<lab;++v){
      Bits a;
      for(int i=0;i<n;++i)if(!(F[i]&((1<<u)|(1<<v))))a.set(i);
      avoids.push_back(a);
    }
    order.resize(n);std::iota(order.begin(),order.end(),0);
    small=order;
    std::sort(order.begin(),order.end(),[&](int a,int b){
        int x=__builtin_popcount(F[a]),y=__builtin_popcount(F[b]);
        return W[a]!=W[b]?W[a]>W[b]:x!=y?x<y:F[a]<F[b];});
    std::sort(small.begin(),small.end(),[&](int a,int b){
        int x=__builtin_popcount(F[a]),y=__builtin_popcount(F[b]);
        return x!=y?x<y:W[a]!=W[b]?W[a]>W[b]:F[a]<F[b];});
  }
  int total(const Bits& a)const{
    int result=0;
    for(std::size_t z=a._Find_first(); z<SZ; z=a._Find_next(z))result+=W[z];
    return result;
  }
  int colors(const Bits& a,const std::vector<int>& ord,int cap)const{
    // Partition compatible candidates into groups of mutually disjoint
    // faces. Each group's largest contribution bounds the single face
    // that any intersecting family may choose from it.
    std::array<int,SZ> used{},w{};
    int c=0,sum=0;
    for(int z:ord)if(a[z]){
      int i=0;
      while(i<c&&(F[z]&used[i]))++i;
      if(i==c){used[c]=F[z];w[c++]=W[z];sum+=W[z];}
      else {used[i]|=F[z];if(W[z]>w[i]){sum+=W[z]-w[i];w[i]=W[z];}}
      if(sum>cap)return sum;
    }
    return sum;
  }
  void dfs(Bits avail,Bits in,int earned){
    ++nodes;
    if(out || found)return;
    if(nodes>5000000){out=true;return;}
    if(earned>maxstar){found=true;std::cout<<"relaxed trace candidate weight "<<earned<<"\n";return;}
    if(earned+total(avail)<=maxstar){++sumcuts;if(cert)std::cout<<"S\n";return;}
    auto maybe=avail|in;
    for(const Bits& a:avoids)if((maybe&a).none()){++cuts;return;}
    int budget=maxstar-earned;
    if(colors(avail,order,budget)<=budget){
      ++colorcuts;if(cert)std::cout<<"C 0\n";return;
    }
    if(colors(avail,small,budget)<=budget){
      ++colorcuts;if(cert)std::cout<<"C 1\n";return;
    }
    // Number of removed remaining weights from each branch; prefer a
    // balanced potentially constraining branch, not just maximum degree.
    int v=-1,score=-1, win=0;
    Bits a,b;
    for(std::size_t z=avail._Find_first();z<SZ;z=avail._Find_next(z)){
      Bits forced=avail&up[z], ban=avail&down[z];
      Bits incompatible=avail&no[z];
      if(incompatible.none()){
        if(cert)std::cout<<"F "<<F[z]<<"\n";
        dfs(avail&~forced,in|forced,earned+total(forced));
        return;
      }
      int k=__builtin_popcount(F[z]);
      int s= (std::min<unsigned>(ban.count(),30)*5+3)
             *(std::min<unsigned>(incompatible.count(),125)+20) + W[z]/20;
      s+=k==2?500:0;
      if(s>score){v=z;score=s;a=forced;b=ban;}
    }
    assert(v>=0);win=total(a);
    if(cert)std::cout<<"B "<<F[v]<<"\n";
    dfs(avail&yes[v]&~a,in|a,earned+win);
    dfs(avail&~b,in,earned);
  }
};


using Vec=std::vector<int>;
void parts(int a,int b,Vec& p,std::vector<Vec>& out){
  if(!a){if(p.size()>=2)out.push_back(p);return;}
  for(int x=b;x<=a;++x){p.push_back(x);parts(a-x,x,p,out);p.pop_back();}
}
struct Tree {
  std::array<std::uint32_t,31> adj{};
  std::array<int,31> tag{};
  int lab;
  int N;
  Tree(int N_,int n,const Vec& A,const Vec& B):lab(n+2),N(N_) {
    for(int z=0;z<=n;++z)put(z,z+1);
    for(int x=1;x<=n;++x)tag[x]=1<<(x-1);
    int d=n+2;
    for(int h:{0,n+1}){
      auto& ls=h==0?A:B;
      // Order: shortest odd (ties arbitrary), or longest even.
      int best=-1;
      for(int i=0;i<static_cast<int>(ls.size());++i) if(ls[i]%2){best=i;break;}
      if(best<0)best=static_cast<int>(ls.size())-1;
      for(int i=0;i<static_cast<int>(ls.size());++i){
        int v=h;
        for(int j=0;j<ls[i];++j){put(v,d);v=d++;}
        if(i==best)tag[v]=1<<(h==0?n:n+1);
      }
    }
    assert(d==N);
  }
  void put(int a,int b){adj[a]|=1u<<b;adj[b]|=1u<<a;}
  int mu()const{
    auto go=[&](auto&& self,int u,int parent)->std::array<int,3>{
      auto scan=adj[u];int a=1,b=0,c=0,d=10000;
      while(scan){
        int v=__builtin_ctz(scan);scan &= scan-1;if(v==parent)continue;
        auto t=self(self,v,u);
        a+=std::min(t[1],t[2]); b+=std::min(t[0],t[1]); c+=t[1];
        d=std::min(d,t[0]-std::min(t[0],t[1]));
      }
      return {a,b+d,c};
    };
    auto t=go(go,0,-1);
    return std::min(t[0],t[1]);
  }
  Solver problem() const {
    // All coefficients are counted by the actual graph on its vertices.
    std::vector<int> w(1<<lab);
    std::array<int,31> stars{};
    auto go=[&](auto&& self,std::uint32_t pool,int k,int f,std::uint32_t path)->void{
      if(!k){
        ++w[f];
        while(path){int z=__builtin_ctz(path);path &=path-1;++stars[z];}
        return;
      }
      while(__builtin_popcount(pool)>=k){
        int z=__builtin_ctz(pool);pool &=pool-1;
        self(self,pool&~adj[z],k-1,f|tag[z],path|(1u<<z));
      }
    };
    go(go,(1u<<N)-1,6,0,0);
    Solver s;
    s.lab=lab;
    s.maxstar=*std::max_element(stars.begin(),stars.end());
    for(int f=1;f<(1<<lab);++f)if(w[f]&&__builtin_popcount(f)>=2){
      s.F.push_back(f);s.W.push_back(w[f]);
    }
    assert(s.F.size()<SZ);s.seal();
    return s;
  }
};

int main(int argc,char** argv){
  int order=argc>1?std::atoi(argv[1]):28;
  if(order<28||order>30)return 1;
  int only=argc>2?std::atoi(argv[2]):0;
  bool compact=argc>3&&std::string(argv[3])=="certificate";
  bool use_two_covers=argc<=3;
  std::vector<Vec> tab[22];
  for(int a=4;a<=order-11;++a){Vec p;parts(a,2,p,tab[a]);}
  std::uint64_t nodes=0,cols=0,pairs=0,sums=0;
  int trees=0, unresolved=0;
  for(int n=9;n<=order-10;++n){
    if(only&&only!=n)continue;
    int subt=0,subf=0;
    for(int l=4;l<=order-n-6;++l)for(auto& A:tab[l])for(auto& B:tab[order-n-2-l]){
      if(A>B)continue;
      Tree t(order,n,A,B);
      if(t.mu()<12)continue;
      ++trees;++subt;
      auto s=t.problem();
      s.cert=compact;
      if(compact){
        std::cout<<"T "<<order<<" "<<n<<" "<<s.maxstar<<" "<<s.F.size()<<" "<<A.size();
        for(int i:A)std::cout<<" "<<i;
        for(int i:B)std::cout<<" "<<i;
        std::cout<<"\n";
      }
      if(!use_two_covers)s.avoids.clear();
      Bits all;
      for(int i=0;i<static_cast<int>(s.F.size());++i)all.set(i);
      s.dfs(all,{},0);
      if(compact)std::cout<<"E\n";
      nodes+=s.nodes;cols+=s.colorcuts;pairs+=s.cuts;sums+=s.sumcuts;
      if(s.out||s.found){
        ++unresolved;++subf;
        std::cerr<<"inconclusive about n "<<n<<" A";
        for(int i:A)std::cerr<<" "<<i;
        std::cerr<<" B";for(int i:B)std::cerr<<" "<<i;
        std::cerr<<" nodes "<<s.nodes<<" masks "<<s.F.size()<<std::endl;
      }
    }
    std::cout<<"N="<<order<<" n="<<n<<", trees="<<subt<<", unresolved="<<subf<<std::endl;
  }
  if(!only)assert(trees==(order==28?3:order==29?29:136));
  std::cout<<"N="<<order<<" nodes="<<nodes<<" color="<<cols<<" pair="<<pairs<<" sum="<<sums
    <<" unresolved="<<unresolved<<std::endl;
  return unresolved?2:0;
}
