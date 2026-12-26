/* Music clock and sounds. The song plays from memory, so its position is exact; a stored fingerprint of each
   recording corrects the few milliseconds that different phones add when they unpack an mp3. */
'use strict';
/* recorded taps, [start, length] in audio/taps.wav: six places from the left hand to the right, each with several takes; v under the singer, g for gold */
const TAPS={"kit":{"p":[[[0.0,0.24],[0.252,0.24],[0.504,0.22]],[[0.736,0.3],[1.048,0.3]],[[1.36,0.28],[1.652,0.28]],[[1.944,0.24],[2.196,0.24],[2.448,0.24]],[[2.7,0.26],[2.972,0.26]],[[3.244,0.18],[3.436,0.16],[3.608,0.2]]],"v":[[3.82,0.13],[3.962,0.15],[4.124,0.12],[4.256,0.12]],"g":[[4.388,0.62],[5.02,0.62]]},"hand":{"p":[[[5.652,0.26],[5.924,0.24],[6.176,0.26]],[[6.448,0.24],[6.7,0.22]],[[6.932,0.076],[7.0197,0.12],[7.1517,0.12]],[[7.2837,0.13],[7.4257,0.13],[7.5677,0.14]],[[7.7197,0.16],[7.8917,0.17]],[[8.0737,0.17],[8.2557,0.17],[8.4377,0.17]]],"v":[[8.6197,0.11],[8.7417,0.044],[8.7978,0.11],[8.9198,0.043]],"g":[[8.9752,0.26],[9.2472,0.3]]},"snap":{"p":[[[9.5592,0.15],[9.7212,0.15]],[[9.8832,0.15],[10.0452,0.15]],[[10.2072,0.15],[10.3692,0.15]],[[10.5312,0.15],[10.6932,0.15]],[[10.8552,0.15],[11.0172,0.12]],[[11.1492,0.146],[11.3076,0.12]]],"v":[[11.4396,0.11],[11.5616,0.11],[11.6836,0.09]],"g":[[11.7856,0.48],[12.2776,0.48]]},"wood":{"p":[[[12.7696,0.15],[12.9316,0.15],[13.0936,0.15]],[[13.2556,0.15],[13.4176,0.15],[13.5796,0.15]],[[13.7416,0.15],[13.9036,0.15],[14.0656,0.15]],[[14.2276,0.15],[14.3896,0.15],[14.5516,0.15]],[[14.7136,0.15],[14.8756,0.15],[15.0376,0.15]],[[15.1996,0.15],[15.3616,0.15],[15.5236,0.15]]],"v":[[15.6856,0.09],[15.7876,0.09],[15.8896,0.09],[15.9916,0.09]],"g":[[16.0936,0.27]]},"flick":[[16.3756,0.24],[16.6276,0.24],[16.8796,0.24],[17.1316,0.24],[17.3836,0.24]]};
const KITS=[['song','This song'],['kit','Drum kit'],['hand','Hand drums'],['snap','Finger snaps'],['wood','Wood'],['soft','Soft tick']];
const AU={ctx:null,src:null,buf:null,lag:0,t0:0,rate:1,off:null,fx:{},cache:null,
 on(){if(!this.ctx){try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch(e){}
   const A=window.AudioContext||window.webkitAudioContext,c=this.ctx=new A({latencyHint:'interactive'});this.master=c.createGain();this.master.connect(c.destination);this.mg=c.createGain();this.eg=c.createGain();this.an=c.createAnalyser();this.an.fftSize=512;this.an.smoothingTimeConstant=.55;this.lp=c.createBiquadFilter();this.lp.type='lowpass';this.lp.frequency.value=20000;this.lp.Q.value=.3;this.lp.connect(this.mg);this.mg.connect(this.an);this.an.connect(this.master);this.eg.connect(this.master);this.hall();this.vol();this.make();
   for(const [k,f] of [['grace','grace'],['hit','boom'],['whoosh','whoosh'],['win','win'],['taps','']])fetch(f?'audio/fx_'+f+'.mp3':'audio/taps.wav').then(r=>r.arrayBuffer()).then(b=>this.dec(b)).then(b=>this.fx[k]=b).catch(()=>{});}
  if(this.ctx.state!=='running')this.ctx.resume().catch(()=>{});},
 /* a hall that opens around the song while a note is held */
 hall(){const c=this.ctx,n=Math.floor(c.sampleRate*1.3),ir=c.createBuffer(2,n,c.sampleRate);for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);let s=11+ch*5,lp=0;for(let i=0;i<n;i++){s=(s*16807)%2147483647;lp+=(s/1073741823.5-1-lp)*.45;d[i]=lp*Math.pow(1-i/n,3);}}const v=c.createConvolver();v.buffer=ir;const h=c.createBiquadFilter();h.type='highpass';h.frequency.value=700;this.sendG=c.createGain();this.sendG.gain.value=0;this.mg.connect(h);h.connect(this.sendG);this.sendG.connect(v);v.connect(this.an);},
 sing(v){if(this.sendG)this.sendG.gain.setTargetAtTime(v?.55:0,this.ctx.currentTime,v?.09:.22);},
 /* a miss: the song goes dull for a moment, then opens again */
 dull(){if(!this.lp||!this.ctx)return;const f=this.lp.frequency,n=this.ctx.currentTime;try{f.cancelScheduledValues(n);f.setTargetAtTime(650,n,.012);f.setTargetAtTime(20000,n+.11,.10);}catch(e){}},
 /* one of several takes, never the same one twice running, and never quite the same twice */
 pick(a){let i=Math.floor(Math.random()*a.length);if(a.length>1&&i===a.last)i=(i+1)%a.length;a.last=i;return a[i];},
 cut(b,at,len,v){const c=this.ctx,s=c.createBufferSource(),g=c.createGain();s.buffer=b;s.playbackRate.value=.965+Math.random()*.07;g.gain.value=v*(.88+Math.random()*.12);s.connect(g);g.connect(this.eg);s.start(0,at,len);},
 /* the sound of a tap: where it lies, what it follows (the singer, the lead, the drums) and which set is chosen. soft = letting go of a held note */
 tap(n,L,v,soft){if(!this.ctx||!SET.hit)return;const T=this.fx.taps,K=SET.kit||'song',one=(a,q)=>{const e=this.pick(a);this.cut(T,e[0],e[1],q);};
  if(K==='soft'||!T){this.sfx(n.ty===2?'flick':n.c&&!soft?'gold':'tap',v*(n.ty===2?.75:n.src===1?.55:.85));return;}
  if(n.ty===2){one(TAPS.flick,v*.9);if(K==='song')one(TAPS.snap.p[5],v*.35);else one(TAPS[K].p[5],v*.5);return;}
  const p=L===6?n.l:[0,2,3,5][n.l],own=K==='song'&&this.cache&&this.cache.kit,S=TAPS[K==='song'?'snap':K];
  if(soft){one(S.v,v);return;}
  if(own&&n.src!==1){const H=this.sets||(this.sets=[[0,1,2],[3,4,5],[6,7]]);this.cut(own,this.pick(H[n.src===2?2:p<3?0:1])*.25,.246,v*(n.src===2?1.1:.85));if(n.src===2)one(S.p[p],v*.35);}
  else one(n.src===1&&K!=='song'&&K!=='snap'?(n.dur?S.p[p]:S.v):S.p[p],v*(n.src===1?.62:.85));
  if(n.c)one(S.g,v*.5);},
 vol(){if(!this.ctx)return;this.mg.gain.value=SET.music/10*.95;this.eg.gain.value=SET.hit/10;},
 dec(b){return new Promise((a,r)=>{const p=this.ctx.decodeAudioData(b,a,r);if(p&&p.then)p.then(a,r);});},
 /* crisp short sounds: a stick tick, a brighter gold tick, an airy flick. Nothing pitched. */
 make(){const c=this.ctx,sr=c.sampleRate,mk=(d,f)=>{const n=Math.floor(d*sr),b=c.createBuffer(1,n,sr),x=b.getChannelData(0);let s=7,lp=0,hp=0,pv=0;for(let i=0;i<n;i++){s=(s*16807)%2147483647;const w=s/1073741823.5-1;x[i]=f(i/sr,w,i/n);}return b;};
  let l1=0,l2=0;this.fx.tap=mk(.07,(t,w)=>{l1+=(w-l1)*.55;return (w-l1)*Math.exp(-t*210)*.85+Math.sin(6.283*(190*t-700*t*t))*Math.exp(-t*70)*.55;});l1=0;
  this.fx.gold=mk(.26,(t,w)=>{l1+=(w-l1)*.6;return (w-l1)*(Math.exp(-t*190)*.8+Math.exp(-t*17)*.16)+Math.sin(6.283*(150*t-420*t*t))*Math.exp(-t*42)*.75;});l1=0;
  this.fx.flick=mk(.17,(t,w,u)=>{const k=.06+.5*u;l1+=(w-l1)*k;l2+=(l1-l2)*k*.5;return (l1-l2)*Math.sin(3.1416*Math.min(1,u*1.05))*1.5;});l1=l2=0;
  this.fx.tick=mk(.03,(t,w)=>{l1+=(w-l1)*.5;return (w-l1)*Math.exp(-t*380)*.35;});this.fx.miss=mk(.10,(t,w)=>{l1+=(w-l1)*.05;return l1*Math.exp(-t*40)*2.4;});},
 sfx(k,v){const b=this.fx[k];if(!b||!this.ctx||!SET.hit)return;const s=this.ctx.createBufferSource(),g=this.ctx.createGain();s.buffer=b;g.gain.value=v===undefined?1:v;s.connect(g);g.connect(this.eg);s.start();},
 async fetchBuf(url,cb){const r=await fetch(url);if(!r.ok)throw Error('song '+r.status);const n=+r.headers.get('content-length')||0;if(!r.body||!n){const b=await r.arrayBuffer();cb&&cb(.9);return b;}const rd=r.body.getReader(),L=[];let got=0;for(;;){const {done,value}=await rd.read();if(done)break;L.push(value);got+=value.length;cb&&cb(Math.min(.9,got/n*.9));}const o=new Uint8Array(got);let p=0;for(const c of L){o.set(c,p);p+=c.length;}return o.buffer;},
 async load(S,cb){if(this.cache&&this.cache.id===S.id)return this.cache;this.cache=null;const raw=await this.fetchBuf('audio/'+S.file+'.mp3',cb),buf=await this.dec(raw);cb&&cb(1);const lag=this.align(buf,S.fp);let kit=null;try{kit=await this.dec(await fetch('audio/h_'+S.file+'.wav').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer();}));}catch(e){}return this.cache={id:S.id,buf,lag,kit};},
 /* compare the unpacked song with its fingerprint; returns seconds that this device's copy is late */
 align(buf,fp){try{const sr=buf.sampleRate,L=buf.getChannelData(0),Rr=buf.numberOfChannels>1?buf.getChannelData(1):L,res=[];for(const f of fp||[]){const v=Uint8Array.from(atob(f.v),c=>c.charCodeAt(0)),M=140,n=v.length+2*M,e=new Float32Array(n+1);for(let i=0;i<=n;i++){const a=Math.floor((f.t+(i-M)/1000)*sr),b=Math.floor((f.t+(i-M+1)/1000)*sr);let s=0;for(let j=a;j<b;j++)if(j>=0&&j<L.length)s+=Math.abs(L[j]+Rr[j])*.5;e[i]=s/(b-a);}const d=new Float32Array(n);for(let i=3;i<n;i++)d[i]=Math.max(0,e[i]-e[i-3]);let best=-1,bi=0,vm=0;for(const x of v)vm+=x;vm/=v.length;for(let k=0;k<=2*M;k++){let s=0,q=0,m=0;for(let i=0;i<v.length;i++)m+=d[i+k];m/=v.length;for(let i=0;i<v.length;i++){const x=d[i+k]-m;s+=x*(v[i]-vm);q+=x*x;}s/=Math.sqrt(q)+1e-9;if(s>best){best=s;bi=k;}}res.push((bi-M)/1000);}if(!res.length)return 0;res.sort((a,b)=>a-b);const m=res[res.length>>1];return Math.abs(m)<.13?m:0;}catch(e){return 0;}},
 start(c,at,delay){this.stop();const x=this.ctx,s=this.src=x.createBufferSource();s.buffer=c.buf;const g=this.sg=x.createGain();s.connect(g);g.connect(this.lp);const w=x.currentTime+(delay||0),o=at+c.lag;this.t0=w-at;if(o<0)s.start(w-o,0);else s.start(w,o);this.off=null;},
 fade(t){if(this.sg&&this.ctx){const n=this.ctx.currentTime;this.sg.gain.setValueAtTime(this.sg.gain.value,n);this.sg.gain.linearRampToValueAtTime(0,n+t);}},
 stop(){this.sing(0);if(this.src){try{this.src.stop();}catch(e){}this.src.disconnect();this.src=null;}},
 lat(){const c=this.ctx;let l=c.outputLatency;if(!(l>0&&l<.6))l=c.baseLatency||0;return l;},
 /* song position heard at a given moment of performance.now(), smoothed so notes never jitter */
 tick(){const c=this.ctx,p=performance.now()/1000,d=c.currentTime-p;if(this.off===null||Math.abs(d-this.off)>.05)this.off=d;else this.off+=(d-this.off)*.06;},
 at(ms){return ms/1000+this.off-this.t0-this.lat()-SET.offset/1000;},
 level(){if(!this.an)return 0;const a=this._a||(this._a=new Uint8Array(this.an.frequencyBinCount));this.an.getByteFrequencyData(a);let s=0;for(let i=1;i<7;i++)s+=a[i];return s/6/255;},
 /* short loop on the song list */
 async preview(S){const id=this.pv=(this.pv||0)+1;this.unpreview();if(!this.ctx||!SET.music)return;try{const m=this.pc||(this.pc={});const b=m[S.id]||(m[S.id]=await fetch('audio/p_'+S.file+'.mp3').then(r=>r.arrayBuffer()).then(x=>this.dec(x)));if(id!==this.pv)return;const s=this.ctx.createBufferSource(),g=this.ctx.createGain(),n=this.ctx.currentTime;s.buffer=b;s.loop=true;g.gain.setValueAtTime(0,n);g.gain.linearRampToValueAtTime(.75,n+.7);s.connect(g);g.connect(this.mg);s.start();this.pn={s,g};}catch(e){}},
 unpreview(){const p=this.pn;if(!p)return;this.pn=null;const n=this.ctx.currentTime;p.g.gain.cancelScheduledValues(n);p.g.gain.setValueAtTime(p.g.gain.value,n);p.g.gain.linearRampToValueAtTime(0,n+.25);setTimeout(()=>{try{p.s.stop();}catch(e){}p.s.disconnect();},320);}
};
