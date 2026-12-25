/* ---------- the finished dish: on the table, tasted by somebody, medal, coins, and on to the next ---------- */
const RES={o:null,t:0,last:0,kind:'',face:'happy'};
const GUESTY=.2;
function showResult(o){RES.o=o;RES.kind='dish';go('result');}
/* serving a whole menu */
function showMenu(m){const first=!S.menu[m.id];let coins=0;if(first){S.menu[m.id]=1;coins=m.rw;S.coins+=coins;const g=m.gift;if(g[0]==='hat')S.own['ht_'+g[1]]=true;else if(g[0]==='outfit')S.own['of_'+g[1]]=true;else{S.own[g[1]]=true;S.decor[g[1]]=true;}S.loyal[m.who]=(S.loyal[m.who]||0)+2;save();}
  const others=Object.keys(PEOPLE).filter(k=>k!==m.who);RES.o={menu:m,coins,first,ppl:[others[hash(m.id)%others.length],m.who,others[(hash(m.id)+3)%others.length]]};RES.kind='menu';go('result');}
RS.result=function(){layout();FX.clear();const o=RES.o,w=$('#s-result');RES.t=0;RES.last=performance.now();RES.step=0;RES.pan=0;RES.face='happy';RES.said=false;
  const menu=RES.kind==='menu',r=menu?null:o.s.r,who=menu?o.menu.who:r.who,P=PEOPLE[who];
  /* a short grace, once a day and when a menu is served */
  RES.grace=menu||S.grace!==dayKey();if(RES.grace&&!menu){S.grace=dayKey();save();}
  const line=sayTo(menu?pick(['What a table! Thank you, {n}.','All of this, from your kitchen?','Sit down with us, {n}!']):P.say[o.sc.m-1]);RES.line=line;
  if(menu){const g=giftOf(o.menu);w.innerHTML=`<div class="rtop"><h2>${o.menu.n}</h2><p>Served for ${P.n} and friends</p></div>${RES.grace?`<p class="grace" id="rG">${pick(GRACES)}</p>`:''}<div class="bub rb2" id="rB"></div>
     <div class="rpan" id="rP">${o.first?`<div class="rgift">${g.ic}<span><b>${g.n}</b><small>${o.menu.gift[0]==='decor'?'stands in your kitchen now':'is hanging on your page now'}</small></span><span class="rc">${ICON('coin',28)}<b>+${o.coins}</b></span></div>`:'<p class="rw1">Lovely to do it again.</p>'}<div class="dbtn"><button class="btn big" id="rN">Lovely!</button></div></div>`;
    on($('#rN'),'click',()=>{A.sfx.tap();bookTab='menus';go(o.first&&o.menu.gift[0]!=='decor'?'chef':o.first?'home':'book');});}
  else{const sc=o.sc,pr=o.s.o.pair,nx=nextDish(),b=o.best;w.innerHTML=`<div class="rtop"><h2>${r.n}</h2><p>${pr?`by ${esc(pName(pr[0]))} and ${esc(pName(pr[1]))}`:`by ${esc(meName())}`}</p></div>${RES.grace?`<p class="grace" id="rG">${pick(GRACES)}</p>`:''}
    <div class="rmed m${sc.m}" id="rM">${mIcon(sc.m,LY.land?104:112)}${o.crown?`<span class="rcr">${ICON('crown',48)}</span>`:''}</div><div class="bub rb2" id="rB"></div>
    <div class="rpan" id="rP"><div class="rrow"><div class="rst">${o.s.res.map(q=>`<i class="g${q.g}"></i>`).join('')}</div><span class="rc">${ICON('coin',30)}<b id="rC">+0</b></span></div>
     <p class="rbest">${pr?pairLine(o,pr):`Best step: <b>${STEPS[b.m].v}</b>${o.wasM&&sc.m>o.wasM?' · better than last time!':''}`}</p>${o.extra.length?`<div class="chips c">${o.extra.map(x=>`<span class="chip g">${x}</span>`).join('')}${o.up?`<span class="chip l">Level ${lvl()}!</span>`:''}</div>`:o.up?`<div class="chips c"><span class="chip l">Level ${lvl()}!</span></div>`:''}
     <div class="dbtn"><button class="btn gh ico" id="rH" aria-label="Home">${ICON('home',30)}</button><button class="btn gh" id="rA">${ICON('replay',26)}Again</button><button class="btn big" id="rN">Next dish</button></div></div>`;
    on($('#rA'),'click',()=>{A.sfx.tap();CK.start(r.id,{chef:o.s.o.chef,pair:pr});});on($('#rH'),'click',()=>{A.sfx.tap();go('home');});
    on($('#rN'),'click',()=>{A.sfx.tap();const op=newlyOpen();if(op){go('map',{to:op.id});return;}go('home');if(nx)openDish(nx.id);});}
  on(w,'pointerdown',e=>{if(e.target.closest('button'))return;RES.t+=1.2;});
  cancelAnimationFrame(RES.raf);const f=n=>{if(scr!=='result')return;RES.raf=requestAnimationFrame(f);const dt=Math.min(.25,(n-RES.last)/1000);RES.last=n;resUpd(dt);try{resDraw(gx);}catch(e){CK.errs.push(String(e.stack||e));}};RES.raf=requestAnimationFrame(f);};
