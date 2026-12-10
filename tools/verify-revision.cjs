// Standalone, bounded exact checks for manuscript revision; no dependencies.
"use strict";
const fs=require("node:fs"), zlib=require("node:zlib"), path=require("node:path"), crypto=require("node:crypto");
const {strict: assert}=require("node:assert");
const base=path.join(__dirname,"..","evidence","prior");
const read=f=>fs.readFileSync(path.join(base,f));
assert.equal(crypto.createHash("sha256").update(read("TWO-BRANCH-TREES-FULL-THEOREM.md")).digest("hex"),
"b9788e284e2e12279e35febec7b6376058497459f13410b3330e5ffc01bbd204");
const C=(n,k)=>{if(k<0||n<k)return 0n;k=Math.min(k,n-k);let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;};
const floor=Math.floor;
function domain(m,n) {
 const top=floor((m+floor((n+2)/3))/2);
 return [n<9||top>n+2?10000:Math.max(7,floor((2*m+2)/3)+1,floor(2*(2*m+n)/13)+1),Math.min(top,7*m-1)];
}
let sh=0, rk=0, scanner=0, scanr=0, scans=0, scr=0, term=0;
for(const [lo,hi] of [[4,25],[26,31],[32,36],[37,41],[42,46],[47,50],[51,54],[55,57],[58,60]]){
 const split=read('.pure-corridors-m'+lo+'-'+hi+'.log').toString().trim().split(/\r?\n/);
 assert.equal(split.length,hi-lo+2);
 for(let m=lo;m<=hi;m++){
  let sh0=0,rk0=0;
  for(let n=9;n<46*m;n++){
   const [l,h]=domain(m,n);
   if(l>h) continue;
   assert(n>=13 && 2*n<87*m);
   sh0+=floor(m/2)-1;rk0+=(h-l+1)*(floor(m/2)-1);
  }
  const row=split[m-lo].trim().split(/\s+/);
  assert.equal(+row[0],m);
  assert.equal(+row[5]+ +row[6],rk0);
  assert(+row[2]+ +row[3]>=sh0);
  sh+=sh0;rk+=rk0;scanner+=+row[2];scans+=+row[3];scanr+=+row[5];scr+=+row[6];term+=+row[8];
 }
}
const corners=new Set(), covered=new Set();
for(const row of read("PURE-TWO-BUNDLE-INTERVALS.txt").toString().trim().split(/\r?\n/)){
 const [m,a,n,l,h]=row.trim().split(/\s+/).map(Number);
 const [p,q]=domain(m,n);
 assert(2<=a&&a<=m-a&&p<=l&&l<=h&&h<=q);
 for(let r=l;r<=h;r++){const key=[m,a,n,r].join();assert(!corners.has(key));corners.add(key);}
}
let bundle=0,plain=0;
for(const row of zlib.gunzipSync(read("PURE-TWO-BUNDLE-WITNESSES.jsonl.gz")).toString().trim().split(/\r?\n/)){
 const [mode,a,b,n,l,h]=JSON.parse(row);
 if(mode==="old")plain++;else {assert.equal(mode,"bundle");bundle++;}
 for(let r=l;r<=h;r++){const key=[a+b,a,n,r].join();assert(corners.has(key)&&!covered.has(key));covered.add(key);}
}
assert.equal(covered.size,corners.size);
assert.deepEqual([sh,rk,scanner,scanr,scans,scr,term,bundle,plain,covered.size],
[1461264,29609602,1460296,29604442,1884,5160,42,1882,4,5160]);
console.log("domain / existing-log agreement / witness index:",{sh,rk,scanner,scanr,scans,scr,term,bundle,plain});
console.log("Scope: interval arithmetic and rank partition only, not a replay of scanner decisions or of Hall weights.");

const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]], lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
let peak=[0n,1n], peakAt, tuples=0;
for(let A=38;A<=69;A++){
 function x(d,s){
  if(d<=5+3*s)return [0n,1n];
  let h=floor((A-5-d)/4)+1;
  assert(h>=4);
  return [BigInt(d-5-3*s)*BigInt(h+1+s)*BigInt(A)**BigInt(d),BigInt(h+1)*BigInt(A+h)**BigInt(d)];
 }
 const mx=(limit,s)=>{let r=[0n,1n]; for(let d=0;d<=limit;d++){const v=x(d,s);if(lt(r,v))r=v;}return r;};
 for(let a=2;a<=23;a++)for(let b=2;a+b<=Math.min(23,floor(A/2));b++){
  const q=add(add(mx(a,1),mx(b,1)),mx(a+b,2));
  if(lt(peak,q)){peak=q;peakAt=[A,a,b];}
  assert(lt(q,[5n,1n]));tuples++;
 }
}
const up6=(p,q)=>(p*1000000n+q-1n)/q;
console.log("High-rank D=5 corner rational checks:",tuples,"max upwards at 10^-6:",up6(...peak).toString(),"shape",peakAt);

