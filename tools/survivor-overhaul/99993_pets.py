#!/usr/bin/env python3
"""99993 - PETS-V1: real pets that eat, evolve and fight (sixteen lines, five forms), the pet page, the butcher's stall and shelter, food in the run, and a boy or a girl to start with.
Code: parts/pets.js (blocks CORE, PAGE, LAB) and parts/pets.css. The 3D animals: upgraded/survivor-wave/assets/pets (PET3D, see its API.md).
Usage: python3 99993_pets.py index.html      (after 99992; run it once, on a copy of the file that does not have PETS-V1 yet)"""
import sys,os,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts')+'/'
if 'PETS-V1' in s: raise SystemExit('99993: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'99993: anchor {k}x (want {c}): {o[:120]!r}')
    s=s.replace(o,n)
def cut(a,b,n='',keep=True):
    """replace everything from a up to b (b itself stays when keep)"""
    global s
    if s.count(a)!=1: raise SystemExit(f'99993: cut start {s.count(a)}x: {a[:120]!r}')
    i=s.index(a); j=s.index(b,i+len(a)); s=s[:i]+n+s[j if keep else j+len(b):]
js=open(P+'pets.js',encoding='utf-8').read()
B={m[1]:m[2] for m in re.finditer(r'/\*==(\w+)==\*/\n(.*?)(?=/\*==\w+==\*/|\Z)',js,re.S)}

# ---- the 3D animals, then the core in front of TEAM (the old pets are read before TEAM drops them)
rep("<script>\n\n'use strict';/*BAL-PATCH-R2*/","<script src=\"assets/pets/pet3d.js\"></script>\n<script>\n\n'use strict';/*BAL-PATCH-R2*/")
rep("/*TEAM-V1*/\n",B['CORE']+"/*TEAM-V1*/\n")
rep("TEAM.load();\n/* loot:","PETS.load();TEAM.load();\n/* loot:")

# ---- pets are no longer merge items. Their old entries stay in survivorTeam, untouched
rep("const TEAM_KINDS={pet:{n:'PETS',max:1},mate:","const TEAM_KINDS={mate:")
cut("  pup:{k:'pet',name:'Biscuit'","  rex:{k:'mate'")
rep("eq:{pet:[],mate:[],tech:[],chip:[]},nid:1,tab:'pet'","eq:{mate:[],tech:[],chip:[]},old:[],oldEq:[],nid:1,tab:'mate'")
rep("this.inv=d.inv.filter(g=>g&&TEAM_ITEMS[g.it]&&g.r>=0&&g.r<=5);this.nid=Math.max(d.nid||1,1+Math.max(0,...this.inv.map(g=>g.id)));\n      for(const k in this.eq)this.eq[k]=","this.inv=d.inv.filter(g=>g&&TEAM_ITEMS[g.it]&&g.r>=0&&g.r<=5);this.old=d.inv.filter(g=>g&&PETS.OLD[g.it]);this.oldEq=(d.eq||{}).pet||[];this.nid=Math.max(d.nid||1,1+Math.max(0,...d.inv.map(g=>g&&+g.id||0)));\n      for(const k in this.eq)this.eq[k]=")
rep("JSON.stringify({inv:this.inv,eq:this.eq,nid:this.nid}));}catch(e){}},\n  give(it,r){const g={id:this.nid++,it,r};this.inv.push(g);return g;},\n  byId(id){return this.inv.find(g=>g.id===id);},\n  mul(r)","JSON.stringify({inv:this.inv.concat(this.old),eq:Object.assign({pet:this.oldEq},this.eq),nid:this.nid}));}catch(e){}},\n  give(it,r){const g={id:this.nid++,it,r};this.inv.push(g);return g;},\n  byId(id){return this.inv.find(g=>g.id===id);},\n  mul(r)")
rep("this.tech={};EARN.reset();},","this.tech={};EARN.reset();PETS.reset();},")
rep("if(!(u.lunge>0)&&u.it!=='turtle'){const off=","{const off=")
rep("u.it==='bruno'?210:u.it==='pup'?230:430","u.it==='bruno'?210:430")
cut("      if(u.it==='pup'){\n","      }else if(e&&u.cd<=0){","      if(e&&u.cd<=0){",keep=False)
cut("  art(g,it,t,mv,o){o=o||{};if(WILD.pet(","g.save();g.translate(0,16);g.scale(.52,.52);","  art(g,it,t,mv,o){o=o||{};")
rep("CHIBI.draw(g,CHIBI.L[it],{half:1,yaw:o.yaw===undefined?1.3:o.yaw,aim:o.yaw===undefined?.4:o.yaw,ph:t*11,amp:mv||0,t,kick:o.kick>0?3:0});g.restore();}\n  },","CHIBI.draw(g,CHIBI.L[it],{half:1,yaw:o.yaw===undefined?1.3:o.yaw,aim:o.yaw===undefined?.4:o.yaw,ph:t*11,amp:mv||0,t,kick:o.kick>0?3:0});g.restore();},")
cut("if(!this.ic[it]){const c=document.createElement('canvas');c.width=c.height=132;","  drawBack(ctx)","return '';},\n")
cut("    for(const u of this.units){const fly=u.it==='owl'","    const T=this.tech;\n    if(T.drone)","""    for(const u of this.units){ctx.save();ctx.translate(u.x,u.y);ctx.fillStyle='rgba(0,0,0,.26)';ctx.beginPath();ctx.ellipse(0,14,13,5.5,0,0,6.283);ctx.fill();
      if(u.r>=3){ctx.strokeStyle=GEAR_RAR[u.r].c;ctx.globalAlpha=0.7;ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(0,14,17,7.5,0,0,6.283);ctx.stroke();ctx.globalAlpha=1;}
      ctx.translate(0,14);ctx.scale(.7,.7);CHIBI.draw(ctx,CHIBI.L[u.it],{half:1,yaw:u.a,ph:now*11+u.slot,amp:Math.min(1,u.mv||0),t:now+u.slot,kick:u.kick>0?3:0});ctx.restore();}
""")
rep("HUB.open('gear',{mate:'surv',tech:'tech',chip:'tech',pet:'pet'}[k||this.tab]||'pet');}","HUB.open('gear',{mate:'surv',tech:'tech',chip:'tech'}[k||this.tab]||'surv');}")
rep("GEAR.loot=function(win){TEAM.last=[];if(win)TEAM.last.push(TEAM.pull(0.05));TEAM.save();","GEAR.loot=function(win){TEAM.last=[];if(win){if(PETS.n()&&!PETS.last&&Math.random()<.24)PETS.last=PETS.gift(.4);else TEAM.last.push(TEAM.pull(0.05));}TEAM.save();")
cut("  pet(g,it,t,mv,o){if(!this.A[it]||!this.PETS[it])","  corpse(c){")
rep("if(n==='pets')for(const k in j){delete TEAM.ic[k];const h=(TEAM.icon(k).match(/src=\"([^\"]+)/)||[])[1];if(h)for(const m of document.querySelectorAll('img[data-pi=\"'+k+'\"]'))m.src=h;}","")
rep("!['all','giant','pets',m].includes(k)","!['all','giant',m].includes(k)")
rep("setTimeout(()=>{WILD.warm();WILD.file('pets');},700);","setTimeout(()=>{WILD.warm();PETS.warm();},700);")

# ---- the first friend is chosen from a cage; later cages hold one little one
rep("val(k){if(k==='t')return TEAM.inv.length;","val(k){if(k==='t')return TEAM.inv.length+PETS.n();")
rep("m=[E.pet[0],E.mate[0],E.tech[0],E.mate[1],E.tech[1],E.tech[2]]","m=[E.mate[0],E.tech[0],E.mate[1],E.tech[1],E.tech[2]]")
rep("sfx(I.k==='pet'?'bark':'dash');}","sfx('dash');}")
rep("this.cage={x,y,it,p:0,t:0};","this.cage={x,y,it,p:0,t:0,L:it==='pet'?(PETS.n()?[RUN.cgp&&!PETS.d.own[RUN.cgp]?RUN.cgp:PETS.newLine()].filter(Boolean):PETS.trio()):null};if(it==='pet'&&!this.cage.L.length){this.cage=null;return;}")
rep("sfx(it==='pup'?'bark':'buzz');},","if(this.cage.L)PETS.hs(PETS.say(this.cage.L[0],1));else sfx('buzz');},")
rep("const pet=!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet'),mate=","const pet=!PETS.n(),mate=")
rep("const it=pet&&t>55?'pup':","const it=pet&&t>55?'pet':")
rep("warn(it==='pup'?'A PUP IS TRAPPED: FOLLOW THE ARROW':'A SOLDIER IS TRAPPED: FOLLOW THE ARROW')","warn(it==='pet'?'LITTLE ONES ARE TRAPPED: FOLLOW THE ARROW':'A SOLDIER IS TRAPPED: FOLLOW THE ARROW')")
rep("    if(C.p>=1){this.cage=null;this.done=true;const g=TEAM.give(C.it,0);","    if(C.p>=1&&C.L){this.cage=null;this.done=true;ANIME.hitRing(C.x,C.y,210,30+player.level*4,90);if(C.L.length<2){PETS.freed(C.L[0],C);return;}const go=()=>{if(state==='play')PETS.choose(C.L,id=>PETS.freed(id,C));else if(state==='ready'||state==='win'){if(!PETS.n())PETS.adopt(C.L[0]);}else setTimeout(go,150);};setTimeout(go,0);return;}\n    if(C.p>=1){this.cage=null;this.done=true;const g=TEAM.give(C.it,0);")
rep("if(C.it==='pup')setTimeout(()=>sfx('bark'),700);","")
rep("ctx.scale(1.25,1.25);TEAM.art(ctx,C.it,q,0,{face:1});","ctx.scale(1.25,1.25);if(C.L)PETS.caged(ctx,C.L,q);else TEAM.art(ctx,C.it,q,0,{face:1});")
rep("ctx.scale(.78,.78);TEAM.art(ctx,C.it,0,0,{face:1});","ctx.scale(.78,.78);if(C.L)PETS.caged(ctx,[C.L[0]],0);else TEAM.art(ctx,C.it,0,0,{face:1});")
rep("pick(){if(this.n===1&&!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet')||","pick(){if(this.n===1&&!PETS.n()||this.n===this.cg&&!this.used.includes('cage')||")
rep("if(k==='cage'){EARN.trap(TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet')?'rex':'pup');","if(k==='cage'){EARN.trap(PETS.n()&&this.n!==this.cg?'rex':'pet');")
rep("cage:'FREE THE PRISONER'","cage:'OPEN THE CAGE'")
rep("    const c=player.chapter||1;this.total=c<=1?4:c<=3?5:6;","    const c=player.chapter||1;this.total=c<=1?4:c<=3?5:6;{/* about one run in four hides a little one in a cage at one of the later stages */const q=PETS.n()&&Math.random()<.27&&PETS.newLine();this.cg=q?2+Math.floor(Math.random()*(this.total-1)):0;this.cgp=q||'';}")
rep("'+this.ICON[O[i]]+' '+this.NAME[O[i]]+(nb?","'+this.ICON[O[i]]+' '+(O[i]==='cage'&&this.n+1===this.cg?'FREE A TRAPPED '+PETS.fam(this.cgp).w.toUpperCase():this.NAME[O[i]])+(nb?")

# ---- recruits, reels, camps: a pet is a new line, never a copy
rep("const HIRE={P:{pup:200,cat:250,turtle:300,owl:350,lamb:400,drake:500,rex:250","const HIRE={P:{rex:250")
rep("got:false};});},\n  cards()","got:false};});if(PETS.n()&&Math.random()<.4){const id=PETS.newLine();if(id)this.off[2]={pet:id,got:false};}},\n  cards()")
rep("this.off.map((o,i)=>{const c=this.price(o.it,o.r);return","this.off.map((o,i)=>{if(o.pet){const c=PETS.price(),I=PETS.L[o.pet];return '<div class=\"hrC\"><div class=\"gCard pc\" style=\"--rc:#7dc0ff\"><div class=\"gIc\">'+PETS.pic(o.pet,1)+'</div><div class=\"gNm\">'+I.n+'</div><div class=\"gRr\">'+PETS.fam(o.pet).w+'</div></div><div class=\"hrD\">'+I.sk[0][1]+'</div>'+(o.got?'<div class=\"hrOk\">JOINED!</div>':'<button class=\"btn green\" data-i=\"'+i+'\" style=\"opacity:'+(gold>=c?1:.45)+'\">'+c+' g</button>')+'</div>';}const c=this.price(o.it,o.r);return")
rep("b.onclick=()=>{const o=this.off[+b.dataset.i];const g=this.buy(o.it,o.r);","b.onclick=()=>{const o=this.off[+b.dataset.i];if(o.pet){if(!PETS.buyPet(o.pet)){sfx('deny');return;}o.got=true;PETS.join(o.pet);sfx('crate');redraw();return;}const g=this.buy(o.it,o.r);")
rep("sfx('crate');if(TEAM_ITEMS[o.it].k==='pet')sfx('bark');redraw();","sfx('crate');redraw();")
rep("if(k==='paw')return n===3?GEAR_RAR[i+1].n+' friend':g(40);","if(k==='paw')return n===3?(PETS.left().length?'A new pet':i?i*2+' steaks':'A steak'):g(40);")
cut("if(n===3){const K=Object.keys(TEAM_ITEMS).filter(x=>!HIRE.has(x))","}else t='+'+g(40*m)+' GOLD';}","if(n===3){const id=PETS.newLine();if(id){PETS.adopt(id);if(L)this.pend.push(()=>PETS.freed(id,player));t=PETS.L[id].n.toUpperCase()+' JOINS YOU';}else{PETS.put('steak',Math.max(1,i*2));PETS.save();t=(i?i*2+' STEAKS':'A STEAK')+' FOR HOME';}")
# spinning the reels at home left them in home mode, and the next road choice in a run never went on
rep("reset(){this.t=45+Math.random()*30;this.pend=[];","reset(){this.t=45+Math.random()*30;this.mode='run';this.pend=[];")

# ---- in the run
rep("TEAM.update(dt);GX.update(dt);","TEAM.update(dt);PETS.update(dt);GX.update(dt);")
rep("player.speed=(field.flight>0?1.65:1)*FORM.spdMul()*","player.speed=(field.flight>0?1.65:1)*FORM.spdMul()*PETS.speed()*")
rep("if(d<1e8){d*=GX.mul(e);","if(d<1e8){d*=GX.mul(e)*PETS.atk();")
rep("  if(TEAM.block())return;\n","  if(TEAM.block())return;\n  if(PETS.block())return;\n")
rep("  e.hp=0;FOE.dead(e);WILD.dead(e);\n","  e.hp=0;FOE.dead(e);WILD.dead(e);PETS.kill(e);\n")
rep("  for(const pk of pickups){\n    const dx=player.x-pk.x,dy=player.y-pk.y,d=Math.hypot(dx,dy)||1;\n","  for(const pk of pickups){\n    if(pk.kind==='food'){PETS.foodTick(pk,dt);continue;}\n    const dx=player.x-pk.x,dy=player.y-pk.y,d=Math.hypot(dx,dy)||1;\n")
rep("  hideEl('chestOv');\n  player.hp=Math.min(player.maxHp,player.hp+15);\n","  hideEl('chestOv');PETS.drop(player.x+56,player.y+12,1);\n  player.hp=Math.min(player.maxHp,player.hp+15);\n")
rep("  const r=chestReward(),R=CHEST_RAR[r.rar||'rare'];\n","  const r=chestReward(),R=CHEST_RAR[r.rar||'rare'];PETS.drop(player.x+56,player.y+12,1);\n")
rep("for(const u of TEAM.units){u.x=p.x;u.y=p.y+30;}","for(const u of TEAM.units.concat(PETS.u)){u.x=p.x;u.y=p.y+30;}")
rep("story.draw(ctx);WILD.nf=0;HAZ.ground();ARMY.ground(ctx);","story.draw(ctx);WILD.nf=0;HAZ.ground();ARMY.ground(ctx);PETS.ground();")
rep("    if(pk.kind==='jackpot'){JACK.draw(pk,bob);}\n","    if(pk.kind==='jackpot'){JACK.draw(pk,bob);}\n    else if(pk.kind==='food')PETS.foodDraw(pk);\n")
rep("  actors.push({isPlayer:true,y:player.y+12});\n","  actors.push({isPlayer:true,y:player.y+12});\n  for(const u of PETS.u)if(onScreen(u,180))actors.push({pt:u,y:u.y});\n")
rep("    else if(a.p)PROPS.draw(a);\n","    else if(a.p)PROPS.draw(a);\n    else if(a.pt)PETS.paint(a.pt);\n")
rep("TEAM.draw(ctx);CAMP.draw(ctx);","TEAM.draw(ctx);PETS.over();CAMP.draw(ctx);")
rep("ctx.fillText('\\u2764\\ufe0f'.repeat(player.xl),12,92);}","ctx.fillText('\\u2764\\ufe0f'.repeat(player.xl),12,!PETS.u.length?92:!TOUCH_UI?266:W<H?212:146);}PETS.hud();")

# ---- after the run
rep("  GEAR.loot(true);{const L=document.getElementById('winLoot');","  const pw=PETS.won(player.chapter||1,!(sioc.stars[player.chapter||1]||{}).clr);\n  GEAR.loot(true);{const L=document.getElementById('winLoot');")
rep("  dailyActive=false;\n  Music.stop();\n  showEl('win');","  for(const x of pw)HUB.note(x);\n  dailyActive=false;\n  Music.stop();\n  showEl('win');")
rep("'<div class=\"xpUp\">LEVEL UP! <span>'+GI('ruby',20)+r+'</span><span>'+GI('m_coin',20)+g+'</span><span>'+GI('bp_weapon',20)+L.up.length*3+'</span></div>';}return h;}","'<div class=\"xpUp\">LEVEL UP! <span>'+GI('ruby',20)+r+'</span><span>'+GI('m_coin',20)+g+'</span><span>'+GI('bp_weapon',20)+L.up.length*3+'</span></div>';}return h+PETS.endHTML();}")
rep("    if(!TEAM.inv.length)G.push({p:1.4,bar:Math.min(1,gameTime/60),t:'Last one minute and find a trapped pup to rescue'});","    {const g=PETS.goal();if(g)G.push(g);}")

# ---- test lab
rep("for(const it in TEAM_ITEMS){const I=TEAM_ITEMS[it];A(I.k==='pet'?'Pets':I.k==='mate'?'Comrades':'Tech parts',","PETS_LAB(A,F);for(const it in TEAM_ITEMS){const I=TEAM_ITEMS[it];A(I.k==='mate'?'Comrades':'Tech parts',")
rep("if(it==='lamb'||it==='grace')player.hp","if(it==='grace')player.hp")
rep("TEAM.units=[];TEAM.tech={};RUN.on=false;","TEAM.units=[];PETS.reset();PETS.came=true;TEAM.tech={};RUN.on=false;")
rep("  update(dt){if(LAB.on||echoMode)return;const L=this.lv();","  update(dt){if(LAB.on){if(this.cage)this.rescue(dt);return;}if(echoMode)return;const L=this.lv();")
rep("/*CAMP-V1*/\n",B['LAB']+"/*CAMP-V1*/\n")

# ---- pages
rep("const HOME={cv:null",B['PAGE']+"const HOME={cv:null")
rep("o.pet=T('pet');","o.pet=PETS.dot();")
rep("o.shop=RETAIN.freeReady()||HD.d.ru>=100||JACK.tok>0;","o.shop=RETAIN.freeReady()||HD.d.ru>=100||JACK.tok>0||PETS.n()>0&&!PETS.today().treat;")
rep("    this.leave();this.pg=pg;this.sub=sub||'';this.sel='';this.shut();","    PETPG.close();PETPG.from=this.pg;this.pid=sub==='pet'?arg:'';this.leave();this.pg=pg;this.sub=sub||'';this.sel='';this.shut();")
cut("  p_pet(){return this.head('Pets')","  p_surv(){","  p_pet(){if(PETPG.on){if(PETPG.id&&!PETPG.busy)PETPG.draw();}else PETPG.open(this.pid);return '';},\n")
rep("  tItem(g){return {t:","  tItem(g){if(g.pet||g.food)return {t:PETS.tile(g),r:g.pet?2:1,n:PETS.gname(g)};return {t:")
rep("  friend(){const g=TEAM.crate();if(!g){","  friend(){if((RETAIN.freeReady()||gold>=TEAM.COST)&&PETS.n()&&Math.random()<.24){/* now and then a little pet sits in the crate, or food for the ones you have */if(RETAIN.freeReady()){RETAIN.d.free=RETAIN.day();RETAIN.save();RETAIN.dot();}else{gold-=TEAM.COST;saveMeta();}this.reveal([this.tItem(PETS.gift(.5))],'FRIEND CRATE','c_friend');this.draw();return;}const g=TEAM.crate();if(!g){")
rep("cr('c_friend','Friend Crate','A pet, a squad friend, a gadget or a weapon part.',","cr('c_friend','Friend Crate','A squad friend, a gadget or a weapon part. Now and then a little pet!',")
rep("      '<h4>Today <small>new in '+left+'</small></h4>","      (PETS.n()?'<h4>Butcher\\'s stall <small>for your pets, fresh every day</small></h4>'+PETPG.stallHTML()+PETPG.shelterHTML():'')+\n      '<h4>Today <small>new in '+left+'</small></h4>")
rep("const E=TEAM.eq,pet=TEAM.byId(E.pet[0]),w=GEAR.on('weapon');if(pet){g.save();g.translate(W/2-122,486);g.scale(3.5,3.5);TEAM.art(g,pet.it,t,0,{});g.restore();}","const w=GEAR.on('weapon');PETS.act().forEach((id,i)=>PETS.stand(g,id,PETS.d.own[id].st,W/2+(i?112:-118),496,[0,104,128,158,190,220][PETS.d.own[id].st],t,{flip:i>0,p:i*2}));")
rep("if(HUB.pg!=='home'&&HOME.cv){HUB.pg='home';","PETPG.close();{const w=document.getElementById('whoOv')||document.getElementById('ppCar');if(w)w.remove();}\n  if(HUB.pg!=='home'&&HOME.cv){HUB.pg='home';")
rep("S('hero',selectedHero,v=>this.$('hbName').textContent=(HEROES[v]||{}).name||'');","S('hero',selectedHero,v=>this.$('hbName').textContent=WHO.d.n||(HEROES[v]||{}).name||'');")
rep("arm.onclick=()=>{arm.classList.remove('dot');ARMY.show();};card.append(arm);","arm.onclick=()=>{arm.classList.remove('dot');ARMY.show();};card.append(arm);const pb=el('button','hmSty hmPet',PETPG.ico('paw')+'PETS','hmPet');pb.onclick=()=>HUB.open('gear','pet');card.append(pb);")
rep("HUB.build(st);EARN.home();\n    this.$('hmL')","HUB.build(st);PETPG.build();EARN.home();setTimeout(()=>WHO.boot(),900);\n    this.$('hmL')")
rep("if(x0!==null&&Math.abs(e.clientX-x0)>46)this.step(e.clientX<x0?1:-1);x0=null;});","if(x0!==null&&Math.abs(e.clientX-x0)>46)this.step(e.clientX<x0?1:-1);else if(x0!==null&&e.target.tagName!=='BUTTON'){const r=this.cv.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*720,y=(e.clientY-r.top)/r.height*560,q=(this.pb||[]).find(b=>Math.abs(x-b[1])<b[3]*.48&&y<b[2]+20&&y>b[2]-b[3]*.95);if(q)HUB.open('gear','pet',q[0]);}x0=null;});")
rep("a.classList.toggle('dot',ARMY.can());}}","a.classList.toggle('dot',ARMY.can());}const p=this.$('hmPet');if(p){p.classList.toggle('hidden',!PETS.n());p.classList.toggle('dot',PETS.n()>0&&PETS.dot());}}")
rep("E=TEAM.eq,mates=E.mate.map(i=>TEAM.byId(i)).filter(Boolean),pet=TEAM.byId(E.pet[0]);","E=TEAM.eq,mates=E.mate.map(i=>TEAM.byId(i)).filter(Boolean);")
rep("    if(pet)S(mates.length?-96:-150,-16,3.6,()=>TEAM.art(g,pet.it,t,0,{}));}","    this.pb=[];PETS.act().forEach((id,i)=>{const st=PETS.d.own[id].st,h=[0,132,160,196,236,272][st],x=(i?1:-1)*(mates.length>i?104:150+st*4),y=14+st*3;PETS.stand(g,id,st,x,y,h,t,{flip:i>0,p:i*2.2});this.pb.push([id,360+x,452+y,h]);});}")
rep("showEl('styleOv');document.body.classList.add('sty');sfx('tick');this.tabs();this.list();},","{const q=document.getElementById('stP');if(q)q.remove();document.getElementById('stT').before(WHO.strip());}showEl('styleOv');document.body.classList.add('sty');sfx('tick');this.tabs();this.list();},")
rep("MIX.tick(dt);render();loopBad=0;","MIX.tick(dt);if(!PETPG.on)render();loopBad=0;")
rep("Erases gold, gear, team and unlocks. Play from the very beginning.","Erases gold, gear, pets, team and unlocks. Play from the very beginning.")

rep("const nd=EARN.NEED[pg];if(nd&&!EARN.open(pg)){","const nd=EARN.NEED[pg];if(nd&&!EARN.open(pg)&&!(sub==='pet'&&PETS.n())){")  # whoever has a pet may always visit it

# ---- css: last style block, so it wins over the older rules
i=s.rindex('</style>',0,s.index('/*PETS-V1')); s=s[:i]+open(P+'pets.css',encoding='utf-8').read()+s[i:]
open(path,'w',encoding='utf-8').write(s); print('99993: applied',len(s))
