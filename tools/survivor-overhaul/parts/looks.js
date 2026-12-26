/*LOOKS-V1: 3D-rendered people. A look is hair or hat + skin + eyes + beard + eyewear + outfit, each tinted live from neutral renders.
  Models: Kay Lousberg (KayKit, CC0) and Quaternius (CC0). Sheets: 9 ways round (front, right, back; left is mirrored) by 8 running frames and 1 standing.*/
const LOOK={
  DIR:'assets/looks/',C:192,FX:96,FY:152,O:'#131a33',
  /* id: [name, price in gold, slot colour it uses (h hair, c accent), hides the face] */
  HAIR:{quiff:['Quiff',0],buzz:['Buzz cut',0],short:['Side sweep',0],slick:['Slick back',0],crop:['Textured crop',0],sidepart:['Side part',0],curtains:['Curtains',0],beard:['Swept back',0],afro:['Afro',0],flattop:['Flat top',0],twists:['Twists',0],locs:['Locs',0],locsup:['Locs up',0],braids:['Cornrows',0],halfbraid:['Braid tail',0],curls:['Curls',0],crest:['Mohawk',0],bald:['Bald',0],topknot:['Top knot',0],tash:['Mini knot',0],long:['Long sweep',0],straight:['Long straight',0],wavy:['Bob',0],ponytail:['Side swept',0],lowpony:['Low pony',0],bigbun:['Big bun',0],buns:['Space buns',0],puffs:['Afro puffs',0],highpuff:['High puff',0],pigtails:['Ribbons',0,'c'],veteran:['Veteran',0],elder:['Grandad',0],wild:['Jungle',100]},
  HAT:{cap:['Cap',0,'c'],girlcap:['Trucker cap',0,'c'],boycap:['Back cap',0,'c'],straw:['Straw hat',80],elf:['Festive hat',80,'c'],hood:['Hood',150,'c'],cleric:['Crown hood',200,'c'],ninja:['Ninja',250],hero:['Masked hero',300,'c'],knight:['Knight',350],drummer:['Drum major',350,'c'],astro:['Astronaut',450,'c'],bearhood:['Bear hood',450,'c'],bear:['Bear',600,'c',1],jay:['Bird',650,'c',1],dino:['Dino',800,'c',1],gold:['Golden helm',1000,'',1]},
  FACE:{none:['None',0],shades:['Shades',0],frames:['Dark frames',0],round:['Readers',0],patch:['Eyepatch',60],goggles:['Goggles',80],bandana:['Bandana',80],mask:['Half mask',80]},
  EARS:{none:['None',0],phones:['Headphones',120,'c']},
  BEARD:{none:['None',0],b_neat:['Neat',0],b_full:['Full',0],b_goatee:['Goatee',0],b_tash:['Moustache',0],b_wise:['Wise',0],b_long:['Long',0]},
  BODY:{street:['Street jacket',0],varsity:['Varsity',0],hoodie:['Hoodie',0],tactical:['Tactical',0],hiker:['Explorer',0],flannel:['Flannel',0],engineer:['Builder',0],farmer:['Overalls',60],ranger:['Ranger',120],cleric:['Robe',120],elf:['Festive',120],dress:['Party dress',180],cloak:['Cloak',200],ninja:['Ninja',300],fur:['Fur coat',300],drummer:['Parade coat',350],knight:['Knight',400],paladin:['Paladin',450],flight:['Flight suit',450],hero:['Super suit',500],bear:['Bear suit',600],jay:['Bird suit',650],jetpack:['Jetpack suit',700],dino:['Dino suit',800]},
  SKIN:['#ffe3cd','#f8cfa6','#eab88c','#d9a06c','#c08552','#a2663c','#855032','#663b24','#4b2b1b'],
  HCOL:['#1e1817','#3b2418','#6b4028','#8f4f29','#c8642a','#e0b052','#f3e4ba','#9aa2ae','#f4f4f8','#e2383f','#ff6fb5','#8a55e6','#3b82f6','#1fbfae','#46b04a','#ff8c1a'],
  EYE:['#241c1c','#6b3d1c','#8a6a2a','#2f9e55','#2f7fe0','#6fc6ff','#8b5cf6','#7b8794'],
  COL:['#e5383b','#ff7a1a','#ffc21a','#4caf50','#1f8a5b','#22b8cf','#2f74f0','#3949ab','#7c3aed','#ec2f8c','#ff9ec7','#8a5a2b','#5f7042','#f4f6fb','#8b95a7','#2b3145'],
  PRE:{survivor:{h:'quiff',hc:'#3b2418',s:'#f8cfa6',e:'#241c1c',b:'none',f:'none',x:'none',o:'street',oc:'#2f74f0',ac:'#e5383b'},
    soldier:{h:'veteran',hc:'#6b4028',s:'#eab88c',e:'#241c1c',b:'b_full',f:'none',x:'none',o:'tactical',oc:'#5f7042',ac:'#5f7042'},
    scout:{h:'cap',hc:'#8f4f29',s:'#f8cfa6',e:'#2f9e55',b:'none',f:'none',x:'none',o:'hiker',oc:'#1f8a5b',ac:'#4caf50'},
    medic:{h:'bigbun',hc:'#3b2418',s:'#a2663c',e:'#241c1c',b:'none',f:'none',x:'none',o:'flight',oc:'#f4f6fb',ac:'#e5383b'},
    engi:{h:'beard',hc:'#c8642a',s:'#f8cfa6',e:'#241c1c',b:'b_long',f:'goggles',x:'none',o:'engineer',oc:'#ff7a1a',ac:'#ffc21a'},
    rex:{h:'curtains',hc:'#6b4028',s:'#eab88c',e:'#241c1c',b:'b_goatee',f:'none',x:'none',o:'ranger',oc:'#2f74f0',ac:'#2f74f0'},
    bruno:{h:'bearhood',hc:'#8f4f29',s:'#d9a06c',e:'#241c1c',b:'b_full',f:'none',x:'none',o:'fur',oc:'#8a5a2b',ac:'#8a5a2b',big:1.14},
    nova:{h:'astro',hc:'#8a55e6',s:'#f8cfa6',e:'#8b5cf6',b:'none',f:'none',x:'none',o:'jetpack',oc:'#7c3aed',ac:'#7c3aed'},
    grace:{h:'cleric',hc:'#1e1817',s:'#855032',e:'#241c1c',b:'none',f:'none',x:'none',o:'cleric',oc:'#f4f6fb',ac:'#f4f6fb'},
    munesu:{h:'slick',hc:'#1e1817',s:'#663b24',e:'#241c1c',b:'none',f:'shades',x:'phones',o:'street',oc:'#ec2f8c',ac:'#ff6fb5'}},
  OFF:/*OFFSETS*/{}/*END*/,
  d:{set:{},own:[]},im:new Map(),sh:new Map(),pt:new Map(),q:[],busy:0,rev:0,subs:[],
  load(){try{const d=JSON.parse(localStorage.getItem('survivorLook')||'null');if(d&&d.set)this.d={set:d.set,own:Array.isArray(d.own)?d.own:[]};}catch(e){}},
  save(){try{localStorage.setItem('survivorLook',JSON.stringify(this.d));}catch(e){}},
  get(id){const P=this.PRE[id]||this.PRE.survivor,S=this.d.set[id]||{},L=Object.assign({},P,S);if(!this.HAIR[L.h]&&!this.HAT[L.h])L.h=P.h;for(const [k,T] of [['o','BODY'],['f','FACE'],['x','EARS'],['b','BEARD']])if(!this[T][L[k]])L[k]=P[k];for(const k of ['hc','s','e','oc','ac'])if(!/^#[0-9a-f]{6}$/i.test(L[k]))L[k]=P[k];return L;},
  cat(t){return {h:Object.assign({},this.HAIR,this.HAT),o:this.BODY,f:this.FACE,x:this.EARS,b:this.BEARD}[t];},
  owns(id,t,k){const c=this.cat(t)[k];return !c||!c[1]||LAB.on||this.d.own.includes(t+':'+k)||(this.PRE[id]||{})[t]===k;},
  key(L,v){return [L.h,L.hc,L.s,L.e,L.b,L.f,L.x,L.o,L.oc,L.ac,v||''].join();},
  /* ---- files ---- */
  img(n){let r=this.im.get(n);if(!r){const i=new Image();r={i,ok:false,bad:false};this.im.set(n,r);const done=()=>{r.ok=true;this.kick();};i.onload=()=>{i.decode?i.decode().then(done,done):done();};i.onerror=()=>{r.bad=true;setTimeout(()=>{this.im.delete(n);},4000);};i.src=this.DIR+n+'.webp';}return r;},
  need(ns){let ok=true;for(const n of ns)if(!this.img(n).ok)ok=false;return ok;},
  parts(L){const A=[[(this.HAIR[L.h]||this.HAT[L.h])&&'h_'+L.h,L.ac]],nf=(this.HAT[L.h]||[])[3];if(!nf){if(L.b!=='none'&&!['hood','ninja'].includes(L.h))A.push(['f_'+L.b,L.oc]);if(L.f!=='none')A.push(['f_'+L.f,L.oc]);if(L.x!=='none')A.push(['f_phones',L.ac]);}return A;},
  /* ---- tinting: grey render + colour map -> finished pixels ---- */
  rgb(h){const n=parseInt(h.slice(1),16);return [n>>16,(n>>8)&255,n&255];},
  cv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;},
  tint(n,sx,sy,sw,sh,w,h,P){/* P: skin, hair, cloth, eye */const a=this.wa||(this.wa=this.cv(8,8)),b=this.wb||(this.wb=this.cv(8,8));for(const c of [a,b])if(c.width<w||c.height<h){c.width=Math.max(c.width,w);c.height=Math.max(c.height,h);}
    const g=a.getContext('2d',{willReadFrequently:true}),m=b.getContext('2d',{willReadFrequently:true});g.clearRect(0,0,w,h);m.clearRect(0,0,w,h);g.drawImage(this.img(n).i,sx,sy,sw,sh,0,0,w,h);m.drawImage(this.img(n+'_m').i,sx,sy,sw,sh,0,0,w,h);
    const A=g.getImageData(0,0,w,h),D=A.data,M=m.getImageData(0,0,w,h).data,[S,H,K,E]=P.map(x=>this.rgb(x));
    for(let i=0;i<D.length;i+=4){if(D[i+3]<3)continue;let r=M[i],q=M[i+1],c=M[i+2];if(r+q+c<10)continue;const e=Math.min(r,q,c);r-=e;q-=e;c-=e;const L=(D[i]+D[i+1]+D[i+2])/612,s=Math.max(0,255-r-q-c-e);
      for(let j=0;j<3;j++){const f=v=>L<=1?v*L:v+(255-v)*(L-1)*.9;D[i+j]=(D[i+j]*s+f(S[j])*r+f(H[j])*q+f(K[j])*c+f(E[j])*e)/255;}}
    return A;},
  pal(L,c,v){return v==='gold'?[L.s,'#ffe14d',c,'#1fbfae']:v==='silver'?[L.s,'#eef2ff',c,'#6fc6ff']:[L.s,L.hc,c,L.e];},
  /* ---- walking sheet, built one row at a time so play never stutters ---- */
  sheet(id,v,half){const L=this.get(id),k=this.key(L,v)+(half?'/2':'');let s=this.sh.get(k);if(s){const n=performance.now();if(!s.ok&&n-s.at>5000){this.need(s.ns);this.kick();s.at=n;}else if(s.ok)s.at=n;return s.ok?s:null;}
    const P=this.parts(L),ns=['b_'+L.o,'b_'+L.o+'_m'];for(const p of P)ns.push(p[0],p[0]+'_m');s={k,L,v,P,ns,c:half?96:192,row:0,ok:false,at:performance.now()};this.sh.set(k,s);this.q.push(s);this.need(ns);this.kick();return null;},
  kick(){if(this.busy)return;this.busy=1;setTimeout(()=>{this.busy=0;this.step();},0);},
  step(){const s=this.q.find(x=>this.need(x.ns));if(!s){for(const f of this.subs.splice(0))if(f()===false)this.subs.push(f);return;}
    const c=s.c,C=this.C,W=c*9,L=s.L;try{
    if(!s.cv){s.cv=this.cv(W,c*9);s.g=s.cv.getContext('2d');s.g.imageSmoothingQuality='high';s.hd=s.P.map(p=>{const x=this.cv(W,c);x.getContext('2d').putImageData(this.tint(p[0],0,0,C*9,C,W,c,this.pal(L,p[1],s.v)),0,0,0,0,W,c);return x;});s.T=this.cv(W,c);s.S=this.cv(W,c);}
    else{const r=s.row,T=s.T.getContext('2d'),S=s.S.getContext('2d'),k=c/C,o=this.OFF[L.o]||[],h=this.OFF._||[];T.clearRect(0,0,W,c);T.putImageData(this.tint('b_'+L.o,0,r*C,C*9,C,W,c,this.pal(L,L.oc,s.v)),0,0,0,0,W,c);
      for(let d=0;d<9;d++){const a=o[r*9+d]||[0,0],b=h[d]||[0,0],x=Math.round((a[0]-b[0])*k),y=Math.round((a[1]-b[1])*k);T.save();T.beginPath();T.rect(d*c,0,c,c);T.clip();for(const q of s.hd)T.drawImage(q,d*c,0,c,c,d*c+x,y,c,c);T.restore();}
      this.line(s.T,S,W,c,2.3*k);s.g.drawImage(s.S,0,r*c);s.g.drawImage(s.T,0,r*c);
      if(++s.row>=9){s.ok=true;s.hd=s.T=s.S=null;this.q=this.q.filter(x=>x!==s);this.rev++;this.trim();}}
    }catch(e){this.q=this.q.filter(x=>x!==s);s.dead=e;}
    this.busy=1;setTimeout(()=>{this.busy=0;this.step();},state==='play'?12:0);},
  /* dark outline so people read on any ground */
  line(src,S,W,H,r){S.globalCompositeOperation='source-over';S.clearRect(0,0,W,H);for(let i=0;i<10;i++){const a=i*.6283;S.drawImage(src,Math.cos(a)*r,Math.sin(a)*r);}S.globalCompositeOperation='source-in';S.fillStyle=this.O;S.fillRect(0,0,W,H);S.globalCompositeOperation='source-over';},
  trim(){const now=performance.now(),A=[...this.sh.values()].filter(s=>s.ok).sort((a,b)=>a.at-b.at);while(A.length>9){const s=A.shift();if(now-s.at<8000)break;s.cv.width=s.cv.height=1;this.sh.delete(s.k);}
    if(!this.q.length)for(const n of [...this.im.keys()])if(n.startsWith('b_'))this.im.delete(n);},
  /* same call as the old painter: yaw is where they face on screen, ph the walk phase, amp 0..1 walking */
  draw(g,id,o){const half=!!o.half,s=this.sheet(id,o.form,half)||(o.form&&this.sheet(id,'',half));if(!s)return false;const y=o.yaw===undefined?1.571:o.yaw,w=Math.atan2(Math.sin(y)/.588,Math.cos(y));let t=1.5708-w;if(t>Math.PI)t-=6.2832;if(t<-Math.PI)t+=6.2832;
    const m=t<0,d=Math.min(8,Math.round(Math.abs(t)/.3927)),run=(o.amp||0)>.2,f=run?((Math.floor((o.ph||0)/6.2832*8)%8)+8)%8:8,k=.62*(s.L.big||1),c=s.c,br=run?0:Math.sin((o.t||0)*2.6)*.012;
    g.save();g.imageSmoothingQuality='high';if(o.kick)g.translate(-Math.cos(y)*o.kick*.8,-Math.sin(y)*o.kick*.5);g.scale(m?-k:k,k*(1+br));g.drawImage(s.cv,d*c,f*c,c,c,-this.FX,-this.FY,this.C,this.C);g.restore();return true;},
  /* ---- big front picture for menus: 420 px, feet at 373 ---- */
  portrait(id,L0,soft){const L=L0||this.get(id),k=this.key(L);let p=this.pt.get(k);if(p)return p;const P=[['p_'+L.o,L.oc,0]].concat(this.parts(L).map(q=>[q[0],q[1],192])),ns=[];for(const q of P)ns.push(q[0],q[0]+'_m');if(!this.need(ns))return null;
    const T=this.cv(420,420),t=T.getContext('2d'),x=this.cv(420,420),X=x.getContext('2d');for(const q of P){X.clearRect(0,0,420,420);X.putImageData(this.tint(q[0],0,q[2],420,420,420,420,this.pal(L,q[1])),0,0,0,0,420,420);t.drawImage(x,0,0);}
    this.line(T,X,420,420,3.2);X.drawImage(T,0,0);this.pt.set(k,x);if(this.pt.size>26){const f=this.pt.keys().next().value;this.pt.delete(f);}return x;},
  /* stand someone at (0,0), s = height scale; true once the picture is ready */
  stand(g,id,s,o){o=o||{};const p=this.portrait(id,o.L);if(!p)return false;const k=s*(this.get(id).big||1),b=1+Math.sin((o.t||0)*2.4)*.008;g.save();g.imageSmoothingQuality='high';g.scale(o.flip?-k:k,k*b);g.drawImage(p,-205,-373);g.restore();return true;},
  when(f){this.subs.push(f);this.kick();},
  /* small tiles for the style screen come from one shared picture */
  tile(g,n,P,S){const T=this.OFF.t||{},i=T[n];if(i===undefined||!this.need(['t','t_m']))return false;const N=12,z=120;const A=this.tint('t',(i%N)*z,Math.floor(i/N)*z,z,z,S,S,P);if(!this.tc)this.tc=this.cv(S,S);if(this.tc.width!==S)this.tc.width=this.tc.height=S;this.tc.getContext('2d').putImageData(A,0,0,0,0,S,S);g.drawImage(this.tc,0,0);return true;},
  warm(){const ids=[selectedHero];for(const i of TEAM.eq.mate){const g=TEAM.byId(i);if(g)ids.push(g.it);}for(const i of ids){this.sheet(i,'',i!==selectedHero);this.portrait(i);}
    setTimeout(()=>{for(const i in this.PRE)this.portrait(i);this.need(['t','t_m']);},1800);},
  /* ================= the style screen ================= */
  ui:{id:'survivor',tab:'h',L:null},
  TABS:[['h','Hair'],['t','Hats'],['s','Skin'],['e','Eyes'],['f','Face'],['b','Beard'],['o','Outfit']],
  open(id){const U=this.ui;U.id=id||selectedHero;U.L=this.get(U.id);U.from=this.key(U.L);U.yaw=1.2;let o=document.getElementById('styleOv');if(!o){o=document.createElement('div');o.id='styleOv';o.className='shopOv hidden';o.innerHTML='<div class="stBox"><div class="stL"><div class="stH"><b id="stN"></b><span id="stG"></span></div><canvas id="stCv" width="640" height="640"></canvas><div class="stB"><button id="stRnd">\ud83c\udfb2 Surprise me</button><button id="stRes">Reset</button></div></div><div class="stR"><div class="stT" id="stT"></div><div class="stC" id="stC"></div><div class="stI" id="stI"></div><button class="btn" id="stOk">DONE</button></div></div>';document.getElementById('settingsOv').parentNode.insertBefore(o,document.getElementById('settingsOv'));
      document.getElementById('stRnd').onclick=()=>this.random();document.getElementById('stRes').onclick=()=>{U.L=Object.assign({},this.PRE[U.id]);sfx('tick');this.apply();this.list();};document.getElementById('stOk').onclick=()=>this.close();
      const c=document.getElementById('stCv');let x0=null;c.addEventListener('pointerdown',e=>{x0=e.clientX;U.hold=1;c.setPointerCapture(e.pointerId);});c.addEventListener('pointermove',e=>{if(x0===null)return;U.yaw-=(e.clientX-x0)*.018;x0=e.clientX;});const up=()=>{x0=null;U.hold=0;};c.addEventListener('pointerup',up);c.addEventListener('pointercancel',up);
      const loop=()=>{if(!o.classList.contains('hidden'))this.paint();setTimeout(loop,33);};loop();}
    showEl('styleOv');document.body.classList.add('sty');sfx('tick');this.tabs();this.list();},
  close(){const U=this.ui;U.tryOn=null;hideEl('styleOv');document.body.classList.remove('sty');sfx('tick');for(const k in heroPortraitCache)delete heroPortraitCache[k];renderHeroes();if(!document.getElementById('teamOv').classList.contains('hidden'))TEAM.render();this.warm();},
  apply(){const U=this.ui,P=this.PRE[U.id],o={};for(const k in U.L)if(U.L[k]!==P[k])o[k]=U.L[k];if(Object.keys(o).length)this.d.set[U.id]=o;else delete this.d.set[U.id];this.save();},
  random(){const U=this.ui,R=a=>a[Math.floor(Math.random()*a.length)],own=(t,T)=>Object.keys(T).filter(k=>this.owns(U.id,t,k)),L=U.L;U.tryOn=null;L.h=Math.random()<.75?R(Object.keys(this.HAIR).filter(k=>this.owns(U.id,'h',k))):R(own('h',this.HAT));L.hc=R(Math.random()<.6?this.HCOL.slice(0,9):this.HCOL);L.s=R(this.SKIN);L.e=R(this.EYE);L.o=R(own('o',this.BODY));L.oc=R(this.COL);L.ac=Math.random()<.5?L.oc:R(this.COL);L.f=Math.random()<.6?'none':R(own('f',this.FACE));L.x=Math.random()<.8?'none':R(own('x',this.EARS));L.b=Math.random()<.65?'none':R(own('b',this.BEARD));sfx('merge');this.apply();this.list();},
  tabs(){const U=this.ui;document.getElementById('stN').textContent=(HEROES[U.id]||{}).name||(TEAM_ITEMS[U.id]||{}).name||'';document.getElementById('stT').innerHTML=this.TABS.map(t=>'<button data-t="'+t[0]+'" class="'+(U.tab===t[0]?'on':'')+'">'+t[1]+'</button>').join('');for(const b of document.querySelectorAll('#stT button'))b.onclick=()=>{U.tab=b.dataset.t;U.tryOn=null;sfx('tick');this.tabs();this.list();const I=document.getElementById('stI'),on=I.querySelector('.on');I.scrollTop=on?Math.max(0,on.offsetTop-I.offsetTop-90):0;};},
  list(){const U=this.ui,L=U.L,t=U.tab,C=document.getElementById('stC'),I=document.getElementById('stI');document.getElementById('stG').textContent=gold.toLocaleString()+' gold';
    const row=(n,k,A)=>'<div class="stSw"><small>'+n+'</small><div>'+A.map(c=>'<i data-k="'+k+'" data-c="'+c+'" class="'+(L[k]===c?'on':'')+'" style="background:'+c+'"></i>').join('')+'</div></div>';
    const cu=(this.HAIR[L.h]||this.HAT[L.h]||[])[2];
    C.innerHTML={h:row('Hair colour','hc',this.HCOL)+(L.h==='pigtails'?row('Ribbon colour','ac',this.COL):''),t:cu==='c'||L.x!=='none'?row('Hat colour','ac',this.COL):'',s:'',e:'',f:L.x!=='none'?row('Headphone colour','ac',this.COL):'',b:row('Beard colour','hc',this.HCOL),o:row('Outfit colour','oc',this.COL)}[t]||'';
    for(const i of C.querySelectorAll('i'))i.onclick=()=>{L[i.dataset.k]=i.dataset.c;sfx('tick');this.apply();this.list();};
    if(t==='s'||t==='e'){const A=t==='s'?this.SKIN:this.EYE;I.className='stI big';I.innerHTML=A.map(c=>'<button data-c="'+c+'" class="'+(L[t]===c?'on':'')+'"><canvas width="156" height="156"></canvas></button>').join('');
      for(const b of I.children){const g=b.firstChild.getContext('2d'),P=t==='s'?[b.dataset.c,L.hc,L.ac,L.e]:[L.s,L.hc,L.ac,b.dataset.c],go=()=>{g.clearRect(0,0,156,156);if(t==='e'){g.save();g.translate(-118,-92);g.scale(2.7,2.7);}const ok=this.tile(g,'h_'+((this.HAT[L.h]||[])[3]?'buzz':L.h),P,120);if(t==='e')g.restore();return ok;};if(t==='s'){g.scale(1.3,1.3);}if(!go())this.when(go);b.onclick=()=>{L[t]=b.dataset.c;sfx('tick');this.apply();this.list();};}
      return;}
    const G=t==='h'?[['h',this.HAIR]]:t==='t'?[['h',this.HAT]]:t==='f'?[['f',this.FACE],['x',this.EARS]]:t==='b'?[['b',this.BEARD]]:[['o',this.BODY]];I.className='stI';let h='';
    for(const [s,T] of G)for(const k in T){if(s==='x'&&k==='none')continue;const own=this.owns(U.id,s,k),sel=(U.tryOn&&U.tryOn[0]===s?U.tryOn[1]:L[s])===k;h+='<button data-s="'+s+'" data-k="'+k+'" class="'+(sel?'on':'')+(own?'':' lk')+'"><canvas width="156" height="156"></canvas><span>'+T[k][0]+'</span>'+(own?'':'<em>'+T[k][1]+'</em>')+'</button>';}
    I.innerHTML=h;
    for(const b of I.children){const s=b.dataset.s,k=b.dataset.k,g=b.firstChild.getContext('2d'),n=k==='none'?'':s==='h'?'h_'+k:s==='o'?'p_'+k:s==='x'?'f_phones':'f_'+k,go=()=>{g.clearRect(0,0,156,156);g.save();g.scale(1.3,1.3);let ok=true;if(s==='f'||s==='x'||s==='b')ok=this.tile(g,'h_'+((this.HAT[L.h]||[])[3]?'buzz':L.h),[L.s,L.hc,L.ac,L.e],120);if(n&&ok)ok=this.tile(g,n,[L.s,L.hc,s==='o'?L.oc:L.ac,L.e],120);g.restore();return ok;};if(!go())this.when(go);
      b.onclick=()=>this.choose(s,k);}
    const T=U.tryOn;if(T){const c=this.cat(T[0])[T[1]],b=document.createElement('div');b.className='stBuy';b.innerHTML='<b>'+c[0]+'</b><button class="'+(gold>=c[1]?'':'no')+'">'+(gold>=c[1]?'Unlock for '+c[1]+' gold':'Needs '+c[1]+' gold')+'</button>';b.lastChild.onclick=()=>{if(gold<c[1]){sfx('deny');return;}gold-=c[1];saveMeta();this.d.own.push(T[0]+':'+T[1]);L[T[0]]=T[1];U.tryOn=null;sfx('win');this.apply();this.list();};C.prepend(b);}},
  choose(s,k){const U=this.ui,L=U.L;if(!this.owns(U.id,s,k)){U.tryOn=[s,k];sfx('tick');this.list();return;}U.tryOn=null;L[s]=s==='x'&&L.x===k?'none':k;sfx('tick');this.apply();this.list();},
  shown(){const U=this.ui,L=Object.assign({},U.L);if(U.tryOn)L[U.tryOn[0]]=U.tryOn[1];return L;},
  paint(){const U=this.ui,c=document.getElementById('stCv'),g=c.getContext('2d'),t=performance.now()/1000,L=this.shown();g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,640,640);
    const q=g.createRadialGradient(320,330,30,320,330,330);q.addColorStop(0,'rgba(120,160,255,.34)');q.addColorStop(1,'rgba(120,160,255,0)');g.fillStyle=q;g.fillRect(0,0,640,640);
    const pad=(x,y,r)=>{g.save();g.translate(x,y);g.scale(1,.3);g.fillStyle='rgba(8,12,26,.5)';g.beginPath();g.arc(0,0,r,0,6.283);g.fill();g.lineWidth=6;g.strokeStyle='rgba(255,210,63,.55)';g.stroke();g.restore();};pad(275,575,170);pad(548,585,66);
    const k=this.key(L);if(U.was!==k){U.was=k;U.pop=t;}g.save();g.translate(275,575);const p=Math.max(0,1-(t-U.pop)*4),im=this.portrait(U.id,L);if(im)U.last=im;if(U.last){g.imageSmoothingQuality='high';g.scale(1.42*(1+p*.05),1.42*(1-p*.04)*(1+Math.sin(t*2.4)*.007));g.drawImage(U.last,-205,-373);}g.restore();
    /* and how it looks in the game, walking round */
    if(!U.hold)U.yaw+=.022;const sv=this.d.set[U.id];this.d.set[U.id]=L;g.save();g.translate(548,582);g.scale(2.3,2.3);if(!this.draw(g,U.id,{yaw:U.yaw,ph:t*9,amp:1,t,half:0})&&U.ps){g.scale(.62,.62);g.drawImage(U.ps,-96,-152);}g.restore();if(sv)this.d.set[U.id]=sv;else delete this.d.set[U.id];}
};
