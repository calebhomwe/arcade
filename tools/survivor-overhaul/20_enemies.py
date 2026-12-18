#!/usr/bin/env python3
"""20_enemies: Survivor Wave enemy overhaul (visuals + behaviour + speed).

Usage: python3 20_enemies.py path/to/index.html   (edits the file in place)

- Per-map enemy colourways: every colour literal in paintCritter goes through PC(),
  which shifts green hues of the four base critters toward the current map's hue.
- Hit flash is the enemy's own silhouette going white (no white circle blob).
- Squash and stretch, overshooting spawn pop-in, a squash-and-pop death.
- Bigger eyes with shine and angry brows, dark outlines on the base critters.
- Behaviour: snakes weave, rats crouch then dash in a straight line, boars paw the
  ground behind a red lane and then charge, toads swell and glow before they spit.
  Elite slams, boss slams/charges and the devourer's burst get progress-filling tells.
- Speed: all enemy shadows in one pass, only on-screen actors are sorted, and when
  more than 90 enemies are on screen the small decorative strokes are skipped.
"""
import re, sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if 'ENEMY-OVERHAUL-v1' in s:
    sys.exit('20_enemies: already applied')


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'20_enemies: anchor found {n}x (want {count}):\n{old[:160]}')
    s = s.replace(old, new)


# ---------------------------------------------------------------- palette system
rep("function critterType(e){\n", r"""/*ENEMY-OVERHAUL-v1: per-map enemy colourways, silhouette hit flash, squash and stretch, crowd LOD*/
const CRIT_HUES={streets:{h:276,s:1.1,l:0.02},autumn:{h:190,s:1.08,l:0.04},desert:null,coast:{h:322,s:1.1,l:0.06},tundra:{h:8,s:1.25,l:0.0},neon:{h:318,s:1.45,l:0.16},ember:{h:84,s:1.35,l:0.16}};
const CRIT_BASE={snake:1,rat:1,boar:1,toad:1};
let PCcur=null,PCsh=null,PCfl=0,CRIT_TH=null;const PCmemo={};
let CRIT_SQX=1,CRIT_SQY=1,CRIT_LOD=false,CRIT_SD=-1,CRIT_CHG=0,CRIT_ANGRY=0;
function PC(c){if(PCcur===null)return c;let v=PCcur.get(c);if(v===undefined){v=pcConv(c);PCcur.set(c,v);}return v;}
function pcConv(c){
  let r,g,b,a=1,m;
  if(c[0]==='#'){let h=c.slice(1);if(h.length===3)h=h[0]+h[0]+h[1]+h[1]+h[2]+h[2];const n=parseInt(h.slice(0,6),16);r=n>>16;g=(n>>8)&255;b=n&255;}
  else if((m=c.match(/rgba?\(([^)]+)\)/))){const p=m[1].split(',').map(Number);r=p[0];g=p[1];b=p[2];a=p.length>3?p[3]:1;}
  else return c;
  if(PCsh){
    const R=r/255,G=g/255,B=b/255,mx=Math.max(R,G,B),mn=Math.min(R,G,B),dd=mx-mn;
    let h=0,sa=0,l=(mx+mn)/2;
    if(dd>1e-6){sa=l>0.5?dd/(2-mx-mn):dd/(mx+mn);h=mx===R?((G-B)/dd+(G<B?6:0)):mx===G?((B-R)/dd+2):((R-G)/dd+4);h*=60;}
    if(PCsh.h!==null&&sa>0.12&&h>=52&&h<=178){h=(PCsh.h+(h-112)*0.5+720)%360;sa=Math.min(1,sa*PCsh.s);}
    if(l>0.22)l=Math.min(1,l+PCsh.l*(1-l));
    const q=l<0.5?l*(1+sa):l+sa-l*sa,p2=2*l-q,hk=h/360;
    const f=t=>{t=(t+1)%1;return t<1/6?p2+(q-p2)*6*t:t<0.5?q:t<2/3?p2+(q-p2)*(2/3-t)*6:p2;};
    if(sa<1e-6){r=g=b=l*255;}else{r=f(hk+1/3)*255;g=f(hk)*255;b=f(hk-1/3)*255;}
  }
  if(PCfl>0){r+=(255-r)*PCfl;g+=(255-g)*PCfl;b+=(255-b)*PCfl;}
  r=Math.round(r);g=Math.round(g);b=Math.round(b);
  return a>=1?'#'+((1<<24)|(r<<16)|(g<<8)|b).toString(16).slice(1):'rgba('+r+','+g+','+b+','+a+')';
}
function critPal(ty,flash){
  const th=CRIT_TH||(typeof themeFor==='function'?themeFor():null);
  const sh=(th&&CRIT_BASE[ty]&&CRIT_HUES[th.id])||null;
  const fl=flash>0?(flash>0.045?0.82:0.55):0;
  if(!sh&&fl===0){PCcur=null;return;}
  const key=(sh?th.id:'-')+fl;
  PCsh=sh;PCfl=fl;
  PCcur=PCmemo[key]||(PCmemo[key]=new Map());
}
function critPalOff(){PCcur=null;PCsh=null;PCfl=0;}
const CRIT_GLOW={neon:{c:'63,230,255',a:0.42},ember:{c:'255,138,61',a:0.38}};const _critGlow={};
function critGlowSpr(id){
  if(_critGlow[id])return _critGlow[id];
  const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');
  const rg=g.createRadialGradient(32,32,6,32,32,32),col=CRIT_GLOW[id].c;
  rg.addColorStop(0,'rgba('+col+',0.95)');rg.addColorStop(0.45,'rgba('+col+',0.45)');rg.addColorStop(1,'rgba('+col+',0)');
  g.fillStyle=rg;g.fillRect(0,0,64,64);return(_critGlow[id]=c);
}
function critRR(x,y,w,h,rad){ctx.beginPath();if(ctx.roundRect)ctx.roundRect(x,y,w,h,rad);else ctx.rect(x,y,w,h);}
function critLane(px,py,a,L,w,p,col){
  ctx.save();ctx.translate(px,py);ctx.rotate(a);
  ctx.fillStyle='rgba('+col+','+(0.10+0.12*p).toFixed(3)+')';critRR(0,-w/2,L,w,w/2);ctx.fill();
  ctx.fillStyle='rgba('+col+','+(0.30+0.35*p).toFixed(3)+')';critRR(0,-w/2,Math.max(w,L*p),w,w/2);ctx.fill();
  ctx.strokeStyle='rgba(255,240,230,'+(0.45+0.4*p).toFixed(3)+')';ctx.lineWidth=3;ctx.beginPath();
  for(let k=1;k<=3;k++){const cx=L*k/4;ctx.moveTo(cx-7,-w*0.28);ctx.lineTo(cx+5,0);ctx.lineTo(cx-7,w*0.28);}
  ctx.stroke();ctx.restore();
}
function critterType(e){
""")

