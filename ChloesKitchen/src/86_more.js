/* ---------- the feel of a touch, the big moment, Dinner rush and the daily job ---------- */
/* every contact is heard: if a step stays quiet when touched, give it a soft sound of its own */
const FEEL={n:0,rays:0,
  SND:{slice:['place','soft'],peel:['scrape'],grate:['scrape'],wash:['drip'],squeeze:['squeeze'],mash:['mash'],stir:['place','soft'],whisk:['whisk'],knead:['press'],shape:['press'],roll:['press'],fold:['fold'],dip:['drip'],spread:['scrape'],pipe:['squeeze'],season:['season'],top:['place','soft'],stack:['place','soft'],plate:['plate'],skewer:['skewer'],pour:['drip'],ladle:['drip'],crack:['eggTap'],cut:['press'],blend:['tap'],fry:['tap'],toss:['tap'],simmer:['tap'],bake:['tap']},
  touch(k){const q=this.SND[k]||['place','soft'],f=A.sfx[q[0]];if(f)f.apply(A.sfx,q.slice(1));},
  /* gold turns the kitchen light on, silver pops, bronze gets a kind pat */
  grade(g,cb){if(g===3){this.rays=1;A.sfx.clap('few');}else if(g===2)A.sfx.pop();else A.sfx.place('soft');
    if(cb===3)CK.palSay(pick(['Three in a row!','You are on a roll!','Look at you go!']));},
  draw(c,dt){if(this.rays<=0)return;this.rays-=dt*.8;const A0=LY.A;sunRays(c,A0.cx,A0.cy-20*LY.s,Math.max(LY.W,LY.H)*.7,CK.s.t,Math.sin(clamp(this.rays,0,1)*PI)*.35);}};
for(const k of Object.keys(A.sfx)){const f=A.sfx[k];if(typeof f==='function')A.sfx[k]=function(){FEEL.n++;return f.apply(this,arguments);};}
function sunRays(c,x,y,R,t,a){c.save();c.translate(x,y);c.rotate(t*.25);c.fillStyle=rg(c,0,0,10,R,[[0,'rgba(255,236,150,'+a+')'],[1,'rgba(255,236,150,0)']]);for(let i=0;i<12;i++){c.beginPath();c.moveTo(0,0);c.arc(0,0,R,i*TAU/12,i*TAU/12+.22);c.closePath();c.fill();}c.restore();}

