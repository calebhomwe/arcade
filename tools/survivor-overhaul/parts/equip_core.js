/*EQUIP-V1: gear with levels, blueprints, merge steps and a skill at each rarity; player level, rubies, treasures. Art: assets/looks/gear.webp (parts/art3d/gear_icons.py).*/
const GI_N=__ATLAS__,GI_I={};GI_N.forEach((n,i)=>GI_I[n]=i);
const GI=(n,s)=>{const i=GI_I[n]||0;return '<i class="gi" style="--gx:'+(i%12/11*100).toFixed(3)+'%;--gy:'+(Math.floor(i/12)/(__ROWS__-1)*100).toFixed(3)+'%'+(s?';--gs:'+s+'px':'')+'"></i>';};
/* everything that is not an item: player level, rubies, blueprints, treasures, today's shop, trials */
const HD={d:{xp:0,lv:0,ru:0,bp:{},tre:{},pity:0,deal:{day:'',got:[]},tri:{},nw:[],free:0},
  load(){let o=null;try{o=JSON.parse(localStorage.getItem('survivorHub')||'null');}catch(e){}if(o&&typeof o==='object')this.d=Object.assign(this.d,o);const D=this.d;for(const k of ['xp','lv','ru','pity'])if(!isFinite(+D[k]))D[k]=0;for(const k of ['bp','tre','tri'])if(!D[k]||typeof D[k]!=='object')D[k]={};if(!Array.isArray(D.nw))D.nw=[];if(!D.deal||!Array.isArray(D.deal.got))D.deal={day:'',got:[]};
    if(!D.lv){/* an older save starts at the level it has already earned; a new player starts at 1 */D.lv=1;let x=(achieves.lifeK||0)*.008+(achieves.lifeB||0)*14;while(x>=this.need(D.lv)&&D.lv<20){x-=this.need(D.lv);D.lv++;}D.xp=Math.floor(Math.min(x,this.need(D.lv)-1));this.save();}},
  save(){try{if(LAB.on)return;localStorage.setItem('survivorHub',JSON.stringify(this.d));}catch(e){}},
  need(l){return Math.round(60+20*Math.pow(l,1.15));},
  bp(k,n){this.d.bp[k]=Math.max(0,(this.d.bp[k]||0)+n);},
  gain(x){const up=[],D=this.d;D.xp+=Math.round(x);while(D.xp>=this.need(D.lv)){D.xp-=this.need(D.lv);D.lv++;const r={lv:D.lv,ru:D.lv%5?8:30,g:D.lv*25,bp:[]};D.ru+=r.ru;gold+=r.g;for(let i=0;i<3;i++){const k=GEAR_SLOTS[Math.floor(Math.random()*6)][0];this.bp(k,1);r.bp.push(k);}up.push(r);}return up;}
};
/* treasures: found on bosses, each makes you a little stronger for good */
const TREA={K:[1,3,6,10,15],
  L:[['horn',"Ram's Horn",{atk:.02},'Priests blew these at Jericho and the walls fell. Joshua 6'],['sling',"Shepherd's Sling",{crit:.01},'David beat Goliath with one smooth stone. 1 Samuel 17'],['lamp','Oil Lamp',{pick:6},'Keep your lamp full and ready. Matthew 25'],['staff',"Shepherd's Staff",{hp:9},'A good shepherd guides with it. Psalm 23'],['harp',"David's Harp",{regen:.15},'David played and King Saul felt better. 1 Samuel 16'],['anchor','Anchor',{arm:.01},'Hope holds you like an anchor. Hebrews 6'],
    ['loaves','Loaves and Fish',{food:.15},'Five loaves and two fish fed five thousand. Matthew 14'],['olive','Olive Branch',{hpp:.02},'A dove brought Noah a fresh olive leaf. Genesis 8'],['manycoat','Coat of Many Colours',{gold:.03},"Jacob's gift to Joseph. Genesis 37"],['scroll','Scroll',{xp:.03},"Jesus read from Isaiah's scroll. Luke 4"],['crown','Crown of Life',{boss:.04},'Promised to those who keep going. James 1'],['ark',"Noah's Ark",{team:.06},'Two of every kind came on board. Genesis 6']],
  lv(id){const n=HD.d.tre[id]||0;let l=0;for(const k of this.K)if(n>=k)l++;return l;},
  give(i){const t=this.L[i];if(!t)return null;HD.d.tre[t[0]]=(HD.d.tre[t[0]]||0)+1;if(!HD.d.nw.includes('t:'+t[0]))HD.d.nw.push('t:'+t[0]);HD.save();return t;},
  find(){/* a boss may leave one; what you do not have yet comes first */const m=Math.min(12,(sioc.stage||1)+2),P=[];for(let i=0;i<m;i++){const l=this.lv(this.L[i][0]);if(l<5)for(let k=0;k<(l?1:4);k++)P.push(i);}return P.length?this.give(P[Math.floor(Math.random()*P.length)]):null;},
  total(){const o={};for(const t of this.L){const l=this.lv(t[0]);if(l)for(const k in t[2])o[k]=(o[k]||0)+t[2][k]*l;}return o;}
};
/* what each number means in words */
const FX_TXT={atk:v=>'+'+Math.round(v*100)+'% attack',hp:v=>'+'+Math.round(v)+' health',hpp:v=>'+'+Math.round(v*100)+'% health',crit:v=>'+'+(Math.round(v*1000)/10)+'% crit chance',cdmg:v=>'Crits hit '+Math.round(v*100)+'% harder',arm:v=>Math.round(v*1000)/10+'% less damage taken',regen:v=>'Heal '+(Math.round(v*100)/100)+' a second',
  cdr:v=>'Attack '+(Math.round(v*1000)/10)+'% faster',spd:v=>'+'+(Math.round(v*1000)/10)+'% move speed',pick:v=>'+'+Math.round(v)+' pickup range',gold:v=>'+'+Math.round(v*100)+'% gold',xp:v=>'+'+Math.round(v*100)+'% XP',boss:v=>'+'+Math.round(v*100)+'% damage to bosses and elites',full:v=>'+'+Math.round(v*100)+'% damage to enemies at full health',
  low:v=>'+'+Math.round(v*100)+'% damage when below half health',near:v=>'+'+Math.round(v*100)+'% damage to enemies close to you',food:v=>'Food heals '+Math.round(v*100)+'% more',kill:v=>'Every defeat heals '+(Math.round(v*100)/100),team:v=>'Friends hit '+Math.round(v*100)+'% harder',dash:v=>'Dash is ready '+Math.round(v*100)+'% sooner',rr:v=>'+'+v+' reroll each run',
  guard:v=>'Blocks one hit every '+v+' seconds',save:()=>'Once a run, get back up at half health',blast:()=>'When you are hurt, enemies are thrown back',hurry:()=>'When you are hurt, run 25% faster for 3 seconds',shock:v=>Math.round(v*100)+'% of crits call lightning',trail:()=>'Leave a trail of fire as you run',aura:()=>'Light burns enemies near you',calm:v=>'Enemies near you are '+Math.round(v*100)+'% slower',light:()=>'Every 30 seconds a wave of light hits everything near you'};