# ---------------------------------------------------------------- paintCritter colours -> PC()
a = s.index('function paintCritter(g,ty,x,y,ang,anim,r,flash,ghost){')
b = s.index('function critterPreviewURL(')
seg = s[a:b]
seg2, nsub = re.subn(r"'(#[0-9a-fA-F]{3,8}|rgba?\([0-9.,\s]+\))'", r"PC('\1')", seg)
if nsub < 100:
    sys.exit(f'20_enemies: only {nsub} colours wrapped in paintCritter')
s = s[:a] + seg2 + s[b:]

# squash/stretch along the facing axis, and a per-enemy seed so palettes vary
rep("  g.translate(x,y);\n  g.rotate(ang);\n  /* CRIT3-PATCH-RB",
    "  g.translate(x,y);\n  g.rotate(ang);\n  if(CRIT_SQX!==1||CRIT_SQY!==1)g.scale(CRIT_SQX,CRIT_SQY);\n  /* CRIT3-PATCH-RB")
rep("  const sd=hash2(Math.round(x*13),Math.round(y*17));\n  let flt='';",
    "  const sd=CRIT_SD>=0?CRIT_SD:hash2(Math.round(x*13),Math.round(y*17));\n  const LOD=CRIT_LOD;")

# --- snake: palette hoisted out of the loop, thicker rims, LOD skips detail
rep("""    for(let i=6;i>=1;i--){
      const d=-r*0.55*i;
      const off=Math.sin(anim*2.2-i*0.85)*r*0.42;
      const rr=r*(0.72-i*0.075);
      const sp=[[PC('#5da33e'),PC('#4c8c3b')],[PC('#7c9a3e'),PC('#5f7a2f')],[PC('#3e9a6e'),PC('#2f7a52')]][Math.floor(sd*3)];
      g.fillStyle=i%2?sp[0]:sp[1];
      g.beginPath();g.arc(d,off,rr,0,Math.PI*2);g.fill();
      g.strokeStyle=PC('rgba(35,48,28,0.9)');g.lineWidth=Math.max(1,rr*0.14);
      g.stroke();
      g.fillStyle=PC('rgba(255,255,255,0.14)');
      g.beginPath();g.arc(d,off-rr*0.3,rr*0.5,0,Math.PI*2);g.fill();
    }""", """    const spi=Math.floor(sd*3),sp=spi===0?[PC('#5da33e'),PC('#4c8c3b')]:spi===1?[PC('#7c9a3e'),PC('#5f7a2f')]:[PC('#3e9a6e'),PC('#2f7a52')];
    const sRim=PC('rgba(22,30,18,0.95)'),sHi=PC('rgba(255,255,255,0.16)');
    for(let i=6;i>=1;i--){
      const d=-r*0.55*i;
      const off=Math.sin(anim*2.2-i*0.85)*r*0.42;
      const rr=r*(0.72-i*0.075);
      g.fillStyle=i%2?sp[0]:sp[1];
      g.beginPath();g.arc(d,off,rr,0,Math.PI*2);g.fill();
      g.strokeStyle=sRim;g.lineWidth=Math.max(1.1,rr*0.17);
      g.stroke();
      if(!LOD){g.fillStyle=sHi;g.beginPath();g.arc(d,off-rr*0.3,rr*0.5,0,Math.PI*2);g.fill();}
    }
    if(!LOD){""")
rep("""      g.moveTo(dd-r*0.09,doff);g.lineTo(dd,doff-r*0.13);g.lineTo(dd+r*0.09,doff);g.lineTo(dd,doff+r*0.13);
    }
    g.fill();
    g.fillStyle=PC('#66b545');
    g.beginPath();g.ellipse(0,0,r*0.82,r*0.62,0,0,Math.PI*2);g.fill();""",
    """      g.moveTo(dd-r*0.09,doff);g.lineTo(dd,doff-r*0.13);g.lineTo(dd+r*0.09,doff);g.lineTo(dd,doff+r*0.13);
    }
    g.fill();
    }
    g.fillStyle=PC('#66b545');
    g.beginPath();g.ellipse(0,0,r*0.82,r*0.62,0,0,Math.PI*2);g.fill();
    g.strokeStyle=sRim;g.lineWidth=Math.max(1.2,r*0.12);g.stroke();""")
