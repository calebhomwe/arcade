#!/usr/bin/env python3
"""992_sound.py - replaces the synthesised/generic sounds with layered CC0 recordings (assets/sfx3, see its CREDITS.md):
one voice per weapon and event, 2-4 variations for repeated sounds. Usage: python3 992_sound.py index.html manifest.json"""
import sys,json,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); M=json.load(open(sys.argv[2]))
if 'SFX3' in s: raise SystemExit('992: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k==c: s=s.replace(o,n); return
    # indentation-tolerant match; keep the file's own whitespace, swap only the sound name
    ol=re.findall(r"sfx\('(\w+)'\)",o); nl=re.findall(r"sfx\('(\w+)'\)",n)
    pat=r'\s*'.join(re.escape(x.strip()) for x in o.split('\n') if x.strip()); m=list(re.finditer(pat,s))
    if len(m)!=c or not ol: raise SystemExit(f'992: anchor {k}x/{len(m)}x (want {c}): {o[:70]!r}')
    for q in reversed(m):
        t=q.group(0); i=t.rindex(f"sfx('{ol[-1]}')"); t=t[:i]+';'.join(f"sfx('{x}')" for x in nl)+t[i+len(f"sfx('{ol[-1]}')"):]; s=s[:q.start()]+t+s[q.end():]
# target loudness (dB, loudest 100 ms), min gap ms, voices, pitch jitter
T={'kunai':(-25,70,3,.05),'slash':(-22,90,2,.04),'swing':(-20,90,2,.04),'throw':(-23,90,2,.05),'shotgun':(-15.5,90,2,.03),'gatling':(-22,70,4,.03),'rifle':(-28,60,3,.03),
 'rocket':(-17,120,2,.03),'boom':(-15,80,3,.05),'bigboom':(-12.5,200,2,.03),'zap':(-18,110,2,.05),'fire':(-20,150,2,.04),'void':(-20,250,1,.03),'hit':(-24,55,3,.06),'pop':(-25,38,5,.09),
 'hurt':(-15,150,1,.04),'punch':(-14,90,2,.05),'blink':(-20,80,2,.04),'ki':(-23,50,4,.06),'charge':(-19,200,1,0),'beam':(-14,200,1,.02),'cometcharge':(-18,300,1,0),'fling':(-18,200,1,0),
 'ascend':(-12,600,1,0),'zen':(-13,600,1,0),'dodge':(-20,80,2,.05),'dash':(-21,80,2,.05),'roar':(-13,900,1,.03),'enrage':(-13,600,1,0),'warn':(-16,900,1,0),'thunder':(-16,1200,1,.03),
 'deny':(-22,150,1,0),'levelup':(-16,300,1,0),'relic':(-15,300,1,0),'win':(-14,300,1,0),'lose':(-15,500,1,0),'shield':(-17,200,1,0),'crate':(-16,300,1,0),'merge':(-17,200,1,0),
 'equip':(-22,80,1,0),'place':(-19,100,2,.04),'bark':(-22,400,1,.05),'heal':(-24,800,1,0),'bass':(-17,300,1,.03)}
D=[];V=[]
for n,fl in M['m'].items():
    t,g,v,j=T[n]; loud=sum(M['q'][f][1] for f in fl)/len(fl); D.append(f"  {n}:['assets/sfx3/{fl[0]}',{10**((t-loud)/20):.3f},{g},{v},{j}],")
    if len(fl)>1: V.append(f"{n}:{json.dumps(['assets/sfx3/'+f for f in fl])}")
import re
a=s.index('const SND_DEFS={'); b=s.index('const COIN_STEPS=')
keep={k:re.search(r"^  "+k+r":\[.*$",s[a:b],re.M).group(0) for k in ('coin','tap','tick','jump')}
gone=[l for l in ('buzz','whoosh')]
comment=s[s.rindex('\n',0,b-1)+1:b] if s[s.rindex('\n',0,b-1)+1:b].startswith('/*') else ''
s=s[:a]+"/*SFX3: layered CC0 recordings; gains level each file to its measured loudness target*/\nconst SND_DEFS={\n"+'\n'.join(keep.values())+'\n'+'\n'.join(D)+"\n};\nconst SND_VAR={"+',\n '.join(V)+"};\n/* old names still used by a few callers */\nSND_DEFS.buzz=SND_DEFS.warn;SND_DEFS.whoosh=SND_DEFS.throw;SND_VAR.whoosh=SND_VAR.throw;\nconst SND_LAYERS={};\n"+comment+s[b:]
rep("for(const k in SND_LAYERS)for(const L of SND_LAYERS[k])s.add(L[0]);return [...s];}","for(const k in SND_VAR)for(const f of SND_VAR[k])s.add(f);return [...s];}")
rep("    const b=this.bufs[d[0]];if(!b)return false;","    const vr=SND_VAR[n];let b=this.bufs[d[0]];\n    if(vr){this.lastV=this.lastV||{};let i=Math.floor(Math.random()*vr.length);if(i===this.lastV[n])i=(i+1)%vr.length;this.lastV[n]=i;b=this.bufs[vr[i]]||b;}\n    if(!b)return false;")
rep("if(n!=='pop'&&n!=='coin'&&n!=='hit')return true;","if(!STEAL[n])return true;")
rep("const COIN_STEPS=","const STEAL={pop:1,coin:1,hit:1,gatling:1,kunai:1,ki:1,shotgun:1,boom:1};\nconst COIN_STEPS=")
i=s.index("  accent(n,t){"); j=s.index("  duckMusic(t){"); s=s[:i]+s[j:]
rep("      this.accent(n,t);\n","")
rep("if(n==='levelup'||n==='win'||n==='lose')this.duckMusic(t);","if(DUCKS[n])this.duckMusic(t);")
rep("const STEAL=","const DUCKS={levelup:1,win:1,lose:1,relic:1,ascend:1,zen:1,roar:1,enrage:1,bigboom:1,beam:1};\nconst STEAL=")
# ---- weapons (inside WEAPONS only) ----
a=s.index('const WEAPONS={'); b=s.index('\n};',a); W=s[a:b]
def wep(key,old,new,c=1):
    global W
    i=W.index('\n  '+key+':{'); m=re.search(r'\n  [a-z]+:\{name:',W[i+5:]); e=i+5+m.start() if m else len(W); seg=W[i:e]
    if seg.count(old)!=c: raise SystemExit(f'992: {key} {old} {seg.count(old)}x')
    W=W[:i]+seg.replace(old,new)+W[e:]
keys=re.findall(r"\n  ([a-z]+):\{name:'([^']+)'",W); print([k for k,_ in keys])
for k,o,n in [('kunai','tap','kunai'),('brick','whoosh','throw'),('molotov','whoosh','fire'),('shotgun','boom','shotgun'),('shotgun','pop','gatling'),('bat','whoosh','swing'),('voidw','buzz','void'),('rpg','pop','rocket'),('katana','whoosh','slash')]:
    wep(k,f"sfx('{o}')",f"sfx('{n}')")
lc=[k for k,n in keys if n.lower().startswith('lightchas')][0]; wep(lc,"sfx('whoosh')","sfx('slash')")
s=s[:a]+W+s[b:]
# ---- anime module ----
rep("fired:false});\n    sfx('whoosh');},","fired:false});\n    sfx('charge');},")
rep("hitDone:false});sfx('whoosh');},","hitDone:false});sfx('blink');},")
rep("evo:!!w.evo,trail:[]});sfx('whoosh');},","evo:!!w.evo,trail:[]});sfx('cometcharge');},")
rep("f.fired=true;sfx('boom');","f.fired=true;sfx('beam');")
rep("if(Math.random()<0.5)sfx('tick');}","sfx('ki');}")
rep("n>4?1:0.6);sfx('boom');","n>4?1:0.6);sfx('punch');")
rep("f.fy0=f.y;sfx('whoosh');}","f.fy0=f.y;sfx('fling');}")
rep("'#a78bfa',1.6);sfx('boom');","'#a78bfa',1.6);sfx('bigboom');")
# ---- events ----
rep("sfx(m==='gold'?'win':'levelup');","sfx(m==='gold'?'ascend':'zen');")
rep("'DODGE','#e0f2fe',0.6,16);sfx('whoosh');","'DODGE','#e0f2fe',0.6,16);sfx('dodge');")
rep("  player.iframes=Math.max(player.iframes,0.3);\n  sfx('whoosh');","  player.iframes=Math.max(player.iframes,0.3);\n  sfx('dash');")
rep("  warn('» '+hero.ult.name+' «');\n  sfx('win');","  warn('» '+hero.ult.name+' «');\n  sfx('charge');sfx('bigboom');")
rep("warn('ENRAGED!');sfx('buzz');","warn('ENRAGED!');sfx('enrage');")
rep("'HORNET QUEEN INCOMING':'TITAN BOA INCOMING');\n  sfx('boom');","'HORNET QUEEN INCOMING':'TITAN BOA INCOMING');\n  sfx('roar');")
rep("warn('RELIC: '+r.name.toUpperCase());sfx('win');","warn('RELIC: '+r.name.toUpperCase());sfx('relic');")
rep("  whiteFlash=0.3;shake=12;\n  sfx('win');","  whiteFlash=0.3;shake=12;\n  sfx('ascend');")
rep("warn('STORM ROLLS IN');sfx('buzz')","warn('STORM ROLLS IN');sfx('thunder')") if "warn('STORM ROLLS IN');sfx('buzz')" in s else None
rep("setTimeout(function(){try{sfx('boom');}catch(e){}},160);","setTimeout(function(){try{sfx('thunder');}catch(e){}},160);")
rep("  whiteFlash=Math.max(whiteFlash,0.10);\n  sfx('buzz');","  whiteFlash=Math.max(whiteFlash,0.10);\n  sfx('zap');")
rep("redFlash=0.5;shake=Math.max(shake,7);\n  sfx('hit');","redFlash=0.5;shake=Math.max(shake,7);\n  sfx('hurt');")
rep("def.name+' UP!','#93c5fd',1,15);\n  sfx('pop');","def.name+' UP!','#93c5fd',1,15);\n  sfx('place');")
rep("  sfx('whoosh');\n","  sfx('rocket');\n",1) if s.count("  sfx('whoosh');\n")==1 else None
rep("'BOOM!','#f87171',1,20);\n        sfx('boom');","'BOOM!','#f87171',1,20);\n        sfx('bigboom');") if "'BOOM!','#f87171',1,20);\n        sfx('boom');" in s else None
for t in ("'TURRET LIMIT','#f87171',1,14);","'STAND BY A TURRET','#f87171',1,14);","'NEED 60 GOLD','#f87171',1,14);","' GOLD','#f87171',1,14);"):
    s=s.replace(t+"sfx('buzz')",t+"sfx('deny')")
s=s.replace("if(mortarCd>0){sfx('buzz')","if(mortarCd>0){sfx('deny')")
rep("warn('JETPACK  •  STEER THROUGH THE HORDE');sfx('whoosh')","warn('JETPACK  •  STEER THROUGH THE HORDE');sfx('rocket')") if "warn('JETPACK  •  STEER THROUGH THE HORDE');sfx('whoosh')" in s else None
rep("dur:99,tick:9});\n  sfx('whoosh');","dur:99,tick:9});\n  sfx('rocket');")
rep("spawnParticles(p.x,p.y,'#f87171',16,1.3,{sprite:'smoke',size:34});\n  sfx('boom');","spawnParticles(p.x,p.y,'#f87171',16,1.3,{sprite:'smoke',size:34});\n  sfx('bigboom');")
rep("whiteFlash=0.35;shake=Math.max(shake,16);\n","whiteFlash=0.35;sfx('bigboom');shake=Math.max(shake,16);\n") if s.count("whiteFlash=0.35;shake=Math.max(shake,16);\n")==1 else None
# ---- team / gear ----
rep("'BLOCKED','#93c5fd',0.7,16);sfx('hit');","'BLOCKED','#93c5fd',0.7,16);sfx('shield');")
rep("u.lunge=0;sfx('hit');}","u.lunge=0;sfx('hit');if(Math.random()<0.3)sfx('bark');}")
rep("<150);}sfx('tick');}","<150);}sfx('zap');}")
rep("if(u.b%3===1)sfx('tick');}","sfx('rifle');}")
rep("life:0.32,sp:680});sfx('pop');}","life:0.32,sp:680});sfx('shotgun');}")
rep("'#86efac',0.6,14);}},","'#86efac',0.6,14);sfx('heal');}},")
rep("this.ring(u.x,u.y,R,'#f0abfc');","this.ring(u.x,u.y,R,'#f0abfc');sfx('bass');")
rep("tg:N[Math.floor(Math.random()*N.length)]});sfx('whoosh');}}","tg:N[Math.floor(Math.random()*N.length)]});sfx('rocket');}}")
rep("TEAM.sel=TEAM.got=g.id;sfx('win');","TEAM.sel=TEAM.got=g.id;sfx('crate');")
rep("sfx(n?'levelup':'tap')","sfx(n?'merge':'tap')",2)
rep("const k=this.merge(g);sfx('levelup');","const k=this.merge(g);sfx('merge');",2)
rep("this.equip(g);sfx('tap');","this.equip(g);sfx('equip');"); rep("this.toggle(g);sfx('tap');","this.toggle(g);sfx('equip');")
rep("shake=Math.max(shake,4);sfx('boom');if(Math.random()<0.35)","shake=Math.max(shake,4);sfx('bass');if(Math.random()<0.35)")
open(path,'w',encoding='utf-8').write(s); print('992_sound: applied')