/* ===== THE BIG MOMENT: the dish turns in the light, one last touch, the cook holds it up, a photo ===== */
const HOT=id=>!/lemonade|milkshake|salad|smoothiebowl|chocberries|wraps|avotoast|cupcakes/.test(id);
const TOUCH=id=>/soup|salad|friedrice|jollof|spaghetti|dumplings|taco|pizza|burger|kebabs|scramble|wraps|potatocakes|avotoast|cheese/.test(id)?['A pinch of herbs','#5fae3c']:['A snow of sparkles','#fff6da'];
const MOMENT={o:null,t:0,tg:0,bits:[],
  start(o){const s=o.s;this.o=o;this.t=0;this.tg=0;this.bits=[];s.ph='moment';$('#judge').className='';$('#card').className='';FX.clear();document.body.classList.add('moment');ART.need(s.r.id);A.sfx.whoosh();},
  tap(){if(!this.tg){if(this.t<.35)return;this.touch();}else if(this.t-this.tg>.7)this.tg=this.t-9;},
  touch(){this.tg=this.t;A.sfx.season();A.sfx.ooh();vib(12);const col=TOUCH(this.o.s.r.id)[1];for(let i=0;i<60;i++)this.bits.push({u:(HR[i]-.5)*.8,v:(HR[i+60]-.5)*.34,d:HR[i+120]*.35,r:2+3*HR[i+180],col:i%5?col:'#ffd23e'});},
  geo(){const L=LY.land,w=Math.min(L?LY.W*.42:LY.W*.88,L?LY.H*1.0:LY.H*.5);return{L,w,x:L?LY.W*.4:LY.W/2,y:L?LY.H*.55:LY.H*.45};},
  upd(dt){this.t+=dt;if(!this.tg&&this.t>1.9)this.touch();if(this.tg&&this.t-this.tg>1.6){const o=this.o,id=o.s.r.id;this.o=null;document.body.classList.remove('moment');
      (S.photos=S.photos||{})[id]={d:dayKey(),m:Math.max(o.sc.m,(S.photos[id]||{}).m||0)};save();A.sfx.pop();showResult(o);}},
  draw(c){const o=this.o;if(!o)return;const g=this.geo(),t=this.t,id=o.s.r.id,W=LY.W,H=LY.H,in0=eback(clamp(t/.6,0,1));
    c.fillStyle=lg(c,0,0,0,H,[[0,'#5a3450'],[1,'#2e1c38']]);c.fillRect(0,0,W,H);
    sunRays(c,g.x,g.y,Math.max(W,H),t,.3);c.fillStyle=rg(c,g.x,g.y,g.w*.1,g.w*.85,[[0,'rgba(255,240,190,.75)'],[1,'rgba(255,240,190,0)']]);c.fillRect(0,0,W,H);
    c.fillStyle=rg(c,g.x,g.y+g.w*.27,g.w*.1,g.w*.6,[[0,'rgba(20,8,20,.5)'],[1,'rgba(20,8,20,0)']]);el(c,g.x,g.y+g.w*.27,g.w*.62,g.w*.2);c.fill();
    const turn=RM()?0:Math.sin(t*2.1);c.save();c.translate(g.x,g.y+(1-in0)*H*.5);c.rotate(turn*.035);c.scale(1-Math.abs(turn)*.05,1);ART.draw(c,id,0,0,g.w);
    /* a sheen runs across it */
    const u=((t*.6)%1.6)-.3;c.globalCompositeOperation='lighter';soft(c,(u-.5)*g.w,-g.w*.05,g.w*.11,'#ffffff',.14,g.w*.26);c.globalCompositeOperation='source-over';c.restore();
    if(HOT(id))for(let i=0;i<9;i++){const p=(t*.45+HR[i])%1;soft(c,g.x+(HR[i+9]-.5)*g.w*.45+Math.sin(t*2+i)*14,g.y-g.w*.1-p*g.w*.6,g.w*(.04+.07*p),'#ffffff',.3*Math.sin(p*PI)*in0);}
    for(let i=0;i<10;i++){const p=(t*.7+HR[i+200])%1,a=HR[i+210]*TAU;glint(c,g.x+Math.cos(a)*g.w*.55,g.y+Math.sin(a)*g.w*.36,5*Math.sin(p*PI)*LY.s,1.5*Math.sin(p*PI)*LY.s,.95,0);glint(c,g.x+Math.cos(a)*g.w*.55,g.y+Math.sin(a)*g.w*.36,1.5*Math.sin(p*PI)*LY.s,5*Math.sin(p*PI)*LY.s,.95,0);}
    const k=this.tg?t-this.tg:-1;
    if(k>=0)for(const b of this.bits){const q=clamp((k-b.d)/.45,0,1);if(!q)continue;c.fillStyle=b.col;const y=lerp(-H*.45,b.v*g.w,q*q);el(c,g.x+b.u*g.w+Math.sin(q*9+b.d*20)*6*(1-q),g.y+y,b.r*LY.s,b.r*.6*LY.s);c.fill();}
    if(k<0){const p=1+Math.sin(t*6)*.05;label(c,'Tap for the last touch',g.x,g.L?H*.1:H*.13,26*LY.s*p,'#fff');if(t>.6){c.strokeStyle='rgba(255,255,255,.8)';c.lineWidth=4*LY.s;const q=(t*1.3)%1;c.globalAlpha=1-q;c.beginPath();c.arc(g.x,g.y,(20+60*q)*LY.s,0,TAU);c.stroke();c.globalAlpha=1;}}
    else{label(c,k<.6?TOUCH(id)[0]+'!':o.s.r.n,g.x,g.L?H*.1:H*.13,(o.s.r.n.length>18?24:28)*LY.s,'#fff');
      const e=eback(clamp((k-.25)/.45,0,1));if(k>.25){const h=g.L?H*.72:H*.34;PERSON.draw(c,o.s.o.pair?o.s.o.pair[0]:me(),g.L?W-h*.3+(1-e)*W*.3:W*.23-(1-e)*W*.5,g.L?H*.99:H*.985,h,{pose:'give',face:'joy',dish:id});
        /* the photo for the Book */
        const p=eback(clamp((k-.55)/.4,0,1));if(k>.55){const pw=Math.min(150*LY.s,g.L?H*.34:W*.38),x=g.L?pw*.72:W-pw*.68,y=g.L?H*.62:H*.84;c.save();c.translate(x,y);c.rotate(.09);c.scale(p,p);polaroid(c,id,o.sc.m,pw);c.restore();}}}}};
function polaroid(c,id,m,w){const h=w*1.14;c.fillStyle='rgba(20,8,20,.35)';rr(c,-w/2+4,-h/2+7,w,h,6);c.fill();c.fillStyle='#fffdf6';rr(c,-w/2,-h/2,w,h,6);c.fill();c.fillStyle=lg(c,0,-h/2,0,h/2,[[0,'#ffd9e4'],[1,'#ffeec2']]);rr(c,-w*.43,-h/2+w*.07,w*.86,w*.82,4);c.fill();
  ART.draw(c,id,0,-h/2+w*.48,w*.8);ART.draw(c,['','medal.bronze','medal.silver','medal.gold'][m],w*.3,h*.34,w*.3);}

