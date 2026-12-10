#include <algorithm>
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
  explicit Tree(int split) : adj(12, 0) {
    for (int v = 0; v <= 10; ++v) add(v, v+1);
    for (int side : {0, 11}) {
      int arms = side == 0 ? split : 8-split;
      for (int i = 0; i < arms; ++i) {
        int p = static_cast<int>(adj.size());
        adj.push_back(0);
        adj.push_back(0);
        add(side,p);
        add(p,p+1);
      }
    }
    assert(adj.size() == 28);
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
    for (int v=0;v<28;++v) if ((s&b(v)) && (s&adj[v])) return false;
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

int main() {
  int total=0;
  std::int64_t certified=0;
  for (int split:{2,3,4}) {
    Tree t(split);
    const Mask V=t.whole();
    auto all=t.independent(V,6);
    int M=0;
    for(int u=0;u<28;++u) {
      int by_enumeration = static_cast<int>(std::count_if(all.begin(),all.end(),
                                           [&](Mask A){return A&b(u);}));
      int by_closed = static_cast<int>(t.independent(V&~t.closed(u),5).size());
      assert(by_enumeration==by_closed);
      M=std::max(M,by_closed);
    }
    assert(M>=27637 && M<=28344);
    int min_slack=M, full=0, below=0;
    std::int64_t subtotal=0;
    for(int u=0;u<28;++u) for(int v=u+1;v<28;++v) {
      auto L=t.independent(V&~(t.closed(u)|b(v)),5);
      auto R=t.independent(V&~(t.closed(v)|b(u)),5);
      Vec L2,R2;
      int both=0;
      for(Mask A:all) {
        if((A&b(u)) && (A&b(v))) ++both;
        else if(A&b(u)) L2.push_back(A^b(u));
        else if(A&b(v)) R2.push_back(A^b(v));
      }
      auto compared=[](Vec a,Vec b){std::sort(a.begin(),a.end());std::sort(b.begin(),b.end());return a==b;};
      assert(compared(L,L2) && compared(R,R2));
      if(!(t.adj[u]&b(v)))
        assert(both==static_cast<int>(t.independent(V&~(t.closed(u)|t.closed(v)),4).size()));
      else assert(both==0);
      int needed=static_cast<int>(L.size()+R.size())+both-M;
      int smaller=static_cast<int>(std::min(L.size(),R.size()));
      // Obtain only the number of disjoint pairs needed for the theorem.
      int got=match_at_least(std::move(L),std::move(R),std::max(0,needed),50037u+83u*u+v+997u*split);
      if(got<needed) {
        std::cerr<<"Uncertified cut: "<<split<<" "<<u<<" "<<v
                 <<" got="<<got<<" need="<<needed<<"\n";
        return 2;
      }
      assert(got>=needed);
      min_slack=std::min(min_slack,got-needed);
      ++total;
      subtotal+=got;
      if(got==smaller) ++full; else ++below;
    }
    certified+=subtotal;
    std::cout<<"arms "<<split<<"+"<<8-split<<", max star "<<M
             <<", min slack "<<min_slack<<", full "<<full<<", partial "<<below
             <<", certified pairs "<<subtotal<<"\n";
  }
  assert(total==1134);
  std::cout<<"Checked "<<total<<" actual two-point covers / "<<certified<<" disjoint matching pairs.\n";
}