rep("""    g.fillStyle=PC('#fff');
    g.beginPath();g.arc(r*0.34,-r*0.26,r*0.2,0,Math.PI*2);g.arc(r*0.34,r*0.26,r*0.2,0,Math.PI*2);g.fill();
    g.fillStyle=PC('#1c2430');
    g.beginPath();g.arc(r*0.42,-r*0.26,r*0.1,0,Math.PI*2);g.arc(r*0.42,r*0.26,r*0.1,0,Math.PI*2);g.fill();
    /* RB: subtle head plate + nostrils */""",
    """    g.fillStyle=PC('#fff');
    g.beginPath();g.arc(r*0.36,-r*0.27,r*0.25,0,Math.PI*2);g.arc(r*0.36,r*0.27,r*0.25,0,Math.PI*2);g.fill();
    g.strokeStyle=sRim;g.lineWidth=Math.max(1,r*0.06);g.stroke();
    g.fillStyle=PC('#1c2430');
    g.beginPath();g.arc(r*0.45,-r*0.25,r*0.13,0,Math.PI*2);g.arc(r*0.45,r*0.25,r*0.13,0,Math.PI*2);g.fill();
    if(!LOD){
    g.fillStyle='rgba(255,255,255,0.95)';
    g.beginPath();g.arc(r*0.49,-r*0.3,r*0.045,0,Math.PI*2);g.arc(r*0.49,r*0.2,r*0.045,0,Math.PI*2);g.fill();
    g.strokeStyle=sRim;g.lineWidth=Math.max(1.3,r*0.1);g.lineCap='round';
    g.beginPath();g.moveTo(r*0.16,-r*0.5);g.lineTo(r*0.56,-r*0.33);g.moveTo(r*0.16,r*0.5);g.lineTo(r*0.56,r*0.33);g.stroke();g.lineCap='butt';
    /* RB: subtle head plate + nostrils */""")
rep("""    /* RB: fork-flick tongue tied to anim */
    {""", """    }
    /* RB: fork-flick tongue tied to anim */
    if(!LOD){""")

# --- rat: outlined body, bigger shiny eyes, LOD skips fur detail
rep("""    g.beginPath();g.moveTo(-r*0.9,0);g.quadraticCurveTo(-r*1.5,wob*2,-r*2.0,wob*3);g.stroke();
    /* RB: tail segment bumps */
    g.fillStyle=PC('#b97d8a');""", """    g.beginPath();g.moveTo(-r*0.9,0);g.quadraticCurveTo(-r*1.5,wob*2,-r*2.0,wob*3);g.stroke();
    const rRim=PC('rgba(40,28,26,0.92)');
    if(!LOD){
    /* RB: tail segment bumps */
    g.fillStyle=PC('#b97d8a');""")
rep("""    const fur=[PC('#9c8b7a'),PC('#8a8073'),PC('#a89a86')][Math.floor(sd*3)];
    E(fur,[0,0],r,r*0.72);""", """    }
    const fur=[PC('#9c8b7a'),PC('#8a8073'),PC('#a89a86')][Math.floor(sd*3)];
    E(fur,[0,0],r,r*0.72);
    g.strokeStyle=rRim;g.lineWidth=Math.max(1.2,r*0.13);g.stroke();""")
rep("""    /* RB: fur texture strokes along the back */
    g.strokeStyle=PC('rgba(58,46,36,0.5)');""", """    if(!LOD){
    /* RB: fur texture strokes along the back */
    g.strokeStyle=PC('rgba(58,46,36,0.5)');""")
rep("""      g.moveTo(fx,fy-r*0.16);g.lineTo(fx-r*0.13,fy+r*0.11);
    }
    g.stroke();""", """      g.moveTo(fx,fy-r*0.16);g.lineTo(fx-r*0.13,fy+r*0.11);
    }
    g.stroke();
    }""")
rep("""    W1(PC('#e8d9c4'),r*0.42);
    g.fillStyle=PC('#26201a');
    g.beginPath();g.arc(r*0.62,-r*0.18,r*0.11,0,Math.PI*2);g.arc(r*0.62,r*0.18,r*0.11,0,Math.PI*2);g.fill();
    /* RB: tiny front paws bobbing */""", """    W1(PC('#e8d9c4'),r*0.42);
    g.fillStyle=CRIT_ANGRY?'#ff4b3a':PC('#26201a');
    g.beginPath();g.arc(r*0.62,-r*0.19,r*0.14,0,Math.PI*2);g.arc(r*0.62,r*0.19,r*0.14,0,Math.PI*2);g.fill();
    if(!LOD){
    g.fillStyle='rgba(255,255,255,0.9)';
    g.beginPath();g.arc(r*0.66,-r*0.23,r*0.045,0,Math.PI*2);g.arc(r*0.66,r*0.15,r*0.045,0,Math.PI*2);g.fill();
    /* RB: tiny front paws bobbing */""")
