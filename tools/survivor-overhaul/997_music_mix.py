#!/usr/bin/env python3
"""997 - MIX: exactly one music track is audible at a time. Entering Munesu's Studio fades the theme out and pauses it, then his song
plays; leaving, pausing, dying or muting puts it back. Adds master / effects / music / song sliders, a soundtrack choice, and the same
sliders on the pause screen. Usage: python3 997_music_mix.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'MIX-V1' in s: raise SystemExit('997: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'997: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
# ---- one owner for both tracks ----
i=s.index("/*STUDIO-SONG: Munesu's 'In The Zone'*/"); j=s.index("/*STUDIO-V1: Munesu's Studio*/")
s=s[:i]+r"""/*STUDIO-SONG: Munesu's 'In The Zone'*/
const SONG={el:null,g:null,primed:false,
  ensure(){if(this.el)return this.el;try{const a=new Audio('assets/music/munesu_in_the_zone.mp3');a.preload='auto';a.loop=true;a.setAttribute('playsinline','');this.el=a;
    const c=AMIX.ensure();if(c&&AMIX.songBus){const src=c.createMediaElementSource(a);this.g=c.createGain();this.g.gain.value=0;src.connect(this.g);this.g.connect(AMIX.songBus);}}catch(e){this.g=null;}return this.el;},
  /* iPhone only lets a track start by itself later if it was loaded during a tap */
  prime(){if(this.primed||!(+settings.songVol>0))return;this.primed=true;const a=this.ensure();if(a)try{a.load();}catch(_){}}
};
/*MIX-V1: the only code that decides which track is heard*/
const MIX={f:{theme:0,song:0},turn:0,rw:null,
  /* screen locked or app switched: frames stop, so cut both tracks now instead of fading */
  cut(){this.f.theme=this.f.song=0;Music.hold=true;Music.pauseAll();if(SONG.el)SONG.el.pause();},
  want(){if(!Music.playing||muted)return null;const song=+settings.songVol>0,theme=+settings.musicVol>0;
    if(STUDIO.act>0&&song)return 'song';
    const t=settings.track;let w=t==='song'?'song':t==='turns'?(this.turn%2?'song':'theme'):'theme';
    if(w==='song'&&!song)w='theme';if(w==='theme'&&!theme)w=(t!=='theme'&&song)?'song':null;return w;},
  songOn(){return this.f.song>0.05;},
  tick(dt){const w=this.want(),f=this.f,q=Math.min(0.1,dt);
    /* the outgoing track must be gone before the next one starts */
    f.theme=Math.max(0,Math.min(1,f.theme+(w==='theme'&&f.song<=0?q/0.8:-q/0.35)));
    f.song=Math.max(0,Math.min(1,f.song+(w==='song'&&f.theme<=0?q/0.5:-q/0.45)));
    if(w!=='theme'&&f.theme<=0){if(!Music.hold){Music.hold=true;Music.pauseAll();}}
    else if(w==='theme'&&f.song<=0&&Music.hold){Music.hold=false;Music.start();}
    const e=SONG.el;
    if(w==='song'&&f.theme<=0){const a=SONG.ensure();if(a&&a.paused){try{const p=a.play();if(p&&p.catch)p.catch(()=>{});}catch(_){}}}
    else if(e&&f.song<=0&&!e.paused)e.pause();
    if(this.rw&&this.rw.paused){try{this.rw.currentTime=0;}catch(_){}this.rw=null;}
    if(AMIX.themeG)AMIX.themeG.gain.value=f.theme;if(SONG.g)SONG.g.gain.value=f.song;
    else if(e){try{e.volume=Math.min(1,sndCurve(settings.songVol)*0.8*f.song);}catch(_){}}
    if(!Music.routed&&Music.realEl){try{Music.realEl.volume=Math.min(1,sndCurve(settings.musicVol)*0.8*f.theme);}catch(_){}}
    if(settings.track==='turns'&&STUDIO.act<=0&&w){const a=w==='song'?e:Music.realEl;if(!this.rw&&a&&!a.paused&&a.duration&&a.duration-a.currentTime<1.2){this.rw=a;this.turn++;}}}
};
/* volume controls, shared by Settings and the pause screen */
const SOUND_ROWS=[['masterVol','All sound'],['sfxVol','Effects'],['musicVol','Music'],['songVol',"Munesu's song"]];
function soundRows(box,compact){
  for(const [k,label] of SOUND_ROWS){const row=document.createElement('div');row.className=compact?'pvRow':'shopRow';const pct=v=>Math.round((+v||0)*100)+'%';
    row.innerHTML='<div class="sn">'+label+'</div><span class="volPct">'+pct(settings[k])+'</span><input type="range" min="0" max="1" step="0.05" value="'+settings[k]+'" aria-label="'+label+' volume">';
    const rg=row.querySelector('input'),pc=row.querySelector('.volPct');
    rg.oninput=()=>{settings[k]=+rg.value;pc.textContent=pct(rg.value);AMIX.applyVolumes();};
    rg.onchange=()=>{settings[k]=+rg.value;saveSettings();AMIX.applyVolumes();if(k==='sfxVol'||k==='masterVol')sfx('pop');};
    box.appendChild(row);}
  const row=document.createElement('div');row.className=compact?'pvRow pvT':'shopRow pvT';
  row.innerHTML='<div class="sn">Soundtrack</div><div class="seg">'+[['theme','Theme'],['song','In The Zone'],['turns','Both in turn']].map(([v,n])=>'<button data-v="'+v+'" class="'+(settings.track===v?'on':'')+'">'+n+'</button>').join('')+'</div>';
  for(const b of row.querySelectorAll('button'))b.onclick=()=>{settings.track=b.dataset.v;MIX.turn=0;saveSettings();sfx('tick');SONG.prime();for(const x of row.querySelectorAll('button'))x.classList.toggle('on',x===b);};
  box.appendChild(row);
}
"""+s[j:]
rep("this.notes.length=0;SONG.stop();},","this.notes.length=0;},")
rep("this.powers(dt);SONG.tick();if(this.act<=0)SONG.stop();}","this.powers(dt);}")
rep("const tr='In The Zone — Munesu';SONG.play();","const tr='In The Zone — Munesu';")
# off-beat bass booms stay silent while his song is the music
rep("sfx('bass')","if(!MIX.songOn())sfx('bass')",s.count("sfx('bass')"))
# ---- buses ----
rep("    this.music=c.createGain();this.music.connect(this.duck);\n","    this.music=c.createGain();this.music.connect(this.duck);\n    this.themeG=c.createGain();this.themeG.gain.value=0;this.themeG.connect(this.music);\n    this.songBus=c.createGain();this.songBus.connect(this.duck);\n")
rep("    set(this.master.gain,muted?0:0.9);\n","    set(this.master.gain,muted?0:0.9*sndCurve(settings.masterVol));\n")
rep("    set(this.music.gain,sndCurve(settings.musicVol)*MUSIC_BASE);\n    if(this.musicReady)","    set(this.music.gain,sndCurve(settings.musicVol)*MUSIC_BASE);\n    set(this.songBus.gain,sndCurve(settings.songVol)*MUSIC_BASE*1.88); /* the song is mastered 5.5 dB quieter than the theme (-15.9 vs -10.4 LUFS) */\n    if(this.musicReady)")
rep("src.connect(AMIX.music);this.routed=true;","src.connect(AMIX.themeG);this.routed=true;")
rep("this.gain.connect(AMIX.music);","this.gain.connect(AMIX.themeG);")
rep("type=(!muted&&+settings.musicVol>0)?","type=(!muted&&(+settings.musicVol>0||+settings.songVol>0))?")
rep("a.volume=Math.min(1,d[1]*1.6*sndCurve(settings.sfxVol));","a.volume=Math.min(1,d[1]*1.6*sndCurve(settings.sfxVol)*sndCurve(settings.masterVol));")
# ---- theme player obeys the mixer ----
rep("  playing:false,timer:null,step:0,","  playing:false,hold:true,timer:null,step:0,")
rep("    this.playing=true;\n    if(+settings.musicVol<=0)","    this.playing=true;SONG.prime();\n    if(this.hold){if(+settings.musicVol>0)this.el();return;}          /* MIX releases it once nothing else is playing */\n    if(+settings.musicVol<=0)")
rep("    if(!this.playing)return;\n    if(+settings.musicVol<=0)this.pauseAll();","    if(!this.playing||this.hold)return;\n    if(+settings.musicVol<=0)this.pauseAll();")
rep("  stop(){this.playing=false;this.pauseAll();},","  stop(){this.playing=false;}, /* MIX fades it out and pauses it */")
rep("  update(dt);\n  render();\n  requestAnimationFrame(loop);","  update(dt);\n  MIX.tick(dt);\n  render();\n  requestAnimationFrame(loop);")
rep("  try{if(document.hidden){const p=c.suspend();","  try{if(document.hidden){MIX.cut();const p=c.suspend();")
# ---- settings ----
rep("sfxVol:1,musicVol:0.6,","sfxVol:1,musicVol:0.6,masterVol:1,songVol:null,track:'theme',")
rep("settings.musicVol=isFinite(+settings.musicVol)?Math.min(1,Math.max(0,+settings.musicVol)):0.6;\n","settings.musicVol=isFinite(+settings.musicVol)?Math.min(1,Math.max(0,+settings.musicVol)):0.6;\nif(settings.songVol==null)settings.songVol=settings.musicVol; /* first run after the update: start at the player's own music level */\nfor(const [k,d] of [['masterVol',1],['songVol',0.6]])settings[k]=isFinite(+settings[k])?Math.min(1,Math.max(0,+settings[k])):d;\nif(!['theme','song','turns'].includes(settings.track))settings.track='theme';\n")
i=s.index("  const vols=[['sfxVol','SFX Volume'],['musicVol','Music Volume']];"); j=s.index("  {const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class=\"sn\">Your Play Log",i)
s=s[:i]+"  soundRows(list,false);\n"+s[j:]
rep('    <button class="btn green" id="pResume"','    <div id="pSound"></div>\n    <button class="btn green" id="pResume"')
rep("  if(state==='play'){state='paused';showEl('pause');Music.stop();}","  if(state==='play'){state='paused';{const p=document.getElementById('pSound');p.innerHTML='';soundRows(p,true);}showEl('pause');Music.stop();}")
rep("  #upBtn,#jackBtn{display:none}","""  .volPct{margin-left:auto;min-width:46px;text-align:right;font-weight:800;color:#ffd23f;font-variant-numeric:tabular-nums}.shopRow input[type=range]{margin-left:10px;width:120px;height:32px;accent-color:#ffd23f}
  .seg{display:flex;gap:4px;margin-left:auto}.seg button{border:2px solid #3d5387;border-radius:10px;background:#1a2542;color:#c4d0e6;font:800 12.5px 'Baloo 2',sans-serif;padding:9px 9px 7px;touch-action:manipulation}.seg .on{border-color:#ffd23f;color:#ffd23f}
  #pSound{width:min(330px,82vw);margin:0 auto 8px;text-align:left}.pvRow{display:flex;align-items:center;gap:8px;min-height:38px}.pvRow .sn{flex:0 0 112px;font-size:15px;color:#eef2f7;font-weight:800}.pvRow .volPct{order:3;margin:0;min-width:44px;font-size:13px}.pvRow input[type=range]{flex:1;min-width:0;height:34px;accent-color:#ffd23f}
  .pvT{flex-wrap:wrap}.pvRow .seg{margin:0;flex:1 1 100%}.pvRow .seg button{flex:1}
  @media(orientation:landscape) and (max-height:520px){.pbox{display:grid;grid-template-columns:auto auto;gap:4px 26px;align-items:center;max-height:96vh;overflow-y:auto}.pbox h1{grid-column:1/3;margin:0}#pSound{grid-column:1;grid-row:2/6;margin:0}.pbox .btn{margin:0}}
  #upBtn,#jackBtn{display:none}""")
rep("'Walk into the door. Music plays, notes hit enemies.'","'Walk into the door. The theme fades out, then only his song plays. Notes hit enemies.'")
open(path,'w',encoding='utf-8').write(s); print('997: applied')
