/* ---------- steps 2: mixing and making ----------
   stir · whisk · blend · knead · shape · roll · cut · fold · skewer · dip */
const MIXK={lemonade:'eggwash',ginger:'mixedspice',mincemeat:'gravy',fruit:'eggwash'};
const PARTN={greens:'herb',chive:'herb',parsley:'herb',cuke:'#9ad867',tomato:'#e5482e',blue:'#4b5bd0',cherry:'#c4182f',raisin:'#4d2438',lemon:'#ffe768',cinnamon:'spice',beef:'mince',chili:'#dd3222'};
/* bits that swim along while you stir */
const SWIM={salad:[['greens',8],['tomato',4],['cuke',5]],fruit:[['berry',5],['blue',6],['cherry',4]],beef:[['chili',5],['nut',0]],mincemeat:[['raisin',12],['cherry',4]],lemonade:[['lemon',3]],tomato:[['basil',4]]};
class Swim{constructor(list,K){this.a=[];let i=0;(list||[]).forEach(([n,k])=>{for(let j=0;j<k;j++){const a=i*2.39996,r=.18+.56*Math.sqrt(HR[i+20]);this.a.push({n,u:Math.cos(a)*r,v:Math.sin(a)*r,x:0,y:0,r:HR[i]*TAU,vr:0,s:.9+HR[i+60]*.35});i++;}});}
  push(u,v,du,dv){for(const q of this.a){const d=Math.hypot(q.u-u,q.v-v);if(d<.42){const k=(1-d/.42);q.x+=du*9*k;q.y+=dv*9*k;q.vr+=(du-dv)*22*k;}}}
  upd(dt){for(const q of this.a){q.u+=q.x*dt;q.v+=q.y*dt;q.r+=q.vr*dt;const f=Math.pow(.05,dt);q.x*=f;q.y*=f;q.vr*=f;const d=Math.hypot(q.u,q.v);if(d>.82){q.u*=.82/d;q.v*=.82/d;q.x*=.5;q.y*=.5;}}
    for(let i=0;i<this.a.length;i++)for(let j=i+1;j<this.a.length;j++){const p=this.a[i],q=this.a[j],dx=q.u-p.u,dy=q.v-p.v,d=Math.hypot(dx,dy)||1e-4;if(d<.17){const m=(.17-d)*.5/d;p.u-=dx*m;p.v-=dy*m;q.u+=dx*m;q.v+=dy*m;}}}
  draw(c,x,y,rx,ry,sz){for(const q of this.a)bit(c,q.n,x+q.u*rx,y+q.v*ry,sz*q.s,q.r);}}
/* what is in the bowl has thickness: unmixed flour stands in soft heaps, and the spoon drags ribbons */
function stirBody(c,l,kd,o,m,mx,rib,t){const col=BALLCOL(kd),wet=/batter|egg|dough|chocolate|ginger|beef|smoothie|cream/.test(o.c);
  if(wet){while(rib.length&&t-rib[0].t>1.5)rib.shift();if(rib.length>3){const P=rib.map(q=>({x:l.x+q.u*l.rx*.9,y:l.y+q.v*l.ry*.9}));c.lineCap='round';c.lineJoin='round';
      /* broad soft folds that trail the whisk and settle */
      const path=(from,dy)=>{c.beginPath();c.moveTo(P[from].x,P[from].y+dy);for(let i=from+1;i<P.length-1;i++)c.quadraticCurveTo(P[i].x,P[i].y+dy,(P[i].x+P[i+1].x)/2,(P[i].y+P[i+1].y)/2+dy);};
      for(let j=0;j<3;j++){const from=Math.min(P.length-3,Math.floor(j*P.length/4)),w=(20+j*7)*LY.s;c.strokeStyle='rgba(190,128,40,.075)';c.lineWidth=w;path(from,w*.45);c.stroke();c.strokeStyle='rgba(255,244,208,.2)';c.lineWidth=w*.72;path(from,-w*.1);c.stroke();}}
    if(mx>.3)for(let i=0;i<14;i++){const p=(t*.45+HR[i+120])%1,a=HR[i+140]*TAU,d=Math.sqrt(HR[i+160])*.72,R=(2+4*HR[i+180])*LY.s*Math.min(1,(mx-.3)*3)*Math.sin(p*PI),x=l.x+Math.cos(a)*d*l.rx,y=l.y+Math.sin(a)*d*l.ry;if(R<.6)continue;c.fillStyle='rgba(176,118,36,.22)';el(c,x+1,y+1.5,R,R*.85);c.fill();c.fillStyle='rgba(255,246,214,.75)';el(c,x,y,R*.82,R*.7);c.fill();}}
  const parts=(o.parts||['flour','egg','milk']).join(),a=clamp(1-mx*1.7,0,1);if(a<=.02||!/flour|sugar/.test(parts))return;const g=c.globalAlpha;c.globalAlpha=g*Math.min(1,a*1.4);
  c.lineCap='round';for(let i=0;i<9;i++){const q=HR[i+200]*TAU,d=.2+.55*HR[i+220];c.strokeStyle='rgba(255,252,240,.75)';c.lineWidth=(3+5*HR[i+240])*LY.s*a;c.beginPath();c.ellipse(l.x,l.y,l.rx*d,l.ry*d,0,q,q+.35+.4*HR[i+260]);c.stroke();}
  for(const[u,v,r]of[[-.4,-.28,.33],[-.18,-.46,.22],[-.55,0,.2]]){const x=l.x+u*l.rx,y=l.y+v*l.ry,R=l.rx*r*(.5+.5*a);soft(c,x+R*.18,y+R*.34,R*1.15,'#a8783c',.5,R*.8);c.fillStyle=rg(c,x-R*.3,y-R*.4,R*.05,R*1.2,[[0,'#ffffff'],[.65,'#fdf6e6'],[1,'#e6d3ac']]);lumpy(c,x,y,R,R*.82,.08,u*9);c.fill();
    for(let i=0;i<14;i++){c.fillStyle=i%2?'#ffffff':'#e2cda2';el(c,x+(HR[i+Math.round(r*90)]-.5)*R*2.4,y+(HR[i+30]-.5)*R*1.9,2.2*LY.s,1.8*LY.s);c.fill();}}c.globalAlpha=g;}
/* ===== STIR: real stirring, everywhere, not too wild ===== */
STEP.stir=(o,K)=>{const kd=MIXK[o.c]||o.c,ves=o.ves||'bowl',m=new ART.Mix(kd,{parts:(o.parts||['flour','egg','milk']).map(p=>PARTN[p]||p),seed:7+(K.c.v||0)}),sw=new Swim(SWIM[o.c],K);
  let down=false,px=0,py=0,tx=0,ty=0,pace=new Pace(),fin=0,zn=[0,0],an=0,mx=0,splashT=0,told=0,puffT=0;const rib=[];const cov=new Cover(10).shape((u,v)=>inDisc(u,v,.86));const goal=.8;
  const L=()=>{const g=geo(ves);return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry};};const tool=ves==='bowl'?(/dough|ginger|mincemeat|salad|fruit|beef/.test(o.c)?'spoon':'whisk'):'spatula';
  let way=0;const pr=()=>clamp(.4*Math.min(1,mx/goal)+.2*Math.min(1,cov.done()/.9)+.4*Math.min(1,way/2500*boostS),0,1),boostS=K.spd('blender');
  return{len:1,pace:.9,upd(dt){const l=L();pace.upd(dt);mx=m.step(dt);sw.upd(dt);splashT-=dt;puffT-=dt;if(!down){tx=lerp(tx||l.x+l.rx*.3,l.x+l.rx*.35,1-Math.pow(.05,dt));ty=lerp(ty||l.y,l.y+l.ry*.05,1-Math.pow(.05,dt));}
      K.loop('stir',down?clamp(pace.v/1100,0,1):0,{salad:'salad',beef:'beef',batter:'batter',dough:'dough',ginger:'dough',egg:'eggs'}[o.c]||(ves==='pot'?'pot':'batter'));
      if(ves!=='bowl'){K.loop(ves==='pot'?'simmer':'sizzle',.35);if(Math.random()<dt*7)FX.steam(l.x+(Math.random()-.5)*l.rx,l.y-l.ry*.3,40);}
      if(pr()>=1&&!fin){fin=.001;FX.burst(l.x,l.y,14,['#fff','#fff0b8'],'spark',1.2);}
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(.34+.76*zn[0]/Math.max(1,zn[1]),.4,1),'Calm, even circles are best');}},
    down(x,y){const l=L();down=true;px=tx=x;py=ty=y;pace.set(x,y);an=Math.atan2(y-l.y,x-l.x);
      if(inDisc((x-l.x)/l.rx,(y-l.y)/l.ry)){FX.burst(x,y,5,BALLCOL(kd),'drop',.5);if(tool==='whisk')A.sfx.whisk();else A.sfx.scrape();}},
    move(x,y){if(!down)return;const l=L(),d=pace.move(x,y),u=(x-l.x)/l.rx,v=(y-l.y)/l.ry,q=Math.hypot(u,v),k=q>.92?.92/q:1,U=u*k,V=v*k,pu=(px-l.x)/l.rx,pv=(py-l.y)/l.ry,pq=Math.hypot(pu,pv),pk=pq>.92?.92/pq:1;
      const du=(U-pu*pk),dv=(V-pv*pk),boost=K.spd('blender');m.stir(U,V,du*boost,dv*boost,o.c==='dough'?.26:.22);sw.push(U,V,du,dv);cov.dab(U,V,.34,.5*boost*Math.min(1,d/(6*K.z)));
      tx=l.x+U*l.rx;ty=l.y+V*l.ry;if(!rib.length||dist(U,V,rib[rib.length-1].u,rib[rib.length-1].v)>.07){rib.push({u:U,v:V,t:K.t});if(rib.length>26)rib.shift();}px=x;py=y;const s=pace.v,w=d/K.z;way+=w;zn[1]+=w;if(s<1500*(1.2-.3*K.hard))zn[0]+=w;else if(splashT<=0){splashT=.16;FX.burst(tx,ty,4,BALLCOL(kd),'drop',.9);if(!told){told=1;K.ok(l.x,l.y-l.ry*1.15,'Gently does it');}}
      if(puffT<=0&&mx<.35&&/flour|sugar/.test((o.parts||[]).join())&&d>3){puffT=.14;FX.puff(tx,ty,1,'#fffaf0',20);}},
    up(){down=false;pace.off();},q:()=>clamp(pr(),.2,1)*.92,
    hand(k){const l=L();return{x:l.x+Math.cos(k*TAU)*l.rx*.56,y:l.y+Math.sin(k*TAU)*l.ry*.56,g:'circle'};},
    bot:strokes(()=>{if(fin)return null;const l=L();return{p:[{x:l.x,y:l.y}],go:t=>{const r=.12+.7*Math.abs(Math.sin(t*.55));return{x:l.x+Math.cos(t*6.4)*l.rx*r,y:l.y+Math.sin(t*6.4)*l.ry*r};},until:t=>fin>0||t>14};}),
    draw(c){const l=L();paintScene(c,l.g);m.draw(c,l.x,l.y,l.rx,l.ry,K.t);stirBody(c,l,kd,o,m,mx,rib,K.t);sw.draw(c,l.x,l.y,l.rx,l.ry,l.rx*(o.c==='mincemeat'?.17:.25));
      const w=tool==='whisk'?142:150;ART.tool(c,tool,tx,ty,w*K.z,{rot:clamp((tx-l.x)/l.rx,-1,1)*.18});ringBar(c,l.x,l.y,l.rx*1.34,l.ry*1.36,pr());}};};