rep("""    g.beginPath();g.moveTo(r*0.85,-r*0.15);g.lineTo(r*wl*1.3,-r*wl*0.3);g.moveTo(r*0.85,r*0.15);g.lineTo(r*wl2*1.3,r*(0.18+wl2*0.22));g.stroke();
  }else if(ty==='boar'){""", """    g.beginPath();g.moveTo(r*0.85,-r*0.15);g.lineTo(r*wl*1.3,-r*wl*0.3);g.moveTo(r*0.85,r*0.15);g.lineTo(r*wl2*1.3,r*(0.18+wl2*0.22));g.stroke();
    }
  }else if(ty==='boar'){""")

# --- boar: outline, LOD, red eyes when winding up / charging
rep("""    E(PC('#5d4230'),[0,0],r,r*0.86);
    E(PC('#6d4f38'),[-r*0.1,0],r*0.8,r*0.66);
    /* RB: muddy patch blotches */""", """    E(PC('#5d4230'),[0,0],r,r*0.86);
    g.strokeStyle=PC('rgba(30,20,14,0.95)');g.lineWidth=Math.max(1.4,r*0.11);g.stroke();
    E(PC('#6d4f38'),[-r*0.1,0],r*0.8,r*0.66);
    if(!LOD){
    /* RB: muddy patch blotches */""")
rep("""      g.moveTo(bx+bs,-bs*0.7);g.lineTo(bx+bs,bs*0.7);g.lineTo(bx-bs*1.1,0);
    }
    g.fill();""", """      g.moveTo(bx+bs,-bs*0.7);g.lineTo(bx+bs,bs*0.7);g.lineTo(bx-bs*1.1,0);
    }
    g.fill();
    }""")
rep("""    /* RB: ear inner color */
    E(PC('#8a684a'),[r*0.58,-r*0.43],r*0.12,r*0.18,-0.5);
    E(PC('#8a684a'),[r*0.58,r*0.43],r*0.12,r*0.18,0.5);""", """    /* RB: ear inner color */
    if(!LOD){E(PC('#8a684a'),[r*0.58,-r*0.43],r*0.12,r*0.18,-0.5);
    E(PC('#8a684a'),[r*0.58,r*0.43],r*0.12,r*0.18,0.5);}""")
rep("""    /* RB: tusk wear notches */
    g.fillStyle=PC('rgba(120,96,64,0.65)');""", """    /* RB: tusk wear notches */
    if(!LOD){
    g.fillStyle=PC('rgba(120,96,64,0.65)');""")
rep("""    g.moveTo(r*1.12*tl,r*0.4*tl);g.lineTo(r*1.2*tl,r*0.52*tl);g.lineTo(r*1.16*tl,r*0.36*tl);
    g.fill();
    g.fillStyle=PC('#26201a');
    g.beginPath();g.arc(r*0.72,-r*0.28,r*0.09,0,Math.PI*2);g.arc(r*0.72,r*0.28,r*0.09,0,Math.PI*2);g.fill();
    /* RB: hoof highlights */""", """    g.moveTo(r*1.12*tl,r*0.4*tl);g.lineTo(r*1.2*tl,r*0.52*tl);g.lineTo(r*1.16*tl,r*0.36*tl);
    g.fill();
    }
    g.fillStyle=CRIT_ANGRY?'#ff3b2f':PC('#26201a');
    g.beginPath();g.arc(r*0.72,-r*0.28,r*0.12,0,Math.PI*2);g.arc(r*0.72,r*0.28,r*0.12,0,Math.PI*2);g.fill();
    g.strokeStyle=PC('rgba(30,20,14,0.95)');g.lineWidth=Math.max(1.4,r*0.09);g.lineCap='round';
    g.beginPath();g.moveTo(r*0.55,-r*0.46);g.lineTo(r*0.86,-r*0.3);g.moveTo(r*0.55,r*0.46);g.lineTo(r*0.86,r*0.3);g.stroke();g.lineCap='butt';
    if(!LOD){
    /* RB: hoof highlights */""")
rep("""    g.beginPath();g.arc(r*0.18,-r*0.68,r*0.07,0,Math.PI*2);g.arc(r*0.18,r*0.68,r*0.07,0,Math.PI*2);g.arc(-r*0.48,-r*0.6,r*0.065,0,Math.PI*2);g.arc(-r*0.48,r*0.6,r*0.065,0,Math.PI*2);g.fill();
  }else if(ty==='toad'){""", """    g.beginPath();g.arc(r*0.18,-r*0.68,r*0.07,0,Math.PI*2);g.arc(r*0.18,r*0.68,r*0.07,0,Math.PI*2);g.arc(-r*0.48,-r*0.6,r*0.065,0,Math.PI*2);g.arc(-r*0.48,r*0.6,r*0.065,0,Math.PI*2);g.fill();
    }
  }else if(ty==='toad'){""")

# --- toad: outline, bigger eyes, throat swells and glows before a spit, LOD skips warts
rep("""    E(tb,[0,0],r*0.95*pulse,r*0.85*pulse);
    g.fillStyle=PC('#61904a');
    for(let i=0,nb=4+Math.floor(sd*4);i<nb;i++){""", """    E(tb,[0,0],r*0.95*pulse,r*0.85*pulse);
    g.strokeStyle=PC('rgba(26,40,20,0.95)');g.lineWidth=Math.max(1.3,r*0.11);g.stroke();
    g.fillStyle=PC('#61904a');
    for(let i=0,nb=LOD?0:4+Math.floor(sd*4);i<nb;i++){""")
