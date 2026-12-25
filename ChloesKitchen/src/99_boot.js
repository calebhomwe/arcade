/* ---------- boot ---------- */
(function boot(){
  $('#ckPause').innerHTML=ICON('pause',26);$('#hbCI').innerHTML=ICON('coin',28);$('#pRlxI').innerHTML=ICON('relax',30);$('#pAstI').innerHTML=ICON('assist',30);
  layout();applyCfg();
  const fonts=document.fonts&&document.fonts.load?Promise.all(["800 20px 'Baloo 2'","700 16px 'Nunito'"].map(f=>document.fonts.load(f).catch(()=>{}))):Promise.resolve();fonts.then(()=>{roomT=0;});
  /* sound wakes with the first touch, and again after a call or a locked screen */
  document.addEventListener('pointerdown',()=>{A.init();A.unlock();},{capture:true,passive:true});document.addEventListener('touchend',()=>{A.unlock();},{capture:true,passive:true});
  /* the page itself never moves: no pinch, no double-tap zoom, no pulling */
  for(const n of['gesturestart','gesturechange','gestureend','dblclick'])document.addEventListener(n,e=>e.preventDefault(),{passive:false});
  let lt=0;document.addEventListener('touchend',e=>{const n=Date.now();if(n-lt<320&&!e.target.closest('input'))e.preventDefault&&e.cancelable&&!e.target.closest('button,label')&&e.preventDefault();lt=n;},{passive:false});
  document.addEventListener('touchmove',e=>{if(e.touches.length>1||!e.target.closest('.scroll,.hs,.md,.pbox,.heads,input'))e.cancelable&&e.preventDefault();},{passive:false});
  document.addEventListener('contextmenu',e=>e.preventDefault());document.addEventListener('selectstart',e=>{if(!e.target.closest||!e.target.closest('input'))e.preventDefault();});
  on($('#s-title'),'click',()=>{A.sfx.bell();go(S.cook?'home':'who');});
  del($('#nav'),'.nb','click',(e,b)=>{const id=b.dataset.go;if(id===scr)return;A.sfx.tap();go(id);});
  on($('#hbMe'),'click',()=>{A.sfx.tap();go('chef');});on($('#hbSet'),'click',()=>{A.sfx.tap();if(scr==='set'||scr==='qa')go(from==='set'||from==='qa'?'home':from);else if(scr==='pantry')go('home');else go('set');});
  on($('#coinPill'),'click',()=>{if(scr==='pantry')return;A.sfx.coin();go('kitchen');});
  on($('#ckPause'),'click',()=>{A.sfx.tap();CK.pause();});on($('#pRes'),'click',()=>{A.sfx.tap();CK.resume();});
  on($('#pRst'),'click',()=>{A.sfx.tap();const s=CK.s;if(s)CK.start(s.r.id,s.o);});
  on($('#pHome'),'click',()=>{A.sfx.tap();const s=CK.s,b=s&&s.o.back;CK.s=null;A.off();go('home');if(b)b();});
  for(const[id,k]of[['#pRlx','rlx'],['#pAst','ast']])on($(id),'click',e=>{e.preventDefault();const s=CK.s;if(!s)return;s[k]=!s[k];$(id).classList.toggle('on',s[k]);S.cfg[k==='rlx'?'relax':'assist']=s[k];save();A.sfx.toggle(s[k]);if(k==='rlx'){if(s.rlx){s.limit=0;}else if(!s.limit){s.limit=s.left=STEPS[s.plan[s.i].m].T*(s.cur.len||1)*1.6;}$('#tbar').style.visibility=s.limit?'':'hidden';s.bar=-1;}});
  document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if($('#modal').classList.contains('on'))closeM();else if(scr==='cooking'){if(CK.s&&CK.s.paused)CK.resume();else CK.pause();}});
  if(MIGRATED_FROM)save();
  const q=new URLSearchParams(location.search);if(q.get('qa')==='1'){go('qa');setTimeout(()=>{const b=$('#qaRun');if(b)b.click();},400);}else go('title');
  /* get the pictures of the first screens ready while the title is showing */
  try{ART.need('core','chloe','micah','kitchen','pantry');}catch(e){}
  if('serviceWorker'in navigator&&/^https?:/.test(location.protocol)&&!navigator.serviceWorker.controller&&window.CK_SW)navigator.serviceWorker.register(window.CK_SW).catch(()=>{});
})();