const BALLCOL=k=>({batter:'#f6dfa0',egg:'#ffc935',eggwash:'#fbd368',dough:'#f0d49e',beef:'#c9604f',salad:'#93cf60',soup:'#f1953c',tomato:'#e64a2c',chocolate:'#5d3019',smoothie:'#ff9fbd',cream:'#fff5e2',mixedspice:'#a9632c',gravy:'#824824'}[k]||'#fff0c8');
/* how far along, drawn around the bowl */
function ringBar(c,x,y,rx,ry,p){if(p<=0)return;c.save();c.lineCap='round';c.globalAlpha=.9;c.strokeStyle='rgba(255,255,255,.5)';c.lineWidth=7*LY.s;c.beginPath();c.ellipse(x,y,rx,ry,0,0,TAU);c.stroke();c.strokeStyle='#7ccc58';c.beginPath();c.ellipse(x,y,rx,ry,0,-PI/2,-PI/2+TAU*Math.min(1,p));c.stroke();c.restore();}
/* ===== WHISK: stay with the glowing spot ===== */
STEP.whisk=(o,K)=>{const kd=MIXK[o.c]||o.c,rv=K.hard>.3;let a=-PI/2,dir=1,sp=3.1,prog=0,down=false,px=0,py=0,on2=0,tot=0,fin=0,ang=0,tr=[],beat=0,th=0,flip=rv?.55:9,pop=new Spring(260,12),okT=0;const need=TAU*(K.hard>.5?6.2:5.2);
  const L=()=>{const g=geo('bowl');return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry};},R=.58;
  return{len:1,pace:1.6,upd(dt){const l=L();pop.upd(dt);const run=K.live&&!fin;
      if(!K.live)a+=dt*2.2;
      if(run){const w=lerp(3.1,5.1+1.2*K.hard,clamp(prog,0,1))*K.spd('blender');sp=lerp(sp,w,dt*2);const gx1=l.x+Math.cos(a)*l.rx*R,gy1=l.y+Math.sin(a)*l.ry*R,near=down&&dist(px,py,gx1,gy1)<K.tol(l.rx*.44);
        if(down||tot>0){a+=dir*sp*dt;tot+=dt;if(near){on2+=dt;okT+=dt;ang+=dir*sp*dt;}else okT=0;prog+=dt*sp/need*(near?1:.45);}
        beat+=dt*sp;if(beat>PI){beat-=PI;if(near){A.sfx.whisk();pop.hit(2.2);if(okT>1.6){okT=0;K.good(l.x,l.y-l.ry*1.2,pick(['In time!','Keep going!','Fluffy!']));}}}
        if(prog>flip){flip=9;dir=-dir;K.word('Other way!',l.x,l.y-l.ry*1.2,'#ffe08a');A.sfx.whoosh();}
        K.loop('whisk',down?clamp(sp/7,.2,1):0);if(prog>=1){fin=.001;FX.burst(l.x,l.y,18,['#fff','#fff0b8'],'spark',1.3);}}
      if(tr.length>0&&(!down||tr.length>18))tr.splice(0,2);
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(.18+.95*on2/Math.max(.1,tot),.35,1),'Keep your finger on the glow');}},
    down(x,y){down=true;px=x;py=y;tr=[];},move(x,y){px=x;py=y;tr.push(x,y);},up(){down=false;},q:()=>clamp(prog*.4+.6*on2/Math.max(.1,tot),.2,1)*.9,
    hand(k){const l=L();return{x:l.x+Math.cos(a)*l.rx*R,y:l.y+Math.sin(a)*l.ry*R,g:'circle'};},
    bot:strokes(()=>{if(fin)return null;const l=L();return{p:[{x:l.x+Math.cos(a)*l.rx*R,y:l.y+Math.sin(a)*l.ry*R}],go:()=>({x:l.x+Math.cos(a+dir*.12)*l.rx*R,y:l.y+Math.sin(a+dir*.12)*l.ry*R}),until:t=>fin>0||t>20};}),
    draw(c){const l=L(),k=1+pop.x*.004;paintScene(c,l.g);ART.liquid(c,kd,l.x,l.y,l.rx*k,l.ry*k,{t:K.t,ang,smooth:prog});
      /* soft peaks rise as it gets fluffy */
      if(prog>.25){c.save();c.globalAlpha=clamp((prog-.25)*1.6,0,.85);c.lineCap='round';for(let j=0;j<3;j++){c.strokeStyle=j===2?'rgba(255,255,255,.75)':'rgba(150,100,50,.16)';c.lineWidth=(j===2?4:10)*K.z;c.beginPath();for(let i=0;i<46;i++){const t=i/45,q=t*2.6*TAU+ang,r=.12+.72*t,x=l.x+Math.cos(q)*l.rx*r,y=l.y+Math.sin(q)*l.ry*r-(j===2?5:0)*K.z;i?c.lineTo(x,y):c.moveTo(x,y);}c.stroke();}c.restore();}
      const gx1=l.x+Math.cos(a)*l.rx*R,gy1=l.y+Math.sin(a)*l.ry*R;c.strokeStyle='rgba(255,255,255,.35)';c.lineWidth=10*K.z;c.beginPath();c.ellipse(l.x,l.y,l.rx*R,l.ry*R,0,0,TAU);c.stroke();
      if(!fin){const z=(22+3*Math.sin(K.t*7))*K.z,nr=down&&dist(px,py,gx1,gy1)<K.tol(l.rx*.44);c.drawImage(glowSprite(nr?'#8fe06a':'#ffd23e',64),gx1-z*2.4,gy1-z*2.4,z*4.8,z*4.8);c.fillStyle=nr?'#b9f29a':'#fff2b0';c.beginPath();c.arc(gx1,gy1,z*.62,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=3*K.z;c.stroke();
        for(let i=1;i<4;i++){const b=a+dir*i*.26;c.globalAlpha=.75-i*.2;c.fillStyle='#fff';c.beginPath();c.arc(l.x+Math.cos(b)*l.rx*R,l.y+Math.sin(b)*l.ry*R,(5.5-i)*K.z,0,TAU);c.fill();}c.globalAlpha=1;}
      const wx=down?px:l.x+l.rx*.2,wy=down?py:l.y;ART.tool(c,'whisk',clamp(wx,l.x-l.rx*.9,l.x+l.rx*.9),clamp(wy,l.y-l.ry*.9,l.y+l.ry*.9),142*K.z,{rot:clamp((wx-l.x)/l.rx,-1,1)*.18+Math.sin(K.t*30)*.02*(down?1:0)});
      ringBar(c,l.x,l.y,l.rx*1.34,l.ry*1.36,prog);}};};
/* ===== BLEND: hold and let go, keep the needle in the green ===== */
STEP.blend=(o,K)=>{const kd={smoothie:'smoothie',soup:'soup',tomato:'tomato'}[o.c]||'smoothie',ch={smoothie:['berry','berry','cheese'],soup:['tomato','parsley','nut'],tomato:['tomato','chili','parsley']}[o.c]||['berry'];let p=0,hold=false,ok=0,t1=0,fin=0,ph=0,lid=new Spring(300,9),sp=0,told=0,inn=0;const need=4.2,bits=[];for(let i=0;i<11;i++)bits.push({n:ch[i%3],a:i*2.4,r:.2+.6*HR[i],h:HR[i+30]});
  const zc=()=>.56+(K.hard>.15?.17*Math.sin(t1*(.9+K.hard*.8)):0),zh=()=>K.tol(.135);
  const L=()=>{const g=geo('pour',{dy:K.land?0:.02}),h=K.land?K.A.h*.86:Math.min(K.A.h*.52,370*K.z),w=h/1.62,base=Math.min(g.base+24*K.z,K.A.y1-20*K.z),x=g.x-(K.land?30:22)*K.z;return{g,x,base,w,h,gx:Math.min(x+w*.62+(K.land?70:44)*K.z,K.A.x1-46*K.z),gy0:base-h*.92,gy1:base-h*.1};};
  return{len:1,pace:1.4,upd(dt){lid.upd(dt);t1+=K.live?dt:0;p=clamp(p+(hold?1.05:-.95)*dt*(1+.3*K.hard),0,1);sp+=p*26*dt;const inz=Math.abs(p-zc())<zh();if(K.live&&!fin){if(p>.12){ph+=dt;}if(inz){ok+=dt*K.spd('blender');inn+=dt;if(inn>1.5){inn=0;const l=L();K.good(l.x,l.base-l.h,pick(['Smooth!','Hold it there!','Silky!']));}}else inn=0;
        if(p>zc()+zh()){if(Math.random()<dt*20){lid.hit(4*Math.random());const l=L();FX.burst(l.x+(Math.random()-.5)*l.w*.5,l.base-l.h*.95,2,BALLCOL(kd),'drop',.9);}if(!told){told=1;const l=L();K.ok(l.x,l.base-l.h,'Whoa! Let go a little');}}}
      K.loop('blender',p*.9);K.shake(p>zc()+zh()?1.6:0);if(ok>=need&&!fin){fin=.001;hold=false;const l=L();FX.burst(l.x,l.base-l.h*.5,16,['#fff',BALLCOL(kd)],'spark',1.2);}
      if(fin){fin+=dt;if(fin>.5)K.done(clamp(.2+.95*ok/Math.max(need,ph),.4,1),'Short presses keep it in the green');}},
    down(){hold=true;A.sfx.toggle(true);},move(){},up(){hold=false;},q:()=>clamp(ok/need,.2,1)*.92,
    hand(k){const l=L();return{x:l.x,y:l.base-l.h*.12,g:'hold'};},
    bot:strokes(()=>{if(fin)return null;const l=L();if(p>zc())return null;return{p:[{x:l.x,y:l.base-l.h*.12}],until:()=>p>zc()+.03||fin>0,gap:.02};}),
    draw(c){const l=L(),k=clamp(ok/need,0,1),jx=p>.1?Math.sin(K.t*70)*p*1.6*K.z:0;paintScene(c,l.g);const v=ART.vessel(c,'blender',l.x+jx,l.base,l.w,.72+.06*p,kd,K.t*(1+p*3));
      const y0=v.y0,y1=lerp(v.y0,v.y1,.72);c.save();for(const b of bits){const s=(1-k)*l.w*.15;if(s<3)break;const a=b.a+sp*(1+.3*b.h),x=l.x+jx+Math.cos(a)*l.w*.24*b.r,y=lerp(y0-10*K.z,y1+14*K.z,(b.h+p*.5*Math.sin(K.t*3+b.a))%1);c.globalAlpha=(Math.sin(a)*.25+.75)*(1-k*.5);bit(c,b.n,x,clamp(y,y1+s*.4,y0-s*.3),s,a);}c.restore();
      if(p>.25){c.strokeStyle='rgba(255,255,255,'+(p*.5)+')';c.lineWidth=3*K.z;for(let i=0;i<3;i++){const y=lerp(y1+8*K.z,y0-30*K.z,i/3);c.beginPath();c.ellipse(l.x+jx,y,l.w*(.28-.06*i),l.w*(.05-.008*i),0,sp+i,sp+i+3.8);c.stroke();}}
      /* gauge */
      const gw=34*K.z,H=l.gy1-l.gy0,Y=q=>l.gy1-q*H;c.fillStyle='rgba(74,37,17,.2)';rr(c,l.gx-gw/2-5*K.z,l.gy0-5*K.z+4*K.z,gw+10*K.z,H+10*K.z,22*K.z);c.fill();c.fillStyle='#fffaf0';rr(c,l.gx-gw/2-5*K.z,l.gy0-5*K.z,gw+10*K.z,H+10*K.z,22*K.z);c.fill();c.fillStyle='#f3dcc3';rr(c,l.gx-gw/2,l.gy0,gw,H,17*K.z);c.fill();
      const z0=clamp(zc()-zh(),0,1),z1=clamp(zc()+zh(),0,1),inz=Math.abs(p-zc())<zh();c.fillStyle=inz?'#7ddc4f':'#a9d98c';rr(c,l.gx-gw/2,Y(z1),gw,(z1-z0)*H,12*K.z);c.fill();
      c.fillStyle='#ff4f7b';c.beginPath();const ny=Y(p);c.moveTo(l.gx+gw*.32,ny);c.lineTo(l.gx+gw*.92,ny-11*K.z);c.lineTo(l.gx+gw*.92,ny+11*K.z);c.closePath();c.fill();c.fillStyle='#4a2511';rr(c,l.gx-gw*.5,ny-2.5*K.z,gw*.86,5*K.z,2.5*K.z);c.fill();
      /* the button */
      const bx=l.x+jx,by=l.base-l.h*.12,br=l.w*.12;if(!hold&&!fin){c.globalAlpha=.6+.4*Math.sin(K.t*5);c.strokeStyle='#fff';c.lineWidth=4*K.z;c.beginPath();c.arc(bx,by,br*1.5,0,TAU);c.stroke();c.globalAlpha=1;}ball(c,bx,by+(hold?2*K.z:0),br*(hold?.94:1),br*(hold?.94:1),hold?'#b8f29a,#5fb440,#35761f':'#ffb3c4,#ff4f7b,#b51f49');
      ringBar(c,bx,by,br*1.5,br*1.5,k);}};};
