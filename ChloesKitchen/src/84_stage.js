/* ---------- the stage: a dressed worktop round every step ----------
   Painted BEFORE the step draws its own things, so nothing here can ever hide a target:
   a tiled wall with a window and a shelf, soft window light, a cloth, the spills that stay,
   and the ingredients still to come, each waiting in its own little dish. */
const DRESS={cache:null,key:'',mess:[],dish:null,
  /* which pictures stand for what a step uses */
  ING:{egg:'egg',flour:'flour',milk:'milk',butter:'butter.pat',sugar:'sugar',berry:'strawberry',strawberry:'strawberry',blue:'blueberry',blueberry:'blueberry',cherry:'cherry',banana:'banana',tomato:'tomato',onion:'onion',carrot:'carrot',cheese:'cheese',
    lettuce:'lettuce',greens:'lettuce',lemon:'lemon',apple:'apple',orange:'orange',mushroom:'mushroom',pepper:'pepper',cuke:'cuke',potato:'potato',avocado:'avocado',chocolate:'chocolate',chip:'chips',cream:'cream',syrup:'syrup',honey:'honey',
    cinnamon:'cinnamon',salt:'salt',seed:'seeds',jam:'jam',beef:'mince',mince:'mince',chicken:'chicken',bread:'bread',bun:'bun',rice:'rice',pasta:'pasta',tortilla:'tortilla',oats:'oats',raisin:'raisins',butter2:'butter.pat',cocoa:'cocoa',chili:'pepperpot'},
  of(c){const L=[],I=this.ING,add=k=>{const n=I[k];if(n&&ART.known(n)&&!L.includes(n))L.push(n);};
    if(c.m==='crack')add('egg');if(c.f&&c.m!=='bake'&&c.m!=='toss'&&c.m!=='fry')add(c.f);if(c.parts)c.parts.forEach(add);if(c.q&&c.m==='pour')add(c.q);
    if(c.ev)c.ev.forEach(e=>{if(e[1])add(e[1]);});if(c.s&&c.m!=='cut')add(c.s);if(c.bits)c.bits.forEach(b=>add(b[0]));
    if(c.order)c.order.forEach(add);if(c.items)c.items.forEach(add);if(c.m==='roll'||c.m==='knead')add('flour');if(c.m==='pipe')add(c.k);return L;},
  /* every ingredient of the dish with the last step that needs it */
  list(s){const out=[];s.plan.forEach((c,i)=>{for(const n of this.of(c)){let e=out.find(q=>q.n===n);if(!e)out.push(e={n,first:i,last:i});e.last=i;}});
    if(s.o.only){const r=s.r;for(const k of r.need){const n=this.ING[k];if(n&&ART.known(n)&&!out.find(q=>q.n===n))out.push({n,first:1,last:1});}}return out;},
  spill(x,y,cols,kind,n){const s=LY.s;for(let i=0;i<n;i++){const a=Math.random()*TAU,d=(50+Math.random()*130)*s;this.mess.push({x:x+Math.cos(a)*d,y:y+Math.abs(Math.sin(a))*d*.8,r:(2.2+Math.random()*(kind==='drop'?6:3))*s,
        c:Array.isArray(cols)?cols[i%cols.length]:cols,k:kind,a:Math.random()*TAU});}while(this.mess.length>46)this.mess.shift();},
  /* ---- the still part, painted once ---- */
  paint(w,h,kind,land,hudB,warm,opt){const d=LY.dpr,v=this.cache||document.createElement('canvas');v.width=Math.round(w*d);v.height=Math.round(h*d);const c=v.getContext('2d',{alpha:false});c.setTransform(d,0,0,d,0,0);SCENE(c,kind,w,h,opt);
    const z=LY.s,front=/pour|table|oven/.test(kind);
    if(!front){const yw=land?hudB+38*z:clamp(h*.262,170,300*z);this.yw=yw;
      const g=c.createLinearGradient(0,0,0,yw);g.addColorStop(0,'#ffe3cf');g.addColorStop(1,'#fff2e2');c.fillStyle=g;c.fillRect(0,0,w,yw);
      const tw=46*z,th=26*z;for(let r=0,y=yw-th;y>-th;r++,y-=th)for(let x=-(r%2)*tw/2;x<w;x+=tw){c.fillStyle=(r*5+Math.round(x/tw))%4?'rgba(255,255,255,.62)':'rgba(255,214,196,.55)';rr(c,x+1.5,y+1.5,tw-3,th-3,5*z);c.fill();c.fillStyle='rgba(255,255,255,.8)';rr(c,x+4,y+3.5,tw-12,2.4*z,1.2*z);c.fill();}
      /* the window */
      const ww=(land?104:128)*z,wh=(land?52:104)*z,wx=land?w*.14:16*z,wy=yw-wh-(land?4:14)*z;
      c.fillStyle='#fffaf3';rr(c,wx-7*z,wy-7*z,ww+14*z,wh+14*z,14*z);c.fill();c.save();rr(c,wx,wy,ww,wh,9*z);c.clip();
      const sk=c.createLinearGradient(0,wy,0,wy+wh);sk.addColorStop(0,'#9fd6ff');sk.addColorStop(1,'#fff0cf');c.fillStyle=sk;c.fillRect(wx,wy,ww,wh);
      c.drawImage(glowSprite('#ffd86a',64),wx+ww*.5,wy-wh*.25,ww*.62,ww*.62);
      for(const[px,py,r,col]of[[.12,1.02,.3,'#8fce7c'],[.5,1.1,.36,'#a6da88'],[.9,1,.3,'#7cc272']]){c.fillStyle=col;el(c,wx+ww*px,wy+wh*py,ww*r,wh*r*1.2);c.fill();}
      c.fillStyle='rgba(255,255,255,.9)';for(const[px,py]of[[.2,.22],[.28,.19],[.35,.23]]){el(c,wx+ww*px,wy+wh*py,ww*.085,wh*.065);c.fill();}c.restore();
      c.strokeStyle='#fffaf3';c.lineWidth=5*z;c.beginPath();c.moveTo(wx+ww/2,wy);c.lineTo(wx+ww/2,wy+wh);c.moveTo(wx,wy+wh*.52);c.lineTo(wx+ww,wy+wh*.52);c.stroke();
      for(const dir of[0,1]){const x=dir?wx+ww+9*z:wx-9*z,m=dir?-1:1;c.fillStyle=c.createLinearGradient(x,0,x+m*26*z,0);c.fillStyle.addColorStop(0,'#ff8fab');c.fillStyle.addColorStop(1,'#ffc2d2');
        c.beginPath();c.moveTo(x,wy-10*z);c.lineTo(x+m*30*z,wy-10*z);c.quadraticCurveTo(x+m*22*z,wy+wh*.45,x+m*5*z,wy+wh*.62);c.quadraticCurveTo(x+m*16*z,wy+wh*.82,x+m*14*z,wy+wh+4*z);c.lineTo(x,wy+wh+4*z);c.closePath();c.fill();}
      /* a shelf with jars, and things standing on the worktop */
      const sx=land?w*.66:w*.47,sw=land?w*.22:w-sx-12*z,sy=yw-(land?20:66)*z,pics=['honey','jam','sugar','oats','pepperpot','oil'].filter(n=>ART.known(n)),k=hash(kind)%3;
      if(!land){c.fillStyle='rgba(120,60,30,.16)';rr(c,sx+4*z,sy+7*z,sw,10*z,5*z);c.fill();
        for(let i=0;i<3&&pics.length;i++){const n=pics[(i+k)%pics.length],ph=(46-i%2*6)*z,r=ART.size(n).r;ART.draw(c,n,sx+sw*(.18+i*.32),sy+1,ph/(r||1),{ay:1});}
        const wg=c.createLinearGradient(0,sy,0,sy+10*z);wg.addColorStop(0,'#f2bd7c');wg.addColorStop(1,'#b9773a');c.fillStyle=wg;rr(c,sx,sy,sw,9*z,4*z);c.fill();}
      const stand=(n,x,hh)=>{if(!ART.known(n))return;const r=ART.size(n).r||1;ART.draw(c,n,x,yw+3*z,hh*z/r,{ay:1,shadow:true});};
      if(land){stand('flour',w*.3,42);stand('milk',w*.355,44);stand('jug',w*.72,40);stand('mug',w*.8,30);}
      else{stand('flour',w-48*z,54);stand('jug',w*.5,48);stand('honey',w*.64,40);}
      /* the back edge of the worktop and its shadow */
      c.fillStyle='#fffdf8';c.fillRect(0,yw,w,5*z);c.fillStyle='#e7c39a';c.fillRect(0,yw+5*z,w,3*z);
      const sh=c.createLinearGradient(0,yw+8*z,0,yw+40*z);sh.addColorStop(0,'rgba(120,60,20,.24)');sh.addColorStop(1,'rgba(120,60,20,0)');c.fillStyle=sh;c.fillRect(0,yw+8*z,w,32*z);
      /* a folded cloth at the near corner */
      c.save();c.translate(w+4*z,land?h*.5:h*.73);c.rotate(-.16);const cw=(land?78:92)*z,ch=(land?104:120)*z;
      c.fillStyle='rgba(110,50,20,.18)';rr(c,-cw*.66+5*z,-ch/2+8*z,cw,ch,14*z);c.fill();c.fillStyle='#fff6ee';rr(c,-cw*.66,-ch/2,cw,ch,14*z);c.fill();c.save();rr(c,-cw*.66,-ch/2,cw,ch,14*z);c.clip();
      c.fillStyle='rgba(255,111,142,.5)';for(let i=0;i<5;i++)c.fillRect(-cw*.66+i*cw*.22,-ch/2,cw*.09,ch);for(let i=0;i<6;i++)c.fillRect(-cw*.66,-ch/2+i*ch*.19,cw,ch*.075);c.restore();
      c.strokeStyle='rgba(255,255,255,.9)';c.lineWidth=2*z;c.setLineDash([5*z,4*z]);rr(c,-cw*.66+6*z,-ch/2+6*z,cw-12*z,ch-12*z,10*z);c.stroke();c.setLineDash([]);c.restore();}
    else this.yw=0;
    /* window light from the upper left and a warm edge; a good streak warms the whole kitchen. All painted once. */
    const lb=c.createRadialGradient(0,this.yw,0,0,this.yw,w*1.05);lb.addColorStop(0,'rgba(255,238,180,.2)');lb.addColorStop(1,'rgba(255,238,180,0)');c.fillStyle=lb;c.fillRect(0,this.yw,w,h-this.yw);
    const vg=c.createRadialGradient(w*.45,h*.48,Math.min(w,h)*.56,w*.5,h*.5,Math.max(w,h)*.7);vg.addColorStop(0,'rgba(150,66,20,0)');vg.addColorStop(1,'rgba(150,66,20,.2)');c.fillStyle=vg;c.fillRect(0,0,w,h);
    if(warm){const q=c.createRadialGradient(w*.4,h*.2,0,w*.4,h*.2,Math.max(w,h)*.8);q.addColorStop(0,'rgba(255,178,62,'+(.09*warm)+')');q.addColorStop(1,'rgba(255,178,62,0)');c.fillStyle=q;c.fillRect(0,0,w,h);}
    this.cache=v;return v;},
  /* a little dish seen from the front, with what waits in it */
  /* each little dish is painted once and then only stamped */
  cup(c,x,y,w,n,full,now){const d=LY.dpr,W=Math.ceil(w*1.4),H=Math.ceil(w*2),key=['cup',n,Math.round(w),full?1:0,now?1:0,ART.has(n)?1:0,d].join('|');
    const v=FOOD.get(key,Math.ceil(W*d),Math.ceil(H*d),k=>{k.setTransform(d,0,0,d,0,0);this.cupPaint(k,W/2,w*1.4,w,n,full,now,0);});c.drawImage(v,x-W/2,y-w*1.4,v.width/d,v.height/d);},
  cupPaint(c,x,y,w,n,full,now,t){const ry=w*.17;ART.shadow(c,x+w*.05,y+w*.24,w*.55,w*.2,.42);
    c.fillStyle='#e79bb0';c.beginPath();c.moveTo(x-w*.5,y);c.bezierCurveTo(x-w*.46,y+w*.34,x+w*.46,y+w*.34,x+w*.5,y);c.closePath();c.fill();
    c.fillStyle='#fffaf6';el(c,x,y,w*.5,ry);c.fill();c.fillStyle='#f3d9d6';el(c,x,y+w*.015,w*.42,ry*.74);c.fill();
    if(full){const r=ART.size(n).r||1,pw=Math.min(w*.8,w*.82/r),bob=now?Math.sin(t*5)*2.5:0;ART.draw(c,n,x,y+w*.08-bob,pw,{ay:.96});}
    else{c.fillStyle='rgba(190,130,80,.55)';for(let i=0;i<5;i++){el(c,x+(HR[i+n.length]-.5)*w*.5,y+(HR[i+40]-.5)*ry,w*.025,w*.018);c.fill();}}
    c.strokeStyle='#fffaf6';c.lineWidth=w*.05;c.beginPath();c.ellipse(x,y,w*.48,ry*.92,0,.1,PI-.1);c.stroke();
    c.fillStyle=lg(c,x-w*.5,y,x+w*.5,y,[[0,'#ffd0dc'],[.3,'#fff'],[1,'#ffc2d2']]);c.beginPath();c.moveTo(x-w*.5,y);c.ellipse(x,y,w*.5,ry,0,PI,0,true);c.bezierCurveTo(x+w*.46,y+w*.34,x-w*.46,y+w*.34,x-w*.5,y);c.closePath();c.fill();
    c.strokeStyle='#ff8fab';c.lineWidth=w*.035;c.beginPath();c.moveTo(x-w*.4,y+w*.2);c.quadraticCurveTo(x,y+w*.34,x+w*.4,y+w*.2);c.stroke();
    if(now){c.strokeStyle='rgba(255,210,62,.95)';c.lineWidth=2.5*LY.s;c.beginPath();c.ellipse(x,y+w*.05,w*.62,w*.4,0,0,TAU);c.stroke();}},
  slots(s){const L=this.list(s),z=LY.s,land=LY.land,max=land?4:5;let a=L.filter(q=>q.last>=s.i);const used=L.filter(q=>q.last<s.i);a=a.slice(0,max);while(a.length<Math.min(max,L.length)&&used.length)a.unshift(used.pop());
    const n=a.length;if(!n)return[];
    if(land){const w=50*z;return a.map((q,i)=>({q,x:LY.W-LY.sr-36*z,y:LY.A.y0+52*z+i*58*z,w}));}
    const room=LY.W-134*z-8,w=Math.min(56*z,room/n*.86);return a.map((q,i)=>({q,x:LY.W-10-(n-i-.5)*(room/n),y:LY.H-Math.max(LY.sb,6)-34*z,w}));}};
