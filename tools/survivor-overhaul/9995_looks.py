#!/usr/bin/env python3
"""9995 - LOOKS-V1: 3D-rendered hero and friends, a style screen (hair, hats, skin, eyes, face, beard, outfit and their colours),
and a fair start: Head Start no longer hands over the ULT, towers or friends; friends join when a stage boss falls.
Needs assets/looks (built by parts/art3d). Usage: python3 9995_looks.py index.html"""
import sys,os
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'LOOKS-V1' in s: raise SystemExit('9995: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9995: anchor {k}x (want {c}): {o[:90]!r}')
    s=s.replace(o,n)
js=open(here+'/parts/looks.js',encoding='utf-8').read(); off=open(here+'/parts/looks_offsets.json').read().strip()
js=js.replace('/*OFFSETS*/{}/*END*/',off)
rep("/*CHIBI-V1: one upright",js+"LOOK.load();\n/*CHIBI-V1 (now only the stand-in until the 3D pictures load): one upright")
rep("st:'spike',gun:'rifle'}","st:'plain',gun:'rifle'}")
rep("trim:'#ffd23f',pants:'#28325a',shoe:'#e5383b',band:'#ef3340',","trim:'#ffd23f',pants:'#28325a',shoe:'#e5383b',")
rep("    if(s==='hood'){g.beginPath()","    if(s==='plain'){cap(hair,1.5,R+.6);shine(-6,hy-11.5,4.6,1.9);return;}\n    if(s==='hood'){g.beginPath()")
rep("  draw(g,L,o){const O=this.O,yaw=","  draw(g,L,o){if(L.id&&LOOK.draw(g,L.id,o))return;const O=this.O,yaw=")
rep("function O_(c){return c.O;}","for(const k in CHIBI.L)CHIBI.L[k].id=k;\nfunction O_(c){return c.O;}")
rep("  url(id,Sz){const c=document.createElement('canvas');c.width=c.height=Sz;const g=c.getContext('2d'),","  url(id,Sz){const c=document.createElement('canvas');c.width=c.height=Sz;const pt=LOOK.portrait(id);if(pt){const q=c.getContext('2d');q.imageSmoothingQuality='high';q.drawImage(pt,22,22,376,376,0,0,Sz,Sz);return c.toDataURL();}const g=c.getContext('2d'),")
rep("""  const k=id+Sz;
  if(!heroPortraitCache[k])heroPortraitCache[k]=heroPortraitURL(id,Sz);
  return heroPortraitCache[k];""","""  const k=id+Sz;if(heroPortraitCache[k])return heroPortraitCache[k];
  const ok=LOOK.portrait(id),u=heroPortraitURL(id,Sz);if(ok)return heroPortraitCache[k]=u;
  LOOK.when(()=>{if(!LOOK.portrait(id))return false;heroPortraitCache[k]=heroPortraitURL(id,Sz);for(const i of document.querySelectorAll('img[data-hp="'+id+'"]'))i.src=heroPortraitCache[k];return true;});return u;""")
rep("""c.innerHTML=`<img src="${heroPortraitCached(id,220)}" alt="">""","""c.innerHTML=`<img data-hp="${id}" src="${heroPortraitCached(id,220)}" alt="">""")
rep("  hero.src=heroPortraitCached(selectedHero,240);\n","  hero.dataset.hp=selectedHero;hero.src=heroPortraitCached(selectedHero,240);\n")
# friends
rep("if(I.icon)return I.icon;if(!this.ic[it]){","if(I.icon)return I.icon;if(I.k==='mate'){const p=LOOK.portrait(it);let u=this.ic[it];if(p&&this.icP&&this.icP[it]!==p)u=null;if(!u){const u2=CHIBI.url(it,132);if(p){(this.icP||(this.icP={}))[it]=p;this.ic[it]=u2;}else LOOK.when(()=>{if(!LOOK.portrait(it))return false;const h=this.icon(it).match(/src=\"([^\"]+)/)[1];for(const i of document.querySelectorAll('img[data-mi=\"'+it+'\"]'))i.src=h;return true;});u=u2;}return '<img data-mi=\"'+it+'\" src=\"'+u+'\" alt=\"\" style=\"width:46px;height:46px;display:block\">';}if(!this.ic[it]){")
rep("CHIBI.draw(ctx,CHIBI.L[u.it],{yaw:u.a,","CHIBI.draw(ctx,CHIBI.L[u.it],{half:1,yaw:u.a,")
rep("CHIBI.draw(g,CHIBI.L[it],{yaw:o.yaw===undefined?1.3:o.yaw,","CHIBI.draw(g,CHIBI.L[it],{half:1,yaw:o.yaw===undefined?1.3:o.yaw,")
# hero in the run
rep("const HCV_SZ=112;","const HCV_SZ=136;")
rep("  const HF=94,HG=15,look=","  const HF=110,HG=15,look=")
rep("fm=FORM.mode,K=.8*player.r/14;","fm=FORM.mode,K=.84*player.r/14;")
rep("CHIBI.draw(g,look,{yaw:player._fa,aim:","CHIBI.draw(g,look,{form:fm||'',yaw:player._fa,aim:")
# home picture
rep("mates.forEach((m,i)=>S(i?168:-168,-34,3.5,()=>CHIBI.draw(g,CHIBI.L[m.it],{yaw:i?1.95:1.15,aim:i?2.7:.4,t:t+i*2})));S(0,0,5.2,()=>CHIBI.draw(g,look,{yaw:1.32+Math.sin(t*.6)*.22,aim:.42+Math.sin(t*.6)*.12,t}));",
    "mates.forEach((m,i)=>S(i?186:-186,-40,1,()=>LOOK.stand(g,m.it,.82,{flip:i===1,t:t+i*2})));S(0,0,1,()=>LOOK.stand(g,look.id,1.2,{t}));")
