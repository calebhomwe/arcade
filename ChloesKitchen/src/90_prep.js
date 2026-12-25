/* ---------- steps 1: getting things ready ----------
   slice · peel · grate · wash · crack · squeeze · mash */
const FW={cuke:.94,carrot:.94,banana:.84,tomato:.6,onion:.58,strawberry:.5,avocado:.62,cheese:.72,lettuce:.7,apple:.58,pepper:.62,mushroom:.56,lemon:.6,orange:.58,bread:.66,sandwich:.62,chocolate:.72,potato:.68};
const JUICE={tomato:'#ff6a4d',strawberry:'#ff5d78',cuke:'#bfe89a',onion:'#f3e2f0',lemon:'#ffe768',orange:'#ffb340',apple:'#f6f0c0',pepper:'#ff7a5c',carrot:'#ff9d3c',avocado:'#cfe08a',banana:'#fff0b8',lettuce:'#a8de8f',cheese:'#ffd76e',sandwich:'#e9b264',chocolate:'#6a3a20',mushroom:'#e9d8c2',pizza:'#ffcf5a',potato:'#f4dd97'};
const SKIN={potato:['#b98a52','#f6e2a8'],apple:['#d8352f','#fff4cf'],orange:['#ff9a1f','#ffe9c4'],carrot:['#e0761c','#ffb766'],cuke:['#3f8f3a','#dff3bd']};
/* ===== SLICE: swipe through the marks. pat: line, dice (then across), beat (on the pulse), wheel (a round thing) ===== */
STEP.slice=(o,K)=>{
  if(o.pat==='wheel')return sliceWheel(o,K);
  const f=o.f,n=o.n||5,dice=o.pat==='dice',beat=o.pat==='beat',mk=[],used=[],cuts=[],sc=[];
  for(let i=0;i<n;i++){mk.push((i+1)/(n+1)+(K.hard>.35?(K.rn()-.5)*.25/(n+1):0));used.push(false);}
  let open=0,fin=0,topple=0,down=false,tr=[],ex=0,ey=0,ext=0,dir=0,cross=null,thud=new Spring(420,16),flash=0,fx=0,pass=0,rows=[],rm=[1/4,2/4,3/4],snap=null,bt=0,heap=0,hop=new Spring(200,11);
  const per=lerp(.78,.58,K.hard);
  const L=()=>{const g=geo('board'),nm=f,r=ART.size(ART.known(nm+'.whole')?nm+'.whole':nm).r;let w=g.w*(FW[f]||.62),h=w*r;const mx=g.h*.8;if(h>mx){w*=mx/h;h=mx;}return{g,x:g.x,y:g.y,w,h};};
  const gap=l=>{const c=cuts.length+1;return Math.min(l.w*.05,l.w*.32/Math.max(1,c))*open;};
  const mx=(l,g)=>l.x-l.w/2+g*l.w+(cuts.filter(v=>v<g).length-cuts.length/2)*gap(l);
  const nxt=()=>used.indexOf(false);
  const ph=()=>((bt/per)%1);                               /* 0 = the ring has just closed */
  function cut(x){const l=L();let b=-1,bd=1e9;mk.forEach((g,i)=>{if(used[i])return;const d=Math.abs(x-mx(l,g));if(d<bd){bd=d;b=i;}});if(b<0)return;
    if(x<l.x-l.w*.56||x>l.x+l.w*.56){K.ok(x,l.y-l.h*.6,'On the food');return;}
    const win=K.tol(10*K.z,'knife');let v=near01(bd,win);if(beat){const p=ph(),te=Math.min(p,1-p)*per;v=v*.45+.55*near01(te,K.tol(.085));}
    const at=clamp(mk[b]+clamp(x-mx(l,mk[b]),-l.w*.4/(n+1),l.w*.4/(n+1))/l.w,.02,.98);used[b]=true;cuts.push(at);sc.push(Math.max(.3,v));if(!K.s.sandbox)S.st.cuts++;
    chopFx(x,l);if(v>.92)K.good(x,l.y-l.h*.78);else if(v<.45)K.ok(x,l.y-l.h*.78,beat?'Wait for the ring':'Near!');
    if(cuts.length>=n){if(dice){pass=1;fin=0;}else fin=.001;}}
  function chopFx(x,l){flash=1;fx=x;thud.hit(26);A.sfx.chop(f);vib(8);K.shake(1.6);FX.burst(x,l.y,7,JUICE[f]||'#ffd9a0',/bread|sandwich|cheese|chocolate/.test(f)?'crumb':'drop',.7);}
  function rowCut(y){const l=L();let b=-1,bd=1e9;rm.forEach((g,i)=>{if(rows.includes(i))return;const d=Math.abs(y-(l.y-l.h/2+g*l.h));if(d<bd){bd=d;b=i;}});if(b<0)return;
    if(Math.abs(y-l.y)>l.h*.62){K.ok(l.x,l.y-l.h*.7,'Across the pieces');return;}
    const v=near01(bd,K.tol(11*K.z,'knife'));rows.push(b);sc.push(Math.max(.3,v));chopFx(l.x,l);if(v>.92)K.good(l.x,l.y-l.h*.78);if(rows.length>=rm.length)fin=.001;}
  return{len:dice?1.35:beat?1.25:n/6+.2,pace:beat?.8:.85,
    upd(dt){bt+=dt;open=lerp(open,cuts.length?1:0,1-Math.pow(.002,dt));thud.upd(dt);hop.upd(dt);if(flash>0)flash=Math.max(0,flash-dt*5);
      if(pass===1&&!snap){snap=document.createElement('canvas');const l=L(),d=LY.dpr;snap.width=l.w*1.3*d;snap.height=l.h*1.2*d;const c=snap.getContext('2d');c.setTransform(d,0,0,d,0,0);ART.cut(c,f,l.w*.65,l.h*.6,l.w,cuts,{open:1});snap.l={w:l.w*1.3,h:l.h*1.2};}
      if(fin>0){fin+=dt;if(dice)heap=clamp(fin/.4,0,1);else if(ART.known(f+'.slice')&&n>3)topple=clamp((fin-.05)/.45,0,1);if(fin>.62)K.done(avg(sc),beat?'Cut when the ring closes':'Follow the marks for even slices');}},
    down(x,y){down=true;tr=[x,y];ex=x;ey=y;ext=pass?x:y;dir=0;cross=null;},
    move(x,y){if(!down)return;tr.push(x,y);if(tr.length>28)tr.splice(0,2);const l=L(),a=pass?x:y,pa=pass?ex:ey,d=Math.sign(a-pa);
      if(d&&d!==dir){dir=d;ext=pa;cross=null;}
      const mid=pass?l.x:l.y;if((pa<mid)!==(a<mid)){const k=(mid-pa)/((a-pa)||1);cross=pass?lerp(ey,y,k):lerp(ex,x,k);}
      const need=(pass?l.w:l.h)*.62;if(cross!==null&&Math.abs(a-ext)>need&&fin===0){pass?rowCut(cross):cut(cross);cross=null;ext=a;dir=0;}
      ex=x;ey=y;},
    up(){down=false;tr=[];},
    q:()=>sc.length?avg(sc)*(.5+.5*sc.length/(n+(dice?3:0))):.3,
    hand(k){const l=L();if(pass){const i=rm.findIndex((_,j)=>!rows.includes(j)),y=l.y-l.h/2+rm[Math.max(0,i)]*l.h;return{x:lerp(l.x-l.w*.62,l.x+l.w*.62,eio(k)),y,g:'swipe'};}
      const i=nxt();if(i<0)return null;return{x:mx(l,mk[i]),y:lerp(l.y-l.h*.75,l.y+l.h*.75,eio(clamp(k*1.3,0,1))),g:'swipe'};},
    bot:strokes(()=>{const l=L();if(fin)return null;if(pass){const i=rm.findIndex((_,j)=>!rows.includes(j));if(i<0)return null;const y=l.y-l.h/2+rm[i]*l.h;return{p:[{x:l.x-l.w*.6,y},{x:l.x+l.w*.6,y}],t:.14,gap:.12};}
      const i=nxt();if(i<0)return null;const x=mx(l,mk[i]);if(beat){const w=(1-ph())*per-.07;if(w>.03)return{p:[{x,y:l.y-l.h*.8}],t:w,gap:0,go:t=>({x,y:l.y-l.h*.8}),until:t=>false||t>=w}&&{p:[{x,y:l.y-l.h*.8},{x,y:l.y-l.h*.8},{x,y:l.y+l.h*.75}],go:t=>({x,y:t<w?l.y-l.h*.8:lerp(l.y-l.h*.8,l.y+l.h*.75,clamp((t-w)/.1,0,1))}),until:t=>t>w+.11,gap:.05};}
      return{p:[{x,y:l.y-l.h*.75},{x,y:l.y+l.h*.75}],t:.12,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);const dy=thud.x*.12*K.z;c.save();c.translate(0,dy);
      if(heap>0&&snap){/* the little pieces jump into a heap */
        const cs=[0,...cuts.slice().sort((a,b)=>a-b),1],cn=cs.length-1,rn2=rm.length+1,g2=gap(l);ART.shadow(c,l.x,l.y+l.h*.16,l.w*.5,l.h*.36,.35);let q=0;
        for(let j=0;j<rn2;j++)for(let i=0;i<cn;i++){q++;const w=(cs[i+1]-cs[i])*l.w,h=l.h/rn2,sx=l.x-l.w/2+cs[i]*l.w+(i-(cn-1)/2)*g2+w/2,sy=l.y-l.h/2+(j+.5)*h+(j-1.5)*l.h*.05,e=eo(heap),
            tx=l.x+(HR[q]-.5)*l.w*.74*(1-Math.abs(j-1.5)*.1),ty=l.y+(HR[q+90]-.42)*l.h*.62,x=lerp(sx,tx,e),y=lerp(sy,ty,e)-Math.sin(heap*PI)*(24+40*HR[q+40])*K.z;
          const d=LY.dpr,ox=(x0=>x0)(snap.l.w/2+(sx-l.x)),oy=snap.l.h/2+(-l.h/2+(j+.5)*h);if(w<2)continue;
          c.save();c.translate(x,y);c.rotate((HR[q+150]-.5)*2.4*e);c.drawImage(snap,(ox-w/2)*d,(oy-h/2)*d,w*d,h*d,-w/2,-h/2,w,h);c.restore();}}
      else if(pass&&snap){const cs=[0,...rows.map(i=>rm[i]).sort((a,b)=>a-b),1],d=LY.dpr,m=cs.length-1;ART.shadow(c,l.x,l.y+l.h*.22,l.w*.56,l.h*.42,.3);
        for(let i=0;i<m;i++){const o0=snap.l.h/2-l.h/2,y0=i?o0+cs[i]*l.h:0,y1=i<m-1?o0+cs[i+1]*l.h:snap.l.h,off=(i-(m-1)/2)*l.h*.05;c.drawImage(snap,0,y0*d,snap.width,(y1-y0)*d,l.x-snap.l.w/2,l.y-snap.l.h/2+y0+off,snap.l.w,y1-y0);}
        rm.forEach((g,i)=>{if(rows.includes(i))return;const y=l.y-l.h/2+g*l.h,nx=i===rm.findIndex((_,j)=>!rows.includes(j));dash(c,l.x-l.w*.64,y,l.x+l.w*.64,y,nx,K.t);});}
      else{const i=nxt();ART.cut(c,f,l.x,l.y,l.w,cuts,{h:l.h,open:open*(1+.6*topple),done:topple,marks:fin?[]:mk.filter((_,j)=>!used[j]),next:0,t:K.t});
        if(beat&&i>=0&&!fin){const x=mx(l,mk[i]),p=ph(),y=l.y-l.h*.6-9;c.strokeStyle='#fff';c.lineWidth=4*K.z;c.globalAlpha=.35+.65*p;c.beginPath();c.arc(x,y,lerp(46,9,p)*K.z,0,TAU);c.stroke();c.globalAlpha=1;}}
      c.restore();
      if(flash>0){c.globalAlpha=flash*.8;c.strokeStyle='#fff';c.lineWidth=(2+6*flash)*K.z;c.beginPath();if(pass){c.moveTo(l.x-l.w*.6,ey);c.lineTo(l.x+l.w*.6,ey);}else{c.moveTo(fx,l.y-l.h*.6);c.lineTo(fx,l.y+l.h*.6);}c.stroke();c.globalAlpha=1;}
      if(tr.length>3){c.strokeStyle='rgba(255,255,255,.5)';c.lineCap='round';c.lineJoin='round';c.lineWidth=7*K.z;c.beginPath();c.moveTo(tr[0],tr[1]);for(let i=2;i<tr.length;i+=2)c.lineTo(tr[i],tr[i+1]);c.stroke();}
      if(down)ART.tool(c,'knife',ex,ey,150*K.z,{shadow:true,rot:pass?.9:0});}};};
function dash(c,x0,y0,x1,y1,on2,t){c.save();c.lineCap='round';c.setLineDash([9*LY.s,9*LY.s]);c.lineDashOffset=-t*26;c.strokeStyle='rgba(90,34,12,.35)';c.lineWidth=on2?6.5:4;c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.strokeStyle=on2?'#fff':'rgba(255,255,255,.72)';c.lineWidth=on2?4:2.4;c.stroke();c.restore();
  if(on2){const k=.5+.5*Math.sin(t*6);c.fillStyle='#ff4f86';c.beginPath();c.arc(x0,y0,(6+k*2)*LY.s,0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=2.5*LY.s;c.stroke();}}
/* a pizza or a cake: swipe right across, through the middle */
function sliceWheel(o,K){const n=o.n||4,an=[],used=[],sc=[],cut=[];for(let i=0;i<n;i++){an.push(i*PI/n+PI/2);used.push(false);}
  let down=false,sx=0,sy=0,ex=0,ey=0,hit=false,fin=0,part=0,th=new Spring(420,16),tr=[];
  const L=()=>{const g=geo('board');return{g,x:g.x,y:g.y,r:g.h*.5};},nx=()=>used.indexOf(false);
  function done1(x0,y0,x1,y1){const l=L(),a=Math.atan2((y1-y0)/.88,x1-x0);let b=-1,bd=9;an.forEach((q,i)=>{if(used[i])return;let d=Math.abs(adiff(a,q));d=Math.min(d,PI-d);if(d<bd){bd=d;b=i;}});if(b<0)return;
    const off=Math.abs((x1-x0)*(y0-l.y)-(x0-l.x)*(y1-y0))/(dist(x0,y0,x1,y1)||1),v=.5*near01(off,K.tol(14*K.z,'knife'))+.5*near01(bd,K.tol(.13));
    used[b]=true;sc.push(Math.max(.35,v));cut.push(a);A.sfx.chop('bread');vib(8);th.hit(24);K.shake(1.6);FX.burst(l.x,l.y,8,['#ffcf5a','#e9ae5c'],'crumb',.8);if(v>.9)K.good(l.x,l.y-l.r);if(cut.length>=n)fin=.001;}
  return{len:.9,pace:.9,upd(dt){th.upd(dt);if(fin){fin+=dt;part=eo(clamp(fin/.4,0,1));if(fin>.6)K.done(avg(sc),'Right through the middle, every time');}},
    down(x,y){down=true;sx=ex=x;sy=ey=y;hit=false;tr=[x,y];},
    move(x,y){if(!down)return;tr.push(x,y);if(tr.length>28)tr.splice(0,2);const l=L();if(!hit&&!fin&&dist(x,y,sx,sy)>l.r*1.35&&dist((sx+x)/2,(sy+y)/2,l.x,l.y)<l.r*.75){hit=true;done1(sx,sy,x,y);}ex=x;ey=y;},up(){down=false;tr=[];},
    q:()=>sc.length?avg(sc)*(.4+.6*sc.length/n):.3,
    hand(k){const l=L(),i=nx();if(i<0)return null;const a=an[i],e=lerp(-1.1,1.1,eio(k));return{x:l.x+Math.cos(a)*l.r*e,y:l.y+Math.sin(a)*l.r*.88*e,g:'swipe'};},
    bot:strokes(()=>{const l=L(),i=nx();if(i<0)return null;const a=an[i];return{p:[-1.1,1.1].map(e=>({x:l.x+Math.cos(a)*l.r*e,y:l.y+Math.sin(a)*l.r*.88*e})),t:.18,gap:.12};}),
    draw(c){const l=L();paintScene(c,l.g);c.save();c.translate(0,th.x*.12*K.z);
      if(fin){const A2=[...cut.map(a=>((a%PI)+PI)%PI)].sort((a,b)=>a-b),all=[...A2,...A2.map(a=>a+PI)];for(let i=0;i<all.length;i++){const a=all[i],b=i<all.length-1?all[i+1]:all[0]+TAU,m=(a+b)/2,d=part*l.r*.09;c.save();c.translate(Math.cos(m)*d,Math.sin(m)*d*.88);c.beginPath();c.moveTo(l.x,l.y);for(let q=0;q<=6;q++){const t=lerp(a,b,q/6);c.lineTo(l.x+Math.cos(t)*l.r*1.3,l.y+Math.sin(t)*l.r*1.15);}c.closePath();c.clip();pizzaPic(c,l.x,l.y,l.r*2,.5,1);c.restore();}}
      else{pizzaPic(c,l.x,l.y,l.r*2,.5,1);cut.forEach(a=>{c.strokeStyle='rgba(120,50,20,.55)';c.lineWidth=3.5*K.z;c.beginPath();c.moveTo(l.x-Math.cos(a)*l.r*.97,l.y-Math.sin(a)*l.r*.86);c.lineTo(l.x+Math.cos(a)*l.r*.97,l.y+Math.sin(a)*l.r*.86);c.stroke();});
        const i=nx();an.forEach((a,j)=>{if(!used[j])dash(c,l.x-Math.cos(a)*l.r*1.12,l.y-Math.sin(a)*l.r*.99,l.x+Math.cos(a)*l.r*1.12,l.y+Math.sin(a)*l.r*.99,j===i,K.t);});}
      c.restore();if(tr.length>3){c.strokeStyle='rgba(255,255,255,.5)';c.lineCap='round';c.lineJoin='round';c.lineWidth=7*K.z;c.beginPath();c.moveTo(tr[0],tr[1]);for(let i=2;i<tr.length;i+=2)c.lineTo(tr[i],tr[i+1]);c.stroke();}
      if(down)ART.tool(c,'knife',ex,ey,150*K.z,{shadow:true,rot:.5});}};}
/* the pizza of this game: dough, sauce, cheese, toppings, by how far it has come */
function pizzaPic(c,x,y,w,done,full,bits){ART.cook(c,'pizza',x,y,w,done,{shadow:true});if(ART.known('pizza.c0')||ART.known('pizza.c2'))return;
  const r=w/2;if(full){ART.liquid(c,'tomato',x,y,r*.84,r*.74,{t:0});ball(c,x,y,r*.76,r*.66,done>.3?'#fff3b8,#ffd561,#e39b2c':'#fffbe2,#ffeaa0,#efc65c',.92);for(let i=0;i<9;i++){const a=i*2.4,q=r*(.2+.42*HR[i]);bit(c,i%3?'basil':'tomato',x+Math.cos(a)*q,y+Math.sin(a)*q*.88,r*.22,a);}}}
/* ===== PEEL: long strokes take the skin off in ribbons ===== */
STEP.peel=(o,K)=>{const f=o.f,sk=SKIN[f]||SKIN.potato,LN=4,sides=2;let side=0,lane=null,rub=null,done=[],strokesN=0,ideal=LN*sides,turn=0,fin=0,px=0,py=0,down=false,len=0,pile=[],fly=[],pace=new Pace(),a0=0,dirn=1,bump=new Spring(300,14),got=0,total=0,on2=false;
  const L=()=>{const g=geo('board'),r=ART.size(ART.known(f+'.whole')?f+'.whole':f).r;let w=g.w*(f==='carrot'?.96:.76),h=w*r;const m=g.h*.72;if(h>m){w*=m/h;h=m;}return{g,x:g.x,y:g.y-g.h*.04,w,h};};
  const mk=()=>{const l=L();rub=new ART.Rub(f+'.whole',f+'.peeled',l.w);done=[];for(let i=0;i<LN;i++)done.push([1,0]);};mk();
  const ly=i=>.5+((i+.5)/LN-.5)*.86;const reach=i=>{const u=Math.abs(ly(i)*2-1);return Math.sqrt(Math.max(.1,1-u*u))*.5;};   /* half length of the skin in that lane */
  const full=i=>done[i][1]-done[i][0]>=reach(i)*2*.8;
  function lay(){if(len>.05){strokesN++;fly.push({x:px,y:py-14*K.z,vx:(HR[strokesN]-.5)*240*K.z,vy:-250*K.z,a:0,l:len,t:0});if(fly.length>8)fly.shift();if(len>.55){K.good(px,py-54*K.z,pick(['Long one!','What a ribbon!','Lovely!']));A.sfx.peel();}}len=0;}
  return{len:1.1,pace:1,
    upd(dt){bump.upd(dt);pace.upd(dt);if(turn>0){turn+=dt*3.4;if(turn>=1&&!on2){on2=true;mk();}if(turn>=2){turn=0;on2=false;}}
      for(const q of fly){if(q.t<0)continue;q.t+=dt;q.vy+=900*K.z*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.a+=dt*5;const l=L();if(q.y>l.g.y+l.g.h*.5+(HR[Math.round(q.l*90)]*40)*K.z&&q.vy>0){pile.push({x:clamp(q.x,l.g.x-l.g.w*.48,l.g.x+l.g.w*.48),y:q.y,a:q.a,l:q.l});q.t=-1;}}
      fly=fly.filter(q=>q.t>=0);
      if(down&&len>.02)K.loop('peel',clamp(pace.v/900,0,1));
      if(!fin&&!turn&&done.every((_,i)=>full(i))){lay();lane=null;down=false;side++;rub.all();FX.burst(L().x,L().y,10,'#fff6c8','spark',.9);if(side>=sides)fin=.001;else{turn=.001;A.sfx.place('soft');}}
      if(fin){fin+=dt;if(fin>.4)K.done(clamp(1.06-.5*(strokesN-ideal)/ideal,.4,1),'One long stroke per ribbon');}},
    down(x,y){down=true;px=x;py=y;pace.set(x,y);lane=null;len=0;},
    move(x,y){if(!down||turn||fin)return;pace.move(x,y);const l=L(),u=(x-(l.x-l.w/2))/l.w,v=(y-(l.y-l.h/2))/l.h;
      if(lane===null){if(u>-.1&&u<1.1&&v>-.2&&v<1.2){let b=-1,bd=9;for(let i=0;i<LN;i++){if(full(i))continue;const d=Math.abs(ly(i)-v);if(d<bd){bd=d;b=i;}}if(b>=0&&bd<.34){lane=b;a0=clamp(u,.5-reach(b),.5+reach(b));}}}
      if(lane!==null){const R=reach(lane),a=clamp(a0,.5-R,.5+R),b=clamp(u,.5-R,.5+R);if(Math.abs(b-a)>.002){dirn=Math.sign(b-a);const y1=ly(lane)*.8+clamp(v,ly(lane)-.08,ly(lane)+.08)*.2;rub.rub(a,y1,b,y1,1.12*.86/LN*rub.r);len+=Math.abs(b-a);done[lane][0]=Math.min(done[lane][0],a,b);done[lane][1]=Math.max(done[lane][1],a,b);}
        a0=u;if(full(lane)&&(b<=.5-R*.96||b>=.5+R*.96)){lay();lane=null;}}
      px=x;py=lane===null?y:lerp(y,l.y-l.h/2+ly(lane)*l.h,.75);},
    up(){lay();down=false;lane=null;pace.off();},
    q:()=>clamp((side+avg(done.map((d,i)=>full(i)?1:0)))/sides,.2,1)*.9,
    hand(k){const l=L(),i=done.findIndex((_,j)=>!full(j));if(i<0||turn)return null;return{x:lerp(l.x-l.w*.5,l.x+l.w*.5,eio(clamp(k*1.2,0,1))),y:l.y-l.h/2+ly(i)*l.h,g:'swipe'};},
    bot:strokes(()=>{const l=L(),i=done.findIndex((_,j)=>!full(j));if(i<0||turn||fin)return null;const y=l.y-l.h/2+ly(i)*l.h;return{p:[{x:l.x-l.w*.53,y},{x:l.x+l.w*.53,y}],t:.42,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);pile.forEach(q=>curl(c,q.x,q.y,l.h/LN*.62,q.l,q.a,sk));
      const sy=turn?Math.abs(1-turn):1,ro=turn?(turn<1?turn:turn-2)*.12:0;c.save();c.translate(l.x,l.y);c.rotate(ro);c.scale(1,Math.max(.12,sy));c.translate(-l.x,-l.y);rub.draw(c,l.x,l.y,l.w,{shadow:true});c.restore();
      if(!turn&&!fin){const i=lane!==null?lane:done.findIndex((_,j)=>!full(j));if(i>=0&&!down){const y=l.y-l.h/2+ly(i)*l.h;c.globalAlpha=.5+.3*Math.sin(K.t*5);c.strokeStyle='#fff';c.lineWidth=3*K.z;c.setLineDash([8*K.z,8*K.z]);c.lineDashOffset=-K.t*30;c.beginPath();c.moveTo(l.x-reach(i)*l.w,y);c.lineTo(l.x+reach(i)*l.w,y);c.stroke();c.setLineDash([]);c.globalAlpha=1;}}
      fly.forEach(q=>curl(c,q.x,q.y,l.h/LN*.62,q.l,q.a,sk));
      if(down&&len>.02)curl(c,px-dirn*8*K.z,py-l.h/LN*.55,l.h/LN*.62,len,-dirn*1.2,sk);
      if(down)ART.tool(c,'peeler',px,py,128*K.z,{shadow:true});}};};
/* a curled strip: skin outside, flesh inside */
function curl(c,x,y,w,len,a,sk){const tn=.7+len*2.3,r1=w*(.5+len*1.15),n=22;c.save();c.translate(x,y);c.rotate(a);c.lineCap='round';c.lineJoin='round';
  for(let p=0;p<3;p++){c.strokeStyle=p===0?'rgba(70,30,10,.25)':p===1?sk[0]:sk[1];c.lineWidth=p===0?w*.62:p===1?w*.55:w*.34;c.beginPath();for(let i=0;i<=n;i++){const u=i/n,t=u*tn*TAU*.55,r=r1*(.25+.75*u),X=Math.cos(t)*r,Y=Math.sin(t)*r*.72+(p===0?w*.18:p===2?-w*.09:0);i?c.lineTo(X,Y):c.moveTo(X,Y);}c.stroke();}
  c.restore();}
/* ===== GRATE: rub up and down ===== */
const SHAVE={cheese:['#ffe58a','#f2b938'],carrot:['#ffb35c','#e8781e'],apple:['#fff6cf','#e9d78f'],chocolate:['#8a5636','#4a2614'],potato:['#fff2c0','#e6cd84']};
STEP.grate=(o,K)=>{const f=o.f,col=SHAVE[f]||SHAVE.cheese,need=9;let am=0,bx=0,by=0,down=false,ly=0,dir=0,amp=0,amps=[],pace=new Pace(),fin=0,sq=new Spring(300,15),jig=0,dropT=0;
  const L=()=>{const g=geo('pour',{dy:K.land?.02:-.02}),h=K.land?K.A.h*.74:Math.min(K.A.h*.46,330*K.z),r=ART.size('grater').r,w=h/(r||1.3),x=g.x+(K.land?20*K.z:10*K.z),base=Math.min(g.base+16*K.z,K.A.y1-34*K.z);return{g,x,base,w,h,top:base-h*.86,bot:base-h*.22,px:x-(K.land?w*1.15:w*.02)};};
  const bs=()=>1-.62*Math.min(1,am);
  function strand(l){const q=FX.add('shave',bx+(Math.random()-.5)*l.w*.4,by+20*K.z,(Math.random()-.5)*70*K.z,40*K.z,900*K.z,.7,(5+Math.random()*3)*K.z,col[Math.random()<.5?0:1]);q.fl=l.base+4*K.z;}
  return{len:1,pace:.7,upd(dt){const l=L();sq.upd(dt);pace.upd(dt);if(!down){bx=lerp(bx||l.x+l.w*.5,l.x+l.w*.12,1-Math.pow(.01,dt));by=lerp(by||l.top,l.top+(l.bot-l.top)*.35,1-Math.pow(.01,dt));}
      K.loop('grate',down?clamp(pace.v/1100,0,1):0);jig=lerp(jig,down?pace.v/900:0,.2);
      if(am>=1&&!fin){fin=.001;down=false;FX.burst(bx,by,12,col,'spark');}
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(.42+.66*avg(amps.length?amps:[.3])/.62,.4,1),'Use the whole grater, top to bottom');}},
    down(x,y){const l=L();down=true;pace.set(x,y);ly=y;amp=0;dir=0;sq.hit(3);},
    move(x,y){if(!down||fin)return;const l=L(),m=pace.move(x,y),y1=clamp(y,l.top,l.bot),dy=y1-by;bx=l.x+clamp(x-l.x,-l.w*.2,l.w*.2)+l.w*.1;
      const d=Math.sign(dy);if(d&&d!==dir){if(amp>l.h*.06){amps.push(Math.min(1,amp/(l.bot-l.top)));A.sfx.grate();if(amp/(l.bot-l.top)>.72&&amps.length%3===0)K.good(l.x+l.w*.55,by,pick(['Long strokes!','That’s it!','Nice rhythm!']));}amp=0;dir=d;}
      amp+=Math.abs(dy);am+=Math.abs(dy)/((l.bot-l.top)*need)*K.spd('knife');dropT+=Math.abs(dy);if(dropT>16*K.z){dropT=0;strand(l);}
      if(am>.8&&!K.told){K.told=1;K.word('Mind your fingers!',l.x,l.top-20*K.z,'#fff');}
      by=y1;},
    up(){down=false;if(amp>20*K.z){const l=L();amps.push(Math.min(1,amp/(l.bot-l.top)));}pace.off();},
    q:()=>clamp(am,.2,1)*.9,
    hand(k){const l=L();return{x:l.x+l.w*.12,y:lerp(l.top,l.bot,.5-.5*Math.cos(k*TAU)),g:'swipe'};},
    bot:strokes(()=>{const l=L();if(fin)return null;return{p:[{x:l.x,y:l.top},{x:l.x,y:l.bot},{x:l.x,y:l.top}],t:.62,gap:0,until:t=>am>=1,go:t=>({x:l.x,y:lerp(l.top,l.bot,.5-.5*Math.cos(t*PI/.34))})};}),
    draw(c){const l=L();paintScene(c,l.g);/* the heap grows */
      const n=Math.round(clamp(am,0,1)*70),hx0=l.px,hy=l.base+(K.land?-6:14)*K.z;if(n){ART.shadow(c,hx0,hy+4*K.z,(30+56*am)*K.z,(10+14*am)*K.z,.4);}
      ART.shadow(c,l.x+l.w*.06,l.base-l.h*.02,l.w*.6,l.w*.16,.45);ART.draw(c,'grater',l.x,l.base,l.w,{ay:1,rot:sq.x*.002});
      c.lineCap='round';for(let i=0;i<n;i++){const u=HR[i]-.5,v=HR[i+100],k=1-i/90,x=hx0+u*(60+110*am)*K.z*(1-v*.55),y=hy-v*(8+52*am)*K.z*(1-Math.abs(u)*1.5)+6*K.z;c.strokeStyle=col[i%2];c.lineWidth=(4.6)*K.z;c.beginPath();c.arc(x,y,(6+5*HR[i+50])*K.z,HR[i+200]*TAU,HR[i+200]*TAU+1.7);c.stroke();}
      const s=bs(),w=l.w*(f==='carrot'?.95:f==='cheese'?.75:.8)*s;ART.draw(c,f,bx,by+Math.sin(K.t*40)*jig*1.2,w,{shadow:false,rot:(f==='carrot'?-.5:-.12)+clamp((by-l.top)/(l.bot-l.top),0,1)*.1});}};};
/* ===== WASH: rub things clean under the tap; or swirl rice until the water stays clear ===== */
STEP.wash=(o,K)=>{if(o.f==='rice')return washRice(o,K);
  const f=o.f,n=o.n||4,it=[];let down=false,px=0,py=0,pace=new Pace(),fin=0,ang=0,mud=0,foam=0;const kind=SCENE.kinds.includes('sink')?'sink':'bowl';
  for(let i=0;i<n;i++){const a=i/n*TAU+.6,d=[];for(let j=0;j<5;j++)d.push({u:Math.cos(j*2.4+i)*(.15+.2*HR[i*7+j]),v:Math.sin(j*2.4+i)*(.15+.2*HR[i*5+j]),r:.16+.12*HR[j+i*3],a:1});it.push({a,u:n>1?Math.cos(a)*(n>3?.54:.46):0,v:n>1?Math.sin(a)*(n>3?.5:.4):0,d,ok:false,sp:new Spring(240,11),x:0,y:0,rot:(HR[i+9]-.5)*.6});}
  const L=()=>{const g=geo(kind),w=Math.min(g.rx*(n>3?.78:.86),g.rx*2/(n>3?2.3:2));return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry,w};};
  const pos=(l,q,i)=>{q.x=l.x+q.u*l.rx+Math.sin(K.t*1.3+i*2)*3*K.z;q.y=l.y+q.v*l.ry+Math.cos(K.t*1.6+i)*3*K.z;};
  const left=()=>it.find(q=>!q.ok);let rubN=0,rubHit=0;
  return{len:1,pace:.8,upd(dt){const l=L();ang+=dt*.25;pace.upd(dt);mud=lerp(mud,it.filter(q=>q.ok).length/n<1?.0:0,dt);foam=Math.max(0,foam-dt*.6);it.forEach((q,i)=>{q.sp.upd(dt);pos(l,q,i);});
      K.loop('tap',.55);if(!fin&&it.every(q=>q.ok)){fin=.001;FX.burst(l.x,l.y,14,['#fff','#cdedf8'],'spark',1.2);}
      if(fin){fin+=dt;if(fin>.5)K.done(clamp(.55+.6*rubHit/Math.max(1,rubN),.5,1),'Rub right on the muddy spots');}},
    down(x,y){down=true;px=x;py=y;pace.set(x,y);},
    move(x,y){if(!down||fin)return;const l=L(),m=pace.move(x,y)/K.z;let hit=false;ang+=m*.0016;
      for(const q of it){if(dist(x,y,q.x,q.y)>l.w*.66)continue;const h=l.w;let any=false;for(const d of q.d){if(d.a<=0)continue;const dd=dist(x,y,q.x+d.u*h,q.y+d.v*h);if(dd<h*.27+K.tol(8*K.z)){d.a=Math.max(0,d.a-m*.0075*K.spd('blender'));any=true;hit=true;}}
        if(any&&Math.random()<.35)FX.add('bubble',x+(Math.random()-.5)*30*K.z,y,(Math.random()-.5)*60*K.z,-40*K.z,-30*K.z,.6,(3+Math.random()*6)*K.z,'#fff');
        if(!q.ok&&q.d.every(d=>d.a<=.04)){q.ok=true;q.sp.hit(3.2);A.sfx.plop('water');vib(8);FX.burst(q.x,q.y,9,['#fff','#cdedf8','#fff6c8'],'spark',.9);K.good(q.x,q.y-l.w*.5,'Clean!');}}
      if(m>1){rubN+=m;if(hit)rubHit+=m;}if(hit){if(Math.random()<.06)A.sfx.wash();}px=x;py=y;},
    up(){down=false;pace.off();},q:()=>clamp(avg(it.map(q=>1-avg(q.d.map(d=>d.a)))),.2,1)*.92,
    hand(k){const q=left();if(!q)return null;const l=L();return{x:q.x+Math.cos(k*TAU)*l.w*.24,y:q.y+Math.sin(k*TAU)*l.w*.2,g:'circle'};},
    bot:strokes(()=>{if(fin)return null;const q=left();if(!q)return null;const l=L();return{p:[{x:q.x,y:q.y}],go:t=>{const d=q.d.find(d=>d.a>.04)||q.d[0];return{x:q.x+d.u*l.w+Math.sin(t*22)*l.w*.13,y:q.y+d.v*l.w+Math.cos(t*17)*l.w*.08};},until:t=>q.ok||t>4,gap:.05};}),
    draw(c){const l=L();paintScene(c,l.g);ART.liquid(c,'water',l.x,l.y,l.rx,l.ry,{t:K.t,ang});
      const tp=l.g.tap||{x:l.x+l.rx*.1,y:l.y-l.ry*1.25};
      it.forEach((q,i)=>{const s=1+q.sp.x*.06;ART.draw(c,f==='lettuce'&&ART.known('lettuce.leaf')?'lettuce.leaf':(ART.known(f+'.whole')?f+'.whole':f),q.x,q.y,l.w*s*(f==='lettuce'?1.1:1),{rot:q.rot,shadow:false,sy:2-s});
        for(const d of q.d){if(d.a<=.02)continue;c.globalAlpha=.92*d.a;const R=d.r*l.w*1.15;c.drawImage(mudS((i+q.d.indexOf(d))%3),q.x+d.u*l.w-R,q.y+d.v*l.w-R*.9,R*2,R*1.8);c.globalAlpha=1;}
        if(q.ok)ART.spark(c,q.x+l.w*.24,q.y-l.w*.24,13*K.z,K.t+i);});
      c.globalAlpha=.85;ART.stream(c,'water',tp.x,tp.y,tp.x,l.y-l.ry*.55,20*K.z,K.t);c.globalAlpha=1;
      c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=2.5*K.z;for(let i=0;i<2;i++){const p=(K.t*1.3+i*.5)%1;c.globalAlpha=(1-p)*.8;c.beginPath();c.ellipse(tp.x,l.y-l.ry*.53,(10+46*p)*K.z,(5+20*p)*K.z,0,0,TAU);c.stroke();}c.globalAlpha=1;
      if(kind==='bowl')ART.draw(c,'tap',tp.x,tp.y-24*K.z,70*K.z,{});}};};
