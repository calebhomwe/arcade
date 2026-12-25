/* ---------- guards: what sound or art has not delivered (yet) is replaced by something close, or by nothing ---------- */
{const near={wash:'plop',mash:'plop',drip:'plop',eggTap:'crack',eggOpen:'crack',peel:'scrape',grate:'scrape',press:'pop',fold:'scrape',slap:'place',skewer:'pop',squeeze:'plop',season:'scrape',pour:'plop',whisk:'scrape',
   sizzle:'scrape',flip:'whoosh',lid:'place',knob:'tick',ovenDoor:'place',cupboard:'place',drawer:'place',fridge:'place',timer:'tick',ding:'bell',plate:'place',cutlery:'tick',glass:'tick',napkin:'scrape',towel:'scrape',
   clap:'done',star:'tick',medal:'done',gift:'bell',pass:'done',toggle:'tap',open:'tap',close:'tap',back:'tap',page:'scrape',good:'done',great:'done',perfect:'done'};
 const raw=A.sfx,no=()=>{};A.has=k=>typeof raw[k]==='function';
 const quiet=()=>typeof CK!=='undefined'&&CK.s&&CK.s.sandbox;   /* the self-test plays dishes in silence */
 A.sfx=new Proxy(raw,{get:(t,k)=>quiet()?no:typeof t[k]==='function'?t[k].bind(t):(near[k]&&typeof t[near[k]]==='function'?()=>t[near[k]]():no)});
 for(const k of['init','unlock','apply','off','loop','dish','fill','say'])if(typeof A[k]!=='function')A[k]=no;
 {const lp=A.loop.bind(A);A.loop=(n,v,k)=>{if(!quiet())lp(n,v,k);};}
 if(typeof A.info!=='function')A.oldMusic=true;}
/* the mood of the music: the kitchen tune, the cooking tune, sleigh bells in December */
function mood(){if(A.oldMusic||typeof A.music!=='function')return;const se=seasonNow();const names=A.names?A.names().music||[]:[];
  if(scr==='cooking'){const r=CK.s&&CK.s.r,b=r&&r.tool==='tray'&&names.includes('bake');A.music(b?'bake':'cook');}
  else A.music(se&&se.music&&names.includes(se.music)?se.music:'home');}
if(typeof ICON!=='function')window.ICON=()=>'';
