/* PET3D stub: every function of the interface, drawn with simple shapes. The real 3D pets replace the inside; the outside stays. See API.md */
(function(){
'use strict';
const IDS=['golden','shep','husky','rott','bull','dach','dal','corgi','tiger','lion','panther','cheetah','snow','lamb','turtle','owl'];
const FOODS=['kibble','bone','fish','drum','steak','feast','greens'];
const C={golden:['#e3a552','#f3cf8e'],shep:['#9a6638','#2a2224'],husky:['#7f8a98','#f4f6f8'],rott:['#2b2527','#b8733a'],bull:['#f3ebe0','#b98455'],dach:['#8a4524','#5e2c16'],dal:['#fbfbf8','#25222a'],corgi:['#e28f42','#fff6ea'],tiger:['#ee9340','#2b2230'],lion:['#e6b05c','#8a4e24'],panther:['#2c2a36','#494658'],cheetah:['#ecbd6c','#2b2230'],snow:['#d3d8df','#5b606c'],lamb:['#fdf8ec','#4a3b45'],turtle:['#74b45e','#9a6a40'],owl:['#a97a4c','#f2dfc0']};
const H=[0,20,27,36,47,60],K={tiger:1.08,lion:1.1,rott:1.06,dach:.62,corgi:.72,bull:.86,turtle:.8,owl:.95,lamb:.95};
const DUR={run:.5,idle:1.6,eat:.6,bite:.34,call:.6,flex:1.1},LOOP={run:1,idle:1,eat:1};
const ACT={chew:1.5,gulp:.8,happy:1.3,flex:2.4,call:1,sit:2.4,sleep:4,sniff:1.4,no:1,spin:1.1,lick:1.3};
const el=(g,x,y,a,b,c,r)=>{g.fillStyle=c;g.beginPath();g.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),r||0,0,6.2832);g.fill();};
/* a simple pet: feet at 0,0, back at height 1; f: 1 towards us .. -1 away, s: sideways */
function pet(g,id,st,bulk,yaw,p){const c=C[id]||C.golden,k=(st-1)/4,hd=.62-.22*k,ln=(id==='dach'?1.5:id==='corgi'?1.1:.72)+.25*k,m=.12*k+.14*bulk*(.3+k),fx=Math.cos(yaw),fy=Math.sin(yaw),w=Math.abs(fx)*ln+Math.abs(fy)*.42+m,ph=p.ph||0,up=p.flex?.35:0;
  g.save();g.scale(1,1);for(let i=0;i<4;i++){const a=i<2?1:-1,b=i%2?1:-1,x=a*ln*.62*fx-b*.24*fy,y=-(a*ln*.62*fy*-.35)-.0,q=p.run?Math.sin(ph*6.2832+(i===0||i===3?0:3.14)):0;el(g,x+q*.14*fx,-.14-Math.max(0,q)*.12-(a>0?up*1.6:0),.13+m*.25,.2,c[0]);}
  el(g,-ln*.95*fx,-.72+fy*.1,.16,.1,c[1],p.wag||0);el(g,0,-.62-up*.4,w*.86,.40+m*.6,c[0]);if(st>2)el(g,ln*.45*fx,-.62-up,.30+m,.32+m,c[1]);
  const hx=ln*.85*fx,hy=-1.02-up*1.2+fy*.22-(p.nod||0);for(const s of[-1,1])el(g,hx+s*hd*.62*Math.max(.35,Math.abs(fy)),hy-hd*.62,hd*.24,hd*.34,c[1]);el(g,hx,hy,hd*.86,hd*.78,c[0]);
  if(fy>-.35){const ex=hx+fx*hd*.35;for(const s of[-1,1]){el(g,ex+s*hd*.34,hy-hd*.02,hd*.15,p.shut?hd*.03:hd*.18,'#1c1628');if(!p.shut)el(g,ex+s*hd*.34-hd*.05,hy-hd*.09,hd*.05,hd*.06,'#fff');}el(g,ex+fx*hd*.25,hy+hd*.28,hd*.12,hd*.08,'#1c1628');if(p.mouth)el(g,ex+fx*hd*.2,hy+hd*.50,hd*.16,hd*.2*p.mouth,'#d8546a');}
  if(st===5)el(g,hx*.8,hy+hd*.86,.34+m,.07,'#ffcf3a');g.restore();}