/* soft smudges of garden soil, painted once */
const MUD=[];function mudS(k){if(MUD[k])return MUD[k];const v=MUD[k]=document.createElement('canvas');v.width=v.height=128;const c=v.getContext('2d');for(let i=0;i<26;i++){const a=i*2.4+k*2,d=Math.sqrt(HR[i+k*30])*38,r=8+14*HR[i+k*20+50];c.fillStyle=rg(c,64+Math.cos(a)*d,64+Math.sin(a)*d*.8,1,r,[[0,'rgba(104,66,34,.62)'],[.6,'rgba(104,66,34,.4)'],[1,'rgba(104,66,34,0)']]);c.beginPath();c.arc(64+Math.cos(a)*d,64+Math.sin(a)*d*.8,r,0,TAU);c.fill();}
  c.fillStyle='rgba(66,38,16,.55)';for(let i=0;i<14;i++){c.beginPath();c.arc(64+(HR[i+k*9]-.5)*70,64+(HR[i+k*9+40]-.5)*60,1.6+2.2*HR[i],0,TAU);c.fill();}return v;}
function washRice(o,K){const R0=3;let r=0,cl=.12,sw=0,ang=0,va=0,down=false,pa=null,drain=0,fin=0,pace=new Pace(),grains=null,zn=[0,0],px=0,py=0;const kind=SCENE.kinds.includes('sink')?'bowl':'bowl',need=[2.2,1.8,1.5];
  const L=()=>{const g=geo(kind);return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry};};
  function mkG(){grains=document.createElement('canvas');grains.width=grains.height=420;const c=grains.getContext('2d');c.fillStyle='#efe6d2';c.beginPath();c.arc(210,210,206,0,TAU);c.fill();c.save();c.beginPath();c.arc(210,210,206,0,TAU);c.clip();const G=['#ffffff','#fdf8ec','#e6dabf','#f8f0dd'];for(let i=0;i<1500;i++){const a=i*2.39996,d=Math.sqrt(i/1500)*204,x=210+Math.cos(a)*d+(HR[i%400]-.5)*12,y=210+Math.sin(a)*d+(HR[(i*7)%400]-.5)*12;c.fillStyle='rgba(130,100,60,.16)';c.save();c.translate(x+1.4,y+2);c.rotate(HR[(i*3)%400]*PI);c.beginPath();c.ellipse(0,0,8,3,0,0,TAU);c.fill();c.restore();c.fillStyle=G[i%4];c.save();c.translate(x,y);c.rotate(HR[(i*3)%400]*PI);c.beginPath();c.ellipse(0,0,8,3,0,0,TAU);c.fill();c.restore();}c.restore();}
  mkG();
  return{len:1.15,pace:.9,upd(dt){const l=L();pace.upd(dt);va*=Math.pow(.12,dt);ang+=va*dt;K.loop('stir',down?clamp(Math.abs(va)/6,0,1):0,'smoothie');
      if(drain>0){drain+=dt*1.7;K.loop('pour',drain<1?.6:drain<1.9?.8:0,'water');if(drain>=1&&cl>.05&&!drain.h)cl=Math.max(cl-dt*4,[.5,.22,0][Math.min(2,r-1)]*.0+.02);if(drain>=2){drain=0;sw=0;cl=.04;if(r>=R0){fin=.001;FX.burst(l.x,l.y,16,['#fff','#cdedf8'],'spark',1.2);}}}
      if(fin){fin+=dt;if(fin>.45)K.done(clamp(.35+.75*zn[0]/Math.max(1,zn[1]),.4,1),'Gentle circles, not too fast');}},
    down(x,y){const l=L();down=true;pace.set(x,y);pa=Math.atan2((y-l.y)/.88,x-l.x);px=x;py=y;},
    move(x,y){if(!down||drain||fin)return;const l=L(),m=pace.move(x,y),a=Math.atan2((y-l.y)/.88,x-l.x),d=adiff(a,pa);pa=a;px=x;py=y;if(dist(x,y,l.x,l.y)>l.rx*1.25)return;
      va=lerp(va,d*26,.25);sw+=Math.abs(d)/TAU;cl=clamp(cl+Math.abs(d)*.09*[1,.62,.32][r],0,[.95,.6,.3][r]);zn[1]++;if(pace.v>140&&pace.v<1250*(1.15-.2*K.hard))zn[0]++;else if(pace.v>1500&&Math.random()<.12)FX.burst(x,y,3,'#fdf8ec','crumb',.7);
      if(sw>=need[r]/K.spd('blender')){r++;drain=.001;down=false;A.sfx.pour('water');K.good(l.x,l.y-l.ry*1.1,['Cloudy! Tip it out','Clearer already','Crystal clear!'][r-1]);}},
    up(){down=false;pace.off();},q:()=>clamp((r+Math.min(1,sw/need[Math.min(2,r)]))/R0,.2,1)*.9,
    hand(k){const l=L();return{x:l.x+Math.cos(k*TAU)*l.rx*.55,y:l.y+Math.sin(k*TAU)*l.ry*.55,g:'circle'};},
    bot:strokes(()=>{if(drain||fin)return null;const l=L();return{p:[{x:l.x+l.rx*.55,y:l.y}],go:t=>({x:l.x+Math.cos(t*7)*l.rx*.55,y:l.y+Math.sin(t*7)*l.ry*.55}),until:t=>drain>0||fin>0||t>6,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);const tip=drain>0&&drain<1?Math.sin(drain*PI)*.1:0,lv=drain?(drain<1?1-drain:drain-1):1;c.save();c.translate(l.x,l.y);c.rotate(tip);
      c.save();c.beginPath();c.ellipse(0,0,l.rx,l.ry,0,0,TAU);c.clip();c.save();c.scale(1,l.ry/l.rx);c.rotate(ang);const q=l.rx*1.02;c.drawImage(grains,-q,-q,q*2,q*2);c.restore();c.restore();
      c.globalAlpha=(.25+.12*lv)*lv;ART.liquid(c,'water',0,0,l.rx,l.ry,{t:K.t,ang});c.globalAlpha=1;c.globalAlpha=cl*lv*.96;ART.liquid(c,'milk',0,0,l.rx*.995,l.ry*.995,{t:K.t,ang});c.globalAlpha=1;c.restore();
      if(drain>0&&drain<1)ART.stream(c,'milk',l.x+l.rx*.9,l.y+l.ry*.2,l.x+l.rx*1.25,l.y+l.ry*1.5,26*K.z*(1-drain),K.t);
      if(drain>=1)ART.stream(c,'water',l.x,l.y-l.ry*1.9,l.x,l.y-l.ry*.2,24*K.z,K.t);
      for(let i=0;i<R0;i++){const x=l.x+(i-1)*24*K.z,y=l.y+l.ry*1.42;c.fillStyle=i<r?'#6cc5e6':'rgba(255,255,255,.65)';c.beginPath();c.moveTo(x,y-11*K.z);c.quadraticCurveTo(x+11*K.z,y+2*K.z,x,y+9*K.z);c.quadraticCurveTo(x-11*K.z,y+2*K.z,x,y-11*K.z);c.fill();}}};}