rep("nav=el('div','hmNav',","sty=el('button','hmSty','\\ud83d\\udc55 STYLE');sty.onclick=()=>LOOK.open(selectedHero);card.append(sty);const nav=el('div','hmNav',")
rep("const card=el('div','hmCard',","const card=el('div','hmCard',")
rep("const hb=ov('heroOv','HEROES');","const hb=ov('heroOv','HEROES'),sb=el('button','btn','\\ud83d\\udc55 CHANGE STYLE');sb.style.cssText='font-size:17px;padding:13px 30px 10px;margin:12px 6px 0';sb.onclick=()=>LOOK.open(selectedHero);hb.insertBefore(sb,hb.lastChild);")
rep("  GEAR.apply();RETAIN.start();DIFF.start();","  GEAR.apply();RETAIN.start();DIFF.start();LOOK.warm();")
rep("""'Max rarity':'Merge '+n+'/3')+'</span>')+'</div>';""","""'Max rarity':'Merge '+n+'/3')+'</span>')+(I.k==='mate'?'<button class="btn" id="tSty">\\ud83d\\udc55 STYLE</button>':'')+'</div>';if($('tSty'))$('tSty').onclick=()=>LOOK.open(g.it);""")
# ---- a fair start
rep("const EARN={L:{ult:3,tur:5,mor:7},JOIN:[4,8,11,14,17,20],","const EARN={L:{ult:3,tur:5,mor:7},JOIN:[7,11,14,17,20,23],\n  /* Head Start gives power, not unlocks: count levels gained in this run */\n  lv(){return player.level-(metaLv.head||0);},at(t){return this.L[t]+(metaLv.head||0);},\n  /* friends arrive when a stage boss falls; runs without stages go by level */\n  due(i){return RUN.on?RUN.done>i:this.lv()>=this.JOIN[i];},")
rep("has(t){return LAB.on||echoMode||player.level>=this.L[t];}","has(t){return LAB.on||echoMode||this.lv()>=this.L[t];}")
rep("const L=player.level,o=[];if(L<this.L.ult)o.push([this.L.ult,'ULT']);if(L<this.L.tur)o.push([this.L.tur,'TOWERS']);if(L<this.L.mor)o.push([this.L.mor,'MORTAR']);","const L=player.level,o=[];for(const [t,n] of [['ult','ULT'],['tur','TOWERS'],['mor','MORTAR']])if(!this.has(t))o.push([this.at(t),n]);")
rep("if(g)o.push([Math.max(L+1,this.JOIN[i]),TEAM_ITEMS[g.it].name.toUpperCase()]);}","if(g)o.push([RUN.on?900+i:Math.max(L+1,this.JOIN[i]+(metaLv.head||0)),TEAM_ITEMS[g.it].name.toUpperCase(),RUN.on?'STAGE '+(i+1)+' BOSS':'']);if(RUN.on)break;}")
rep("return o.sort((a,b)=>a[0]-b[0]).slice(0,3);},","o.sort((a,b)=>a[0]-b[0]);const f=o.find(x=>x[2]);return f?o.filter(x=>x!==f).slice(0,2).concat([f]):o.slice(0,3);},")
rep("'<span><b>LV '+n[0]+'</b>'+n[1]+'</span>'","'<span><b>'+(n[2]||'LV '+n[0])+'</b>'+n[1]+'</span>'")
rep("update(dt){if(LAB.on||echoMode)return;const L=player.level;\n    if(L<this.L.ult)player.ult=0;","update(dt){if(LAB.on||echoMode)return;const L=this.lv();\n    if(L<this.L.ult)player.ult=0;")
rep("this.said=player&&player.level||1;","this.said=player&&this.lv()||1;")
rep("if(this.qi<this.q.length&&L>=this.JOIN[this.qi]){","if(this.qi<this.q.length&&this.due(this.qi)){")
rep("'TOWERS AT LEVEL '+EARN.L.tur","'TOWERS AT LEVEL '+EARN.at('tur')"); rep("'MORTAR AT LEVEL '+EARN.L.mor","'MORTAR AT LEVEL '+EARN.at('mor')")
rep("desc:'Begin each run +1 level'","desc:'Start each run a level higher. Friends and towers still come later'")
# styles
css="""
  /*LOOKS-V1*/
  body.sty #setBtn,body.sty #muteBtn{display:none!important}
  .hmSty{position:absolute;right:10px;bottom:10px;z-index:4;font:15px 'Luckiest Guy',cursive;letter-spacing:.5px;color:#1a1330;background:linear-gradient(#ffe27a,#ffbf1f);border:2.5px solid #1a1330;border-radius:14px;padding:11px 13px 8px;box-shadow:0 4px 0 rgba(0,0,0,.45);min-height:44px}
  .hmSty:active{transform:translateY(3px);box-shadow:0 1px 0 rgba(0,0,0,.45)}
  #styleOv{padding:0;align-items:stretch;background:radial-gradient(120% 60% at 50% 18%,#2c4a94,#131c3a 62%,#0b1126)}
  .stBox{width:100%;height:100%;display:flex;flex-direction:column;padding:max(8px,env(safe-area-inset-top)) 12px max(10px,env(safe-area-inset-bottom));box-sizing:border-box;max-width:620px;margin:0 auto}
  .stL{position:relative;flex:0 0 auto;text-align:center}.stH{display:flex;gap:12px;align-items:baseline;justify-content:space-between;padding:6px 6px 0 4px;color:#fff;text-align:left}.stH b{font:400 26px 'Luckiest Guy',cursive;color:#ffd23f;letter-spacing:1px}.stH span{font:800 14px system-ui;color:#ffe9a8}
  #styleOv canvas{position:static!important;inset:auto!important}#stCv{width:min(35vh,86vw)!important;height:min(35vh,86vw)!important;display:block;margin:-6px auto 0;touch-action:pan-y;cursor:grab}
  .stB{display:flex;justify-content:center;gap:10px;margin-top:2px}.stB button{font:800 13px system-ui;color:#fff;background:rgba(10,16,38,.72);border:1.5px solid rgba(255,255,255,.28);border-radius:12px;padding:0 13px;min-height:44px}
  .stR{flex:1 1 auto;min-height:0;display:flex;flex-direction:column}
  .stT{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin:8px 0 6px}.stT button{font:800 12.5px system-ui;color:#c9d6f2;background:rgba(255,255,255,.08);border:0;border-radius:11px;min-height:44px;padding:0}.stT .on{background:#ffd23f;color:#1a1330}
  .stSw{margin:2px 0 8px}.stSw small{display:block;font:700 12px system-ui;color:#a9b9dc;margin:0 0 5px 2px;text-align:left}.stSw div{display:grid;grid-template-columns:repeat(8,1fr);gap:6px}.stSw i{height:32px;border-radius:10px;border:2px solid rgba(0,0,0,.35);box-sizing:border-box;cursor:pointer}.stSw i.on{border:3px solid #fff;box-shadow:0 0 0 2px #ffd23f}
  .stI{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:max-content;gap:8px;align-content:start;padding:2px 2px 10px}.stI.big{grid-template-columns:repeat(4,1fr)}
  .stI button{position:relative;background:linear-gradient(#33477f,#22315d);border:2.5px solid transparent;border-radius:14px;padding:2px 2px 7px;color:#fff;overflow:hidden;min-width:0}.stI canvas{width:100%!important;height:auto!important;display:block;aspect-ratio:1}.stI span{display:block;font:700 12px/1.15 system-ui;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.stI .on{border-color:#ffd23f;background:linear-gradient(#4a64b4,#2c4080)}.stI .lk canvas{opacity:.72}.stI em{position:absolute;right:4px;top:4px;font:800 11.5px system-ui;color:#1a1330;background:#ffd23f;border-radius:8px;padding:2px 6px}
  .stBuy{display:flex;align-items:center;justify-content:space-between;gap:10px;background:rgba(255,210,63,.14);border:2px solid #ffd23f;border-radius:14px;padding:6px 6px 6px 13px;margin:0 0 8px;color:#fff;font:800 15px system-ui}.stBuy button{font:400 15px 'Luckiest Guy',cursive;background:linear-gradient(#ffe27a,#ffbf1f);color:#1a1330;border:0;border-radius:11px;padding:4px 14px 0;min-height:44px}.stBuy .no{filter:grayscale(1);opacity:.7}
  #stOk{align-self:center;font-size:20px;padding:13px 54px 9px;margin:8px 0 2px;flex:0 0 auto}
  @media(orientation:landscape) and (max-height:560px){.stBox{flex-direction:row;gap:14px;max-width:none;padding-left:max(12px,env(safe-area-inset-left));padding-right:max(12px,env(safe-area-inset-right))}.stL{width:38%}#stCv{width:min(70vh,34vw)!important;height:min(70vh,34vw)!important}.stI{grid-template-columns:repeat(6,1fr)}.stI.big{grid-template-columns:repeat(6,1fr)}.stSw div{grid-template-columns:repeat(16,1fr);gap:4px}.stSw i{height:30px}.stT{margin-top:2px}.stT button{min-height:40px}#stOk{padding:10px 44px 7px;font-size:17px;margin-top:4px}}
"""
rep("  body.noUlt .ultBtn,body.noTur",css+"  body.noUlt .ultBtn,body.noTur")
open(path,'w',encoding='utf-8').write(s); print('9995: applied')
