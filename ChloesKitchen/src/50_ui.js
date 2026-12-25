/* ---------- small ui kit ---------- */
function toast(m,icon){const t=document.createElement('div');t.className='tt';t.innerHTML=(icon?ICON(icon,26):'')+'<span>'+esc(m)+'</span>';$('#toasts').appendChild(t);
  setTimeout(()=>{t.classList.add('out');setTimeout(()=>t.remove(),320);},2500);while($('#toasts').children.length>3)$('#toasts').firstChild.remove();}
/* a sheet from below; returns its element. tap outside or the cross closes it */
let modalClose=null;
function modal(h,o){o=o||{};const r=$('#modal');r.innerHTML=`<div class="md" role="dialog">${o.stay?'':`<button class="ib mx" aria-label="Close">${ICON('close',24)}</button>`}${h}</div>`;r.classList.add('on');modalClose=o.onclose||null;
  const m=r.firstElementChild,x=m.querySelector('.mx');if(x)on(x,'click',()=>{A.sfx.close();closeM();});r.onclick=e=>{if(e.target===r&&!o.stay){A.sfx.close();closeM();}};A.sfx.open();return m;}
function closeM(){const r=$('#modal');if(!r.classList.contains('on'))return;r.classList.remove('on');r.innerHTML='';const f=modalClose;modalClose=null;if(f)f();}
let coinShown=null;
function hdr(){const c=$('#hbCoins');if(!c)return;$('#hbName').textContent='Level '+lvl();$('#hbXp').style.width=clamp(xpIn()/xpNd()*100,4,100)+'%';
  const v=fmt(S.coins);if(c.textContent!==v){c.textContent=v;if(coinShown!==null&&S.coins!==coinShown){const p=$('#coinPill');p.classList.remove('bump');void p.offsetWidth;p.classList.add('bump');}coinShown=S.coins;}
  const k=me()+'|'+S.apron+'|'+S.hat;const a=$('#hbAv');if(a.dataset.k!==k){a.dataset.k=k;a.innerHTML=PERSON.head(me(),'happy',40);}}
function applyCfg(){document.body.dataset.theme=S.theme;document.body.classList.toggle('rmo',RM());try{kCache=null;}catch(e){}A.apply();hdr();}
/* ---- moving between screens ---- */
const RS={},LEAVE={};let scr='title',from='home';
const TITLES={set:'Settings',pantry:'What shall we make?',qa:'Self-test'};
function go(id,o){killTw();closeM();if(LEAVE[scr]&&scr!==id)LEAVE[scr]();
  if(id!=='cooking'&&CK.s&&!CK.s.sandbox&&scr==='cooking'){A.off();CK.s=null;}
  if(id==='set'&&scr!=='set')from=scr;scr=id;document.body.dataset.screen=id;for(const k of['#pause','#pass'])$(k).classList.remove('on');for(const k of['#judge','#card'])$(k).className='';
  document.body.classList.toggle('play',id==='cooking');document.body.classList.toggle('sub',id==='set'||id==='pantry'||id==='qa');document.body.classList.toggle('bare',id==='title'||id==='who'||id==='result');
  $('#stage').classList.toggle('on',id==='cooking'||id==='pantry'||id==='result');$('#stage').classList.toggle('bg',id==='pantry'||id==='result');
  $$('.screen').forEach(s=>s.classList.toggle('on',s.id==='s-'+id));$$('.nb').forEach(b=>b.classList.toggle('on',b.dataset.go===id));
  $('#hbTitle').textContent=TITLES[id]||'';$('#hbSet').innerHTML=ICON(id==='set'||id==='pantry'||id==='qa'?'close':'settings',28);$('#hbSet').setAttribute('aria-label',id==='set'||id==='pantry'||id==='qa'?'Close':'Settings');
  if(RS[id])RS[id](o);if(id!=='cooking')hdr();if(typeof mood==='function')mood();}
function spend(n){if(S.coins<n){toast('A few more dishes first','coin');A.sfx.buzz();return false;}S.coins-=n;A.sfx.coin();save();return true;}
const mIcon=(m,px)=>m?ICON(['','medal.bronze','medal.silver','medal.gold'][m],px):`<span class="nom" style="width:${px}px;height:${px}px"></span>`;
const dishImg=(id,cls)=>`<img class="${cls||'dish'}" src="${dishURL(id)}" alt="${esc(R(id).n)}" draggable="false">`;
/* the room behind the menus */
const room=$('#room'),rx0=room.getContext('2d');
function paintRoom(){if(!['title','who','home','map','book','kitchen','chef','set','qa'].includes(scr))return;const W=innerWidth,H=innerHeight,d=Math.min(devicePixelRatio||1,2);
  if(room.width!==Math.round(W*d)||room.height!==Math.round(H*d)){room.width=Math.round(W*d);room.height=Math.round(H*d);}rx0.setTransform(d,0,0,d,0,0);
  try{rx0.drawImage(kitchenStatic(W,H),0,0,W,H);kitchenLive(rx0,W,H,performance.now()/1000);}catch(e){}}
let roomT=0;
(function roomLoop(){requestAnimationFrame(roomLoop);if(document.hidden)return;const n=performance.now();const busy=scr==='title'||scr==='home'||scr==='who';if(!busy&&n-roomT<900)return;if(n-roomT<(RM()?500:30))return;roomT=n;paintRoom();})();
function afterResize(){roomT=0;for(const k in GEO)delete GEO[k];if(RS[scr]&&scr!=='cooking'&&scr!=='result')RS[scr]({again:1});if(scr==='result'&&typeof resultResize==='function')resultResize();}