/* ===== CRACK: tap, tap, pull apart ===== */
STEP.crack=(o,K)=>{const n=o.n||2;let i=0,ck=0,pull=0,down=false,sx=0,px=0,py=0,wob=0,sc=[],q1=[],fall=0,sh=[],inb=0,bits=[],come=1,fin=0,mx=0,sp=new Spring(260,12),pace=new Pace(),fast=0,bowl=new Spring(300,13);
  const L=()=>{const g=geo('bowl',{dy:K.land?.1:.026,r:K.land?K.A.h*.47:undefined}),w=(K.land?88:112)*K.z;return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry,w,ex:g.x+(1-eback(clamp(come,0,1)))*220*K.z,ey:K.land?K.A.y0+w*.66:Math.max(K.A.y0+w*.8,g.y-g.r*.88-w*.52)};};
  const spot=l=>({x:l.ex+(ck?l.w*.1:-l.w*.12),y:l.ey+l.w*.02});
  return{len:.45+n*.32,pace:1,upd(dt){const l=L();come=Math.min(1,come+dt*4.2);wob=Math.max(0,wob-dt*3.4);sp.upd(dt);bowl.upd(dt);pace.upd(dt);
      if(!down&&ck>=2&&!fall)pull=Math.max(0,pull-dt*4);
      if(fall>0){fall+=dt*2.6;if(fall>=1){fall=0;inb++;A.sfx.plop('egg');bowl.hit(5);FX.burst(l.x,l.y,7,'#ffc935','drop',.6);vib(8);
          if(fast){bits.push({u:(HR[i+3]-.5)*.9,v:(HR[i+8]-.5)*.7,t:0,a:HR[i]*3});K.word('A bit of shell! Tap it out',l.x,l.ey,'#fff');}
          ck=0;pull=0;i++;come=0;fast=0;}}
      for(const s of sh){s.t+=dt;s.vy+=1100*K.z*dt;s.x+=s.vx*dt;s.y+=s.vy*dt;s.r+=s.vr*dt;}sh=sh.filter(s=>s.t<.8);
      bits.forEach(b=>{if(b.out)b.out+=dt*2.4;});bits=bits.filter(b=>!(b.out>1));
      if(!fin&&i>=n&&!bits.length&&!fall)fin=.001;if(fin){fin+=dt;if(fin>.35)K.done(avg(sc),'Pull slowly and level');}},
    down(x,y){const l=L();px=x;py=y;if(bits.length&&!fall){const b=bits.find(b=>!b.out&&dist(x,y,l.x+b.u*l.rx,l.y+b.v*l.ry)<46*K.z);if(b){b.out=.001;A.sfx.pop();return;}}
      if(i>=n||fall||come<.7)return;if(Math.abs(x-l.ex)>l.w*.95||Math.abs(y-l.ey)>l.w*1.05){if(ck<2){const p=spot(l);FX.ring(p.x,p.y,30*K.z,'#ff8cae');K.word('Tap the pink ring',p.x,p.y-45*K.z,'#fff');}return;}
      if(ck<2){const p=spot(l),v=near01(dist(x,y,p.x,p.y),K.tol(26*K.z));ck++;q1.push(Math.max(.4,v));wob=1;sp.hit(-3);A.sfx[ck<2?'eggTap':'crack']();vib(8);FX.burst(p.x,p.y,4+ck*2,'#fff4e2','crumb',.6);if(v>.9)FX.ring(p.x,p.y,30*K.z,'#fff');}
      else{down=true;sx=x;mx=0;pace.set(x,y);}},
    move(x,y){if(!down)return;pace.move(x,y);px=x;py=y;const l=L(),d=Math.abs(x-sx)/(l.w*.95);if(pace.v>1700*(1.2-.35*K.hard))fast=1;pull=clamp(d,0,1);
      if(pull>=1){down=false;const v=near01(Math.abs(y-py)+(fast?70:0)*K.z,40*K.z);sc.push(clamp((avg(q1)*.5+.5)*(fast?.72:1),.35,1));q1=[];A.sfx.eggOpen();fall=.001;if(!fast)K.good(l.ex,l.ey-l.w*.8);
        [-1,1].forEach(d2=>sh.push({x:l.ex+d2*l.w*.55,y:l.ey,vx:d2*330*K.z,vy:-250*K.z,vr:d2*6,r:0,t:0,d:d2}));}},
    up(){if(down&&pull<.95&&pull>.15)K.word('A little further!',L().ex,L().ey-L().w*.8,'#fff');down=false;pace.off();},
    q:()=>clamp((sc.length/n)*.9,.25,1),
    hand(k,t){const l=L();if(bits.length){const b=bits[0];return{x:l.x+b.u*l.rx,y:l.y+b.v*l.ry,g:'press'};}if(i>=n)return null;if(ck<2&&t<1.3||ck<2&&K.live){const p=spot(l);return{x:p.x,y:p.y-Math.abs(Math.sin(k*TAU))*16*K.z,g:'press'};}return{x:l.ex+eio(k)*l.w,y:l.ey+6*K.z,g:'drag'};},
    bot:strokes(()=>{const l=L();if(bits.length&&!bits[0].out){const b=bits[0];return{p:[{x:l.x+b.u*l.rx,y:l.y+b.v*l.ry}],t:.05};}if(i>=n||fall||come<1)return null;if(ck<2){const p=spot(l);return{p:[p],t:.05,gap:.16};}return{p:[{x:l.ex,y:l.ey},{x:l.ex+l.w*1.15,y:l.ey}],t:.5,gap:.1};}),
    draw(c){const l=L();paintScene(c,l.g);if(inb){ART.liquid(c,'eggwash',l.x,l.y,l.rx*(.62+.06*inb),l.ry*(.62+.06*inb),{t:K.t});for(let j=0;j<inb;j++){const a=j*2.4+.8,x=l.x+Math.cos(a)*l.rx*.24,y=l.y+Math.sin(a)*l.ry*.24,s=l.rx*(.36+(j===inb-1?bowl.x*.02:0));if(ART.known('egg.yolk'))ART.draw(c,'egg.yolk',x,y,s);else ball(c,x,y,s*.5,s*.44,'#fff3a8,#ffc42c,#e8900c');}}
      bits.forEach(b=>{const k=b.out||0,x=l.x+b.u*l.rx+k*80*K.z,y=l.y+b.v*l.ry-Math.sin(k*PI*.6)*120*K.z;c.globalAlpha=1-k;c.fillStyle='rgba(90,42,20,.2)';c.beginPath();c.ellipse(x,y+5*K.z,13*K.z,7*K.z,0,0,TAU);c.fill();c.save();c.translate(x,y);c.rotate(b.a+k*4);c.fillStyle='#f6e3c9';c.beginPath();c.moveTo(-14*K.z,4*K.z);c.lineTo(-3*K.z,-11*K.z);c.lineTo(13*K.z,-3*K.z);c.lineTo(5*K.z,10*K.z);c.closePath();c.fill();c.strokeStyle='#caa27c';c.lineWidth=1.6*K.z;c.stroke();c.restore();c.globalAlpha=1;});
      if(i<n&&!fall)ART.egg(c,l.ex,l.ey+sp.x*2,l.w,{crack:ck,pull:ck>=2?pull:0,wob});
      if(ck<2&&i<n&&!fall&&come>=1){const p=spot(l),k=.5+.5*Math.sin(K.t*6);c.strokeStyle='rgba(255,79,134,.95)';c.lineWidth=3*K.z;c.beginPath();c.arc(p.x,p.y,(13+5*k)*K.z,0,TAU);c.stroke();}
      if(fall>0){const y=lerp(l.ey+l.w*.3,l.y,fall*fall);if(ART.known('egg.yolk'))ART.draw(c,'egg.yolk',l.ex,y,l.w*.5);else ball(c,l.ex,y,l.w*.24,l.w*.26,'#fff3a8,#ffc42c,#e8900c');}
      sh.forEach(s=>{c.globalAlpha=clamp(1.6-s.t*2,0,1);const nm=s.d<0?'shell.left':'shell.right';if(ART.known(nm))ART.draw(c,nm,s.x,s.y,l.w*.72,{rot:s.r});else ball(c,s.x,s.y,l.w*.36,l.w*.3,'#fffaf2,#f3d8ba,#c4966e');c.globalAlpha=1;});
      for(let j=0;j<n-i-1;j++)ART.draw(c,ART.known('egg.whole')?'egg.whole':'egg',K.A.x1-(30+j*34)*K.z,l.ey-l.w*.1,34*K.z,{shadow:true});}};};
