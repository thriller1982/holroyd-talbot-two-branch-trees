'use strict';
const fs = require('node:fs');
const U = 1000000, f = Math.floor, max = Math.max, min = Math.min;
function div(a,b) { if (!Number.isSafeInteger(a) || a < 0 || !Number.isSafeInteger(b) || b <= 0) throw Error('integer range '+a+'/'+b); return f(a/b); }
function fixed(a,b,d,high){
  const z=a*b+(high?d-1:0);
  if(Number.isSafeInteger(z))return div(z,d);
  const D=BigInt(d), q=Number((BigInt(a)*BigInt(b)+(high?D-1n:0n))/D);
  if(!Number.isSafeInteger(q))throw Error('scaled result out of range');
  return q;
}
const up=(a,b)=>fixed(a,U,b,true), down=(a,b)=>fixed(a,U,b,false);
const mulhi=(a,b)=>fixed(a,b,U,true), mullo=(a,b)=>fixed(a,b,U,false), lam=n=>n-f(n/3);
function pwr(a,j){let z=U;for(let i=0;i<j;i++)z=mulhi(z,a);return z;}
function bound(m,v,n,L,H) {
 const N=n+2*m+2*v, arms=2*m+v, Lm=arms+lam(n), g=[];
 for(let i=0;i<=4;i++){const d=H-2-i;g[i]=down(max(arms-3+lam(n-6)-2*d,N-10-3*d),d+1);}
 const a0=mullo(g[0],g[1]),a2=mullo(g[2],g[3]);
 const d=mullo(g[1],a2)+4*a2+3*g[3], ff=mullo(a0,a2)+7*mullo(g[1],a2)+16*a2+13*g[3]+3*U;
 const top=U+up(U,g[4]), EV=up(top,ff), ED=up(top,d);
 let y=U+down(1,5*H);
 const twice=max(2*arms+n-4*H-5,2*(arms+n-4*H+3)), spare=L<10?4:3;
 if(twice>2*spare)y=max(y,down(twice-2*spare,2*H));
 for(const b of [min(down(max(0,N-4*H+3),H),down(max(0,N-4*H+5-(m-2)),H-1),down(max(0,N-4*H+7-m),H-2))])y=max(y,b);
 const c=up(y,y-U), cap1=up(H-1,Lm-3-2*(H-2)),cap2=mulhi(cap1,up(H-2,Lm-3-2*(H-3)));
 function mix(degree,cut) {
   const an=[],ln=[];
   for(let s=0;s<3;s++){const k=H-1-s;an[s]=k*pwr(U-down(k-1,N),degree);ln[s]=max(Lm-s-cut-2*(k-1),N-s-cut-3*(k-1));}
   const prob=(s,b)=>up(an[s],an[s]+max(0,ln[s]-b)*U);
   const p0=prob(0,0),wt=[],pr=[],q=U-down(L-2,N);
   let w=mulhi(cap1,mulhi(q,q));
   for(let b=2;b<=m-2;b++){wt.push(w);pr.push(prob(1,b));w=mulhi(w,q);}
   const w2=mulhi(cap2,pwr(U-down(L-3,N),m)),p2=prob(2,m);
   let l=p0,h=U;
   while(h-l>5){const z=f((h+l)/2);let acc=0;
     for(let j=0;j<=f((wt.length-1)/2);j++){const k=wt.length-1-j;acc=max(acc,mulhi(wt[j],max(0,pr[j]-z))+mulhi(wt[k],max(0,pr[k]-z)));}
     if(acc+mulhi(w2,max(0,p2-z))<=z-p0) h=z;else l=z;
   }
   return h;
 }
 const pair=n===9?0:2*mix(1,3)+mix(3,4)+mulhi(4*c+U,EV);
 const dcut=n===9?8:6,Z=arms+lam(n-2)-dcut-2*(H-2),q=Z>0?up(H-1,Z):U;
 const term=q<U?down(U-q,pwr(U+q,dcut)):0;
 return pair<U&&mulhi(c+U,ED)<U&&EV<term;
}
const failed=[]; let ok=0, splits=0, tested=0, ranks=0;
for(let m=4;m<=60;m++)for(let v=1;v<=m;v++){
 const R=f((4*m+3*v+5-(v===1?1:0))/6);
 for(let n=9;n<max(120,21*m+138-48*v);n++){
   const N=n+2*m+2*v,H=min(f((m+2+f(n/3))/2),5*m-1,n+2,f((m+v+1-f((v+1)/2)+f((n+1)/3))/2));
   const L=max(7,R+1,f(N/12)+1);
   for(const [a,b] of [[L,min(H,9)],[max(L,10,f(4*N/23)+1),H]]) {
     if(a>b)continue;
     ranks+=b-a+1;tested++;
     let pass=bound(m,v,n,a,b);
     if(!pass&&b-a>=4){const h=f((a+b)/2);pass=bound(m,v,n,a,h)&&bound(m,v,n,h+1,b);splits++;}
     if(pass) ok++; else failed.push([m,v,n,a,b].join(' '));
   }
 }
}
console.log({ok, failed:failed.length, tested, ranks, splits, first:failed.slice(0,8)});
fs.writeFileSync(process.argv[2],failed.join('\n')+'\n',{flag:'wx'});