function tree(a,b,n){
 const u=n,v=n+1,g=Array.from({length:n+2+2*(a+b)},()=>[]);
 const edge=(x,y)=>{g[x].push(y);g[y].push(x);};
 let prev=u;for(let i=0;i<n;i++){edge(prev,i);prev=i;}edge(prev,v);
 const leaves=[];
 let idx=n+2;
 for(const [hub,count] of [[u,a],[v,b]]){
  leaves.push(idx+1);
  for(let j=0;j<count;j++){edge(hub,idx);edge(idx,idx+1);idx+=2;}
 }
 return {g,u,v,leaves};
}
const K=7;
const one=()=>[1n,...Array(K).fill(0n)];
function mul(p,q){const z=Array(K+1).fill(0n);for(let i=0;i<=K;i++)for(let j=0;i+j<=K;j++)z[i+j]+=p[i]*q[j];return z;}
const sum=(a,b)=>a.map((x,i)=>x+b[i]);
function forest(g,ban){
 const seen=new Set();let all=one();
 function go(u,p){
  seen.add(u);let a=one(),b=[0n,1n,...Array(K-1).fill(0n)];
  for(const v of g[u])if(v!==p&&!ban.has(v)){
   assert(!seen.has(v));const [c,d]=go(v,u);a=mul(a,sum(c,d));b=mul(b,c);
  }
  return [a,b];
 }
 for(let i=0;i<g.length;i++)if(!ban.has(i)&&!seen.has(i))all=mul(all,sum(...go(i,-1)));
 return all;
}
function exact(g,take,omit,r) {
 if(r<take.length||new Set(take).size<take.length)return 0n;
 const s=new Set(take), ban=new Set(omit);
 for(const p of take){if(ban.has(p)||g[p].some(q=>s.has(q)))return 0n;}
 for(const p of take){ban.add(p);for(const q of g[p])ban.add(q);}
 return forest(g,ban)[r-take.length];
}
let a0=tree(2,2,0);
assert.equal(exact(a0.g,[],a0.leaves,2),21n);
assert.equal(mul([1n,4n,3n,0n,0n,0n,0n,0n],[1n,4n,3n,0n,0n,0n,0n,0n])[2],22n);
assert.equal(C(25,5),53130n);assert.equal(C(26,5),65780n);
console.log("Adjacent hub rank-2 negative control: 21 actual, 22 uncorrected; rank-6 binomial transcription fixed.");

const n=19,r=7,{g,u,v,leaves}=tree(2,5,n);
let M=0n;for(let z=0;z<g.length;z++){const d=exact(g,[z],[],r);if(d>M)M=d;}
function vm(needEta,needTheta){
 let z=0n;
 for(let l=0;l<=1;l++)for(let t=0;t<=1;t++){
  const chosen=[],absent=[];
  (l?chosen:absent).push(0);(t?chosen:absent).push(n-1);
  if(needEta)chosen.push(l?2:1);if(needTheta)chosen.push(t?n-3:n-2);
  z+=exact(g,chosen,absent,r);
 }
 return z;
}
const V=vm(true,false),J=vm(true,true),E=V-M;
assert.deepEqual([M,V,J,E],[394984n,397018n,83318n,2034n]);
let min=null,comps=0;
for(let y=3;y<=n-4;y++){
 const W=Array.from({length:128},(_,b)=>{
  const lab=[leaves[0],leaves[1],0,n-1,b&4?2:1,b&8?n-3:n-2,y];
  return exact(g,lab.filter((_,i)=>b&(1<<i)),lab.filter((_,i)=>!(b&(1<<i))),r);
 });
 for(let b=1;b<128;b++)for(let j=0;j<7;j++)if(!(b&(1<<j))){
  const d=W[b]-W[b|(1<<j)];assert(d>=0n);comps++;
  if(b===16||b===32){assert(d>=E);if(min===null||d<min)min=d;}
 }
}
assert.equal(min,56160n);
console.log("Critical physical case:",{M:String(M), V:String(V), J:String(J), E:String(E), minDebit:String(min), monotonicityComparisons:comps, survivingPoints:n-6});

const airr=tree(5,5,1);
const centre=exact(airr.g,[0],[],5);
let allMax=0n,leafMax=0n;
for(let i=0;i<airr.g.length;i++){
 const w=exact(airr.g,[i],[],5); if(w>allMax)allMax=w;
 if(airr.g[i].length===1 && w>leafMax)leafMax=w;
}
assert.deepEqual([centre,leafMax,allMax],[3360n,3270n,3360n]);
console.log("Recent literature control T(5,5), one bridge point, legal rank 5:",
{mu:11, centre:String(centre), leafMax:String(leafMax), actualMax:String(allMax)});