const pairLine=(o,pr)=>{const q=k=>{const L=o.s.res.filter((_,i)=>i%2===k);const b=L.slice().sort((a,b)=>b.q-a.q)[0];return b?`<b>${esc(pName(pr[k]))}</b>: ${STEPS[b.m].v.toLowerCase()}`:'';};return'Best moments. '+[q(0),q(1)].filter(Boolean).join(' · ');};
/* a chapter that has just come within reach */
function newlyOpen(){for(const c of CHAPTERS)if(c.need&&chOpen(c)&&!S.gate[c.id]){S.gate[c.id]=1;save();setTimeout(()=>{A.sfx.gift();toast(c.n+' is open!',c.i);},450);return c;}return null;}
function resUpd(dt){const o=RES.o,g0=RES.grace?1.9:0;RES.t+=dt;const t=RES.t;FX.upd(Math.min(dt,.05));const at=(k,q,f)=>{if(RES.step<k&&t>=q){RES.step=k;f();}};const G=geo('guest',resGeo());
  at(1,.42,()=>{A.sfx.bell();A.sfx.plate();A.sfx.whoosh();FX.burst(G.plate.x,G.plate.y,16,['#fff','#ffe08a','#ffb3c8'],'spark',1.5);vib(12);});
  at(2,.85,()=>{const m=$('#rM');if(m)m.classList.add('on');if(RES.kind==='dish'){A.sfx.medal(['','bronze','silver','gold'][o.sc.m]);if(o.sc.m===3)FX.burst(G.plate.x,G.plate.y-60*LY.s,34,['#ffd23e','#ff7fa3','#8fd48a','#fff'],'spark',2,1.3);}else A.sfx.medal('gold');const e=$('#rG');if(e){e.classList.add('on');RES.face='yum';}});
  at(3,1.35+g0,()=>{const e=$('#rG');if(e)e.classList.remove('on');RES.face='wow';});
  at(4,1.8+g0,()=>{RES.face=RES.kind==='menu'||o.sc.m>=2?'yum':'happy';A.sfx.bite('soft');if(RES.kind==='dish'){const y=G.plate.y-G.plate.w*.2;FX.burst(G.plate.x,y,14,['#f3c172','#e8a24e','#fff0c8'],'drop',.8);FX.ring(G.plate.x,y,70*LY.s,'#ffe9b0');}});
  at(5,2.35+g0,()=>{RES.face=RES.kind==='menu'||o.sc.m===3?'joy':'happy';const b=$('#rB');b.textContent=RES.line;b.classList.add('on');A.say('mm');for(let i=0;i<5;i++)FX.add('bit',G.x+(i-2)*30*LY.s,G.y-G.h*.55,(i-2)*50*LY.s,-190*LY.s,120*LY.s,1.1,15*LY.s,'#fff','heart');});
  if(!RES.pan&&t>=1){RES.pan=1;(()=>{$('#rP').classList.add('on');if(RES.kind==='dish'&&o.coins)setTimeout(()=>{tw($('#rC'),o.coins,700,v=>'+'+Math.round(v));A.sfx.coin();},260);})();}}
/* the steps above are listed by story; the buttons come early, on their own flag, so they skip none of them */
const resGeo=()=>LY.land?{r:Math.max(LY.W/5.4,LY.H*.4),dy:(.565*LY.H-LY.A.cy)/LY.A.h}:{dy:-.06};
function resDraw(c){c.setTransform(LY.dpr,0,0,LY.dpr,0,0);const o=RES.o,t=RES.t,g=geo('guest',resGeo());paintScene(c,g);const rise=eback(clamp((t-.05)/.5,0,1)),W=LY.W;
  const guest=(w,x,k,h)=>{c.save();c.beginPath();c.rect(0,-50,W,g.y+50);c.clip();PERSON.draw(c,w,x,g.y+(1-k)*h*.9,h,{view:'bust',face:RES.face==='yum'&&w!==(o.menu?o.menu.who:'')&&o.menu?'joy':RES.face,pose:RES.face==='joy'?'cheer':RES.face==='yum'?'taste':'stand',t:t+x*.01});c.restore();};
  if(RES.kind==='menu'){const dx=LY.land?g.r*1.15:Math.min(g.r*.72,W*.33);guest(o.ppl[0],g.x-dx,rise,g.h*.8);guest(o.ppl[2],g.x+dx,rise,g.h*.8);guest(o.ppl[1],g.x,rise,g.h*(LY.land?.88:.94));
    o.menu.d.forEach((d,i)=>{const k=clamp((t-.12*i)/.42,0,1),w=g.plate.w*(LY.land?.86:.7),x=g.plate.x+(i-1)*(LY.land?g.r*.95:Math.min(g.r*.72,W*.32)),y=g.plate.y+(i===1?g.r*.13:0);ART.draw(c,d,x,y-(1-k*k)*240*LY.s,w,{shadow:true});});}
  else{guest(o.s.r.who,g.x,rise,g.h*(LY.land?.93:1));const k=clamp(t/.42,0,1),land=t>.42?Math.exp(-(t-.42)*7)*Math.sin((t-.42)*26)*.1:0,w=g.plate.w*1.12;ART.draw(c,o.s.r.id,g.plate.x,g.plate.y-(1-k*k)*300*LY.s,w,{shadow:true,sx:1+land,sy:1-land});if(t>.6&&t<9)ART.steam(c,g.plate.x,g.plate.y-w*.25,w*.3,t,.35);if(t>.5&&o.sc.m===3)ART.spark(c,g.plate.x+w*.36,g.plate.y-w*.2,18*LY.s,t);}
  FX.draw(c);}
function resultResize(){layout();}