const SET_GOD={n:'Armour of God',ref:'Ephesians 6',it:['spirit','breastplate','helm','truthbelt','faith','peace'],b:[[2,{atk:.10,hpp:.10}],[4,{arm:.08}],[6,{light:1}]]};
Object.assign(GEAR,{
  CAP:[10,20,30,40,60,80],PST:[0,0,0,5,5,6],PMX:[0,0,0,2,2,3],
  load(){try{const d=JSON.parse(localStorage.getItem('survivorGear')||'null');if(d&&Array.isArray(d.inv)){this.inv=d.inv.filter(g=>g&&GEAR_ITEMS[g.it]&&g.r>=0&&g.r<=5);this.eq=d.eq||{};this.nid=Math.max(d.nid||1,1+Math.max(0,...this.inv.map(g=>g.id)));}}catch(e){}
    for(const g of this.inv){g.l=Math.max(1,g.l|0);g.p=Math.max(0,Math.min(this.PMX[g.r],g.p|0));}for(const k in this.eq)if(!this.byId(this.eq[k]))delete this.eq[k];},
  give(it,r,p){const g={id:this.nid++,it,r,l:1,p:p||0};this.inv.push(g);HD.d.nw.push(g.id);if(HD.d.nw.length>80)HD.d.nw.shift();return g;},
  name(g){return GEAR_ITEMS[g.it].name;},rank(g){return GEAR_RAR[g.r].n+(g.p?' +'+g.p:'');},
  cap(g){return this.CAP[g.r]+(g.p||0)*this.PST[g.r];},
  cost(g,l){l=l||g.l;return {g:60+26*l,b:1+Math.floor(l/15)};},
  paid(g){let a=0,b=0;for(let l=1;l<g.l;l++){const c=this.cost(g,l);a+=c.g;b+=c.b;}return {g:a,b};},
  isOn(g){return this.eq[GEAR_ITEMS[g.it].slot]===g.id;},
  on(sl){return this.byId(this.eq[sl]);},
  base(g){const I=GEAR_ITEMS[g.it],o={},m=(1+g.r*.75+(g.p||0)*.2)*(1+.02*(g.l-1));for(const k in I.st)o[k]=I.st[k]*m;return o;},
  stats(g){const I=GEAR_ITEMS[g.it],o=this.base(g);for(let i=0;i<g.r;i++){const s=I.sk[i];for(const k in s){if(k==='wd'||k==='wl'||k==='wc')continue;o[k]=k==='guard'&&o[k]?Math.min(o[k],s[k]):(o[k]||0)+s[k];}}return o;},
  add(t,o){for(const k in o)t[k]=k==='guard'&&t[k]?Math.min(t[k],o[k]):(t[k]||0)+o[k];return t;},
  godN(){return SET_GOD.it.filter(i=>{const g=this.on(GEAR_ITEMS[i].slot);return g&&g.it===i;}).length;},
  total(){const t={};for(const sl in this.eq){const g=this.byId(this.eq[sl]);if(g)this.add(t,this.stats(g));}const n=this.godN();for(const [k,o] of SET_GOD.b)if(n>=k)this.add(t,o);return this.add(t,TREA.total());},
  weapon(){const g=this.on('weapon');if(!g)return null;const I=GEAR_ITEMS[g.it],o={id:I.w,d:0,l:1,c:0};for(let i=0;i<g.r;i++){o.d+=I.sk[i].wd||0;o.l+=I.sk[i].wl||0;o.c+=I.sk[i].wc||0;}return o;},
  worth(o){const W={atk:1000,hp:4,hpp:420,crit:900,cdmg:260,arm:1000,regen:110,cdr:1000,spd:500,pick:.9,gold:180,xp:300,boss:420,full:320,low:260,near:380,food:60,kill:160,dash:120,rr:30,save:160,blast:70,hurry:50,shock:900,trail:110,aura:110,calm:300,light:200,team:260,wd:420,wl:90,wc:420};let s=0;for(const k in o)s+=k==='guard'?1400/o[k]:(W[k]||0)*o[k];return s;},
  /* one number to compare items with */
  pow(g){const o=Object.assign({},this.stats(g)),I=GEAR_ITEMS[g.it];if(I.w)for(let i=0;i<g.r;i++)for(const k of ['wd','wl','wc'])if(I.sk[i][k])o[k]=(o[k]||0)+I.sk[i][k];return Math.round(this.worth(o)+10);},
  power(){const w=this.weapon(),o=Object.assign({},this.total());if(w){o.wd=w.d;o.wl=w.l-1;o.wc=w.c;}return Math.round(100+this.worth(o)+HD.d.lv*4);},
  apply(){const t=this.total();
    if(t.atk)player.metaAtk*=1+t.atk;{const h=Math.round((player.maxHp+(t.hp||0))*(1+(t.hpp||0)));player.maxHp=h;player.hp=h;}
    if(t.crit)player.metaCrit=(player.metaCrit||0)+t.crit;if(t.cdmg)player.critMul+=t.cdmg;if(t.arm)player.metaArmor=Math.min(.7,(player.metaArmor||0)+t.arm);
    if(t.regen)player.metaRegen=(player.metaRegen||0)+t.regen;if(t.spd){player.baseSpeed*=1+t.spd;player.speed=player.baseSpeed;}
    player.gearPick=t.pick||0;if(t.gold)player.goldMul*=1+t.gold;player.gearCdr=Math.min(.4,t.cdr||0);if(t.kill)player.metaLeech=(player.metaLeech||0)+t.kill;GX.start(t);},
  roll(ch,win){const u=Math.random();let r=Math.min(3,Math.floor((ch-1)/3));if(u<.05)r+=2;else if(u<.27)r+=1;else if(u>.8)r-=1;return Math.max(0,Math.min(ch>=9&&win&&Math.random()<.05?4:3,r));},
  POOL(s){return Object.keys(GEAR_ITEMS).filter(k=>!!GEAR_ITEMS[k].S===!!s);},
  loot(win){const ch=player.chapter||1,n=Math.min(5,1+Math.floor((CAMP.on?CAMP.st:gameTime)/150)+(win?2:0)),K=this.POOL(),got=[],fresh=!this.inv.length;
    for(let i=0;i<n;i++){let r=this.roll(ch,win),it=K[Math.floor(Math.random()*K.length)];
      if(fresh&&i===0){/* the very first find is a weapon that plays differently from yours */const h=(HEROES[selectedHero]||{}).weapon,W=['slugger','scatter','rifle'].filter(k=>GEAR_ITEMS[k].w!==h);it=W[Math.floor(Math.random()*W.length)];}
      else if(r===3&&ch>=4&&Math.random()<.04){const S=this.POOL(1);it=S[Math.floor(Math.random()*S.length)];}
      got.push(this.give(it,r));}
    /* blueprints and player XP for what happened since the run (or this try) began */
    const b=Math.max(0,bossCount-GX.b0),k=Math.max(0,(player.kills||0)-GX.k0),tm=Math.max(0,gameTime-GX.t0),L=GX.pay={bp:{},ru:Math.min(12,b*2),xp:Math.round(k*.012+b*22+(win?60:0)+Math.min(900,tm)/10),lv0:HD.d.lv,x0:HD.d.xp,up:[]};
    const packs=1+Math.min(3,b)+(win?1:0);for(let i=0;i<packs;i++){const s=GEAR_SLOTS[Math.floor(Math.random()*6)][0];L.bp[s]=(L.bp[s]||0)+2;}if(tm<25&&!win){L.bp={};}
    for(const s in L.bp)HD.bp(s,L.bp[s]);HD.d.ru+=L.ru;L.up=HD.gain(L.xp);HD.save();if(L.up.length)saveMeta();
    this.lastLoot=got;this.save();return got;},
  /* ---- merging ---- */
  need(g){/* what the next step eats: how many, and whether they must be the same item */
    if(g.r<3)return {n:2,same:1,r:g.r,to:[g.r+1,0]};const S=!!GEAR_ITEMS[g.it].S;
    if(g.r===3)return g.p===0?{n:1,r:3,to:[3,1]}:g.p===1?{n:2,r:3,to:[3,2]}:{n:S?2:1,same:S?0:1,r:3,to:[4,0]};
    if(g.r===4)return g.p<2?{n:1,r:4,to:[4,g.p+1]}:{n:S?2:1,same:S?0:1,r:4,to:[5,0]};
    return g.p<3?{n:1,r:5,to:[5,g.p+1]}:null;},
  food(g){const N=this.need(g);if(!N)return [];const sl=GEAR_ITEMS[g.it].slot;return this.inv.filter(x=>x.id!==g.id&&x.r===N.r&&!this.isOn(x)&&GEAR_ITEMS[x.it].slot===sl&&(!N.same||x.it===g.it)&&(g.r<3||!GEAR_ITEMS[x.it].S||x.it===g.it)).sort((a,b)=>(a.p-b.p)||(a.l-b.l));},
  canMerge(g){const N=this.need(g);return !!N&&this.food(g).length>=N.n;},
  back(g){/* levels are never lost: gold and blueprints come back */const c=this.paid(g);if(c.g){gold+=c.g;HD.bp(GEAR_ITEMS[g.it].slot,c.b);}g.l=1;return c;},
  drop(g){this.inv=this.inv.filter(x=>x.id!==g.id);HD.d.nw=HD.d.nw.filter(x=>x!==g.id);},
  merge(g,use){const N=this.need(g);if(!N)return null;use=(use||this.food(g).slice(0,N.n)).filter(Boolean);if(use.length<N.n)return null;for(const x of use){this.back(x);this.drop(x);}g.r=N.to[0];g.p=N.to[1];if(!HD.d.nw.includes(g.id))HD.d.nw.push(g.id);this.save();HD.save();saveMeta();return g;},
  mergeAll(){let n=0,go=true;const out=[];while(go){go=false;for(const g of this.inv.slice().sort((a,b)=>a.r-b.r||(this.isOn(b)?1:0)-(this.isOn(a)?1:0)||b.l-a.l)){if(g.r<3&&this.canMerge(g)){this.merge(g);if(!out.includes(g))out.push(g);n++;go=true;break;}}}this.merged=out.filter(g=>this.byId(g.id));return n;},
  /* ---- levelling ---- */
  canUp(g){if(!g||g.l>=this.cap(g))return false;const c=this.cost(g);return gold>=c.g&&(HD.d.bp[GEAR_ITEMS[g.it].slot]||0)>=c.b;},
  up(g,max){let n=0;while(this.canUp(g)&&(max||!n)){const c=this.cost(g);gold-=c.g;HD.bp(GEAR_ITEMS[g.it].slot,-c.b);g.l++;n++;}if(n){this.save();HD.save();saveMeta();}return n;},
  equip(g){const sl=GEAR_ITEMS[g.it].slot,o=this.on(sl);if(o&&o.id!==g.id&&o.l>g.l){/* the level you paid for moves to the new item */const c=this.back(o);let l=1,a=c.g,b=c.b;const k=sl;const cap=this.cap(g);while(g.l<cap){const q=this.cost(g);if(a<q.g||b<q.b)break;a-=q.g;b-=q.b;gold-=q.g;HD.bp(k,-q.b);g.l++;}}
    this.eq[sl]=g.id;this.save();HD.save();saveMeta();},
  take(sl){delete this.eq[sl];this.save();},
  SAL:[1,3,8,20,60,160],
  salvage(g){const c=this.back(g),n=this.SAL[g.r]*(1+(g.p||0)*.5)|0;HD.bp(GEAR_ITEMS[g.it].slot,n);if(this.isOn(g))this.take(GEAR_ITEMS[g.it].slot);this.drop(g);this.save();HD.save();saveMeta();return n;},
  best(sl){return this.inv.filter(g=>GEAR_ITEMS[g.it].slot===sl).sort((a,b)=>this.flat(b)-this.flat(a))[0];},
  flat(g){/* worth of an item if it carried the slot's level */const o=this.on(GEAR_ITEMS[g.it].slot),l=g.l;g.l=Math.min(this.cap(g),Math.max(g.l,o?o.l:1));const v=this.pow(g);g.l=l;return v;},
  better(sl){const b=this.best(sl),o=this.on(sl);return b&&(!o||this.flat(b)>this.flat(o)+1)?b:null;},
  equipBest(){let n=0;for(const [sl] of GEAR_SLOTS){const b=this.better(sl);if(b){this.equip(b);n++;}}return n;},
  /* ---- tiles ---- */
  tile(g,o){o=o||{};const I=GEAR_ITEMS[g.it];return '<button class="tl r'+g.r+(I.S?' S':'')+(o.c?' '+o.c:'')+'" data-a="'+(o.a||'item')+'" data-v="'+g.id+'" aria-label="'+this.rank(g)+' '+I.name+'">'+GI(I.img||g.it)+'<b>Lv.'+g.l+'</b>'+(g.p?'<u>'+g.p+'</u>':'')+(I.S?'<em>S</em>':'')+(o.x||'')+'</button>';},
  cardHTML(g){return this.tile(g,{a:''}).replace('<button','<span').replace('</button>','</span>');},
  lootHTML(){const L=GX.pay||{bp:{},up:[]};let h='';if(this.lastLoot.length)h+='<div class="gLoot"><div class="gLootT">YOU FOUND</div><div class="gLootR">'+this.lastLoot.map(g=>this.cardHTML(g)).join('')+Object.keys(L.bp).map(s=>'<span class="tl bpT">'+GI('bp_'+s)+'<b>\u00d7'+L.bp[s]+'</b></span>').join('')+(L.ru?'<span class="tl bpT">'+GI('ruby')+'<b>\u00d7'+L.ru+'</b></span>':'')+GX.tre.map(t=>'<span class="tl r4 tre">'+GI(t)+'</span>').join('')+TEAM.last.map(g=>HUB.ttile(g,{a:''}).replace('<button','<span').replace('</button>','</span>')).join('')+'</div></div>';
    const D=HD.d;h+='<div class="xpRow"><b>LEVEL '+D.lv+'</b><span><i style="width:'+Math.round(D.xp/HD.need(D.lv)*100)+'%"></i></span><em>+'+(L.xp||0)+' XP</em></div>';
    if(L.up.length){const r=L.up.reduce((a,u)=>a+u.ru,0),g=L.up.reduce((a,u)=>a+u.g,0);h+='<div class="xpUp">LEVEL UP! <span>'+GI('ruby',20)+r+'</span><span>'+GI('m_coin',20)+g+'</span><span>'+GI('bp_weapon',20)+L.up.length*3+'</span></div>';}return h;}
});
/* gear at work inside a run */
const GX={t:{},w:null,chip:{},k0:0,b0:0,t0:0,k:-1,pay:null,tre:[],gd:0,hur:0,sav:0,lt:0,tr:0,au:0,sh:0,
  start(t){this.t=t;this.w=GEAR.weapon();this.k=-1;this.pay=null;this.tre=[];this.gd=0;this.hur=0;this.sav=0;this.lt=12;this.tr=0;this.au=0;this.sh=0;this.chip={};
    for(const id of TEAM.eq.tech){const g=TEAM.byId(id),I=g&&TEAM_ITEMS[g.it];if(I&&I.w)this.chip[I.w]={d:.15*TEAM.mul(g.r),c:g.r>=5?.2:0};}
    if(t.rr)setTimeout(()=>{rerollsLeft+=t.rr;},0);},
  first(id){return this.w&&!LAB.on?this.w.id:id;},lvl(){return this.w&&!LAB.on?Math.min(4,this.w.l):1;},
  wd(id){let m=1;if(this.w&&this.w.id===id)m+=this.w.d;const c=this.chip[id];if(c)m+=c.d;const h=HEROES[player.runHero||selectedHero];if(h&&h.weapon===id)m+=.2;return m;},
  wc(id){let m=1;if(this.w&&this.w.id===id)m-=this.w.c;const c=this.chip[id];if(c)m-=c.c;return Math.max(.4,m);},
  mul(e){const t=this.t;let m=1;if(t.boss&&(e.isBoss||e.isElite))m+=t.boss;if(t.full&&e.hp>=e.maxHp*.99)m+=t.full;if(t.low&&player.hp<player.maxHp*.5)m+=t.low;if(t.near){const x=e.x-player.x,y=e.y-player.y;if(x*x+y*y<22500)m+=t.near;}return m;},
  crit(e){if(this.t.shock&&this.sh<=0&&Math.random()<this.t.shock){this.sh=.18;const x=e.x,y=e.y,d=(10+player.level*1.6)*(player.metaAtk||1);setTimeout(()=>{if(state==='play'){strikeLightning(x,y,46,d);whiteFlash=Math.min(whiteFlash,.05);}},60);}},
  block(){if(!this.t.guard||this.gd>0||LAB.on)return false;this.gd=this.t.guard;player.iframes=Math.max(player.iframes||0,.6);addFloater(player.x,player.y-34,'BLOCKED','#ffe08a',.7,16);sfx('shield');TEAM.ring(player.x,player.y,90,'#ffe08a');return true;},
  hurt(){const t=this.t;if(t.blast)this.push(130,(6+player.level)*(player.metaAtk||1),120,'#ffe08a');if(t.hurry)this.hur=3;},
  push(r,d,kb,c){TEAM.hitAt(player.x,player.y,r,d,kb);TEAM.ring(player.x,player.y,r,c);},
  save(){if(this.t.save&&!this.sav&&player.hp<=0){this.sav=1;player.hp=player.maxHp*.5;player.iframes=3;addFloater(player.x,player.y-46,'STAND FIRM!','#ffe08a',1.4,24);sfx('relic');whiteFlash=Math.max(whiteFlash,.3);this.push(240,60+player.level*6,200,'#ffe08a');}},
  boss(){if(LAB.on)return;if(Math.random()<.17){const t=TREA.find();if(t){this.tre.push(t[0]);const l=TREA.lv(t[0]);setTimeout(()=>{if(state==='play'){warn('TREASURE: '+t[1].toUpperCase());sfx('relic');}},1500);}}},
  update(dt){if(this.k<0){this.k=1;this.k0=player.kills||0;this.b0=bossCount;this.t0=gameTime;}const t=this.t;this.gd-=dt;this.sh-=dt;
    if(this.hur>0){this.hur-=dt;player.gxS=1.25;}else player.gxS=1;
    if(t.trail&&player.moving&&(this.tr-=dt)<=0){this.tr=.26;zones.push({kind:'burn',x:player.x,y:player.y+8,r:26,dur:1.5,tick:0,dmg:(3+player.level*.45)*(player.metaAtk||1)*t.trail});}
    if(t.calm){const k=t.calm*dt;for(const e of enemies){if(e.hp<=0||e.isBoss)continue;const x=e.x-player.x,y=e.y-player.y,d=Math.hypot(x,y);if(d<150&&d>1){const v=(e.speed||60)*k;e.x+=x/d*v;e.y+=y/d*v;}}}
    if(t.aura&&(this.au-=dt)<=0){this.au=1;TEAM.hitAt(player.x,player.y,95,(4+player.level*.7)*(player.metaAtk||1),0);}
    if(t.light&&(this.lt-=dt)<=0){this.lt=30;whiteFlash=Math.max(whiteFlash,.18);sfx('relic');addFloater(player.x,player.y-46,'LET THERE BE LIGHT','#fff3b0',1.3,20);this.push(460,(40+player.level*7)*(player.metaAtk||1),160,'#fff3b0');}}
};