/* ===== KNEAD: press, press, fold ===== */
STEP.knead=(o,K)=>{const n=o.n||9,seq=[];for(let i=0;i<n;i++)seq.push(i%5===4?'F':(i%5)%2?'R':'L');if(K.hard>.4)for(let i=0;i<n;i++)if(seq[i]!=='F'&&K.rn()<.25)seq[i]=seq[i]==='L'?'R':'L';
  let i=0,t0=0,sc=[],press=[],sq=new Spring(190,9),sk=new Spring(200,10),down=false,sx=0,sy=0,fold=0,fin=0,folding=0;const per=()=>lerp(.72,.5,K.hard)*(i<3?1.2:1);
  const L=()=>{const g=geo('counter'),w=g.rx*1.42;return{g,x:g.x,y:g.y,w,h:w*.62};};
  const at=(l,k)=>k==='F'?{x:l.x,y:l.y-l.h*.4}:{x:l.x+(k==='L'?-1:1)*l.w*.2,y:l.y-l.h*.04};
  function hit(v,x,y){sc.push(Math.max(.4,v));i++;t0=0;if(v>.9)K.good(x,y-60*K.z);vib(8);if(i>=n)fin=.001;}
  return{len:n/9,pace:1,upd(dt){const l=L();sq.upd(dt);sk.upd(dt);if(K.live)t0+=dt;press.forEach(p=>p.a=Math.max(0,p.a-dt*.42));if(folding){folding+=dt*3;if(folding>=1)folding=0;}if(!down)fold=Math.max(0,fold-dt*5);
      if(fin){fin+=dt;if(fin>.45)K.done(avg(sc),'Press just as the ring closes');}},
    down(x,y){if(fin)return;down=true;sx=x;sy=y;const l=L(),k=seq[i];if(k==='F')return;const p=at(l,k),side=x<l.x?'L':'R';
      if(Math.abs(x-l.x)>l.w*.62||Math.abs(y-l.y)>l.h*.95)return;
      const te=Math.max(0,per()-t0),ts=te>0?near01(te,K.tol(.17)):near01(t0-per(),K.tol(.38));const v=side===k?.55+.45*ts:.45;
      press.push({x:x,y:y,r:l.w*.155,a:1});if(press.length>6)press.shift();sq.hit(-7);sk.hit(side==='L'?-5:5);A.sfx.slap();K.shake(1.4);FX.puff(x,y,1,'#fffaf0',20);if(side!==k)K.ok(l.x,l.y-l.h*.8,'The other side');hit(v,x,y);},
    move(x,y){if(!down||fin)return;const l=L();if(seq[i]==='F'){fold=clamp((y-sy)/(l.h*.72),0,1);if(fold>=1){down=false;fold=0;folding=.001;sq.hit(9);A.sfx.fold();FX.puff(l.x,l.y,2,'#fffaf0',60);press=[];const lt=t0-per();hit(lt<.9?1:.75,l.x,l.y);}}},
    up(){down=false;},q:()=>sc.length?avg(sc)*(.45+.5*i/n):.25,
    hand(k){const l=L(),q=seq[Math.min(i,n-1)],p=at(l,q);return q==='F'?{x:p.x,y:p.y+eio(k)*l.h*.8,g:'swipe'}:{x:p.x,y:p.y-Math.abs(Math.sin(k*PI))*18*K.z,g:'press'};},
    bot:strokes(()=>{if(fin||folding)return null;const l=L(),q=seq[i],p=at(l,q),w=per()-t0-.02;if(q==='F')return{p:[p,{x:p.x,y:p.y+l.h*.86}],t:.2,gap:.1};if(w>.03)return null;return{p:[p],t:.05,gap:.1};}),
    draw(c){const l=L(),r=1-i/n;paintScene(c,l.g);const s=sq.x*.02,f=folding?Math.sin(folding*PI):0;c.save();c.translate(l.x,l.y);c.scale(1-s*.6+f*.05,1+s-f*.16);c.transform(1,0,sk.x*.006,1,0,0);
      ART.dough(c,0,0,l.w,.16+.12*(1-r),{rough:clamp(r*1.1-.1,0,1),press:press.map(p=>({x:p.x-l.x,y:p.y-l.y,r:p.r,a:p.a}))});
      if(fold>0||f>0){const k=folding?1:fold,H=l.h*.5;c.save();c.beginPath();c.rect(-l.w,-l.h*.62+k*l.h*.5,l.w*2,l.h);c.clip();c.globalAlpha=folding?1-folding:1;c.translate(0,-l.h*.5+k*l.h*.62);ball(c,0,0,l.w*.4,H*.62,BALL.roll);c.restore();}
      c.restore();
      if(!fin&&seq[i]){const q=seq[i],p=at(l,q),k=clamp(t0/per(),0,1);if(q==='F'){for(let j=0;j<3;j++){const u=((K.t*1.5+j/3)%1);c.globalAlpha=Math.sin(u*PI);c.strokeStyle='#ff4f86';c.lineWidth=9*K.z;c.lineCap='round';c.lineJoin='round';const y=p.y+u*l.h*.75;c.beginPath();c.moveTo(p.x-26*K.z,y-13*K.z);c.lineTo(p.x,y+9*K.z);c.lineTo(p.x+26*K.z,y-13*K.z);c.stroke();}c.globalAlpha=1;}
        else{c.fillStyle='rgba(255,79,134,.2)';c.beginPath();c.ellipse(p.x,p.y,34*K.z,30*K.z,0,0,TAU);c.fill();c.strokeStyle='#ff4f86';c.lineWidth=4*K.z;c.stroke();c.strokeStyle='#fff';c.lineWidth=5*K.z;const z=lerp(84,34,k)*K.z;c.globalAlpha=.4+.6*k;c.beginPath();c.ellipse(p.x,p.y,z,z*.88,0,0,TAU);c.stroke();c.globalAlpha=1;}}
      pipsRow(c,l.x,l.y+l.g.ry*1.06,n,i);}};};