/* ===== DINNER RUSH: neighbours ask, you do the two moments that matter, no clock ===== */
const RUSH={q:null,
  dishes(){const known=RECIPES.filter(r=>mOf(r.id));return known.length>=3?known:CHAPTERS[0].dishes.map(R).concat(known);},
  make(){const n=3+Math.min(2,Math.floor(medals(1)/8)),who=Object.keys(PEOPLE).sort(()=>Math.random()-.5).slice(0,n),used={};
    return{i:0,combo:0,tips:0,got:[],orders:who.map(w=>{const all=this.dishes(),mine=all.filter(r=>r.who===w&&!used[r.id]),free=all.filter(r=>!used[r.id]),r=pick(mine.length?mine:free.length?free:all);used[r.id]=1;
      const L=r.steps.filter(s=>!/plate|wash|season/.test(s.m)),a=ri(0,Math.max(0,Math.ceil(L.length/2)-1)),b=ri(Math.ceil(L.length/2),L.length-1);
      return{who:w,id:r.id,steps:[L[a],L[b]].filter((s,i,q)=>s&&q.indexOf(s)===i).map(s=>{const c={...s,hard:.15,v:ri(0,9)};delete c.alt;return c;})};})};},
  open(){this.q=this.make();this.ticket();},
  ticket(last){const q=this.q,o=q.orders[q.i],r=R(o.id),P=PEOPLE[o.who];go('home');
    modal(`<div class="rush" style="text-align:center">${last?`<p><b>${last}</b></p>`:''}<small>Dinner rush · order ${q.i+1} of ${q.orders.length}${q.combo>1?` · combo ${q.combo}`:''}</small><h2>${P.n} would love</h2>${dishImg(o.id)}<h3>${r.n}</h3><p><small>${o.steps.map(s=>s.l||STEPS[s.m].v).join(', then ')}</small></p></div><div class="dbtn"><button class="btn gh" id="ruX">Close up</button><button class="btn big" id="ruGo">Cook it</button></div>`,{stay:true});
    on($('#ruX'),'click',()=>{A.sfx.tap();this.q=null;closeM();});
    on($('#ruGo'),'click',()=>{A.sfx.bell();closeM();CK.start(o.id,{steps:o.steps,rush:true,relax:true,title:`${P.n} · ${r.n}`});});},
  done(s,sc){const q=this.q;if(!q){go('home');return;}const o=q.orders[q.i],P=PEOPLE[o.who];q.combo=sc.m>=2?q.combo+1:0;const tip=1+sc.m+Math.min(3,q.combo);q.tips+=tip;q.got.push([P.n,tip]);q.i++;
    A.sfx.coin();if(q.i<q.orders.length)return this.ticket(`${P.n}: “${sayTo(P.say[sc.m-1])}” Tip +${tip}`);
    /* coins stay modest: the whole jar once a day, a little after that */
    const first=S.rushDay!==dayKey(),pay=first?Math.min(40,q.tips):Math.min(10,q.tips);S.rushDay=dayKey();S.coins+=pay;S.st.rush=(S.st.rush||0)+1;save();this.q=null;go('home');A.sfx.clap('few');
    modal(`<div style="text-align:center"><h2>Everybody is fed!</h2><p>${q.got.map(([n,t])=>`${n} +${t}`).join(' · ')}</p><p>${ICON('coin',30)} <b>+${pay}</b></p><small>${first?'That is today’s big tip jar.':'Practice makes a happy street. The big tip jar fills again tomorrow.'}</small></div><div class="dbtn"><button class="btn big" id="ruE">Lovely!</button></div>`,{stay:true});
    on($('#ruE'),'click',()=>{A.sfx.tap();closeM();RS.home();});}};

/* ===== THE DAILY JOB: one kind of step, done well twice ===== */
const DAILY={
  get(){if(!S.daily||S.daily.d!==dayKey()){const L=[];RECIPES.forEach(r=>{if(canCook(r))r.steps.forEach(s=>{if(!L.includes(s.m))L.push(s.m);});});if(!L.length)L.push('stir');S.daily={d:dayKey(),k:L[hash(dayKey())%L.length],n:0};}return S.daily;},
  step(k,g){const d=this.get();if(k!==d.k||g<2||d.n>=2)return;d.n++;if(d.n>=2){S.coins+=30;A.sfx.coin();toast('Daily job done! +30','coin');}save();}};