rep("""    W1(PC('#8fb35a'),r*0.6);
    g.fillStyle=PC('#f2e6a0');
    g.beginPath();g.arc(r*0.42,-r*0.34,r*0.26,0,Math.PI*2);g.arc(r*0.42,r*0.34,r*0.26,0,Math.PI*2);g.fill();
    g.fillStyle=PC('#1c2430');
    g.beginPath();g.arc(r*0.5,-r*0.34,r*0.12,0,Math.PI*2);g.arc(r*0.5,r*0.34,r*0.12,0,Math.PI*2);g.fill();""",
    """    if(CRIT_CHG>0){W1(PC('rgba(214,255,120,0.55)'),r*(0.7+0.45*CRIT_CHG));W1(PC('#c8f56a'),r*0.6*(1+0.35*CRIT_CHG));}
    else W1(PC('#8fb35a'),r*0.6);
    g.fillStyle=PC('#f2e6a0');
    g.beginPath();g.arc(r*0.42,-r*0.35,r*0.3,0,Math.PI*2);g.arc(r*0.42,r*0.35,r*0.3,0,Math.PI*2);g.fill();
    g.strokeStyle=PC('rgba(26,40,20,0.95)');g.lineWidth=Math.max(1,r*0.07);g.stroke();
    g.fillStyle=PC('#1c2430');
    g.beginPath();g.arc(r*0.51,-r*0.34,r*0.15,0,Math.PI*2);g.arc(r*0.51,r*0.34,r*0.15,0,Math.PI*2);g.fill();""")
rep("""    g.beginPath();g.arc(r*0.42,-r*0.34,r*0.27,0,Math.PI*2);g.arc(r*0.42,r*0.34,r*0.27,0,Math.PI*2);g.fill();
    }else{""", """    g.beginPath();g.arc(r*0.42,-r*0.35,r*0.31,0,Math.PI*2);g.arc(r*0.42,r*0.35,r*0.31,0,Math.PI*2);g.fill();
    }else{""")
rep("""    g.beginPath();g.arc(r*0.55,0,r*0.3,0.4,Math.PI-0.4);g.stroke();
    /* RB: two chin folds above pulsing throat */""", """    g.beginPath();g.arc(r*0.55,0,r*0.3,0.4,Math.PI-0.4);g.stroke();
    if(!LOD){
    /* RB: two chin folds above pulsing throat */""")
rep("""    g.beginPath();g.arc(-r*0.06,r*0.28,r*0.6,0.6,Math.PI-0.6);g.moveTo(r*0.53,r*0.38);g.arc(-r*0.06,r*0.06,r*0.68,0.51,Math.PI-0.51);g.stroke();
  }else if(ty==='scorpion'){""", """    g.beginPath();g.arc(-r*0.06,r*0.28,r*0.6,0.6,Math.PI-0.6);g.moveTo(r*0.53,r*0.38);g.arc(-r*0.06,r*0.06,r*0.68,0.51,Math.PI-0.51);g.stroke();
    }
  }else if(ty==='scorpion'){""")

# --- shared tail of paintCritter: contact shading only when not crowded
rep("""  if(urx>0){
    g.strokeStyle=PC('rgba(14,18,20,0.12)');g.lineWidth=ury*0.9;""", """  if(urx>0&&!LOD){
    g.strokeStyle=PC('rgba(14,18,20,0.12)');g.lineWidth=ury*0.9;""")
rep("""  try{g.filter='none';}catch(_){}
  g.restore();
}
function critterPreviewURL(""", """  g.restore();
}
function critterPreviewURL(""")

