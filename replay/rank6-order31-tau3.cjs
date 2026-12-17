'use strict';
const max=Math.max,min=Math.min,clz=Math.clz32;
const Ctable=Array.from({length:35},()=>new Int32Array(7));
function C(n,k){return n>=0&&k>=0&&k<=n?Ctable[n][k]:0;}
for(let n=0;n<35;n++){Ctable[n][0]=1;for(let k=1;k<=min(n,6);k++)Ctable[n][k]=C(n-1,k)+C(n-1,k-1);}
const pop=x=>31-clz(x&-x);
function pc(x){x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0x0f0f0f0f)*0x01010101)>>>24;}
const Full=0x7fffffff;
function make(n,A,B){
 const adj=new Int32Array(31);let h=n+2;
 const e=(u,v)=>{adj[u]|=1<<v;adj[v]|=1<<u;};
 for(let i=0;i<=n;i++)e(i,i+1);
 for(const [hub,L] of [[0,A],[n+1,B]])for(const l of L){let v=hub;for(let j=0;j<l;j++){e(v,h);v=h++;}}
 if(h!==31)throw Error('order');return adj;
}
function mu(adj){
 function go(v,p){let take=1,no=0,need=0,extra=10000;
   for(let x=adj[v]&~(1<<p);x;x&=x-1){const w=pop(x);const [i,j,k]=go(w,v);take+=min(j,k);no+=min(i,j);need+=j;extra=min(extra,i-min(i,j));}
   return [take,no+extra,need];
 }return min(...go(0,31).slice(0,2));
}
const deg=new Int32Array(31);
function count(adj,X,k){
 const m=pc(X);let e=0,a=0;
 for(let s=X;s;s&=s-1){const u=pop(s);const d=pc(adj[u]&X);deg[u]=d;e+=d;a+=C(d,2);}
 e/=2;if(k===3)return C(m,3)-e*(m-2)+a;
 let t4=0,t5=0,t5tree=0;
 for(let s=X;s;s&=s-1){const u=pop(s),d=deg[u];t4+=C(d,3);if(k===5)t5tree+=C(d,4);
   for(let N=adj[u]&X;N;){const v=pop(N);N&=N-1;const g=deg[v];
     if(u<v){t4+=(d-1)*(g-1);if(k===5)t5tree+=C(d-1,2)*(g-1)+C(g-1,2)*(d-1);}
     if(k===5)for(let q=N;q;q&=q-1){const w=pop(q);t5+=e-d-g-deg[w]+2;t5tree+=(g-1)*(deg[w]-1);}
   }
 }
 return k===4?C(m,4)-e*C(m-2,2)+(C(e,2)-a)+a*(m-3)-t4:C(m,5)-e*C(m-2,3)+(C(e,2)-a)*(m-4)+a*C(m-3,2)-t4*(m-4)-t5+t5tree;
}
function brute(adj,X,k){if(k===0)return 1;let r=0;while(pc(X)>=k){const u=pop(X);X&=X-1;r+=brute(adj,X&~adj[u],k-1);}return r;}
const M=C(28,5),Small=10236,Q=2925,L=53130,step=128;
function compat(k){
 const a=new Int32Array(M+1);
 function go(start,left,S){
  if(left){for(let v=start;v<=28-left;v++)go(v+1,left-1,S|(1<<v));return;}
  let mask=0xfffffff^S,j=-1,q=0;
  for(let i=0;i<5;i++){const w=pop(mask);mask&=mask-1;for(let t=j+1;t<w;t++)q+=C(27-t,4-i);j=w;}a[q]++;
 }
 go(0,k,0);for(let t=M-1;t>=0;t--)a[t]+=a[t+1];
 if(a[0]!==C(28,k))throw Error('lex');
 return a;
}
const p4=compat(4),p5=compat(5);
for(const [kind,bound] of [[0,13309],[1,15471]]){
 let cap=0;for(let x=1;x<=bound;x++)cap=max(cap,x+p4[x]);if((kind?2*cap+bound:3*cap+C(25,3))>=L)throw Error('centered');
 console.log('centered',kind,cap);
}
const curves=[new Map(),new Map(),new Map()];
function curve(kind,cap){
 const m=curves[kind];if(m.has(cap))return m.get(cap);
 const V=new Int32Array(Small+1),U=new Int32Array(Small+1),S=new Int32Array(Small+2),memo=new Map();
 for(let a=1;a<=Small;a++){V[a]=a+min(p4[a],cap);U[a]=max(V[a],U[a-1]);}
 function j(s,d){
   if(s<1||2*s<d)return -1;
   if(d<=2)return kind===2?s+U[s]:2*U[s];
   const q=s*4096+d;if(memo.has(q))return memo.get(q);
   let v=0;
   if(kind===2){for(let x=max(1,d-s);x<=s;x++)v=max(v,s+V[x]);}
   else{S[s+1]=0;for(let x=s;x>=1;x--)S[x]=max(S[x+1],V[x]);for(let x=max(1,d-s);x<=s;x++)v=max(v,V[x]+S[max(d-x,1)]);}
   memo.set(q,v);return v;
 }
 const r=new Int32Array(M+1),start=kind===0?13309:15471;
 for(let a=start+1;a<=M;a++){const b=kind===1?0:p4[a],v=j(min(a,Small,p5[a]),max(0,Q-b));r[a]=max(r[a-1],v>=0?a+b+v:0);}
 m.set(cap,r);return r;
}
const tab=Array.from({length:21},()=>[]);
function parts(sum,l,a,q){if(!sum){if(a.length>=2)tab[q].push(a);return;}for(let v=l;v<=sum;v++)parts(sum-v,v,[...a,v],q);}
for(let i=4;i<=20;i++)parts(i,2,[],i);
function lexle(A,B){for(let i=0;i<min(A.length,B.length);i++)if(A[i]!==B[i])return A[i]<B[i];return A.length<=B.length;}
let graphs=0,tested=0,peak=0;
for(let n=9;n<=21;n++){
 let here=0,npeak=0;
 for(let s=4;s<=25-n;s++)for(const A of tab[s])for(const B of tab[29-n-s]){
  if(!lexle(A,B))continue;const adj=make(n,A,B);if(mu(adj)<12)continue;graphs++;here++;
  let star=0;
  for(let u=0;u<31;u++){const X=Full&~((1<<u)|adj[u]);star=max(star,count(adj,X,5));if(graphs<=2&&u<4)for(let k=3;k<=5;k++)if(count(adj,X,k)!==brute(adj,X,k))throw Error('count');}
  if(star<L)throw Error('star');
  for(let u=0;u<31;u++)for(let v=u+1;v<31;v++)for(let w=v+1;w<31;w++){
   const Z=[u,v,w],out=Full&~((1<<u)|(1<<v)|(1<<w));
   const zz=[!!(adj[v]&(1<<w)),!!(adj[w]&(1<<u)),!!(adj[u]&(1<<v))];
   const isIndependent=!zz.some(Boolean);
   const tp=isIndependent?count(adj,out&~(adj[u]|adj[v]|adj[w]),3):0;
   const caps=Z.map((_,i)=>zz[i]?0:count(adj,out&~(adj[Z[(i+1)%3]]|adj[Z[(i+2)%3]]),4));
   for(let i=0;i<3;i++){const j=(i+1)%3,k=(i+2)%3;
    const mode=isIndependent?0:zz[i]?1:2,cap=Math.ceil(min(p4[1],max(caps[j],caps[k]))/step)*step;
    const D=out&~adj[Z[i]], acap=min(M,count(adj,D,5)-C(pc(D)-9,5));
    const ub=tp+curve(mode,cap)[acap];if(!(ub<=star))throw Error(JSON.stringify({n,A,B,Z,i,ub,star,acap,cap}));tested++;peak=max(peak,ub);npeak=max(npeak,ub);
   }
  }
 }
 console.log(n,here,npeak);
}
console.log({graphs,tested,peak});if(graphs!==469||tested!==6324465||peak!==52476)throw Error('total');