/* small progress beads under the work */
function pipsRow(c,x,y,n,i){const s=LY.s,d=Math.min(17*s,300*s/n);y=Math.min(y,LY.A.y1-12*s);for(let j=0;j<n;j++){const px=x+(j-(n-1)/2)*d;c.fillStyle='rgba(74,37,17,.18)';c.beginPath();c.arc(px,y+1.5*s,5.6*s,0,TAU);c.fill();c.fillStyle=j<i?'#7ccc58':'#fffaf0';c.beginPath();c.arc(px,y,5.2*s,0,TAU);c.fill();}}
/* ===== SHAPE: rub in little circles until it is round ===== */
STEP.shape=(o,K)=>{const n=o.n||4,f=o.f,pat=f==='patty',col=BALL[f]||BALL.roll,sz=pat?1.32:1,dn=[];let i=0,rd=0,down=false,px=0,py=0,pa=null,pace=new Pace(),zn=[0,0],fin=0,go1=0,sq=new Spring(240,11),spin=0,wt=0,flat=0,come=1;const need=(pat?2.4:2.1)*TAU;
  const L=()=>{const g=geo(f==='cookie'||f==='roll'?'counter':'board'),r=(K.land?46:56)*K.z*sz,W=g.rx?g.rx*2:g.w,gp=Math.min(W/n,r*2.1),ty=g.y+(K.land?.0:1)*(g.ry?g.ry*.62:g.h*.33);return{g,x:K.land?g.x-W*.2:g.x,y:K.land?g.y:g.y-(g.ry?g.ry*.24:g.h*.16),r,slot:j=>K.land?{x:g.x+W*.24+(j%2)*r*1.25,y:g.y+(Math.floor(j/2)-(Math.ceil(n/2)-1)/2)*r*1.3}:{x:g.x+(j-(n-1)/2)*gp,y:ty},sr:Math.min(r*.66,gp*.45)};};
  return{low:!K.land,len:.3+n*.24,pace:.7,upd(dt){const l=L();sq.upd(dt);pace.upd(dt);come=Math.min(1,come+dt*5);if(down&&!go1&&!flat){K.loop('knead',clamp(pace.v/900,0,1));}
      if(flat){flat+=dt*4;if(flat>=1&&flat<2){flat=2;go1=.001;}}
      if(go1){go1+=dt*4;if(go1>=1){dn.push(1);go1=0;rd=0;flat=0;i++;come=0;if(i>=n)fin=.001;}}
      if(fin){fin+=dt;if(fin>.35)K.done(clamp(.3+.8*zn[0]/Math.max(1,zn[1]),.4,1),'Small circles, right on top');}},
    down(x,y){const l=L();if(fin||go1)return;down=true;px=x;py=y;pace.set(x,y);pa=null;if(pat&&rd>=1&&!flat&&dist(x,y,l.x,l.y)<l.r*1.6){flat=.001;sq.hit(-9);A.sfx.mash();vib(8);K.shake(2);K.good(l.x,l.y-l.r*1.6,'Patted flat!');}},
    move(x,y){if(!down||fin||go1||flat||i>=n||come<.6)return;const l=L(),m=pace.move(x,y);if(dist(x,y,l.x,l.y)>l.r*2){px=x;py=y;return;}
      const a=Math.atan2(y-py,x-px);if(m>1.2*K.z){if(pa!==null){const d=Math.min(1.1,Math.abs(adiff(a,pa)));if(rd<1){rd=Math.min(1,rd+d/need);spin+=d*.8;const w=d;zn[1]+=w;if(dist(x,y,l.x,l.y)<l.r*1.15&&pace.v<1500)zn[0]+=w;wt=.12;}}pa=a;px=x;py=y;}
      if(rd>=1&&!pat&&!go1){go1=.001;down=false;sq.hit(6);A.sfx.pop();vib(8);K.good(l.x,l.y-l.r*1.5,pick(['Round as can be!','Lovely!','Next one!']));}},
    up(){down=false;pace.off();},q:()=>clamp((i+rd*.8)/n,.2,1)*.9,
    hand(k){const l=L();if(pat&&rd>=1)return{x:l.x,y:l.y,g:'press'};return{x:l.x+Math.cos(k*TAU)*l.r*.5,y:l.y+Math.sin(k*TAU)*l.r*.44,g:'circle'};},
    bot:strokes(()=>{if(fin||go1||flat||come<1)return null;const l=L();if(pat&&rd>=1)return{p:[{x:l.x,y:l.y}],t:.05};return{p:[{x:l.x+l.r*.5,y:l.y}],go:t=>({x:l.x+Math.cos(t*11)*l.r*.5,y:l.y+Math.sin(t*11)*l.r*.44}),until:t=>go1>0||rd>=1||t>5,gap:.06};}),
    draw(c){const l=L();paintScene(c,l.g);const ck={cookie:'cookies',roll:'breadroll',meatball:'meatball',patty:'patty'}[f];
      const one=(x,y,r,round,fl)=>{const w=1-round,meat=f==='patty'||f==='meatball';ART.shadow(c,x+r*.08,y+r*.34,r*1.1,r*.76,.34);
        if(meat&&fl>.5){bakedPic(c,'patty',x,y,r*2.45,0,{shadow:false});return;}
        c.save();c.translate(x,y);c.scale(1+fl*.22,lerp(1,.68,fl));
        const lump=(dx,dy,q,a)=>{if(meat)bakedPic(c,'meatball',dx,dy,q*2.2,0,{shadow:false,rot:a});else ART.dough(c,dx,dy,q*2.6,0,{rough:w*.8});};
        if(meat){const R2=r*(1-w*.04);for(let j=0;j<3&&w>.03;j++){const a=j*2.2+spin*.35+i;lump(Math.cos(a)*r*.36*w,Math.sin(a)*r*.27*w,R2*(.62+.08*HR[j+9]),a);}c.scale(1+w*.13,1-w*.09);c.rotate(Math.sin(i*2.1)*.3*w);lump(0,0,R2*(1-w*.06),spin*.4);c.restore();return;}
        if(w>.03)for(let j=0;j<5;j++){const a=j*1.26+spin*.35+i,d=r*.55*w*(.7+.6*HR[j+i*6]);lump(Math.cos(a)*d,Math.sin(a)*d*.8,r*(.5+.14*HR[j+9]),a);}
        lump(0,0,r*(1-w*.12),spin*.4);c.restore();};
      for(let j=0;j<n;j++){const s=l.slot(j);if(j<dn.length)one(s.x,s.y,l.sr,1,pat?1:0);else{c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=2.5*K.z;c.setLineDash([6*K.z,6*K.z]);c.beginPath();c.ellipse(s.x,s.y,l.sr*.9,l.sr*.8,0,0,TAU);c.stroke();c.setLineDash([]);}}
      if(i<n){const s=l.slot(i),e=go1?eio(Math.min(1,go1)):0,k=sq.x*.02,x=lerp(l.x,s.x,e),y=lerp(l.y,s.y,e)-Math.sin(e*PI)*50*K.z-(1-eback(come))*40*K.z,r=lerp(l.r,l.sr,e)*(.3+.7*eback(come));c.save();c.translate(x,y);c.scale(1-k,1+k);c.translate(-x,-y);one(x,y,r,rd,flat?Math.min(1,flat):0);c.restore();
        if(pat&&rd>=1&&!flat){const z=(l.r*1.2+6*Math.sin(K.t*6)*K.z);c.strokeStyle='#ff4f86';c.lineWidth=4*K.z;c.beginPath();c.ellipse(l.x,l.y,z,z*.86,0,0,TAU);c.stroke();chip(c,'Tap to pat it flat',l.x,l.y-l.r*1.75,16*K.z);}
        else if(rd>0&&!go1)ringBar(c,l.x,l.y,l.r*1.42,l.r*1.28,rd);}}};};
/* ===== ROLL OUT: up and down makes it long, left and right makes it wide ===== */
STEP.roll=(o,K)=>{const wide=o.shape==='wide';let sx=.5,sy=.5,down=false,px=0,py=0,ax=null,pinA=0,tx=0,ty=0,pace=new Pace(),fin=0,strokesN=0,over=0,sq=new Spring(200,12),puffT=0,lastD=0;const TX=wide?1.12:1,TY=wide?.8:1;
  const L=()=>{const g=geo('counter'),w=g.rx*1.72;return{g,x:g.x,y:g.y,w};};const fx=()=>sx/TX,fy=()=>sy/TY;
  return{len:1,pace:.9,upd(dt){const l=L();pace.upd(dt);sq.upd(dt);puffT-=dt;K.loop('roll',down?clamp(pace.v/1100,0,1):0);if(!down){tx=lerp(tx||l.x,l.x,1-Math.pow(.02,dt));ty=lerp(ty||l.y+l.w*.5,l.y+l.w*.5,1-Math.pow(.02,dt));if(!K.live)pinA=0;}
      if(fx()>=.985&&fy()>=.985&&!fin){fin=.001;down=false;FX.burst(l.x,l.y,14,['#fff','#fff0c8'],'spark',1.3);A.sfx.pop();}
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(1.04-Math.max(0,over-.05)*2.8,.45,1),'Roll both ways so it stays even');}},
    down(x,y){down=true;px=tx=x;py=ty=y;ax=null;pace.set(x,y);},
    move(x,y){if(!down||fin)return;const l=L(),dx=x-px,dy=y-py;pace.move(x,y);const m=Math.hypot(dx,dy);if(m<.5)return;if(ax===null||Math.abs(dx)>Math.abs(dy)*1.6&&ax==='y'||Math.abs(dy)>Math.abs(dx)*1.6&&ax==='x')ax=Math.abs(dx)>Math.abs(dy)?'x':'y';
      const onD=dist(x,(y-l.y)/.88+l.y,l.x,l.y)<l.w*.72;if(onD){const k=m/(l.w*7.6)*K.spd('knife')*(1.05-.12*K.hard);const D=Math.sign(ax==='x'?dx:dy);if(D&&D!==lastD){lastD=D;strokesN++;sq.hit(1.4);if(strokesN%5===0)K.good(x,y-60*K.z,pick(['Smooth!','Even all over!','Nice and thin!']));}
        if(ax==='x'){sx=Math.min(TX*1.16,sx+k*TX);sy=Math.min(TY*1.16,sy+k*.05);}else{sy=Math.min(TY*1.16,sy+k*TY);sx=Math.min(TX*1.16,sx+k*.05);}over=Math.max(over,fx()-1,fy()-1);if(puffT<=0){puffT=.12;FX.puff(x+(Math.random()-.5)*80*K.z,y,1,'#fffaf0',30);}}
      pinA=ax==='x'?PI/2:0;tx=x;ty=y;px=x;py=y;},
    up(){down=false;pace.off();},q:()=>clamp(Math.min(fx(),fy()),.3,1)*.92,
    hand(k){const l=L(),v=fy()<=fx(),e=.5-.5*Math.cos(k*TAU);return v?{x:l.x,y:lerp(l.y-l.w*.32,l.y+l.w*.32,e),g:'drag'}:{x:lerp(l.x-l.w*.36,l.x+l.w*.36,e),y:l.y,g:'drag'};},
    bot:strokes(()=>{if(fin)return null;const l=L(),v=fy()<=fx();return{p:v?[{x:l.x,y:l.y-l.w*.36},{x:l.x,y:l.y+l.w*.36},{x:l.x,y:l.y-l.w*.36}]:[{x:l.x-l.w*.38,y:l.y},{x:l.x+l.w*.38,y:l.y},{x:l.x-l.w*.38,y:l.y}],t:.62,gap:.05};}),
    draw(c){const l=L(),f=clamp((sx+sy)/2,0,1);paintScene(c,l.g);const pth=()=>{c.beginPath();if(wide)rr(c,l.x-l.w*TX/2,l.y-l.w*TY*.44,l.w*TX,l.w*TY*.88,l.w*.2);else c.ellipse(l.x,l.y,l.w/2,l.w*.44,0,0,TAU);};
      c.save();c.translate(l.x,l.y);c.scale(sx/lerp(.62,1,f)*1,sy/lerp(.62,1,f)*(1+sq.x*.01));ART.dough(c,0,0,l.w,f,{kind:K.s.r&&/ginger/.test(K.s.r.id)?'gingerbread':''});c.restore();
      const okx=fx()>=.985,oky=fy()>=.985;c.save();c.setLineDash([11*K.z,10*K.z]);c.lineDashOffset=-K.t*22;c.lineCap='round';c.strokeStyle='rgba(120,50,20,.35)';c.lineWidth=7*K.z;pth();c.stroke();c.strokeStyle=okx&&oky?'#8fe06a':'#ff4f86';c.lineWidth=4*K.z;pth();c.stroke();c.restore();
      if(!down&&!fin){const v=fy()<=fx();c.globalAlpha=.75;for(const d of[-1,1])arrow(c,l.x+(v?0:d*l.w*.62),l.y+(v?d*l.w*.56:0),v?d*PI/2:(d>0?0:PI),20*K.z);c.globalAlpha=1;}
      const pw=l.w*.98;ART.draw(c,'rollingpin',tx,ty,pw,{rot:pinA,shadow:true,lift:down?0:10*K.z});}};};
