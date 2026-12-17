'use strict';
const max=Math.max, min=Math.min, f=Math.floor;
const P=[[1n],[1n,1n],[1n,2n],[1n,3n,1n],[1n,4n,3n]];
function mul(a,b){const out=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)out[i+j]+=a[i]*b[j];return out;}
const states=new Map(), types=new Map();
for(let s=2;s<=58;s++){const row=[];for(let v=0;v<=s;v++)row.push([s-v,v]);types.set(s,row);}
function build(tw,fo,e,l){
 const M=fo?4:2;
 let a=P[M-1-l], b=e?[]:[0n,...P[max(0,M-2-l)]];
 for(let i=0;i<tw-(M===2);i++){a=mul(a,P[2]);if(!e)b=mul(b,P[1]);}
 for(let i=0;i<fo-(M===4);i++){a=mul(a,P[4]);if(!e)b=mul(b,P[3]);}
 const p=Array.from({length:max(a.length,b.length)},(_,i)=>(a[i]??0n)+(b[i]??0n));
 for(let j=0;j<p.length;j++)if(p[j]<=0n || j>0&&j+1<p.length&&p[j]*p[j]<p[j-1]*p[j+1])throw Error('side not positive/logconcave');
 return p;
}
function sides(a,v){const k=64*a+v;if(!states.has(k)){const p=[];for(let e=0;e<2;e++)for(let l=0;l<2;l++)p.push(build(a-v,v,e,l));states.set(k,p);}return states.get(k);}
function dco(a,b,k){let r=0n;for(let i=max(0,k-b.length);i<=min(a.length-1,k);i++){const j=k-i;r+=a[i]*((b[j]??0n)-(b[j-1]??0n));}return r;}
let total=0,border=0;
for(let m=4;m<=60;m++)for(let a=2;a<=f(m/2);a++){
 const b=m-a;
 for(const [,v] of types.get(a))for(const [,w] of types.get(b)){
   if(!v&&!w||a===b&&v>w)continue;
   const R=f((4*m+3*(v+w)+5-(v+w===1?1:0))/6);
   const p=sides(a,v),q=sides(b,w);
   for(let i=0;i<4;i++)for(let j=0;j<4;j++){
     const k=R-max(1,(i>>1)+(i&1)+(j>>1)+(j&1));
     if(k-1>=p[i].length+q[j].length-1||dco(p[i],q[j],k)<0n)throw Error([m,a,b,v,w,i,j,k].join(','));
     total++;if(v+w===1)border++;
   }
 }
}
console.log({sidePolynomials:states.size*4,total,vEqualsOne:border});