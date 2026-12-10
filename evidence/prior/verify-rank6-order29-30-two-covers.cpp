#include <algorithm>
#include <array>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <utility>
#include <vector>

using Mask = std::uint32_t;
using Vec = std::vector<Mask>;
constexpr Mask b(int v) { return Mask(1) << v; }

struct Tree {
  Vec adj;
  explicit Tree(int n,const std::vector<int>& A,const std::vector<int>& B) : adj(n+2,0) {
    for(int u=0;u<=n;++u)add(u,u+1);
    for(int u:{0,n+1})for(int l:(u==0?A:B)){
      int p=u;
      for(int j=0;j<l;++j){int q=adj.size();adj.push_back(0);add(p,q);p=q;}
    }
  }
  int mu() const{
    auto go=[&](auto&& self,int u,int parent)->std::array<int,3>{
      Mask scan=adj[u];int a=1,b=0,c=0,d=10000;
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
  void add(int v,int w) { adj[v] |= b(w); adj[w] |= b(v); }
  Mask whole() const { return (Mask(1) << adj.size()) - 1; }
  Mask closed(int v) const { return b(v) | adj[v]; }
  void independent(Mask pool, int k, Mask s, Vec& out) const {
    if (!k) { out.push_back(s); return; }
    while (__builtin_popcount(pool) >= k) {
      int v = __builtin_ctz(pool);
      pool ^= b(v);
      independent(pool & ~adj[v], k-1, s | b(v), out);
    }
  }
  Vec independent(Mask pool, int k) const {
    Vec out;
    independent(pool,k,0,out);
    return out;
  }
  bool legal(Mask s,int k) const {
    if (__builtin_popcount(s) != k) return false;
    for (int v=0;v<static_cast<int>(adj.size());++v) if ((s&b(v)) && (s&adj[v])) return false;
    return true;
  }
};

// Certificate finder, not a trusted maximum solver. Every returned pair
// is independently rechecked below. A failure to find enough pairs aborts.
int match_at_least(Vec l, Vec r,int goal,std::uint32_t seed) {
  if (l.size()>r.size()) l.swap(r);
  if (goal <= 0) return 0;
  assert(goal <= static_cast<int>(l.size()));
  std::mt19937 prng(seed);
  std::shuffle(l.begin(),l.end(),prng);
  std::shuffle(r.begin(),r.end(),prng);
  std::vector<int> owner(r.size(),-1), free;
  for (int j=0;j<static_cast<int>(r.size());++j) free.push_back(j);
  std::vector<int> pending;
  int paired=0;
  for (int i=0;i<static_cast<int>(l.size()) && paired<goal;++i) {
    auto it=std::find_if(free.begin(),free.end(),[&](int j){return !(l[i]&r[j]);});
    if (it==free.end()) { pending.push_back(i); continue; }
    owner[*it]=i;
    *it=free.back();
    free.pop_back();
    ++paired;
  }
  // An ordinary alternating-path repair, needed only at tight caps.
  std::vector<int> seen(r.size(),-1);
  auto augment = [&](auto&& self,int i,int round)->bool {
    for (int j=0;j<static_cast<int>(r.size());++j) {
      if (seen[j]!=round && owner[j]<0 && !(l[i]&r[j])) {
        seen[j]=round;
        owner[j]=i;
        return true;
      }
    }
    for (int j=0;j<static_cast<int>(r.size());++j) {
      if (seen[j]==round || (l[i]&r[j])) continue;
      seen[j]=round;
      if (self(self,owner[j],round)) {
        owner[j]=i;
        return true;
      }
    }
    return false;
  };
  for(int t=0;t<static_cast<int>(pending.size()) && paired<goal;++t)
    if (augment(augment,pending[t],t)) ++paired;
  std::vector<bool> used(l.size(),false);
  int checked=0;
  for(int j=0;j<static_cast<int>(r.size());++j) if(owner[j]>=0) {
    int i=owner[j];
    assert(i<static_cast<int>(l.size()));
    assert(!used[i] && !(l[i]&r[j]));
    used[i]=true;
    ++checked;
  }
  assert(paired==checked);
  return checked;
}


void parts(int a,int b,std::vector<int>& p,std::vector<std::vector<int>>& out){
  if(!a){if(p.size()>=2)out.push_back(p);return;}
  for(int x=b;x<=a;++x){p.push_back(x);parts(a-x,x,p,out);p.pop_back();}
}
int C(int n,int k){int c=1;for(int i=1;i<=k;++i)c=c*(n-i+1)/i;return c;}
int main(int argc,char** argv){
  int N=argc>1?std::atoi(argv[1]):30;
  if(N!=29&&N!=30)return 1;
  int only=argc>2?std::atoi(argv[2]):0;
  std::vector<std::vector<int>> tab[22];
  for(int a=4;a<=N-11;++a){std::vector<int> p;parts(a,2,p,tab[a]);}
  int all_trees=0,all_tests=0,all_unfinished=0;
  std::int64_t paired=0;
  const int ordinary=C(N-1,5)-C(N-4,5)+C(N-4,3);
  for(int n=9;n<=N-10;++n){
    if(only&&only!=n)continue;
    int trees=0,tests=0,unfinished=0;
    for(int s=4;s<=N-n-6;++s)for(auto& A:tab[s])for(auto& B:tab[N-n-2-s]){
      if(A>B)continue;
      Tree t(n,A,B);
      assert(static_cast<int>(t.adj.size())==N);
      if(t.mu()<12)continue;
      ++trees;
      Mask V=t.whole();
      int M=0;
      for(int z=0;z<N;++z)M=std::max(M,static_cast<int>(t.independent(V&~t.closed(z),5).size()));
      for(int u=0;u<N;++u)for(int v=u+1;v<N;++v){
        Mask common=V&~(t.closed(u)|t.closed(v));
        auto both=(t.adj[u]&b(v))?0:static_cast<int>(t.independent(common,4).size());
        if(ordinary-C(N-2,4)+both<=M)continue;
        ++tests;
        auto L=t.independent(V&~(t.closed(u)|b(v)),5);
        auto R=t.independent(V&~(t.closed(v)|b(u)),5);
        int target=static_cast<int>(L.size()+R.size())+both-M;
        if(target<=0)continue;
        assert(target<=static_cast<int>(std::min(L.size(),R.size())));
        int got=match_at_least(std::move(L),std::move(R),target,50037u+83u*u+v+997u*trees);
        if(got<target)++unfinished;
        paired+=got;
      }
    }
    all_trees+=trees;all_tests+=tests;all_unfinished+=unfinished;
    std::cout<<"N="<<N<<" n="<<n<<", trees="<<trees<<", matches requested="<<tests
      <<", inconclusive="<<unfinished<<std::endl;
  }
  if(!only){
    assert(all_trees==(N==30?136:29));
    assert(all_tests==(N==30?587:7293));
  }
  std::cout<<"trees="<<all_trees<<" tests="<<all_tests<<" unfinished="<<all_unfinished
    <<" disjoint pairs="<<paired<<std::endl;
  return all_unfinished?2:0;
}