function arrow(c,x,y,a,s){c.save();c.translate(x,y);c.rotate(a);c.fillStyle='#fff';c.strokeStyle='#d02a58';c.lineWidth=s*.16;c.lineJoin='round';c.beginPath();c.moveTo(s*.8,0);c.lineTo(-s*.2,-s*.8);c.lineTo(-s*.2,-s*.32);c.lineTo(-s*.9,-s*.32);c.lineTo(-s*.9,s*.32);c.lineTo(-s*.2,s*.32);c.lineTo(-s*.2,s*.8);c.closePath();c.fill();c.stroke();c.restore();}
/* ===== CUT OUT: press the cutter on each shape ===== */
function shapePath(c,s,x,y,r){c.beginPath();
  if(s==='round'){c.ellipse(x,y,r,r*.9,0,0,TAU);}
  else if(s==='star'){for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?r*.52:r*1.08;const X=x+Math.cos(a)*q,Y=y+Math.sin(a)*q*.92;i?c.lineTo(X,Y):c.moveTo(X,Y);}}
  else if(s==='heart'){c.moveTo(x,y+r*.95);c.bezierCurveTo(x-r*1.5,y-r*.05,x-r*.8,y-r*1.15,x,y-r*.42);c.bezierCurveTo(x+r*.8,y-r*1.15,x+r*1.5,y-r*.05,x,y+r*.95);}
  else if(s==='tree'){c.moveTo(x,y-r*1.1);c.lineTo(x+r*.52,y-r*.35);c.lineTo(x+r*.3,y-r*.35);c.lineTo(x+r*.72,y+r*.25);c.lineTo(x+r*.42,y+r*.25);c.lineTo(x+r*.92,y+r*.8);c.lineTo(x+r*.2,y+r*.8);c.lineTo(x+r*.2,y+r*1.08);c.lineTo(x-r*.2,y+r*1.08);c.lineTo(x-r*.2,y+r*.8);c.lineTo(x-r*.92,y+r*.8);c.lineTo(x-r*.42,y+r*.25);c.lineTo(x-r*.72,y+r*.25);c.lineTo(x-r*.3,y-r*.35);c.lineTo(x-r*.52,y-r*.35);}
  else{/* a little gingerbread friend */const q=r;c.arc(x,y-q*.68,q*.42,PI*.78,PI*.22);c.quadraticCurveTo(x+q*.36,y-q*.26,x+q*.8,y-q*.34);c.quadraticCurveTo(x+q*1.1,y-q*.16,x+q*.86,y+q*.1);c.quadraticCurveTo(x+q*.6,y+q*.08,x+q*.42,y+q*.14);c.quadraticCurveTo(x+q*.44,y+q*.5,x+q*.66,y+q*.92);c.quadraticCurveTo(x+q*.5,y+q*1.2,x+q*.2,y+q*1.04);c.quadraticCurveTo(x+q*.08,y+q*.72,x,y+q*.6);c.quadraticCurveTo(x-q*.08,y+q*.72,x-q*.2,y+q*1.04);c.quadraticCurveTo(x-q*.5,y+q*1.2,x-q*.66,y+q*.92);c.quadraticCurveTo(x-q*.44,y+q*.5,x-q*.42,y+q*.14);c.quadraticCurveTo(x-q*.6,y+q*.08,x-q*.86,y+q*.1);c.quadraticCurveTo(x-q*1.1,y-q*.16,x-q*.8,y-q*.34);c.quadraticCurveTo(x-q*.36,y-q*.26,x-q*.26,y-q*.36);}
  c.closePath();}