/* ===== SQUEEZE: press and twist ===== */
STEP.squeeze=(o,K)=>{const f=o.f,n=(o.n||2),q=f==='orange'?'custard':'lemon';let i=0,left=1,an=0,vx=0,down=false,px=0,lv=0,pace=new Pace(),fin=0,zn=[0,0],pips=[],sp=new Spring(280,12),off=0,press=0,drip=0,tl=0,turnD=0;const per=2.5;
  const L=()=>{const g=geo('pour',{dy:K.land?0:.02}),w=(K.land?118:156)*K.z,base=Math.min(g.base+14*K.z,K.A.y1-26*K.z),v={r:1.42};return{g,x:g.x,base,w,top:base-w*1.36,jw:w*1.24};};
  const kind=f==='orange'?'custard':'eggwash';
  return{len:.5+n*.28,pace:.8,upd(dt){const l=L();sp.upd(dt);pace.upd(dt);press=lerp(press,down?1:0,1-Math.pow(.001,dt));an+=vx*dt;vx*=Math.pow(.02,dt);
      if(off>0){off+=dt*2.6;if(off>=1){off=0;i++;left=1;if(i>=n){const k=K.hard>.15?2:1;for(let j=0;j<k;j++)pips.push({u:(HR[j+5]-.5)*.9,t:0});if(!pips.length)fin=.001;else K.word('Tap the pips out',l.x,l.top-60*K.z,'#fff');}else A.sfx.place('soft');}}
      pips.forEach(p=>{p.t+=dt;if(p.out)p.out+=dt*2.6;});if(i>=n&&!fin&&pips.every(p=>p.out>.4))fin=.001;
      K.loop('pour',down&&pace.v>150&&left>0&&!off?.35:0,'water');
      if(fin){fin+=dt;if(fin>.35)K.done(clamp(.3+.8*zn[0]/Math.max(1,zn[1]),.4,1),'Steady twists, left and right');}},
    down(x,y){const l=L();px=x;if(i>=n){const y0=l.base-l.w*(.1+1.12*lv);let b=null,bd=48*K.z;pips.forEach(p=>{if(p.out)return;const d=dist(x,y,l.x+p.u*l.w*.5,y0);if(d<bd){bd=d;b=p;}});if(b){b.out=.001;A.sfx.pop();FX.burst(l.x+b.u*l.w*.5,y0,5,'#fff3b0','drop',.6);}return;}
      down=true;pace.set(x,y);sp.hit(-3);A.sfx.squeeze('lemon');},
    move(x,y){if(!down||off||i>=n)return;const l=L(),dx=(x-px)/K.z;pace.move(x,y);px=x;vx=lerp(vx,dx*3.2,.3);const w=Math.abs(dx);if(w<.2)return;tl+=w;
      const g=pace.v>120&&pace.v<1500*(1.2-.3*K.hard);zn[1]+=w;if(g)zn[0]+=w;else if(pace.v>1700&&Math.random()<.2)FX.burst(l.x,l.top-20*K.z,4,'#ffe768','drop',1.1);
      left=Math.max(0,left-w/(1150/per*2.2)*K.spd('blender'));lv=Math.min(1,lv+w/(1150/per*2.2)/n*.9*K.spd('blender'));drip+=w;if(drip>26){drip=0;FX.add('drop',l.x+(Math.random()-.5)*l.w*.5,l.top+8*K.z,0,60*K.z,900*K.z,.35,4*K.z,'#ffe89a');}
      if(left<=0){off=.001;down=false;K.good(l.x,l.top-70*K.z,pick(['Every drop!','Juicy!','That’s it!']));A.sfx.squeeze('lemon');vib(8);}},
    up(){down=false;pace.off();},q:()=>clamp((i+1-left)/n,.2,1)*.9,
    hand(k){const l=L();if(i>=n){const p=pips.find(p=>!p.out);return p?{x:l.x+p.u*l.w*.5,y:l.base-l.w*(.1+1.12*lv),g:'press'}:null;}return{x:l.x+Math.sin(k*TAU)*l.w*.55,y:l.top-20*K.z,g:'drag'};},
    bot:strokes(()=>{const l=L();if(fin||off)return null;if(i>=n){const p=pips.find(p=>!p.out);return p?{p:[{x:l.x+p.u*l.w*.5,y:l.base-l.w*(.1+1.12*lv)}],t:.05,gap:.15}:null;}return{p:[{x:l.x,y:l.top-20*K.z}],go:t=>({x:l.x+Math.sin(t*8.5)*l.w*.6,y:l.top-20*K.z}),until:t=>off>0||i>=n||t>6,gap:.08};}),
    draw(c){const l=L();paintScene(c,l.g);ART.vessel(c,'glass',l.x,l.base,l.w,lv*.92,f==='orange'?'custard':'eggwash',K.t);
      pips.forEach(p=>{const y0=l.base-l.w*(.1+1.12*lv),k=p.out||0,x=l.x+p.u*l.w*.5+k*90*K.z,y=y0-Math.sin(k*2)*90*K.z+Math.sin(K.t*3+p.u*9)*1.5;c.globalAlpha=1-k;c.fillStyle='#d9b064';c.beginPath();c.ellipse(x,y,9*K.z,5.5*K.z,.5+k*4,0,TAU);c.fill();c.fillStyle='#fff3cf';c.beginPath();c.ellipse(x-2*K.z,y-1.6*K.z,3*K.z,1.6*K.z,.5,0,TAU);c.fill();c.globalAlpha=1;});
      if(i<n||off){const jy=l.top+4*K.z;if(ART.known('juicer'))ART.draw(c,'juicer',l.x,jy,l.jw,{ay:.72});else{c.fillStyle='#ffd9e4';c.strokeStyle='#e58aa6';c.lineWidth=2.5*K.z;c.beginPath();c.moveTo(l.x-l.jw*.5,jy-14*K.z);c.quadraticCurveTo(l.x,jy+46*K.z,l.x+l.jw*.5,jy-14*K.z);c.closePath();c.fill();c.stroke();el(c,l.x,jy-14*K.z,l.jw*.5,l.jw*.12);c.fillStyle='#fff0f5';c.fill();c.stroke();c.fillStyle='#ffc2d4';c.beginPath();c.moveTo(l.x-l.jw*.16,jy-10*K.z);c.quadraticCurveTo(l.x,jy-l.jw*.48,l.x+l.jw*.16,jy-10*K.z);c.fill();}
        const k=off,y=jy-l.jw*.3+press*9*K.z-Math.sin(k*2)*130*K.z,s=(1-.16*(1-left))*(1+sp.x*.02),x=l.x+k*170*K.z;c.globalAlpha=1-k*k;ART.draw(c,ART.known(f+'.dome')?f+'.dome':f+'.half',x,y,l.w*.92,{rot:Math.sin(an*.6)*.2+k*3,sx:1-.09*Math.abs(Math.sin(an)),sy:s*(1-press*.08)});c.globalAlpha=1;}
      for(let j=0;j<n;j++){const x=K.A.x1-30*K.z,y=l.base-(20+j*40)*K.z;if(j<n-i-1)ART.draw(c,f+'.half',x,y,38*K.z,{shadow:true});}}};};
