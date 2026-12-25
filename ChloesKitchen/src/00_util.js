"use strict";
/* ============================================================================
   CHLOE'S KITCHEN 3
   00 utils · 10 save · 20 data · 22 recipes · 30-31 art · 40-41 sound ·
   50 ui · 60 screens · 62 pantry · 70 stage · 80 cooking · 90-93 steps ·
   95 self-test · 99 boot            python3 ChloesKitchen/build.py joins them
============================================================================ */
const VERSION='3.0';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const TAU=Math.PI*2,PI=Math.PI;
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;
const rnd=(a,b)=>a+Math.random()*(b-a),ri=(a,b)=>Math.floor(rnd(a,b+1)),pick=a=>a[Math.floor(Math.random()*a.length)];
const eo=t=>1-Math.pow(1-t,3),eio=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const eback=t=>{const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2);};
const fmt=n=>Math.round(n).toLocaleString('en-US'),avg=a=>a.length?a.reduce((x,y)=>x+y,0)/a.length:0;
const adiff=(a,b)=>{let d=a-b;while(d>PI)d-=TAU;while(d<-PI)d+=TAU;return d;};
const dist=(ax,ay,bx,by)=>Math.hypot(ax-bx,ay-by);
/* today; ?day=2026-12-24 in the address lets a test choose the date */
const DAYQ=(()=>{try{const q=new URLSearchParams(location.search).get('day');if(!q)return null;const d=new Date(q+'T12:00:00');return isNaN(d)?null:d;}catch(e){return null;}})();
const today=()=>DAYQ?new Date(DAYQ):new Date();
let dayKeyOver=null;
const dayKey=()=>{if(dayKeyOver)return dayKeyOver;const d=today();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate();};
const hash=s=>{let h=0;for(let i=0;i<s.length;i++)h=(h*31+s.charCodeAt(i))|0;return Math.abs(h);};
/* small seeded generator, so a day's pantry and a dish's variations are repeatable */
const rng=seed=>{let a=(typeof seed==='string'?hash(seed):seed)|0;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};};
const shuf=(a,r)=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor((r||Math.random)()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;};
const vib=m=>{try{navigator.vibrate&&navigator.vibrate(m);}catch(e){}};
const on=(e,v,f,o)=>{if(e)e.addEventListener(v,f,o||{passive:false});};
const del=(r,s,v,f)=>{on(r,v,e=>{const t=e.target.closest(s);if(t&&r.contains(t))f(e,t);});};
const hx=n=>{const p=parseInt(n.slice(1),16);return[p>>16,(p>>8)&255,p&255];};
const mixc=(a,b,t)=>{const A=hx(a),B=hx(b);return`rgb(${Math.round(lerp(A[0],B[0],t))},${Math.round(lerp(A[1],B[1],t))},${Math.round(lerp(A[2],B[2],t))})`;};
const rgba=(h,a)=>{const c=hx(h);return`rgba(${c[0]},${c[1]},${c[2]},${a})`;};
const esc=s=>String(s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));
let tweens=[];
function tw(el,to,ms,f){if(!el)return;const t0=performance.now(),h={s:false};tweens.push(h);
  const step=t=>{if(h.s||!el.isConnected)return;const k=clamp((t-t0)/ms,0,1);el.textContent=f(to*eo(k));if(k<1)requestAnimationFrame(step);};requestAnimationFrame(step);}
function killTw(){tweens.forEach(h=>h.s=true);tweens=[];}
