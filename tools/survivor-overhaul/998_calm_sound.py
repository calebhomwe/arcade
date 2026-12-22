#!/usr/bin/env python3
"""998 - CALM-V1: no more pitched pickup scale or steel-drum jingles. One soft whoosh per level, own sounds for chests, missions and waves,
repeats get quieter the more often they play, and pickups/level-ups have their own volume. Needs assets/sfx3 from build_sfx4.py.
Usage: python3 998_calm_sound.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'CALM-V1' in s: raise SystemExit('998: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'998: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
rep("SND_DEFS.buzz=SND_DEFS.warn;","""/*CALM-V1: [file, gain, min gap ms, voices, jitter]. Old names keep working; their pitched files are gone.*/
{const A=(n,ext,g,gap,v,j,k)=>{const f=i=>'assets/sfx3/'+n+(k?i:'')+'.'+ext;SND_DEFS[n]=[f(1),g,gap,v,j];if(k)SND_VAR[n]=Array.from({length:k},(_,i)=>f(i+1));return n;},same=(old,n)=>{SND_DEFS[old]=SND_DEFS[n];delete SND_VAR[old];if(SND_VAR[n])SND_VAR[old]=SND_VAR[n];};
same('levelup',A('lvl','wav',.17,1500,1,.04,3));same('coin',A('gem','wav',.17,95,2,.12,4));A('cash','wav',.24,160,1,.05,3);A('reveal','mp3',.25,400,1,.03);A('mission','wav',.18,900,1,0);A('wave','mp3',.38,900,1,.03);
same('relic',A('relicb','mp3',.33,600,1,.02));same('win',A('winb','mp3',.58,900,1,0));same('merge',A('fuse','mp3',.42,200,1,.04));
A('lever','wav',.66,150,1,0);A('reel','wav',.4,28,3,.1,3);A('stop','wav',.42,60,3,.02,3);A('pour','mp3',.47,300,1,.03);A('tense','mp3',.26,300,1,0);A('bigwin','mp3',.6,600,1,0);
/* the ones you hear hundreds of times: wider pitch spread, longer gaps */
for(const [n,gap,j] of [['rifle',90,.08],['kunai',110,.09],['ki',90,.09],['gatling',85,.07],['hit',95,.1],['pop',75,.12],['slash',120,.08],['shotgun',120,.06],['bark',6000,.05],['place',140,.06]]){SND_DEFS[n][2]=gap;SND_DEFS[n][4]=j;}}
const TIRES={rifle:1,kunai:1,ki:1,gatling:1,hit:1,pop:1,slash:1,swing:1,throw:1,whoosh:1,shotgun:1,boom:1,coin:1,gem:1,cash:1,zap:1,punch:1,fire:1,place:1,rocket:1,blink:1};
const UI_SND={levelup:1,coin:1,gem:1,cash:1,reveal:1,mission:1,wave:1,relic:1,merge:1,crate:1,equip:1,heal:1,deny:1,tick:1,tap:1,lever:1,reel:1,stop:1,pour:1,tense:1,bigwin:1,win:1};
SND_DEFS.buzz=SND_DEFS.warn;""")
rep("const DUCKS={levelup:1,win:1,lose:1,relic:1,","const DUCKS={win:1,lose:1,bigwin:1,")
rep("const COIN_STEPS=[0,2,4,5,7,9,11,12,14,16,17,19];\n","")
rep("""    if(n==='coin'){
      this.chain=(ms-this.chainT<380)?Math.min(this.chain+1,COIN_STEPS.length-1):0;
      this.chainT=ms;rate=Math.pow(2,COIN_STEPS[this.chain]/12);
    }
""","""    if(TIRES[n]){ /* the more often a sound plays, the further back it sits (down to about -10 dB), and it recovers in a few seconds */
      const H=this.tired||(this.tired={}),h=H[n]||(H[n]={v:0,t:ms}),A=H._||(H._={v:0,t:ms}),f=Math.exp(-Math.max(0,ms-h.t)/2200),F=Math.exp(-Math.max(0,ms-A.t)/1500);
      h.v=h.v*f+1;h.t=ms;A.v=A.v*F+1;A.t=ms;gain*=Math.max(.32,1/(1+.11*Math.max(0,h.v-2)))*Math.max(.62,1/(1+.025*Math.max(0,A.v-8)));
    }
    this.out=UI_SND[n]?this.ui:this.sfx;
""")
rep("    s.connect(g);g.connect(this.sfx);s.start(t);","    s.connect(g);g.connect(this.out||this.sfx);s.start(t);")
rep("    this.sfx=c.createGain();this.sfx.connect(this.master);\n","    this.sfx=c.createGain();this.sfx.connect(this.master);\n    this.ui=c.createGain();this.ui.connect(this.master);\n")
rep("    set(this.sfx.gain,sndCurve(settings.sfxVol));\n","    set(this.sfx.gain,sndCurve(settings.sfxVol));\n    set(this.ui.gain,sndCurve(settings.uiVol));\n")
rep("masterVol:1,songVol:null,","masterVol:1,uiVol:null,songVol:null,")
rep("for(const [k,d] of [['masterVol',1],","if(settings.uiVol==null)settings.uiVol=settings.sfxVol;\nfor(const [k,d] of [['masterVol',1],['uiVol',1],")
rep("['sfxVol','Effects'],","['sfxVol','Weapons & hits'],['uiVol','Pickups & level-ups'],")
rep("if(k==='sfxVol'||k==='masterVol')sfx('pop');","if(k==='sfxVol'||k==='masterVol')sfx('rifle');else if(k==='uiVol')sfx('levelup');")
rep(".pvRow .sn{flex:0 0 112px;",".pvRow .sn{flex:0 0 126px;line-height:1.05;")
# ---- one sound per event, and only one event per sound ----
rep("player.hpShow=(player.hpShow||player.hp);/*FEEL-PATCH-R2*/\n    sfx('levelup');\n","player.hpShow=(player.hpShow||player.hp);/*FEEL-PATCH-R2*/\n")
rep("' GOLD');sfx('levelup');","' GOLD');sfx('wave');")
rep("        sfx('levelup');\n        openChest();","        openChest();")
rep("  buzz(40);sfx('levelup');\n","  buzz(40);sfx('reveal');\n")
rep("  sfx('levelup');buzz(25);whiteFlash=Math.max(whiteFlash,0.06);","  sfx('reveal');buzz(25);whiteFlash=Math.max(whiteFlash,0.06);")
rep("'#93c5fd',1.2,15);sfx('levelup');","'#93c5fd',1.2,15);sfx('mission');")
rep("      try{sfx('levelup');}catch(e){}","      try{sfx('mission');}catch(e){}")
rep("addFloater(player.x,player.y-26,'+'+(pk.v||5)+' GOLD','#ffd23f',0.8,14);\n        sfx('coin');","addFloater(player.x,player.y-26,'+'+(pk.v||5)+' GOLD','#ffd23f',0.8,14);\n        sfx('cash');")
open(path,'w',encoding='utf-8').write(s); print('998: applied')