const doc=typeof document!=='undefined'?document:null;let okk=null;
const P={IDS,FOODS,stub:true,
  get ok(){if(okk===null){try{const c=doc.createElement('canvas');const g=c.getContext('webgl2');okk=!!g;const x=g&&g.getExtension('WEBGL_lose_context');if(x)x.loseContext();}catch(e){okk=false;}}return okk;},
  thumb(id,st){const i=Math.max(0,IDS.indexOf(id));return {src:'assets/pets/thumbs.webp',x:(st-1)*192,y:i*192,w:192,h:192};},
  food(f,s){const i=Math.max(0,FOODS.indexOf(f));return {src:'assets/pets/food.webp',x:(s|0)*128,y:i*128,w:128,h:128};},
  height(id,st){return Math.round(H[st]*(K[id]||1));},
  view(cv,o){const g=cv.getContext('2d');let W=o.w,Hh=o.h,D=o.dpr||1,id='golden',st=1,bulk=0,tb=0,ph=0,run=1,raf=0,last=0,mo=0,lk=null,act=null,stk=0,ev=null,dead=0;
    const size=(w,h,d)=>{W=w;Hh=h;D=d||D;cv.width=Math.round(W*D);cv.height=Math.round(Hh*D);cv.style.width=W+'px';cv.style.height=Hh+'px';};size(W,Hh,D);
    const S=()=>Math.min(W,Hh)*(.24+.035*st),end=()=>{if(act){const r=act.r;act=null;r();}};
    const draw=t=>{raf=0;if(dead||!run||doc.hidden)return;const dt=Math.min(.05,(t-last)/1000||0);last=t;ph+=dt;bulk+=(tb-bulk)*Math.min(1,dt*4);stk=Math.max(0,stk-dt*1.4);if(act){act.t+=dt;if(act.t>act.d)end();}
      let gl=0,z=1;if(ev){ev.t+=dt;gl=Math.min(1,ev.t/.6);z=1+.12*Math.sin(ev.t*8);if(ev.t>2.1&&!ev.f){ev.f=1;st=ev.s;if(ev.o&&ev.o.flash)ev.o.flash();}if(ev.t>2.1)gl=Math.max(0,1-(ev.t-2.1)/.5);if(ev.t>3.5){const r=ev.r;ev=null;gl=0;z=1;r();}}
      const n=act?act.n:'',s=S()*z;g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,Hh);el(g,W/2,Hh*.86,s*1.1,s*.16,'rgba(20,26,50,.22)');g.save();g.translate(W/2,Hh*.86-(n==='happy'?Math.abs(Math.sin(act.t*8))*s*.3:0));g.scale(s,s);
      const lx=lk?Math.max(-.5,Math.min(.5,(lk[0]-W/2)/W)):0;pet(g,id,st,bulk,1.15-lx+(n==='spin'?act.t*6:0)+(n==='no'?Math.sin(act.t*18)*.3:0),{nod:Math.sin(ph*2)*.02-(n==='chew'?Math.sin(act.t*14)*.03:0),wag:Math.sin(ph*(stk>0||n==='happy'?16:5))*.5,shut:n==='sleep'||stk>.1||(ph%3.4)<.12,mouth:Math.max(mo,n==='chew'?Math.abs(Math.sin(act.t*9)):n==='call'?1:0),flex:n==='flex'});g.restore();
      if(gl>0){g.globalCompositeOperation='source-atop';g.fillStyle='rgba(255,240,190,'+gl+')';g.fillRect(0,0,W,Hh);g.globalCompositeOperation='source-over';}raf=requestAnimationFrame(draw);};
    const kick=()=>{if(!raf&&!dead&&run){last=performance.now();raf=requestAnimationFrame(draw);}};doc.addEventListener('visibilitychange',kick);kick();
    return {show(i,s,b){const same=i===id&&s===st;id=i;st=s;tb=b||0;if(!same)bulk=tb;kick();},look(x,y){lk=x===null||x===undefined?null:[x,y];},mouth(){const s=S();return {x:W/2+s*.3,y:Hh*.86-s*.95,r:s*.3};},open(k){mo=k;},
      act(n){end();return new Promise(r=>{act={n,t:0,d:ACT[n]||1,r};});},tap(x,y){const s=S(),X=(x-W/2)/s,Y=(y-Hh*.86)/s;if(Y<-.75&&Y>-1.7&&X>-.45&&X<.95)return 'head';if(Math.abs(X)<1&&Y<-.6&&Y>-1.05)return 'back';if(Math.abs(X)<.9&&Y<-.15&&Y>-.62)return 'belly';if(X<-.6&&X>-1.5&&Y<-.4&&Y>-1.2)return 'tail';return null;},
      stroke(p,k){stk=Math.max(stk,.3+.5*(k===undefined?1:k));},evolve(s,oo){end();return new Promise(r=>{ev={s,t:0,o:oo,r};});},size(w,h,d){size(w,h,d);kick();},pause(b){run=!b;if(run)kick();},stop(){dead=1;end();if(ev){const r=ev.r;ev=null;r();}doc.removeEventListener('visibilitychange',kick);if(raf)cancelAnimationFrame(raf);}};},
  bake(id,st,o){const b=o&&o.bulk||0;const A={id,stage:st,top:1.62,wide:id==='dach'?3.2:2.2,dur:a=>DUR[a]||1,
      draw(g,x,y,h,yaw,an,t,q){q=q||{};const L=DUR[an]||1,u=LOOP[an]?(t/L)%1:Math.min(1,t/L);g.save();g.translate(x,y-(q.lift||0));if(q.r)g.rotate(q.r);g.scale(h*(q.sx||1),h*(q.sy||1));if(q.alpha!==undefined)g.globalAlpha*=q.alpha;if(q.flash)g.filter='brightness(2.4)';pet(g,id,st,b,yaw,{run:an==='run',ph:u,mouth:an==='bite'||an==='call'?Math.sin(u*3.14):an==='eat'?Math.abs(Math.sin(u*6.28)):0,flex:an==='flex',nod:an==='idle'?Math.sin(u*6.28)*.02:0});g.restore();},free(){}};return new Promise(r=>setTimeout(()=>r(A),60));}};
(typeof window!=='undefined'?window:globalThis).PET3D=P;
})();