/* steps whose own things live along the bottom (or the side) */
const NOCUPS=s=>{const c=s.plan[s.i];if(!c)return true;if(/skewer|plate/.test(c.m))return true;if(LY.land)return /fry|bake|simmer|shape|fold|blend|ladle|squeeze|crack|dip/.test(c.m);return c.m==='fold';};
function stageDress(c,g){const s=CK.s;if(!s||s.sandbox||document.body.dataset.screen!=='cooking'||/guest|pantry|kitchen|picnic/.test(g.kind))return false;
  if(ART.known('scene.'+g.kind)&&!ART.has('scene.'+g.kind))ART.need('scene.'+g.kind);if(ART.known('stage.'+g.kind)&&!ART.has('stage.'+g.kind))ART.need('stage.'+g.kind);
  const w=LY.W,h=LY.H,warm=clamp(s.cb-1,0,3),key=[w,h,g.kind,warm,LY.dpr,JSON.stringify(g.opt||{}),ART.has('scene.'+g.kind)?1:0,ART.has('stage.'+g.kind)?1:0,['honey','jam','sugar','flour','jug','oats','oil','pepperpot','mug','milk'].map(n=>ART.has(n)?1:0).join('')].join('|');
  if(DRESS.key!==key){DRESS.key=key;DRESS.paint(w,h,g.kind,LY.land,LY.A.y0,warm,g.opt);}
  c.drawImage(DRESS.cache,0,0,w,h);
  /* spills stay where they fell */
  for(const m of DRESS.mess){if(m.y<DRESS.yw+10)continue;c.save();c.translate(m.x,m.y);c.rotate(m.a);if(m.k==='drop'){c.globalAlpha=.75;c.fillStyle=m.c;el(c,0,0,m.r*1.3,m.r*.8);c.fill();el(c,m.r*1.9,m.r*.3,m.r*.35,m.r*.3);c.fill();c.fillStyle='rgba(255,255,255,.7)';el(c,-m.r*.4,-m.r*.22,m.r*.3,m.r*.18);c.fill();}
    else{c.fillStyle='rgba(110,60,20,.25)';c.fillRect(-m.r*.6,-m.r*.3,m.r*1.4,m.r);c.fillStyle=m.c;c.fillRect(-m.r*.7,-m.r*.6,m.r*1.4,m.r);}c.restore();}
  /* a string of little lights: one more wakes with every good moment */
  if(DRESS.yw){const n=LY.land?14:9,y0=DRESS.yw-(LY.land?28:122*LY.s),cols=['#ffd23e','#ff7fa3','#8fd6ff','#9be08a'];c.strokeStyle='rgba(120,80,60,.45)';c.lineWidth=1.5;c.beginPath();c.moveTo(0,y0);for(let i=0;i<n;i++)c.quadraticCurveTo(w*(i+.5)/n,y0+14*LY.s,w*(i+1)/n,y0);c.stroke();
    for(let i=0;i<n;i++){const x=w*(i+.5)/n,y=y0+9*LY.s,on2=i<s.cb*1.5;if(on2){const q=26*LY.s*(1+.12*Math.sin(s.t*3+i));c.drawImage(glowSprite(cols[i%4],32),x-q/2,y-q/2,q,q);}c.fillStyle=on2?cols[i%4]:'#f1dccb';el(c,x,y,3.6*LY.s,4.6*LY.s);c.fill();}}
  if(!NOCUPS(s))for(const p of DRESS.slots(s)){const now=p.q.first<=s.i&&p.q.last>=s.i&&DRESS.of(s.plan[s.i]).includes(p.q.n),lifted=now&&s.ph==='card'&&s.pt>.45;DRESS.cup(c,p.x,p.y,p.w,p.q.n,p.q.last>=s.i&&!lifted,now&&!lifted,s.t);}
  /* the food lands on the worktop */
  if(s.ph==='card'&&!RM()){const k=clamp(s.pt/.42,0,1),dy=(1-k*k)*-46*LY.s,sq=k>=1?Math.exp(-(s.pt-.42)*11)*Math.sin((s.pt-.42)*26)*.055:0;c.translate(g.x,g.y+dy);c.scale(1+sq,1-sq);c.translate(-g.x,-g.y);}
  return true;}
