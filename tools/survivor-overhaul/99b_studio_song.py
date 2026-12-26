#!/usr/bin/env python3
"""99b_studio_song.py - Munesu's own track 'In The Zone' plays while the studio powers are active.
The song resumes where it left off on each visit; the game music dips while it plays. Usage: python3 99b_studio_song.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'STUDIO-SONG' in s: raise SystemExit('99b: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'99b: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
J=r"""/*STUDIO-SONG: Munesu's 'In The Zone'*/
const SONG={el:null,g:null,src:null,on:false,fade:0,
  ensure(){if(this.el)return;try{const a=new Audio('assets/music/munesu_in_the_zone.mp3');a.preload='auto';a.loop=true;a.setAttribute('playsinline','');this.el=a;
    const c=(typeof AMIX!=='undefined'&&AMIX.ensure)?AMIX.ensure():null;
    if(c&&AMIX.master){this.src=c.createMediaElementSource(a);this.g=c.createGain();this.g.gain.value=0;this.src.connect(this.g);this.g.connect(AMIX.master);}}catch(e){this.g=null;}},
  level(){const v=typeof sndCurve==='function'?sndCurve(settings.musicVol):(settings.musicVol??0.6);return Math.min(1.2,v*(typeof MUSIC_BASE==='number'?MUSIC_BASE:0.5)*1.9);},
  play(){this.ensure();if(!this.el)return;this.on=true;this.fade=1;try{const p=this.el.play();if(p&&p.catch)p.catch(()=>{});}catch(_){}
    if(AMIX&&AMIX.music&&AMIX.ctx){const t=AMIX.ctx.currentTime;AMIX.music.gain.cancelScheduledValues(t);AMIX.music.gain.setTargetAtTime(sndCurve(settings.musicVol)*MUSIC_BASE*0.18,t,0.3);}},
  stop(){if(!this.on)return;this.on=false;
    if(AMIX&&AMIX.music&&AMIX.ctx){const t=AMIX.ctx.currentTime;AMIX.music.gain.cancelScheduledValues(t);AMIX.music.gain.setTargetAtTime(sndCurve(settings.musicVol)*MUSIC_BASE,t,0.6);}
    if(this.g&&AMIX.ctx){this.g.gain.setTargetAtTime(0,AMIX.ctx.currentTime,0.4);setTimeout(()=>{if(!this.on&&this.el)this.el.pause();},1400);}else if(this.el)this.el.pause();},
  tick(){if(!this.on||!this.el)return;const L=muted?0:this.level();
    if(this.g&&AMIX.ctx){if(Math.abs(this.g.gain.value-L)>0.02)this.g.gain.setTargetAtTime(L,AMIX.ctx.currentTime,0.25);}else this.el.volume=Math.max(0,Math.min(1,L));
    if(state!=='play'&&state!=='lvlup'&&state!=='chest')this.stop();}
};
"""
rep("/*STUDIO-V1: Munesu's Studio*/", J+"/*STUDIO-V1: Munesu's Studio*/")
rep("  start(){this.act=25;this.cd=90;const tr=this.tracks[Math.floor(Math.random()*this.tracks.length)];",
    "  start(){this.act=25;this.cd=90;const tr='In The Zone \u2014 Munesu';SONG.play();")
rep("    if(this.act>0){this.act-=dt;this.powers(dt);}",
    "    if(this.act>0){this.act-=dt;this.powers(dt);SONG.tick();if(this.act<=0)SONG.stop();}")
rep("  reset(){this.b=null;this.act=0;this.cd=0;this.enter=0;this.notes.length=0;},",
    "  reset(){this.b=null;this.act=0;this.cd=0;this.enter=0;this.notes.length=0;SONG.stop();},")
open(path,'w',encoding='utf-8').write(s); print('99b_studio_song: applied')
