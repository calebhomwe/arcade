#!/usr/bin/env python3
"""99990 - ICON3D-V1: every emoji becomes our own 3D icon through a small colour font (assets/fonts/icons3d.ttf, family SVI), and the things you
pick up are 3D pictures (assets/looks/loot.webp). Art source: parts/art3d/icons.py, pack_icons.py. Usage: python3 99990_icons.py index.html"""
import sys,os,re,json
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'ICON3D-V1' in s: raise SystemExit('99990: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'99990: anchor {k}x (want {c}): {o[:100]!r}')
    s=s.replace(o,n)
rng='U+FE0F,U+23E9-23FA,U+2600-2604,U+2622,U+2694-2699,U+26A1,U+2705,U+2708,U+271A,U+2734,U+2744,U+2764,U+2B06,U+1F300-1FAFF'
s=s.replace('cursive','SVI,cursive'); s=re.sub(r'(?<![-\w,])system-ui','SVI,system-ui',s); s=s.replace("'Baloo 2',system-ui","'Baloo 2',SVI,system-ui")
rep("@font-face{font-family:'Baloo 2'","/*ICON3D-V1*/@font-face{font-family:SVI;src:url('assets/fonts/icons3d.ttf') format('truetype');font-display:block;unicode-range:"+rng+"}\n@font-face{font-family:'Baloo 2'")
loot=json.load(open(here+'/parts/loot.json'))
rep("let score=0;\nlet paused=false;","""/*LOOT-V1: 3D pickups*/
const LOOT={A:"""+json.dumps(loot,separators=(',',':'))+""",im:null,
  load(){if(this.im)return;const i=new Image();i.onload=()=>{this.im=i;};i.src='assets/looks/loot.webp';try{document.fonts.load('20px SVI','\\u26a1\\u2764').catch(()=>{});}catch(e){}},
  put(k,x,y,s,sx,r){const a=this.A[k];if(!this.im||!a)return false;if(sx!==undefined||r){ctx.save();ctx.translate(x,y);if(r)ctx.rotate(r);ctx.scale(sx===undefined?1:sx,1);ctx.drawImage(this.im,a[0],a[1],a[2],a[3],-s/2,-s/2,s,s);ctx.restore();}else ctx.drawImage(this.im,a[0],a[1],a[2],a[3],x-s/2,y-s/2,s,s);return true;},
  gem(g){const q=performance.now()/1000,t=g.xp>=8?3:g.xp>=5?2:g.xp>=4?1:g.xp>=2.5?1:0,b=Math.sin(g.ph)*2,s=[21,24,28,33][t],w=1-.16*Math.abs(Math.sin(q*2.2+g.x));ctx.fillStyle='rgba(16,20,46,.22)';ctx.beginPath();ctx.ellipse(g.x,g.y+s*.44,s*.30,s*.12,0,0,6.283);ctx.fill();if(!this.put('gem'+t,g.x,g.y+b-1,s,w))return false;
    const k=(q*.55+g.x*.013+g.y*.007)%1;if(k<.16){const z=Math.sin(k/.16*3.14)*4.6;ctx.fillStyle='#fff';ctx.beginPath();ctx.moveTo(g.x-3,g.y+b-5-z);ctx.lineTo(g.x-2,g.y+b-6);ctx.lineTo(g.x-3+z,g.y+b-5);ctx.lineTo(g.x-2,g.y+b-4);ctx.lineTo(g.x-3,g.y+b-5+z);ctx.lineTo(g.x-4,g.y+b-4);ctx.lineTo(g.x-3-z,g.y+b-5);ctx.lineTo(g.x-4,g.y+b-6);ctx.closePath();ctx.fill();}return true;},
  pick(pk,bob){const q=performance.now()/1000,k=pk.kind;if(!this.im)return false;
    if(k==='coin'){const f=Math.floor((q*7+pk.x*.05)%6);return this.put('coin'+f,pk.x,pk.y+bob,25);}
    const big={chest:'#ffd23f',magnet:'#ff8a8a',bomb:'#ffb060',recruit:'#8fd0ff',chicken:'#ffc98a'}[k];if(!big)return false;
    ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=.42+.12*Math.sin(q*4);const R=k==='chest'?46:32;ctx.drawImage(ANIME.glowSpr(big),pk.x-R,pk.y-R+bob*.5,R*2,R*2);ctx.restore();
    if(k==='chest'){const w=Math.max(0,Math.sin(q*3+pk.x))**8;return this.put('chest',pk.x,pk.y+bob-6,52,1,Math.sin(q*26)*.09*w);}
    return this.put(k,pk.x,pk.y+bob-3,k==='chicken'?37:40,1,Math.sin(q*2.4+pk.x)*.10);}
};
let score=0;\nlet paused=false;""")
rep("    ctx.drawImage(heroGemSprite(tier),g.x-size/2,g.y-size/2+bob,size,size);","    if(!LOOT.gem(g))ctx.drawImage(heroGemSprite(tier),g.x-size/2,g.y-size/2+bob,size,size);")
rep("    if(pk.kind==='jackpot'){JACK.draw(pk,bob);}\n","    if(pk.kind==='jackpot'){JACK.draw(pk,bob);}\n    else if(LOOT.pick(pk,bob)){}\n")
rep("PROPS.load();ARMY.load();","LOOT.load();PROPS.load();ARMY.load();")
# the kill counter was a skull: a sword now
rep("ctx.drawImage(SKULL_CV,NARROW?140:156,NARROW?24:22,NARROW?18:22,NARROW?18:22);","ctx.font=(NARROW?16:19)+'px SVI,system-ui';ctx.fillText('\\u2694\\ufe0f',NARROW?149:167,34);ctx.font='16px '+F1;")
rep("'btn green','CREATURES')","'btn green','\U0001F43E CREATURES')")
rep("b.textContent='MEDALS';","b.textContent='\U0001F3C5 MEDALS';")
rep("b.textContent='RUN LOG';","b.textContent='\U0001F4DC RUN LOG';")
rep("fangs:{icon:'\U0001F987',name:'Vampire Fangs'","fangs:{icon:'\U0001F497',name:'Life Steal'")
s=s.replace("Demon Blade","Blaze Blade")
# small fixes around the edges of the screen
rep("      disc(x,y,pack?24:10,'#072f47');disc(x,y,pack?21:8,'#53f4ff');\n","      if(!pack&&LOOT.put('gem0',x,y+Math.sin(performance.now()/260+x)*2.5,25))continue;\n      disc(x,y,pack?24:10,'#072f47');disc(x,y,pack?21:8,'#53f4ff');\n")
rep("const bw=Math.min(W-80,430),bx=(W-bw)/2,by=H-92;","const PT=W<H,bw=PT?W-128:Math.min(W-80,430),bx=PT?18:(W-bw)/2,by=PT?H-58:H-92,BX=bx+bw/2;")
rep("    ctx.fillRect(bx,by,bw,10);\n    ctx.fillStyle='#ef4444';\n    ctx.fillRect(bx,by,bw*Math.max(0,boss.hp/boss.maxHp),10);","    {const h=Math.max(0,boss.hp/boss.maxHp);boss.hs=boss.hs===undefined?h:boss.hs+(h-boss.hs)*.06;ctx.beginPath();ctx.roundRect(bx,by,bw,10,5);ctx.fill();ctx.fillStyle='#ffe9b0';ctx.beginPath();ctx.roundRect(bx,by,Math.max(8,bw*boss.hs),10,5);ctx.fill();const g=ctx.createLinearGradient(0,by,0,by+10);g.addColorStop(0,'#ff8a6b');g.addColorStop(1,'#e0263c');ctx.fillStyle=g;ctx.beginPath();ctx.roundRect(bx,by,Math.max(8,bw*h),10,5);ctx.fill();ctx.fillStyle='rgba(255,255,255,.85)';ctx.fillRect(bx+bw*.5-1,by,2,10);}")
rep("    ctx.font='12px '+F1;\n    ctx.fillText(boss.kind==='goliath'?","    ctx.font='17px '+F1;ctx.lineJoin='round';ctx.lineWidth=5;ctx.strokeStyle='#141b33';ctx.strokeText(boss.kind==='goliath'?'GOLIATH':WILD.S[boss.sp]?WILD.S[boss.sp].n:'BOSS',BX,by-14);\n    ctx.fillText(boss.kind==='goliath'?")
rep("WILD.S[boss.sp].n:'BOSS',W/2,by+5);","WILD.S[boss.sp].n:'BOSS',BX,by-14);")
css="""  /*ICON3D-V1*/
  button,.mute,.dashBtn{font-family:SVI,system-ui,sans-serif}.mute{font-size:21px;line-height:1;padding:0}.dashBtn{font-size:33px}
  .coin{width:1.06em;height:1.06em;border-radius:0;box-shadow:none;background:url(assets/looks/loot.webp) -3.233em 0/16.165em 1.06em no-repeat;vertical-align:-14%}.coin::before,.coin::after{display:none!important}
  @media(orientation:portrait){.tut{left:14px;transform:none;max-width:calc(100vw - 140px);white-space:normal;text-align:left;bottom:112px}}
"""
rep("  /*WILD-V1*/\n",css+"  /*WILD-V1*/\n")
rep("ctx.drawImage(COIN_CV,16,gy,20,20);","if(!LOOT.put('coin0',26,gy+10.5,21))ctx.drawImage(COIN_CV,16,gy,20,20);")
# a big hit used to flip every colour on the screen; now it is a warm flash from the middle
rep("ctx.globalCompositeOperation='difference';ctx.fillStyle='#ffffff';ctx.globalAlpha=0.9;ctx.fillRect(0,0,W,H);ctx.restore();","const g=ctx.createRadialGradient(W/2,H/2,20,W/2,H/2,Math.max(W,H)*.62);g.addColorStop(0,'rgba(255,250,225,.62)');g.addColorStop(.45,'rgba(255,214,120,.26)');g.addColorStop(1,'rgba(255,150,60,0)');ctx.globalCompositeOperation='lighter';ctx.globalAlpha=Math.min(1,this.impact/.05);ctx.fillStyle=g;ctx.fillRect(0,0,W,H);ctx.restore();")
open(path,'w',encoding='utf-8').write(s); print('99990: applied')