# ---------------------------------------------------------------- drawEnemy
a = s.index('function drawEnemy(e){')
b = s.index('function shade(hex,amt){')
s = s[:a] + r"""function drawEnemy(e){
  if(!onScreen(e,120))return;
  const px=e.x,py=e.y;
  if(!e._shDone)drawShadow(px,py+e.r*0.8,e.r*1.05*(e.isBoss?1.25:1),0.32);
  e._shDone=false;
  const ty=critterType(e);
  const sp0=e.spawnT>0?Math.max(0,1-e.spawnT/(e.spawnMax||0.65)):1;
  /* overshooting pop-in: grows past full size, then settles */
  const spn=sp0>=1?1:Math.max(0.2,1+2.70158*Math.pow(sp0-1,3)+1.70158*Math.pow(sp0-1,2));
  const st2=(e.stagger||0)>0?(e.stagger/0.13):0;
  const ang=(e.face!==undefined)?e.face:Math.atan2(player.y-py,player.x-px);
  const now=performance.now();
  /* ---- tells drawn under the body ---- */
  if(e.spawnT>0){
    ctx.fillStyle='rgba(36,10,52,'+(0.38*(1-sp0*0.6)).toFixed(3)+')';
    ctx.beginPath();ctx.ellipse(px,py+e.r*0.55,e.r*(0.7+0.7*sp0),e.r*(0.3+0.3*sp0),0,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='rgba(248,113,113,'+(0.25+0.4*Math.abs(Math.sin(sp0*14))).toFixed(3)+')';
    ctx.lineWidth=2;ctx.setLineDash([7,6]);
    ctx.beginPath();ctx.arc(px,py,e.r+12,0,Math.PI*2);ctx.stroke();ctx.setLineDash([]);
  }
  if(e.cState==='wind')critLane(px,py,e.face||0,e.cLen||200,e.r*1.5,1-Math.max(0,e.bT2)/0.7,'239,68,68');
  if(e.type==='boss'&&e.bState==='windup')critLane(px,py,e.chargeDir||0,320,e.r*1.7,1-Math.max(0,e.bT)/0.7,'239,68,68');
  if(e.type==='boss'&&e.bState==='telegraph'){
    const p=1-Math.max(0,e.bT)/0.9;
    ctx.fillStyle='rgba(239,68,68,'+(0.10+0.10*Math.abs(Math.sin(now/70))).toFixed(3)+')';
    ctx.beginPath();ctx.arc(px,py,130,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='rgba(239,68,68,0.30)';ctx.beginPath();ctx.arc(px,py,130*p,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='rgba(255,90,80,0.9)';ctx.lineWidth=3;ctx.beginPath();ctx.arc(px,py,130,0,Math.PI*2);ctx.stroke();
  }
  if(e.isElite&&e.slamT>0){
    const p=1-e.slamT/1.2;
    ctx.fillStyle='rgba(245,158,11,'+(0.10+0.10*Math.abs(Math.sin(now/70))).toFixed(3)+')';
    ctx.beginPath();ctx.arc(px,py,135,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='rgba(239,68,68,0.28)';ctx.beginPath();ctx.arc(px,py,135*p,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='rgba(239,68,68,0.9)';ctx.lineWidth=3;ctx.beginPath();ctx.arc(px,py,135,0,Math.PI*2);ctx.stroke();
  }
  if(e.kind==='devourer'&&e.bT>0&&e.bT<0.6){
    const p=1-e.bT/0.6,n=9;
    ctx.strokeStyle='rgba(196,160,255,'+(0.35+0.5*p).toFixed(3)+')';ctx.lineWidth=2.5+2*p;
    ctx.beginPath();ctx.arc(px,py,e.r+8+18*(1-p),0,Math.PI*2);ctx.stroke();
    ctx.lineWidth=3;ctx.beginPath();
    for(let i=0;i<n;i++){const a2=(i/n)*Math.PI*2+(e.anim+e.bT*5)*0.3;ctx.moveTo(px+Math.cos(a2)*(e.r+10),py+Math.sin(a2)*(e.r+10));ctx.lineTo(px+Math.cos(a2)*(e.r+16+22*p),py+Math.sin(a2)*(e.r+16+22*p));}
    ctx.stroke();
  }
  if(e.rState==='dash'){
    ctx.strokeStyle='rgba(255,255,255,0.45)';ctx.lineWidth=2;ctx.beginPath();
    const bx2=-Math.cos(ang),by2=-Math.sin(ang),nx=-by2,ny=bx2;
    for(let k=-1;k<=1;k+=2){ctx.moveTo(px+bx2*e.r*1.2+nx*k*e.r*0.4,py+by2*e.r*1.2+ny*k*e.r*0.4);ctx.lineTo(px+bx2*e.r*2.6+nx*k*e.r*0.4,py+by2*e.r*2.6+ny*k*e.r*0.4);}
    ctx.stroke();
  }
  /* ---- body: squash and stretch along the facing axis ---- */
  let sx=1,sy=1;
  if(st2>0){sx-=0.16*st2;sy+=0.16*st2;}
  if(CRIT_BASE[ty]&&!e.isElite&&!e.isBoss){
    if(e.rState==='crouch'){sx*=0.78;sy*=1.16;}
    else if(e.rState==='dash'){sx*=1.28;sy*=0.84;}
    else if(e.cState==='wind'){sx*=0.86+Math.sin(e.anim*9)*0.03;sy*=1.08;}
    else if(e.cState==='charge'){sx*=1.16;sy*=0.9;}
    else if(e.chg>0){sx*=1-0.08*e.chg;sy*=1+0.2*e.chg;}
    else if(e.recoil>0){sx*=1-e.recoil;sy*=1+e.recoil*0.7;}
    else{const bb=Math.sin(e.anim*2.2+(e.seed||0));sx*=1+bb*0.045;sy*=1-bb*0.045;}
  }
  CRIT_SQX=sx;CRIT_SQY=sy;CRIT_SD=((e.seed||0)*0.618)%1;CRIT_CHG=e.chg>0?e.chg:0;
  CRIT_ANGRY=(e.cState==='wind'||e.cState==='charge'||e.rState==='crouch'||e.rState==='dash')?1:0;
  const lodWas=CRIT_LOD;if(e.r*spn<9)CRIT_LOD=true;
  critPal(ty,e.flash);
  ctx.globalAlpha=0.35+0.65*sp0;
  paintCritter(ctx,ty,px,py,ang+Math.sin(e.anim*1.4)*st2*0.1,e.anim+(e.seed||0),e.r*spn,e.flash);
  ctx.globalAlpha=1;
  critPalOff();CRIT_SQX=CRIT_SQY=1;CRIT_SD=-1;CRIT_CHG=0;CRIT_ANGRY=0;CRIT_LOD=lodWas;
  /* ---- tells drawn over the body ---- */
  if(e.chg>0){
    ctx.strokeStyle='rgba(200,255,120,'+(0.35+0.5*e.chg).toFixed(3)+')';ctx.lineWidth=2+2*e.chg;
    ctx.beginPath();ctx.arc(px,py,e.r*(2.1-0.9*e.chg),0,Math.PI*2);ctx.stroke();
  }
  if(e.frostT>0){
    ctx.fillStyle='rgba(150,205,255,0.28)';
    ctx.beginPath();ctx.arc(px,py,e.r+4,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='rgba(200,235,255,0.7)';ctx.lineWidth=1.6;
    ctx.beginPath();ctx.arc(px,py,e.r+5,0,Math.PI*2);ctx.stroke();
  }
  if(e.isElite){
    ctx.strokeStyle='rgba(245,158,11,'+(0.5+Math.sin(e.anim*0.7)*0.2).toFixed(3)+')';
    ctx.lineWidth=3;
    ctx.beginPath();ctx.arc(px,py,e.r+8+Math.sin(e.anim)*2,0,Math.PI*2);ctx.stroke();
  }
  if(e.isBoss||e.isElite||e.type==='tank'){
    const bw=e.r*2.1,bx=px-bw/2,byy=py-e.r-14,hr=Math.max(0,e.hp/e.maxHp);
    ctx.fillStyle='rgba(10,8,22,0.78)';critRR(bx-2,byy-2,bw+4,9,4.5);ctx.fill();
    ctx.fillStyle=e.isBoss?'#ef4444':'#f59e0b';critRR(bx,byy,Math.max(5,bw*hr),5,2.5);ctx.fill();
    ctx.fillStyle='rgba(255,255,255,0.28)';ctx.fillRect(bx+2,byy+0.5,Math.max(0,bw*hr-4),1.5);
  }
}
""" + s[b:]