STEP.cut=(o,K)=>{const s=o.s||'star',n=o.n||6,gb=/ginger/.test(o.food),cl=gb?['#d99a5e','#a9632c','#6b3a14']:['#fdeecb','#f0d49e','#c49a58'],P=[],got=[];let down=false,px=0,py=0,press=0,ax=0,ay=0,sc=[],fin=0,sq=new Spring(300,12),out=0;
  const cols=n<=4?2:3,rows=Math.ceil(n/cols);for(let i=0;i<n;i++){const r=Math.floor(i/cols),inr=Math.min(cols,n-r*cols);P.push({u:((i%cols)-(inr-1)/2)*(cols===3?.54:.62)+(K.rn()-.5)*.07*(1+K.hard),v:(r-(rows-1)/2)*(rows>1?.76:0)+(K.rn()-.5)*.06,ok:false,x:0,y:0,p:new Spring(260,11),ph:i*1.1});}
  const L=()=>{const g=geo('counter'),w=g.rx*1.86,h=w*.72;return{g,x:g.x,y:g.y,w,h,r:Math.min(w/cols/2.62,h/rows/2.5)*(s==='star'?1.06:1)};};
  const pos=(l,p)=>({x:l.x+p.u*l.w*.5,y:l.y+p.v*l.h*.5});
  return{len:.25+n*.125,pace:.9,upd(dt){sq.upd(dt);press=Math.max(0,press-dt*5);P.forEach(p=>p.p.upd(dt));if(got.length>=n&&!fin)fin=.001;if(fin){fin+=dt;out=eo(clamp((fin-.12)/.4,0,1));if(fin>.75)K.done(avg(sc),'Line the cutter up with the dots');}},
    down(x,y){if(fin)return;down=true;px=x;py=y;A.sfx.tap();},move(x,y){px=x;py=y;},
    up(x,y,cx){if(!down)return;down=false;if(cx||fin)return;const l=L();let b=null,bd=1e9;P.forEach(p=>{if(p.ok)return;const q=pos(l,p),d=dist(x,y,q.x,q.y);if(d<bd){bd=d;b=p;}});if(!b)return;if(bd>l.r*1.25){K.ok(x,y-50*K.z,'On one of the shapes');return;}
      const q=pos(l,b),v=near01(bd,K.tol(10*K.z,'knife')),k=clamp(1-bd/(l.r*1.3),0,1);b.ok=true;b.x=lerp(q.x,x,.75)-l.x;b.y=lerp(q.y,y,.75)-l.y;b.w=l.w;got.push(b);sc.push(Math.max(.4,v));press=1;ax=x;ay=y;b.p.hit(8);sq.hit(5);A.sfx.press();vib(8);K.shake(1.6);FX.puff(x,y,6,'#fffaf0',50);if(v>.92)K.good(x,y-l.r*1.3);},
    q:()=>sc.length?avg(sc)*(.4+.6*got.length/n):.25,
    hand(k){const l=L(),p=P.find(p=>!p.ok);if(!p)return null;const q=pos(l,p);return{x:q.x,y:q.y-Math.abs(Math.sin(k*PI))*22*K.z,g:'press'};},
    bot:strokes(()=>{const l=L(),p=P.find(p=>!p.ok);if(!p||fin)return null;const q=pos(l,p);return{p:[{x:q.x+14*K.z,y:q.y+20*K.z},q,q],t:.22,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);
      c.save();c.globalAlpha=1-out;c.translate(l.x,l.y+out*20*K.z);c.scale(1,(l.h/l.w)/.88*(1+sq.x*.006));ART.dough(c,0,0,l.w*1.04,1,{kind:gb?'gingerbread':''});c.restore();
      P.forEach(p=>{const q=pos(l,p);if(p.ok){const k=l.w/p.w,x=l.x+p.x*k,y=l.y+p.y*k,h=Math.abs(p.p.x)*1.2*K.z+out*4*K.z,r=l.r*(1+p.p.x*.01);
          ART.shadow(c,x+2*K.z,y+r*.2+h,r*1.0,r*.8,.25+.15*out);if(out<1){c.globalAlpha=1-out;shapePath(c,s,x,y+2.5*K.z,r*1.03);c.fillStyle=rgba(cl[2],.7);c.fill();c.globalAlpha=1;}
          shapePath(c,s,x,y+3.5*K.z-h,r);c.fillStyle=cl[2];c.fill();shapePath(c,s,x,y-h,r);c.fillStyle=lg(c,x-r,y-r,x+r*.6,y+r,[[0,cl[0]],[1,cl[1]]]);c.fill();c.strokeStyle='rgba(255,255,255,.45)';c.lineWidth=2*K.z;c.stroke();}
        else{c.setLineDash([7*K.z,7*K.z]);c.lineDashOffset=-K.t*16;shapePath(c,s,q.x,q.y,l.r);c.strokeStyle='rgba(120,50,20,.4)';c.lineWidth=5*K.z;c.stroke();c.strokeStyle='#fff';c.lineWidth=3*K.z;c.stroke();c.setLineDash([]);}});
      if(down||press>0){const x=down?px:ax,y=down?py:ay,lift=(down?16:16*(1-press))*K.z,r=l.r*1.02;const nm='cutter.'+s;if(ART.known(nm))ART.draw(c,nm,x,y-lift*.5,r*2.3,{shadow:true,lift});
        else{shapePath(c,s,x+lift*.4,y+lift*.6,r);c.strokeStyle='rgba(74,32,14,.25)';c.lineWidth=9*K.z;c.lineJoin='round';c.stroke();for(const[dy,col,w]of[[0,'#9fa7b4',9],[-6,'#e8ebf0',6],[-7,'#ffffff',2]]){shapePath(c,s,x,y-lift+dy*K.z,r);c.strokeStyle=col;c.lineWidth=w*K.z;c.stroke();}}}}};};
/* ===== FILL AND FOLD: hold to fill, fold over, pinch along ===== */
STEP.fold=(o,K)=>{const kd=o.k||'dumpling',n=o.n||3,PH={dumpling:['fill','fold','crimp'],taco:['fill','fold'],pie:['fill','lid','rim'],mince:['fill','lid']}[kd];let i=0,ph=0,fill=0,hold=false,fo=0,cr=new Uint8Array(14),down=false,sx=0,sy=0,px=0,py=0,sc=[],part=[],fin=0,go1=0,sq=new Spring(240,11),come=1,lidx=0,lidy=0,done=[],settle=0;const goal=.74;
  const big=kd==='pie';const L=()=>{const g=geo(big?'counter':'board'),W=g.rx?g.rx*2:g.w,r=big?g.rx*.78:Math.min(g.h*.44,(K.land?104:112)*K.z);return{g,W,x:big?g.x:(K.land?g.x-W*.12:g.x),y:big?g.y:g.y-(K.land?0:g.h*.02),r,ry:r*.88};};
  const name=()=>PH[ph];
  function next(v){part.push(v);ph++;fo=0;hold=false;down=false;settle=.001;if(ph>=PH.length){sc.push(avg(part));part=[];go1=.001;A.sfx.pop();vib(8);const l=L();K.good(l.x,l.y-l.ry*1.25,pick(kd==='taco'?['Crunchy!','Next one!','That’s a taco!']:['Pinched shut!','What a parcel!','Lovely!']));}}
  const rimP=(l,j)=>{const k=(j+.5)/14;if(kd==='pie'){const a=-PI/2+k*TAU;return{x:l.x+Math.cos(a)*l.r*.94,y:l.y+Math.sin(a)*l.ry*.94};}const a=k*PI;return{x:l.x+Math.cos(a)*l.r*.9,y:l.y+Math.sin(a)*l.ry*.9};};
  return{low:!K.land,len:big?.8:.3+n*(kd==='mince'?.2:.26),pace:1,upd(dt){const l=L();sq.upd(dt);come=Math.min(1,come+dt*4.5);if(settle){settle+=dt*5;if(settle>=1)settle=0;}
      if(hold&&name()==='fill'){fill=Math.min(1.12,fill+dt*(big?.62:1.05)*(1+.25*K.hard));if(Math.random()<dt*14)A.sfx.place('soft');}
      if(!down&&name()==='fold')fo=Math.max(0,fo-dt*4);
      if(go1){go1+=dt*3.2;if(go1>=1){done.push(1);i++;if(i>=n)fin=.001;else{ph=0;fill=0;fo=0;cr.fill(0);come=0;}go1=0;}}
      if(fin){fin+=dt;if(fin>.3)K.done(avg(sc),'Fill to the ring, then bring the edges together');}},
    down(x,y){const l=L();if(fin||go1||come<.6)return;down=true;sx=px=x;sy=py=y;const q=name();if(q==='fill'){if(dist(x,y,l.x,l.y)<l.r*1.25)hold=true;}else if(q==='crimp'||q==='rim')this.crimp(x,y);},
    crimp(x,y){const l=L();let any=0;for(let j=0;j<14;j++){if(cr[j])continue;const p=rimP(l,j);if(dist(x,y,p.x,p.y)<K.tol(24*K.z)){cr[j]=1;any=1;}}if(any){A.sfx.press();sq.hit(1);}let c0=0;for(let j=0;j<14;j++)c0+=cr[j];if(c0>=13){cr.fill(1);next(1);}},
    move(x,y){if(!down)return;const l=L(),q=name();if(q==='fold'){fo=clamp((y-sy)/(l.ry*1.55),0,1);if(fo>=1){A.sfx.fold();sq.hit(-7);next(clamp(1-Math.max(0,Math.abs(x-sx)-20*K.z)/(l.r*1.2),.5,1));}}
      else if(q==='lid'){lidx=x;lidy=y;}
      else if(q==='crimp'||q==='rim'){const st=Math.max(1,Math.ceil(dist(px,py,x,y)/(10*K.z)));for(let s=1;s<=st&&down;s++)this.crimp(lerp(px,x,s/st),lerp(py,y,s/st));}px=x;py=y;},
    up(x,y){const l=L(),q=name();if(q==='fill'&&hold){hold=false;if(fill<goal-K.tol(.2)){K.word('A little more!',l.x,l.y-l.ry*1.2,'#fff');}else{const v=near01(Math.abs(fill-goal),K.tol(.085));if(fill>goal+.22)K.ok(l.x,l.y-l.ry*1.2,'Nice and full!');next(Math.max(.45,v));}}
      else if(q==='lid'&&down){const d=dist(x,y,l.x,l.y);if(d<l.r*1.0||dist(x,y,sx,sy)<9*K.z){A.sfx.place('soft');sq.hit(-6);next(Math.max(.5,dist(x,y,sx,sy)<9*K.z?.95:near01(d,K.tol(20*K.z))));}}
      down=false;},
    q:()=>clamp((i+ph/PH.length)/n,.2,1)*.9,
    hand(k){const l=L(),q=name()||'fill';if(q==='fill')return{x:l.x,y:l.y,g:'hold'};if(q==='fold')return{x:l.x,y:lerp(l.y-l.ry*.85,l.y+l.ry*.85,eio(k)),g:'drag'};if(q==='lid'){const h=this.lid0(l);return{x:lerp(h.x,l.x,eio(k)),y:lerp(h.y,l.y,eio(k)),g:'drag'};}const p=rimP(l,clamp(Math.floor(k*14),0,13));return{x:p.x,y:p.y,g:'drag'};},
    lid0(l){return K.land?{x:l.x+l.r*2.1,y:l.y}:{x:l.x,y:Math.min(l.y+l.ry*1.9,K.A.y1-l.ry*.55)};},
    bot(dt){return this._b(dt);},_b:null,full:()=>fill>=goal||name()!=='fill',isRim:()=>name()==='crimp'||name()==='rim',isLid:()=>name()==='lid',busy:()=>!!(go1||fin||come<1||settle),
    draw(c){const l=L(),q=name(),pe=1-eback(come);paintScene(c,l.g);
      const fillc=kd==='taco'?BALL.beef:kd==='pie'?BALL.apple:kd==='mince'?BALL.fruit:BALL.veg,ds=kd==='taco'?['#ffe9b8','#f3cc82','#c99648']:['#fff6e0','#f6ddb0','#caa163'];
      /* finished ones wait on the side */
      if(!big)done.forEach((_,j)=>{const w=l.r*.62,x=K.land?l.g.x+l.W*.34:l.g.x+(j-(n-1)/2)*w*1.25,y=K.land?l.g.y+(j-(n-1)/2)*w*.92:l.g.y+l.g.h*.5+w*.62;foldPic(c,kd,x,y,w,ds,fillc);});
      const k=big?0:fin?1:go1?eio(Math.min(1,go1)):0,ox=pe*200*K.z+(big?0:0),s=1-k*.38;c.save();c.translate(l.x+ox,l.y+k*l.ry*.6);c.scale(s*(1+sq.x*.006),s*(1-sq.x*.006));c.globalAlpha=big?1:1-Math.max(0,k-.7)*3.3;
      const disc=(rx,ry,col,dy)=>{c.fillStyle=col[2];c.beginPath();c.ellipse(0,(dy||0)+4*K.z,rx,ry,0,0,TAU);c.fill();c.fillStyle=rg(c,-rx*.3,-ry*.35,4,rx*1.4,[[0,'#fffdf4'],[.35,col[0]],[1,col[1]]]);c.beginPath();c.ellipse(0,dy||0,rx,ry,0,0,TAU);c.fill();};
      const heap=(R,f)=>{const m=Math.round(6+f*18),kinds=kd==='pie'?['potato','strawberry','potato']:kd==='mince'?['strawberry','blueberry','orange']:kd==='taco'?['onion','pepper','avocado']:['mushroom','pepper','avocado','potato'];for(let j=0;j<m;j++){const a=j*2.4,d=R*Math.sqrt(j/24)*.84,x=Math.cos(a)*d,y=Math.sin(a)*d*.86-f*9*K.z*(1-d/R);if(kd==='taco'&&j%3)bakedPic(c,'meatball',x,y,R*.62,.62,{shadow:false,rot:a});else chunk(c,kinds[j%kinds.length],x,y,R*.46,a,j<12);}};
      const F=Math.max(0,fill);
      if(kd==='pie'||kd==='mince'){ART.shadow(c,3*K.z,l.ry*.2,l.r*1.12,l.ry*1.05,.4);disc(l.r*1.06,l.ry*1.06,['#ffdbe5','#f08fab','#a83c5c']);disc(l.r*.96,l.ry*.96,ds);c.fillStyle='rgba(150,95,40,.28)';c.beginPath();c.ellipse(0,2*K.z,l.r*.8,l.ry*.8,0,0,TAU);c.fill();
        if(F>0)heap(l.r*.78*Math.min(1,.35+F*.75),F);
        if(ph>=2||(ph>=PH.length)){if(kd==='pie'){disc(l.r*.95,l.ry*.95,ds,-5*K.z);c.strokeStyle='rgba(180,120,60,.45)';c.lineWidth=4*K.z;c.lineCap='round';for(let j=0;j<4;j++){const a=j*PI/2+.78;c.beginPath();c.moveTo(Math.cos(a)*l.r*.16,Math.sin(a)*l.ry*.16-5*K.z);c.lineTo(Math.cos(a)*l.r*.42,Math.sin(a)*l.ry*.42-5*K.z);c.stroke();}}else{shapePath(c,'star',0,-1*K.z,l.r*.78);c.fillStyle=ds[2];c.fill();shapePath(c,'star',0,-6*K.z,l.r*.78);c.fillStyle=lg(c,-l.r*.5,-l.r*.5,l.r*.5,l.r*.5,[[0,ds[0]],[1,ds[1]]]);c.fill();}}
        for(let j=0;j<14;j++)if(cr[j]&&kd==='pie'){const p=rimP({x:0,y:-4*K.z,r:l.r,ry:l.ry},j);c.fillStyle='rgba(170,110,50,.5)';c.beginPath();c.ellipse(p.x,p.y,11*K.z,7*K.z,Math.atan2(p.y,p.x)+PI/2,0,TAU);c.fill();c.fillStyle='rgba(255,250,235,.7)';c.beginPath();c.ellipse(p.x-1.5*K.z,p.y-3*K.z,8*K.z,3*K.z,Math.atan2(p.y,p.x)+PI/2,0,TAU);c.fill();}}
      else{ART.shadow(c,3*K.z,l.ry*.16,l.r*1.05,l.ry,.35);const folded=ph>=2||(PH[ph]===undefined);
        if(folded){halfMoon(c,l.r,l.ry,ds,1,kd,fillc);if(kd==='dumpling')for(let j=0;j<14;j++){const p=rimP({x:0,y:0,r:l.r,ry:l.ry},j);if(cr[j]){c.fillStyle='rgba(170,120,60,.45)';c.beginPath();c.ellipse(p.x,p.y,10*K.z,6*K.z,Math.atan2(p.y,p.x)+PI/2,0,TAU);c.fill();c.fillStyle='#fffaf0';c.beginPath();c.ellipse(p.x-1*K.z,p.y-3*K.z,8*K.z,3.4*K.z,Math.atan2(p.y,p.x)+PI/2,0,TAU);c.fill();}}}
        else{disc(l.r,l.ry,ds);if(kd==='taco'){c.fillStyle='rgba(170,110,40,.18)';for(let j=0;j<9;j++){const a=j*2.4,d=.75*Math.sqrt(HR[j+5]);c.beginPath();c.ellipse(Math.cos(a)*l.r*d,Math.sin(a)*l.ry*d,l.r*.07,l.r*.05,0,0,TAU);c.fill();}}
          if(F>0)heap(l.r*.56*Math.min(1,.3+F*.8),F);if(q==='fold'&&fo>0)halfMoon(c,l.r,l.ry,ds,fo,kd,fillc,true);}}
      c.restore();
      if(!go1&&!fin&&come>=1){if(q==='fill'){const rr0=(kd==='pie'||kd==='mince'?l.r*.78:l.r*.56),R=rr0*Math.min(1,.35+goal*.75)*1.12,inb=Math.abs(fill-goal)<K.tol(.085);c.strokeStyle=inb?'#7ddc4f':'#ff4f86';c.lineWidth=(inb?6:4)*K.z;c.setLineDash([9*K.z,8*K.z]);c.beginPath();c.ellipse(l.x,l.y,R,R*.88,0,0,TAU);c.stroke();c.setLineDash([]);ringBar(c,l.x,l.y,l.r*1.18,l.ry*1.18,Math.min(1,fill/goal));}
        else if(q==='fold'){for(let j=0;j<3;j++){const u=((K.t*1.4+j/3)%1);c.globalAlpha=Math.sin(u*PI)*.9;c.strokeStyle='#ff4f86';c.lineWidth=8*K.z;c.lineCap='round';c.lineJoin='round';const y=lerp(l.y-l.ry*.8,l.y+l.ry*.7,u);c.beginPath();c.moveTo(l.x-22*K.z,y-11*K.z);c.lineTo(l.x,y+8*K.z);c.lineTo(l.x+22*K.z,y-11*K.z);c.stroke();}c.globalAlpha=1;}
        else if(q==='lid'){const h=this.lid0(l),x=down?lidx||h.x:h.x,y=down?lidy||h.y:h.y;c.strokeStyle='#ff4f86';c.lineWidth=4*K.z;c.setLineDash([9*K.z,8*K.z]);c.beginPath();c.ellipse(l.x,l.y,l.r*.9,l.ry*.9,0,0,TAU);c.stroke();c.setLineDash([]);const R=l.r*(big?.95:.78)*(down?1.04:.8);ART.shadow(c,x+6*K.z,y+(down?24:9)*K.z,R,R*.85,.3);if(kd==='pie'){c.fillStyle=ds[2];el(c,x,y+4*K.z,R,R*.88);c.fill();c.fillStyle=rg(c,x-R*.3,y-R*.3,4,R*1.4,[[0,'#fffdf4'],[.35,ds[0]],[1,ds[1]]]);el(c,x,y,R,R*.88);c.fill();}else{shapePath(c,'star',x,y+4*K.z,R);c.fillStyle=ds[2];c.fill();shapePath(c,'star',x,y,R);c.fillStyle=lg(c,x-R*.5,y-R*.5,x+R*.5,y+R*.5,[[0,ds[0]],[1,ds[1]]]);c.fill();}}
        else for(let j=0;j<14;j++){if(cr[j])continue;const p=rimP(l,j);c.fillStyle='#fff';c.strokeStyle='#ff4f86';c.lineWidth=2.5*K.z;c.beginPath();c.arc(p.x,p.y,(5+Math.sin(K.t*6+j)*1)*K.z,0,TAU);c.fill();c.stroke();}}
      }};};
/* the half that comes over: k 0 flat behind .. 1 lying on the front edge */
function halfMoon(c,r,ry,ds,k,kd,fc,open){const e=lerp(-1,1,k),h=ry*e;c.save();if(!open){/* lower half of the round, plump */c.fillStyle=ds[2];c.beginPath();c.ellipse(0,5*LY.s,r,ry,0,0,PI);c.closePath();c.fill();if(kd==='taco'){for(let j=0;j<9;j++){const x=(j-4)/4.6*r*.82;ball(c,x,-r*.08*Math.cos((j-4)*.35)-3*LY.s,r*.16,r*.15,j%3===1?'#e6f7b0,#8fcf55,#4c8a2c':j%3===2?'#ffb3a0,#e84a32,#9c2417':fc);}}
    c.fillStyle=rg(c,-r*.25,ry*.1,4,r*1.3,[[0,'#fffdf4'],[.35,ds[0]],[1,ds[1]]]);c.beginPath();c.ellipse(0,0,r,ry,0,0,PI);c.quadraticCurveTo(0,kd==='taco'?-r*.1:-r*.3,r,0);c.closePath();c.fill();c.strokeStyle='rgba(180,120,60,.35)';c.lineWidth=2.5*LY.s;c.beginPath();c.ellipse(0,0,r*.8,ry*.78,0,.25,PI-.25);c.stroke();}
  else{c.fillStyle='rgba(120,70,30,.2)';c.beginPath();c.ellipse(0,6*LY.s,r,Math.abs(h)*1.02,0,h>0?0:PI,h>0?PI:TAU);c.fill();c.fillStyle=k<.5?ds[1]:rg(c,-r*.25,h*.3,4,r*1.3,[[0,'#fffdf4'],[.4,ds[0]],[1,ds[1]]]);c.beginPath();c.ellipse(0,0,r,Math.max(2,Math.abs(h)),0,h>0?0:PI,h>0?PI:TAU);c.quadraticCurveTo(0,-Math.sin(k*PI)*r*.32,h>0?r:-r,0);c.closePath();c.fill();}
  c.restore();}
function foldPic(c,kd,x,y,w,ds,fc){ART.shadow(c,x,y+w*.16,w*.52,w*.3,.32);c.save();c.translate(x,y);if(kd==='mince'){const R=w*.5;c.fillStyle='#f08fab';el(c,0,3*LY.s,R,R*.88);c.fill();c.fillStyle=ds[1];el(c,0,0,R*.92,R*.8);c.fill();ball(c,0,0,R*.7,R*.6,fc);shapePath(c,'star',0,-2*LY.s,R*.72);c.fillStyle=ds[0];c.fill();c.strokeStyle=ds[2];c.lineWidth=1.5*LY.s;c.stroke();}else{c.translate(0,-w*.16);halfMoon(c,w*.5,w*.44,ds,1,kd,fc);}c.restore();}
/* the good cook's hands for fill and fold need to see inside the step, so they are attached here */
{const mk=STEP.fold;STEP.fold=(o,K)=>{const s=mk(o,K);
  s._b=strokes(()=>{if(s.busy())return null;const h0=s.hand(0),h1=s.hand(.999);if(!h0)return null;if(h0.g==='hold')return{p:[{x:h0.x,y:h0.y}],until:t=>s.full()||t>3,gap:.25};if(s.isRim()){const P=[];for(let i=0;i<=14;i++){const q=s.hand(i/14.01);P.push({x:q.x,y:q.y});}return{p:P,t:.75,gap:.2};}return{p:[{x:h0.x,y:h0.y},{x:h1.x,y:h1.y},{x:h1.x,y:h1.y+(s.isLid()?0:14*LY.s)}],t:.42,gap:.25};});return s;};}
/* ===== SKEWER: slide them on in the right order ===== */
const SKP={chicken:'#fff0dc,#f1cfa2,#b98646',pepper:'#ff9a80,#e8402e,#8f1c12',onion:'#fff9fb,#ecd3e4,#a87fa0',mushroom:'#fff7ec,#dcc3a5,#8f6f50',strawberry:'#ff9aa6,#e8304a,#8f1428',banana:'#fffbe2,#f6e08c,#c0983c',blueberry:'#9aa8f0,#4556c4,#232c78',orange:'#ffdf9a,#ff9f2a,#b85f08'};
const SKN={pepper:['pepper.slice',1.15],onion:['onion.slice',1.1],mushroom:['mushroom.slice',1.1],banana:['banana.slice',1.05],orange:['orange.slice',1.1],chicken:['chicken.bit',1.1]};
STEP.skewer=(o,K)=>{const ord=o.order,n=o.n||2,all=Object.keys(SKP).filter(k=>ord.includes(k)),pool=[];const extra=all.length<4?['mushroom','pepper','onion'].filter(k=>!all.includes(k)).slice(0,1):[];const kinds=shuf([...all,...extra],K.rn);let st=0,on2=[],dn=[],drag=null,miss=0,fly=null,fin=0,go1=0,sh=new Spring(300,9),t1=0,sq=new Spring(260,11),cor=0;
  const L=()=>{const g=geo('board'),y=g.y-g.h*(K.land?.2:.12),x0=g.x-g.w*.46,x1=g.x+g.w*.46,sz=(K.land?46:52)*K.z,ty=K.land?g.y+g.h*.3:Math.min(g.y+g.h*.5+70*K.z,K.A.y1-52*K.z);return{g,y,x0,x1,sz,ty,tw:Math.min(K.A.w/kinds.length,84*K.z)};};
  const tp=(l,j)=>({x:l.g.x+(j-(kinds.length-1)/2)*l.tw,y:l.ty+Math.sin(t1*2+j*1.4)*4*K.z}),sp=(l,j)=>({x:l.x0+l.sz*(.9+j*.98),y:l.y});
  function put(k,x,y){const l=L();if(k===ord[on2.length]){fly={k,x,y,t:0,j:on2.length};on2.push(k);cor++;return true;}miss++;sh.hit(9);A.sfx.buzz();K.ok(l.g.x,l.y-l.sz*1.2,'Look at the card');return false;}
  return{low:1,len:.35+n*ord.length*.075,pace:1.1,upd(dt){t1+=dt;sh.upd(dt);sq.upd(dt);if(fly){fly.t+=dt*4.6;if(fly.t>=1){fly=null;A.sfx.skewer();sq.hit(5);vib(8);const l=L(),p=sp(l,on2.length-1);FX.burst(p.x,p.y,4,'#fff6d8','spark',.6);if(on2.length>=ord.length){go1=.001;K.good(l.g.x,l.y-l.sz*1.2,pick(['A full stick!','So colourful!','Just right!']));}}}
      if(go1){go1+=dt*2.4;if(go1>=1){go1=0;dn.push(on2);on2=[];st++;if(st>=n)fin=.001;}}if(fin){fin+=dt;if(fin>.3)K.done(clamp(1-miss*.16,.4,1),'Follow the little card, left to right');}},
    down(x,y){const l=L();if(fin||go1||fly)return;let b=-1,bd=l.tw*.62;kinds.forEach((k,j)=>{const p=tp(l,j),d=dist(x,y,p.x,p.y);if(d<bd){bd=d;b=j;}});if(b>=0){drag={k:kinds[b],x,y,mx:0,j:b};A.sfx.pop();}},
    move(x,y){if(!drag)return;drag.mx+=dist(x,y,drag.x,drag.y);drag.x=x;drag.y=y;},
    up(x,y,cx){if(!drag)return;const d=drag;drag=null;if(cx)return;const l=L();if(d.mx<14*K.z||y<l.ty-l.sz*.6)put(d.k,x,y);},
    q:()=>clamp((st+on2.length/ord.length)/n,.2,1)*clamp(1-miss*.1,.5,1),
    hand(k){const l=L(),j=kinds.indexOf(ord[Math.min(on2.length,ord.length-1)]),p=tp(l,j),q=sp(l,on2.length),e=eio(clamp(k*1.2,0,1));return{x:lerp(p.x,q.x,e),y:lerp(p.y,q.y,e),g:'drag'};},
    bot:strokes(()=>{if(fin||go1||fly)return null;const l=L(),j=kinds.indexOf(ord[on2.length]);if(j<0)return null;const p=tp(l,j),q=sp(l,on2.length);return{p:[p,{x:(p.x+q.x)/2,y:(p.y+q.y)/2},q],t:.32,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);const pc=(k,x,y,s,a)=>chunk(c,k,x,y,s*1.12,a||0);
      const stick=(y,al)=>{c.globalAlpha=al;c.strokeStyle='rgba(90,42,20,.25)';c.lineWidth=7*K.z;c.lineCap='round';c.beginPath();c.moveTo(l.x0,y+5*K.z);c.lineTo(l.x1,y+5*K.z);c.stroke();c.strokeStyle='#c98d4a';c.lineWidth=6*K.z;c.beginPath();c.moveTo(l.x0,y);c.lineTo(l.x1,y);c.stroke();c.strokeStyle='#ecc084';c.lineWidth=2.4*K.z;c.beginPath();c.moveTo(l.x0,y-1.4*K.z);c.lineTo(l.x1,y-1.4*K.z);c.stroke();c.globalAlpha=1;};
      dn.forEach((d,r)=>{const y=l.y-(K.land?.0:0)+l.sz*1.05*(r+1)*.86;c.save();c.translate(l.g.x*.16,y*.16);c.scale(.84,.84);stick(y,1);d.forEach((k,j)=>pc(k,sp(l,j).x,y,l.sz));c.restore();});
      const e=go1?eio(go1):0,y0=l.y+e*l.sz*.9;stick(y0,1);on2.forEach((k,j)=>{const p=sp(l,j),s=l.sz*(j===on2.length-1?1+sq.x*.012:1);if(fly&&fly.j===j){const q=eo(clamp(fly.t,0,1));pc(k,lerp(fly.x,p.x,q),lerp(fly.y,p.y,q),l.sz,(1-q)*1.5);}else pc(k,p.x,y0,s);});
      if(!go1&&!fin){const p=sp(l,on2.length+(fly?0:0));if(on2.length<ord.length){c.strokeStyle='#ff4f86';c.lineWidth=3.5*K.z;c.setLineDash([7*K.z,7*K.z]);c.beginPath();c.arc(p.x,l.y,l.sz*.54,0,TAU);c.stroke();c.setLineDash([]);}}
      /* the card with the order */
      const cw=ord.length*30*K.z+26*K.z,cx0=l.g.x+sh.x*.8,cy=K.land?l.g.y-l.g.h*.5-4*K.z:l.g.y-l.g.h*.5-34*K.z;c.fillStyle='rgba(74,37,17,.2)';rr(c,cx0-cw/2,cy-21*K.z+3*K.z,cw,42*K.z,16*K.z);c.fill();c.fillStyle='#fffaf0';rr(c,cx0-cw/2,cy-21*K.z,cw,42*K.z,16*K.z);c.fill();
      ord.forEach((k,j)=>{const x=cx0+(j-(ord.length-1)/2)*30*K.z,ok=j<on2.length;if(j===on2.length&&!go1){c.fillStyle='#ffe08a';c.beginPath();c.arc(x,cy,17*K.z,0,TAU);c.fill();}c.globalAlpha=ok?.35:1;pc(k,x,cy-1*K.z,23*K.z);c.globalAlpha=1;});
      kinds.forEach((k,j)=>{const p=tp(l,j),nx=k===ord[on2.length];c.fillStyle='rgba(255,250,240,.92)';c.beginPath();c.ellipse(p.x,p.y+5*K.z,l.tw*.46,l.tw*.4,0,0,TAU);c.fill();if(drag&&drag.j===j)return;pc(k,p.x,p.y,l.sz*(nx?1+.06*Math.sin(t1*6):1));});
      if(drag)pc(drag.k,drag.x,drag.y-8*K.z,l.sz*1.15);}};};
/* ===== DIP: dunk, wait, lift ===== */
STEP.dip=(o,K)=>{const n=(o.n||2)*2,f=o.f||'bread';let i=0,down=false,px=0,py=0,inn=0,soak=0,sc=[],fin=0,out=0,sq=new Spring(200,10),lift=0,wet=[0,0],rip=0,x0=0,y0=0,dripT=0;const goal=1,tmax=1.5;
  const L=()=>{const g=geo('bowl',{dy:K.land?.02:.06}),w=g.rx*1.12;return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry,w,hx:K.land?g.x-g.rx*2.05:g.x,hy:K.land?g.y:Math.max(K.A.y0+w*.5,g.y-g.ry-w*.62)};};
  function leave(){const l=L(),v=near01(Math.abs(soak-goal),K.tol(.2));sc.push(Math.max(.4,v));out=.001;A.sfx.plop('water');if(v>.9)K.good(l.x,l.y-l.ry*1.3,pick(['Soaked just right!','Lovely!','Drip, drip!']));else K.ok(l.x,l.y-l.ry*1.3,soak<goal?'A moment longer':'Nice and eggy!');wet[i%2]=1;}
  return{len:.35+n*.17,pace:1.7,upd(dt){const l=L();sq.upd(dt);rip=Math.max(0,rip-dt*1.6);const isIn=down&&!out&&Math.abs(px-l.x)<l.rx*.75&&Math.abs(py-l.y)<l.ry*.85;if(isIn&&!inn){inn=1;soak=0;sq.hit(-5);A.sfx.plop('dough');rip=1;FX.burst(l.x,l.y,9,'#fbd368','drop',.9);vib(8);}
      if(inn&&isIn&&!out){soak+=dt/1.05*(1+.2*K.hard);if(soak>tmax){inn=0;leave();}}else if(inn&&!out&&!isIn){if(soak>.35){inn=0;leave();}else{inn=0;soak=0;}}
      if(out){out+=dt*2.7;dripT+=dt;if(dripT>.07){dripT=0;FX.add('drop',l.x+(Math.random()-.5)*l.w*.6,l.y-l.ry*.5,0,60*K.z,900*K.z,.35,4*K.z,'#fbd368');}if(out>=1){out=0;i++;soak=0;if(i%2===0)wet=[0,0];if(i>=n)fin=.001;}}
      K.loop('tap',0);if(fin){fin+=dt;if(fin>.3)K.done(avg(sc),'Lift it when the ring is full');}},
    down(x,y){if(fin)return;down=true;px=x;py=y;},move(x,y){px=x;py=y;},up(){down=false;},q:()=>sc.length?avg(sc)*(.4+.6*i/n):.25,
    hand(k){const l=L(),e=k<.3?eio(k/.3):k>.8?1-eio((k-.8)/.2):1;return{x:lerp(l.hx,l.x,e),y:lerp(l.hy,l.y,e),g:'drag'};},
    bot:strokes(()=>{if(fin||out)return null;const l=L();return{p:[{x:l.hx,y:l.hy}],go:t=>{const e=clamp(t/.18,0,1);return{x:lerp(l.hx,l.x,e),y:lerp(l.hy,l.y,e)};},until:t=>soak>=goal||out>0||t>4,gap:.2};}),
    draw(c){const l=L();paintScene(c,l.g);ART.liquid(c,o.c||'eggwash',l.x,l.y,l.rx,l.ry,{t:K.t,ang:K.t*.1});if(rip>0){c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=4*K.z;for(let j=0;j<2;j++){const p=clamp(1-rip+j*.25,0,1);c.globalAlpha=(1-p)*.8;c.beginPath();c.ellipse(l.x,l.y,l.rx*(.5+.45*p),l.ry*(.5+.45*p),0,0,TAU);c.stroke();}c.globalAlpha=1;}
      let x=l.hx,y=l.hy,s=1,rot=0,sy=1;if(out){const e=eio(Math.min(1,out));x=lerp(l.x,l.hx,e);y=lerp(l.y,l.hy,e)-Math.sin(e*PI)*30*K.z;sy=Math.cos(e*PI);if(Math.abs(sy)<.1)sy=.1;sy=Math.abs(sy);}else if(down){x=lerp(l.hx,px,inn?1:.9);y=lerp(l.hy,py,inn?1:.9);if(inn){x=lerp(x,l.x,.7);y=lerp(y,l.y,.7);}}else y+=Math.sin(K.t*2.4)*5*K.z;
      const q=wet[i%2]||0;c.save();if(inn&&!out){c.globalAlpha=.9;}if(f!=='bread'&&CHUNK[f]){const R0=l.w*.55;c.translate(x,y+sq.x*1.5-(inn?0:12*K.z));c.scale(1+sq.x*.006,sy);chunk(c,f,0,0,R0,.2,!inn);if(q){c.beginPath();c.rect(-R0,R0*.02,R0*2,R0);c.clip();c.filter='none';c.globalAlpha=.93;c.fillStyle=rg(c,-R0*.2,R0*.1,4,R0*.8,[[0,'#8a4c26'],[1,'#3c1a08']]);c.beginPath();c.moveTo(-R0*.47,-R0*.06);c.bezierCurveTo(-R0*.4,R0*.4,-R0*.1,R0*.55,0,R0*.58);c.bezierCurveTo(R0*.1,R0*.55,R0*.4,R0*.4,R0*.47,-R0*.06);c.quadraticCurveTo(R0*.2,R0*.14,0,R0*.02);c.quadraticCurveTo(-R0*.2,R0*.16,-R0*.47,-R0*.06);c.fill();glint(c,-R0*.2,R0*.2,R0*.07,R0*.13,.5,.5);}}else ART.cook(c,'toast',x,y+sq.x*1.5,l.w*(inn?.97:1),q||inn?.12+.1*Math.min(1,soak+q):0,{shadow:!inn,sy,sx:1+sq.x*.006,lift:inn?0:12*K.z});c.restore();
      if(inn&&!out){c.save();c.globalAlpha=.42;c.beginPath();c.rect(l.x-l.rx,l.y-l.ry,l.rx*2,l.ry*2);c.clip();ART.liquid(c,o.c||'eggwash',l.x,l.y,l.rx*.99,l.ry*.99,{t:K.t});c.restore();
        const ok=Math.abs(soak-goal)<K.tol(.2);c.lineCap='round';c.strokeStyle='rgba(255,255,255,.6)';c.lineWidth=11*K.z;c.beginPath();c.ellipse(l.x,l.y,l.w*.4,l.w*.35,0,0,TAU);c.stroke();c.strokeStyle=ok?'#7ddc4f':soak>goal?'#ff9d50':'#ffb62e';c.beginPath();c.ellipse(l.x,l.y,l.w*.4,l.w*.35,0,-PI/2,-PI/2+TAU*Math.min(1,soak));c.stroke();if(ok)label(c,'Lift!',l.x,l.y,34*K.z,'#fff');}
      pipsRow(c,l.x,l.y+l.ry*1.42,n,i);}};};