/* ---- over the step: the helper's hand bringing the next ingredient, and the warmth of a good streak ---- */
function stageOver(c){const s=CK.s;if(!s||s.sandbox||s.ph==='finished')return;const z=LY.s;
  if(s.ph==='card'&&!NOCUPS(s)&&!RM()){const need=DRESS.of(s.plan[s.i]),p=DRESS.slots(s).find(q=>need.includes(q.q.n));
    if(p&&s.pt<.95){const k=s.pt/.95,reach=k<.45?eo(k/.45):1,carry=k<.45?0:eio((k-.45)/.55),tx=LY.A.cx,ty=LY.A.cy,hx=lerp(p.x+40*z,p.x,reach)+(tx-p.x)*carry*.75,hy=lerp(p.y+150*z,p.y,reach)+(ty-p.y)*carry*.75,a=c.globalAlpha;
      c.globalAlpha=k>.8?(1-k)/.2:1;if(carry>0){const r=ART.size(p.q.n).r||1;ART.draw(c,p.q.n,hx,hy,Math.min(p.w,p.w/r)*(1+carry*.6),{shadow:true,lift:30*z});}
      armPic(c,hx,hy+8*z,p.x+70*z,p.y+230*z,z);c.globalAlpha=a;}}
  if(s.cb>=2){
    if(!RM())for(let i=0;i<Math.min(12,s.cb*2);i++){const t=(s.t*.13+HR[i+9])%1,x=HR[i+60]*LY.W+Math.sin(s.t+i)*12*z,y=LY.H*(1-t);c.globalAlpha=Math.sin(t*PI)*.8;ART.spark(c,x,y,(4+3*HR[i])*z,s.t+i);}c.globalAlpha=1;}}