/* ===== MASH: press the lumps flat ===== */
STEP.mash=(o,K)=>{const f=o.f,n=11,lp=[];const col=BALL[f]||BALL.avocado,base={avocado:'salad',potato:'custard',strawberry:'jam'}[f]||'custard';for(let i=0;i<n;i++){const a=i*2.39996+.4,r=Math.sqrt((i+.5)/n)*.74;lp.push({u:Math.cos(a)*r,v:Math.sin(a)*r,h:1,s:.2+.05*HR[i],sp:new Spring(220,10),tx:0});}
  let taps=0,hits=0,press=0,mx=0,my=-1e3,fin=0,ang=0,bw=new Spring(320,13);
  const L=()=>{const g=geo('bowl');return{g,x:g.x,y:g.y,rx:g.rx,ry:g.ry};},up=()=>lp.filter(p=>p.h>.05);
  function hit(x,y){const l=L();press=1;mx=x;my=y;taps++;bw.hit(7);A.sfx.mash();vib(8);K.shake(2);let any=0;
    for(const p of lp){if(p.h<=.05)continue;const d=dist(x,y,l.x+p.u*l.rx,l.y+p.v*l.ry),R=l.rx*.3+K.tol(6*K.z);if(d<R){any++;p.h=Math.max(0,p.h-(d<R*.6?.62:.4)*K.spd('blender'));if(p.h<.12)p.h=0;p.sp.hit(-5);}
      else if(d<R*2.1){const a=Math.atan2(p.v*l.ry-(y-l.y),p.u*l.rx-(x-l.x));p.u=clamp(p.u+Math.cos(a)*.04,-.78,.78);p.v=clamp(p.v+Math.sin(a)*.04,-.78,.78);p.sp.hit(2);}}
    if(any){hits++;FX.burst(x,y,5+any*2,col.split(',')[1],'drop',.7);if(any>=2)K.good(x,y-60*K.z,any>2?'Big squash!':'Two at once!');}else{FX.ring(x,y,24*K.z,'#fff4d5');K.ok(x,y-50*K.z,'Find the lumps');}}
  return{len:1,pace:.7,upd(dt){press=Math.max(0,press-dt*5.5);bw.upd(dt);lp.forEach(p=>p.sp.upd(dt));if(!up().length&&!fin)fin=.001;if(fin){fin+=dt;if(fin>.45)K.done(clamp(.46+.62*hits/Math.max(1,taps),.4,1),'Aim right at the lumps');}},
    down(x,y){if(!fin)hit(x,y);},move(){},up(){},q:()=>clamp(1-avg(lp.map(p=>p.h)),.2,1)*.92,
    hand(k){const l=L(),p=up()[0];return p?{x:l.x+p.u*l.rx,y:l.y+p.v*l.ry-Math.abs(Math.sin(k*PI))*24*K.z,g:'press'}:null;},
    bot:strokes(()=>{const p=up().sort((a,b)=>b.h-a.h)[0];if(!p||fin)return null;const l=L();return{p:[{x:l.x+p.u*l.rx,y:l.y+p.v*l.ry}],t:.05,gap:.2};}),
    draw(c){const l=L(),sm=1-avg(lp.map(p=>p.h));paintScene(c,l.g);ART.liquid(c,base,l.x,l.y+bw.x*.1,l.rx,l.ry,{t:K.t,ang:sm*2,smooth:sm});
      lp.slice().sort((a,b)=>a.v-b.v).forEach(p=>{const x=l.x+p.u*l.rx,y=l.y+p.v*l.ry,k=p.h,r=l.rx*p.s*(1+(1-k)*.5),q=p.sp.x*.03;if(k<=.02){return;}ART.shadow(c,x+3*K.z,y+r*.5*k,r*1.02,r*.72,.3*k);ball(c,x,y-r*.24*k,r*(1+q),r*lerp(.5,.86,k)*(1-q),col,clamp(.35+k,0,1));});
      if(my>-900){const lift=(1-press)*60*K.z,s=126*K.z;if(ART.known('masher'))ART.tool(c,'masher',mx,my,s,{shadow:true,lift});else{ART.shadow(c,mx+lift*.3,my+lift*.2,44*K.z,30*K.z,.35);c.save();c.translate(mx,my-lift);c.strokeStyle='#c9cdd6';c.lineWidth=7*K.z;c.lineCap='round';for(let j=-1;j<=1;j++){c.beginPath();c.ellipse(0,j*13*K.z,40*K.z,5*K.z,0,0,TAU);c.stroke();}c.strokeStyle='#e7e9ef';c.lineWidth=6*K.z;c.beginPath();c.moveTo(-26*K.z,-6*K.z);c.lineTo(16*K.z,-96*K.z);c.lineTo(30*K.z,4*K.z);c.stroke();c.strokeStyle='#ff7ea5';c.lineWidth=17*K.z;c.beginPath();c.moveTo(16*K.z,-98*K.z);c.lineTo(34*K.z,-152*K.z);c.stroke();c.restore();}}}};};