# ---------------------------------------------------------------- render: one shadow pass, cull before sort, death pop
rep("""  /* death dissolve */
  for(const c2 of corpses){
    if(!onScreen(c2,80))continue;
    const t2=c2.life/c2.max;
    ctx.save();
    ctx.globalAlpha=t2*0.85;
    paintCritter(ctx,c2.ty,c2.x,c2.y,c2.ang+t2*0.6,1.2,13*c2.s*(0.7+0.3*t2),0);
    ctx.restore();
    ctx.globalAlpha=1;
  }""", """  /*ENEMY-OVERHAUL: every enemy shadow in one pass, under everything; skip small detail when crowded*/
  {
    CRIT_TH=(typeof themeFor==='function')?themeFor():null;
    /* on the dark maps a shadow is invisible, so the same pass draws a themed back-glow instead (same cost) */
    const GL=CRIT_TH&&CRIT_GLOW[CRIT_TH.id];
    const shS=GL?critGlowSpr(CRIT_TH.id):shadowSpr();let on=0;
    ctx.globalAlpha=GL?GL.a:0.32;
    for(const e of enemies){
      if(e.hp<=0||!onScreen(e,120)){e._shDone=false;continue;}
      on++;
      const sp=e.spawnT>0?Math.max(0.3,1-e.spawnT/(e.spawnMax||0.65)):1;
      if(GL){const R=e.r*(e.isBoss?1.7:2.0)*sp;ctx.drawImage(shS,e.x-R,e.y-R*0.92,R*2,R*2);}
      else{const rx=e.r*1.05*(e.isBoss?1.25:1)*sp;ctx.drawImage(shS,e.x-rx,e.y+e.r*0.8-rx/2,rx*2,rx);}
      e._shDone=true;
    }
    ctx.globalAlpha=1;
    CRIT_LOD=on>90;
  }
  /* death: flash white and squash flat, then shrink away inside a burst ring */
  for(const c2 of corpses){
    if(!onScreen(c2,80))continue;
    const t2=c2.life/c2.max,k=1-t2,er=13*c2.s;
    const sq=Math.min(1,k/0.35);
    CRIT_SQX=1-0.5*sq;CRIT_SQY=1+0.42*sq;CRIT_SD=c2.sd!==undefined?c2.sd:-1;
    critPal(c2.ty,k<0.45?0.06:0);
    ctx.globalAlpha=k<0.35?1:Math.max(0,t2/0.65);
    paintCritter(ctx,c2.ty,c2.x,c2.y,c2.ang,1.2,er*(k<0.35?1:1-(k-0.35)*0.9),0);
    critPalOff();CRIT_SQX=CRIT_SQY=1;CRIT_SD=-1;
    ctx.globalAlpha=1;
    ctx.strokeStyle='rgba(255,255,255,'+(0.7*t2).toFixed(3)+')';ctx.lineWidth=0.5+3*t2;
    ctx.beginPath();ctx.arc(c2.x,c2.y,er*(0.7+k*1.5),0,Math.PI*2);ctx.stroke();
  }""")
rep("""  const actors=[...enemies];
  actors.push({isPlayer:true,y:player.y});""", """  const actors=[];
  for(const e of enemies)if(onScreen(e,120))actors.push(e);
  actors.push({isPlayer:true,y:player.y});""")

# corpses remember the enemy's palette seed
rep("corpses.push({ty:critterType(e),x:e.x,y:e.y,life:0.3,max:0.3,s:e.r/13,ang:Math.atan2(player.y-e.y,player.x-e.x)});",
    "corpses.push({ty:critterType(e),x:e.x,y:e.y,life:0.34,max:0.34,s:e.r/13,ang:(e.face!==undefined?e.face:Math.atan2(player.y-e.y,player.x-e.x)),sd:((e.seed||0)*0.618)%1});")

