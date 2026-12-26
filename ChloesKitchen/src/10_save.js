/* ---------- save + migration ---------- */
const KEY='chloeKitchen_v2';
const LEGACY=['chloeKitchen_v1','chloeKitchenSave_v2','chloeKitchenSave_v1'];
const DEF={v:3,cook:'',name:'', /* who plays: 'chloe' or 'micah', and the player's own name */
  coins:40,xp:0,prog:1,stars:{},bought:{},own:{},theme:'strawberry',
  apron:'strawberry',hat:'chef', /* what Chloe wears: an outfit id and a hat id (art reads both) */
  decor:{plant:false,runner:false,curtain:false,cat:false,lamp:false},
  cfg:{music:55,sfx:88,amb:50,voice:80,asmr:false,relax:false,assist:false,rm:false,mute:false,big:false,kbd:false,silentOk:false},
  seen:{},      /* step kind -> how often it was played */
  skill:{},     /* step kind -> best grade 1..3 */
  mast:{},      /* dish -> {best 0..100, plays, m medal 0..3, crown, steps:[grades]} */
  photos:{},
  found:{},     /* dish -> day it was found on the pantry table or cooked */
  hint:{},      /* dish -> how many hints were asked for */
  loyal:{},     /* person -> hearts */
  menu:{},      /* menu -> 1 served */
  gate:{},      /* chapter -> 1 opened (announced) */
  pantry:{d:'',ing:[],tools:[]},
  dod:{d:'',done:0},grace:'',first:1,
  chal:{d:'',done:{}},claim:{},
  st:{meals:0,perfect:0,combo:0,cuts:0,photos:0,gold:0,pair:0,given:0},migrated:false};
function dm(b,o){const r={...b};for(const k in o){if(o[k]&&typeof o[k]==='object'&&!Array.isArray(o[k])&&b[k]&&typeof b[k]==='object'&&!Array.isArray(b[k]))r[k]=dm(b[k],o[k]);else if(o[k]!==undefined)r[k]=o[k];}return r;}
const clone=o=>JSON.parse(JSON.stringify(o));
function migrate(){
  try{
    if(localStorage.getItem(KEY))return null;
    for(const k of LEGACY){const raw=localStorage.getItem(k);if(!raw)continue;
      const o=JSON.parse(raw);const n=clone(DEF);n.v=2;
      n.coins=o.coins??n.coins;n.xp=o.xp??n.xp;n.prog=o.prog??o.progress??n.prog;
      n.stars=o.stars||o.levelStars||{};n.bought=o.bought||o.purchasedRecipes||{};
      n.own=o.own||o.purchases||{};n.theme=o.theme||n.theme;n.apron=o.apron||n.apron;
      n.hat=o.hat!==undefined?o.hat:true;n.mast=o.mast||o.mastery||{};
      n.loyal=o.loyal||o.loyalty||{};n.claim=o.claim||o.claimed||{};
      const st=o.st||o.stats||{};n.st=dm(n.st,{meals:st.meals||0,perfect:st.perfect||st.perfects||0,combo:st.combo||st.bestCombo||0,cuts:st.cuts||0,photos:st.photos||0});
      const cf=o.cfg||o.settings||{};n.cfg=dm(n.cfg,{music:cf.music,sfx:cf.sfx,amb:cf.amb??cf.ambient,asmr:cf.asmr,relax:cf.relax??cf.relaxed,rm:cf.rm??cf.reducedMotion,mute:cf.mute??cf.muted,big:cf.big});
      const dc=o.decor||{};n.decor=dm(n.decor,{plant:dc.plant,runner:dc.runner,curtain:dc.curtain??dc.curtains,cat:dc.cat??dc.pet,lamp:dc.lamp});
      n.migrated=true;localStorage.setItem(KEY,JSON.stringify(n));return k;}
  }catch(e){}
  return null;
}
const MIGRATED_FROM=migrate();
const medalOf=v=>v>=86?3:v>=62?2:v>0?1:0;
/* saves of the first version (v2) keep everything they had: coins, levels, best scores, things bought */
function up3(s,raw){if((raw.v||2)>=3)return s;
  s.v=3;s.seen={};
  for(const id in s.mast){const m=s.mast[id];m.plays=m.plays||m.n||1;m.best=m.best||60;m.m=medalOf(m.best);s.found[id]=s.found[id]||'before';}
  const UL=['pancakes','scramble','berrycakes','frenchtoast','avotoast','grilledcheese','milkshake','cookies','burger','salad'];
  UL.forEach((id,i)=>{if(i<(s.prog||1)-1||s.bought[id])s.found[id]=s.found[id]||'before';});
  const O={strawberry:'strawberry',vanilla:'vanilla',pistachio:'mint',lavender:'lavender',chocolate:'cocoa'};
  const ap=s.apron;
  for(const k in O)if(s.own['ap_'+k])s.own['of_'+O[k]]=true;
  if(O[ap])s.own['of_'+O[ap]]=true;s.apron=O[ap]||'strawberry';s.hat=s.hat===false?'none':typeof s.hat==='string'?s.hat:'chef';
  if(raw.coins===undefined)s.coins=DEF.coins;
  s.first=Object.keys(s.mast).length?0:1;
  return s;}
function load(){try{const r=localStorage.getItem(KEY);if(!r)return clone(DEF);const o=JSON.parse(r);return up3(dm(clone(DEF),o),o);}catch(e){return clone(DEF);}}
let S=load();
const SYSRM=(()=>{try{return matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){return false;}})();
const RM=()=>S.cfg.rm||SYSRM;
let saveT=0;
function save(){try{localStorage.setItem(KEY,JSON.stringify(S));}catch(e){}if(typeof hdr==='function')hdr();}
const lvl=()=>1+Math.floor(Math.sqrt(S.xp/50));
const xpIn=()=>S.xp-50*Math.pow(lvl()-1,2),xpNd=()=>50*Math.pow(lvl(),2)-50*Math.pow(lvl()-1,2);
const totStars=()=>Object.values(S.stars).reduce((a,b)=>a+(b||0),0);
const medals=k=>Object.keys(S.mast).filter(id=>(S.mast[id].m||0)>=(k||1)).length;
const mOf=id=>(S.mast[id]&&S.mast[id].m)||0,playsOf=id=>(S.mast[id]&&S.mast[id].plays)||0;
/* the player's cook, and the friend who helps */
const COOKS={chloe:{n:'Chloe',free:'strawberry'},micah:{n:'Micah',free:'ocean'}};
const me=()=>S.cook==='micah'?'micah':'chloe',pal=()=>me()==='chloe'?'micah':'chloe';
const meName=()=>(S.name||'').trim()||COOKS[me()].n,palName=()=>COOKS[pal()].n;
