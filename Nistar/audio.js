/* Music clock and sounds. The song plays from memory, so its position is exact; a stored fingerprint of each
   recording corrects the few milliseconds that different phones add when they unpack an mp3. */
'use strict';
const AU={ctx:null,src:null,buf:null,lag:0,t0:0,rate:1,off:null,fx:{},cache:null,
 on(){if(!this.ctx){try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch(e){}
   const A=window.AudioContext||window.webkitAudioContext,c=this.ctx=new A({latencyHint:'interactive'});this.master=c.createGain();this.master.connect(c.destination);this.mg=c.createGain();this.eg=c.createGain();this.an=c.createAnalyser();this.an.fftSize=512;this.an.smoothingTimeConstant=.55;this.lp=c.createBiquadFilter();this.lp.type='lowpass';this.lp.frequency.value=20000;this.lp.Q.value=.3;this.lp.connect(this.mg);this.mg.connect(this.an);this.an.connect(this.master);this.eg.connect(this.master);this.hall();this.vol();this.make();
   for(const [k,f] of [['grace','grace'],['hit','boom'],['whoosh','whoosh'],['win','win']])fetch('audio/fx_'+f+'.mp3').then(r=>r.arrayBuffer()).then(b=>this.dec(b)).then(b=>this.fx[k]=b).catch(()=>{});}
  if(this.ctx.state!=='running')this.ctx.resume().catch(()=>{});},
 /* a hall that opens around the song while a note is held */
 hall(){const c=this.ctx,n=Math.floor(c.sampleRate*1.3),ir=c.createBuffer(2,n,c.sampleRate);for(let ch=0;ch<2;ch++){const d=ir.getChannelData(ch);let s=11+ch*5,lp=0;for(let i=0;i<n;i++){s=(s*16807)%2147483647;lp+=(s/1073741823.5-1-lp)*.45;d[i]=lp*Math.pow(1-i/n,3);}}const v=c.createConvolver();v.buffer=ir;const h=c.createBiquadFilter();h.type='highpass';h.frequency.value=700;this.sendG=c.createGain();this.sendG.gain.value=0;this.mg.connect(h);h.connect(this.sendG);this.sendG.connect(v);v.connect(this.an);},
 sing(v){if(this.sendG)this.sendG.gain.setTargetAtTime(v?.55:0,this.ctx.currentTime,v?.09:.22);},
 /* a miss: the song goes dull for a moment, then opens again */
 dull(){if(!this.lp||!this.ctx)return;const f=this.lp.frequency,n=this.ctx.currentTime;try{f.cancelScheduledValues(n);f.setTargetAtTime(650,n,.012);f.setTargetAtTime(20000,n+.11,.10);}catch(e){}},
 /* taps on the drums sound like this song's own kick (left hand) and snare (right hand) */
 drum(right,v){const b=this.cache&&this.cache.kit;if(!b||!this.ctx||!SET.hit)return false;const s=this.ctx.createBufferSource(),g=this.ctx.createGain();s.buffer=b;g.gain.value=v;s.connect(g);g.connect(this.eg);s.start(0,right?.3:0,.28);return true;},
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
