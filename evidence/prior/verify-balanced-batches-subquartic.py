#!/usr/bin/env python3
"""Independent exact graph tests for the max-degree-four batch extension."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
from random import Random

rnd=Random(5198193)
tally=Counter()
def graph(L,R,n):
    adj=[set(),set()]
    first=[[],[]]
    leaf=[[],[]]
    def path(v,l):
        a=[]
        for _ in range(l):
            p=len(adj)
            adj.append({v})
            adj[v].add(p)
            a.append(p)
            v=p
        return a
    for side,ls in enumerate((L,R)):
        for le in ls:
            a=path(side,le)
            first[side].append(a[0])
            leaf[side].append(a[-1])
    b=path(0,n)
    adj[b[-1]].add(1)
    adj[1].add(b[-1])
    return adj,first,leaf,b

def mu(G):
    def dfs(v,p):
        c=[dfs(w,v) for w in G[v]-{p}]
        t=[min(a,b) for a,b,_ in c]
        return (1+sum(min(b,d) for _,b,d in c),
                min((sum(t)-z+a for z,(a,_,__) in zip(t,c)),default=100000),
                sum(b for _,b,__ in c))
    return min(dfs(0,-1)[:2])

def independent(G,A): return not any(G[v]&A for v in A)

def greedy(G,F,B,r):
    A=set(F)
    if A&B or not independent(G,A): return None
    vals=list(set(range(len(G)))-A-B)
    rnd.shuffle(vals)
    for p in vals:
        if len(A)==r: break
        if not (G[p]&A): A.add(p)
    return A if len(A)==r else None

for p,q in ((2,2),(2,3),(3,2),(3,3)):
    for ls in product((2,4,6),repeat=p+q):
        for n in (9,10,11):
            g,*_=graph(ls[:p],ls[p:],n)
            assert 3*mu(g)<=len(g)+p+q
            tally['physical domination residue instances']+=1

for r in range(7,129):
    N=6*r-8; L=3*r-6
    g=2-Q(2,r-2); c=g/(g-1)
    assert Q(1,2)+Q(23,100)+(4*c+1)*Q(16,729)<1
    assert 1+c<Q(27,7)
    for s in (0,1,2):
        k=r-1-s
        assert Q(k,L+1-s)*Q(N-3,N-3+k-1)<=Q(1,3)
        assert Q(k,L-s)*Q(N-4,N-4+k-1)**2<=Q(23,77)
    for q,t in ((2,0),(3,0),(3,1)):
        for s in (0,1):
            k=r-q-s
            A=N-2*q-1-t
            assert Q(k,L+q-s-t)*Q(A,A+k-1)<=Q(2,7)
    tally['uniform rational odds and gain controls']+=1

cases=[]
for r in (7,8,9,10,13,16,24):
 for L,R in (((2,2),(2,2,2)),((2,2,2),(2,2,2)),((2,4),(2,4,6)),
             ((2,4,4),(2,4,4))):
    n=max(9,6*r-sum(L+R)-len(L+R)-2)
    while n<6*r and 2*r>mu(graph(L,R,n)[0]): n+=1
    cases.append((L,R,n,r))
for _ in range(29):
    L=tuple(rnd.randrange(2,15,2) for _ in range(rnd.randint(2,3)))
    R=tuple(rnd.randrange(2,15,2) for _ in range(rnd.randint(2,3)))
    n=rnd.randrange(13,40)
    r=mu(graph(L,R,n)[0])//2
    if r>=7 and max(L+R)<=n: cases.append((L,R,n,r))

for L,R,n,r in cases:
    G,FIRST,LEAF,X=graph(L,R,n)
    assert 2*r<=mu(G)
    Vs=set(range(len(G))); full=(1<<len(G))-1
    adj=[sum(1<<j for j in G[i]) for i in Vs]
    Lmark=LEAF[0][max(range(len(L)),key=lambda i:L[i])]
    Rmark=LEAF[1][max(range(len(R)),key=lambda i:R[i])]
    @lru_cache(None)
    def ind(mask,k):
        if k==0: return 1
        if k<0 or mask.bit_count()<k: return 0
        lead=mask&-mask
        x=lead.bit_length()-1
        return ind(mask^lead,k)+ind(mask&~(lead|adj[x]),k-1)
    def cnt(F,B):
        if F&B or not independent(G,F): return 0
        excludes=(F|B).union(*(G[x] for x in F))
        return ind(full^sum(1<<x for x in excludes),r-len(F))
    states=[]
    V=J=0
    for Sbits in range(4):
        S=frozenset(i for i in (0,1) if Sbits&(1<<i))
        deny={0,1}-S
        le=X[int(0 in S)]; re=X[-1-int(1 in S)]
        states.append((S,deny,le,re))
        V+=cnt(S|{le},deny)
        J+=cnt(S|{le,re},deny)
    M=max(cnt({x},set()) for x in Vs); E=V-M
    assert 0<=E and E*729<=16*V and J*4<=V
    tally['real maximal star / exact virtual excess and joint counts']+=1
    if E: tally['nonzero excess geometries']+=1
    for rep in range(11):
        i=rnd.randrange(2,n-5)
        j=rnd.randrange(i+3,n-2)
        assert 100*cnt({X[i],X[j]},set())<=23*M
        tally['true two-middle-point joint margins']+=1
    for side,X0 in ((0,X),(1,X[::-1])):
        far=1-side
        d=0
        for s in (0,1):
            hset={far} if s else set()
            common=Vs-{0,1}-set(FIRST[side])-set(X0[:4])
            if s: common-=G[far]
            d+=ind(sum(1<<p for p in common),r-2-s)
        assert 7*d>=27*E
        tally['real same-tail initial orientation deficits']+=1
    for inds in [(2,3,4),(n-5,n-4,n-3)]:
        W=[0]*128
        for S,deny,le,re in states:
            marks=[Lmark,Rmark,le,re]+[X[i] for i in inds]
            for mask in range(128):
                Qs={marks[i] for i in range(7) if mask&(1<<i)}
                W[mask]+=cnt(S|Qs,deny|(set(marks)-Qs))
        for mask in range(1,128):
            for i in range(7):
                if not mask&(1<<i):
                    assert W[mask|(1<<i)]<=W[mask]
                    tally['actual seven-label decreasing weights']+=1
        for i in (2,3):
            assert sum(W[mask] for mask in range(128) if mask&(1<<i))==V
            for j in range(7):
                if i==j: continue
                assert W[1<<i]-W[(1<<i)|(1<<j)]>=E
                tally['positive terminal singleton slack']+=1

    # Exercise fixed-state quota arrows, deliberately arranging a virtual
    # forbidden neighbour in several fixtures by taking different hub states.
    for rep in range(18):
        j=([2,n-3][rep//8] if rep<16 else rnd.randrange(3,n-3))
        y=X[j]; w=sorted(G[y])
        blockers=set.union(*(G[x]-{y} for x in w))
        visible=[Lmark,Rmark]+X[2:n-2]
        cohorts=defaultdict(list)
        for t in range(26):
            S,deny,le,re=rnd.choice(states)
            A=greedy(G,S|{y},deny,r)
            if A is None: continue
            dstate=rnd.choice(states)
            DD,dban,dle,dre=dstate
            old_trace=set(v for v in visible if v in A)
            D=greedy(G,DD|{y},dban|(old_trace-{y})|
                        ({dle} if le in A else set())|
                        ({dre} if re in A else set()),r)
            if D is None: continue
            forb={v for v in D if v in visible}
            if dle in D: forb.add(le)
            if dre in D: forb.add(re)
            assert (forb&A)-{y}==set()
            cohorts[(S,frozenset(A&blockers))].append((frozenset(A),frozenset(forb)))
        for (S,Z),rows in cohorts.items():
            rows=dict(rows)
            d=r-len(S)-len(Z)
            mloads=defaultdict(Q)
            for A,D in rows.items():
                targets={}
                for p in Vs-A-{0,1}-D-(blockers-Z):
                    B=(A-{y})|{p}
                    if independent(G,B): targets[p]=frozenset(B)
                free=sum(1 for p in w if p in targets)
                supply=Q(len(targets)+free*(d-1),d)
                assert supply>=2-Q(2,r-2),(r,y,A,D,Z,free,len(targets))
                if any(p in D for p in w): tally['actual changing virtual representative controls']+=1
                for p,v in targets.items(): mloads[v]+=1 if p in w else Q(1,d)
                tally['actual private-neighbor flow rows']+=1
                tally['actual quota arrows']+=len(targets)
            assert all(v<=1 for v in mloads.values())
    ind.cache_clear()
for k,v in tally.items(): print(k,v)