/* a child's arm and hand in the helper's sleeve */
function armPic(c,x,y,x0,y0,z){const sleeve=pal()==='micah'?['#4aa3dd','#2e7ab5']:['#ff7ea5','#d9517c'],mx=lerp(x0,x,.55)+16*z,my=lerp(y0,y,.55);c.lineCap='round';
  c.strokeStyle='rgba(80,34,12,.18)';c.lineWidth=30*z;c.beginPath();c.moveTo(x0+8,y0+10);c.quadraticCurveTo(mx+8,my+10,x+8,y+12);c.stroke();
  c.strokeStyle='#8a5232';c.lineWidth=23*z;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(mx,my,x+2*z,y+8*z);c.stroke();
  c.strokeStyle=sleeve[1];c.lineWidth=36*z;c.beginPath();c.moveTo(x0,y0);c.quadraticCurveTo(lerp(x0,mx,.6),lerp(y0,my,.6),mx,my);c.stroke();c.strokeStyle=sleeve[0];c.lineWidth=28*z;c.stroke();
  c.fillStyle='#fff';c.save();c.translate(mx,my);c.rotate(Math.atan2(y-my,x-mx));rr(c,-7*z,-19*z,13*z,38*z,6*z);c.fill();c.restore();
  c.fillStyle='#8a5232';el(c,x,y+6*z,17*z,14*z);c.fill();c.strokeStyle='#8a5232';c.lineWidth=8*z;for(const[a,l]of[[-2.5,21],[-2.0,24],[-1.45,24],[-.45,19]]){c.beginPath();c.moveTo(x,y+4*z);c.lineTo(x+Math.cos(a)*l*z,y+4*z+Math.sin(a)*l*z);c.stroke();}
  c.fillStyle='rgba(255,220,200,.3)';el(c,x-4*z,y+2*z,7*z,5*z);c.fill();}
ART.on(n=>{if(/^(scene|stage)\./.test(n))DRESS.key='';});
/* every splash and crumb leaves a little behind */
{const burst=FX.burst.bind(FX);FX.burst=(x,y,n,col,k,sp,sz)=>{burst(x,y,n,col,k,sp,sz);if(CK.s&&!CK.s.sandbox&&CK.s.ph==='play'&&(k===undefined||k==='drop'||k==='crumb'))DRESS.spill(x,y,col,k||'drop',Math.min(4,Math.ceil(n/3)));};}