# ---------------------------------------------------------------- behaviour
rep("""    const dx=player.x-e.x,dy=player.y-e.y,d=Math.hypot(dx,dy)||1;
    if(e.type==='spitter'){
      if(d>280){e.x+=(dx/d)*e.spdM*dt;e.y+=(dy/d)*e.spdM*dt;}
      else if(d<200){e.x-=(dx/d)*e.speed*0.7*dt;e.y-=(dy/d)*e.speed*0.7*dt;}
      e.shootCd-=dt;
      if(e.shootCd<=0&&d<420&&onScreen(e,140)){
        e.shootCd=2.6;
        const sp=170;
        eprojs.push({x:e.x,y:e.y,vx:(dx/d)*sp,vy:(dy/d)*sp,life:3,dmg:9+difficulty});
        sfx('pop');
      }
    }else{
      e.x+=(dx/d)*e.spdM*dt;e.y+=(dy/d)*e.spdM*dt;
    }""", """    const dx=player.x-e.x,dy=player.y-e.y,d=Math.hypot(dx,dy)||1;
    /*ENEMY-OVERHAUL: each type moves its own way, with a clear tell before anything dangerous*/
    if(e.recoil>0)e.recoil=Math.max(0,e.recoil-dt*1.6);
    if(e.type==='spitter'){
      if(e.chg>0){
        /* swell and glow for 0.55s, then spit at where you are now */
        e.chg+=dt/0.55;
        if(e.chg>=1){
          e.chg=0;e.shootCd=2.05;e.recoil=0.22;
          const sp=175;
          eprojs.push({x:e.x+(dx/d)*e.r,y:e.y+(dy/d)*e.r,vx:(dx/d)*sp,vy:(dy/d)*sp,life:3,dmg:9+difficulty});
          sfx('pop');
        }
      }else{
        if(d>280){e.x+=(dx/d)*e.spdM*dt;e.y+=(dy/d)*e.spdM*dt;}
        else if(d<200){e.x-=(dx/d)*e.speed*0.7*dt;e.y-=(dy/d)*e.speed*0.7*dt;}
        else{const side=(e.seed%2)<1?1:-1;e.x+=(-dy/d)*side*e.spdM*0.35*dt;e.y+=(dx/d)*side*e.spdM*0.35*dt;}
        e.shootCd-=dt;
        if(e.shootCd<=0&&d<420&&onScreen(e,140))e.chg=0.001;
      }
    }else if(e.type==='fast'||e.type==='baby'){
      /* rats: scurry, crouch, then a committed straight dash you can sidestep */
      if(e.rT===undefined)e.rT=0.6+Math.random()*1.2;
      e.rT-=dt;
      if(e.rState==='crouch'){
        e.x+=(dx/d)*e.spdM*0.15*dt;e.y+=(dy/d)*e.spdM*0.15*dt;
        if(e.rT<=0){e.rState='dash';e.rT=0.32;e.face=Math.atan2(dy,dx);e.dvx=Math.cos(e.face);e.dvy=Math.sin(e.face);}
      }else if(e.rState==='dash'){
        e.x+=e.dvx*e.spdM*2*dt;e.y+=e.dvy*e.spdM*2*dt;
        if(e.rT<=0){e.rState='run';e.rT=1.1+Math.random()*0.9;e.face=undefined;}
      }else{
        e.x+=(dx/d)*e.spdM*0.9*dt;e.y+=(dy/d)*e.spdM*0.9*dt;
        if(e.rT<=0){if(d<340){e.rState='crouch';e.rT=0.24;}else e.rT=0.4;}
      }
    }else if(e.type==='tank'||e.type==='splitter'){
      /* boars: plod, then paw the ground behind a red lane and charge down it */
      if(e.bT2===undefined)e.bT2=2.5+Math.random()*2;
      e.bT2-=dt;
      if(e.cState==='wind'){
        if(e.bT2<=0){e.cState='charge';e.bT2=e.type==='tank'?0.62:0.5;}
      }else if(e.cState==='charge'){
        const cs=(e.type==='tank'?300:270)*(e.frostT>0?0.5:1);
        e.x+=e.dvx*cs*dt;e.y+=e.dvy*cs*dt;
        if(Math.random()<0.3)spawnParticles(e.x-e.dvx*e.r,e.y-e.dvy*e.r,'#b59a73',1,0.6);
        if(e.bT2<=0){e.cState='walk';e.bT2=3.8+Math.random()*1.8;e.face=undefined;}
      }else{
        e.x+=(dx/d)*e.spdM*dt;e.y+=(dy/d)*e.spdM*dt;
        if(e.bT2<=0){
          if(d<330&&d>90&&onScreen(e,20)&&(e.type==='tank'||gameTime>150)){
            e.cState='wind';e.bT2=0.7;e.face=Math.atan2(dy,dx);e.dvx=Math.cos(e.face);e.dvy=Math.sin(e.face);
            e.cLen=(e.type==='tank'?300*0.62:270*0.5)+e.r;
          }else e.bT2=0.5;
        }
      }
    }else if(e.type==='grunt'){
      /* snakes: slither side to side while closing in (same approach speed) */
      const w=Math.sin(e.anim*0.55+(e.seed||0))*0.5*Math.min(1,d/90),ux=dx/d,uy=dy/d;
      e.x+=(ux-uy*w)*e.spdM*dt;e.y+=(uy+ux*w)*e.spdM*dt;
    }else{
      e.x+=(dx/d)*e.spdM*dt;e.y+=(dy/d)*e.spdM*dt;
    }""")
# a charging boar hurts a little less than a full body-slam so the first minutes stay fair
rep("""      if(e.type!=='spitter'){
        hurtPlayer(e.dmg);
        player.iframes=0.5;
      }""", """      if(e.type!=='spitter'){
        hurtPlayer(e.cState==='charge'?e.dmg*0.85:e.dmg);
        player.iframes=0.5;
      }""")

open(path, 'w', encoding='utf-8').write(s)
print('20_enemies: applied')
