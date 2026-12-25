/* ---------- self-test: opens with ?qa=1, or a long press on the version number in the settings ----------
   It plays every kind of step and every dish through the same finger a player uses, only faster and without drawing. */
const QA={rows:[],ran:false,ms:0,
  add(g,n,ok,d){this.rows.push({g,n,ok:!!ok,d:d===undefined||d===true?'':String(d)});},
  t(g,n,f){let ok=false,d='';try{const r=f();ok=r!==false;d=typeof r==='string'?r:'';}catch(e){d=String(e&&e.message||e);}this.add(g,n,ok,d);},
  /* play until the end; returns the results, or throws when something gets stuck */
  play(id,o){const keep=CK.s;CK.start(id,{relax:false,assist:false,...o,sandbox:true});const s=CK.s,dt=1/60;let t=0,down=false,ov=0;
    try{while(s.ph!=='finished'){t+=dt;if(t>400)throw new Error('stuck in '+s.plan[s.i].m+' (step '+(s.i+1)+')');
        if(s.ph==='play'){const cur=s.cur,b=(o&&o.idle)?null:cur.bot(dt);if(b&&b.d){s.ptr=1;s.px=b.x;s.py=b.y;if(!down){down=true;cur.down&&cur.down(b.x,b.y);}else cur.move&&cur.move(b.x,b.y);}else if(down){down=false;s.ptr=null;const x=b?b.x:s.px,y=b?b.y:s.py;if(s.cur===cur&&s.ph==='play')cur.up&&cur.up(x,y,false);}}else down=false;
        CK.upd(dt);if(CK.s!==s)throw new Error('left the dish');}
      return{t,res:s.res,sc:s.sc};}
    finally{CK.s=keep;FX.clear();}},
  run(){const T0=performance.now(),t=this.t.bind(this);this.rows=[];const S0=JSON.stringify(S);
    t('Data',RECIPES.length+' dishes, no name twice',()=>new Set(RECIPES.map(r=>r.id)).size===RECIPES.length&&RECIPES.length>=20);
    t('Data',"the owner's ten dishes are all here",()=>['pancakes','scramble','berrycakes','frenchtoast','avotoast','grilledcheese','milkshake','cookies','burger','salad'].every(id=>R(id)));
    t('Data','every dish belongs to one chapter or season',()=>RECIPES.every(r=>[...CHAPTERS,...SEASONS].filter(c=>c.dishes.includes(r.id)).length===1));
    t('Data','every step is a kind that exists',()=>RECIPES.every(r=>[...r.steps,...r.steps.flatMap(s=>s.alt||[]),...(r.plus||[])].every(s=>STEP[s.m]&&STEPS[s.m])));
    t('Data',Object.keys(STEPS).length+' kinds of step, all used',()=>{const u=new Set();RECIPES.forEach(r=>r.steps.forEach(s=>{u.add(s.m);(s.alt||[]).forEach(a=>u.add(a.m));}));const miss=Object.keys(STEPS).filter(k=>!u.has(k));if(miss.length)throw new Error('unused: '+miss);return Object.keys(STEPS).length>=16;});
    t('Data','every pantry combination makes one dish only',()=>{const k=RECIPES.map(r=>r.need.slice().sort().join('+')+'|'+r.tool);return new Set(k).size===k.length;});
    t('Data','every pantry thing has a name',()=>RECIPES.every(r=>r.need.every(i=>INGR[i])&&TOOLS[r.tool]&&PEOPLE[r.who]));
    t('Data','menus, gifts and guests exist',()=>MENUS.every(m=>m.d.every(R)&&PEOPLE[m.who]&&(m.gift[0]==='hat'?HATS:m.gift[0]==='outfit'?OUTFITS:DEC).some(x=>x.id===m.gift[1])));
    t('Data','chapters can always be opened',()=>{let n=0;for(const c of CHAPTERS){if(c.need>n)throw new Error(c.n);n+=c.dishes.length;}return true;});
    t('Pantry','sixty days in a row: something to make every day',()=>{const keep=S;try{for(let i=0;i<60;i++){S=clone(DEF);const p=pantryAt('t'+i);if(!dishesIn(p).length)throw new Error('day '+i);if(p.ing.length>10||p.tools.length>4)throw new Error('too much on day '+i);}}finally{S=keep;}return true;});
    t('Save','defaults fill the gaps, choices stay',()=>{const m=dm({a:1,n:{x:1,y:2}},{n:{y:9}});return m.a===1&&m.n.x===1&&m.n.y===9;});
    t('Save','a save of the first version keeps coins, medals and clothes',()=>{const o={v:2,coins:777,xp:900,prog:6,stars:{1:3},own:{ap_lavender:true,cat:true},apron:'lavender',hat:false,mast:{pancakes:{best:91,plays:4},salad:{best:70,plays:1}},decor:{cat:true}},s=up3(dm(clone(DEF),o),o);return s.coins===777&&s.mast.pancakes.m===3&&s.mast.salad.m===2&&s.apron==='lavender'&&s.hat==='none'&&s.own.of_lavender&&s.decor.cat&&s.found.frenchtoast;});
    t('Save','storage works',()=>{localStorage.setItem('__ck','1');const v=localStorage.getItem('__ck')==='1';localStorage.removeItem('__ck');return v;});
    t('Score','gold, silver and bronze, never nothing',()=>medalOf(90)===3&&medalOf(70)===2&&medalOf(10)===1);
    const cfgs={};RECIPES.forEach(r=>{[...r.steps,...r.steps.flatMap(s=>s.alt||[]),...(r.plus||[])].forEach(s=>{const c={...s};delete c.alt;delete c.at;const k=c.m+'|'+(c.f||c.c||c.k||c.q||c.set||c.s||c.shape||'')+'|'+(c.pat||c.into||c.path||c.on||'');if(!cfgs[k])cfgs[k]={c,id:r.id};});});
    for(const k in cfgs){t('Step',cfgs[k].c.m+' '+k.split('|').slice(1).filter(Boolean).join(' '),()=>{const a=this.play(cfgs[k].id,{only:{...cfgs[k].c,hard:.1,v:0}}),b=this.play(cfgs[k].id,{only:{...cfgs[k].c,hard:.9,v:1}});if(a.res[0].q<.6)throw new Error('a good hand only gets '+a.res[0].q.toFixed(2));return`${a.t.toFixed(1)} s, ${Math.round(a.res[0].q*100)} · hard ${b.t.toFixed(1)} s, ${Math.round(b.res[0].q*100)}`;});}
    RECIPES.forEach(r=>{t('Dish',r.n,()=>{const a=this.play(r.id,{n:0}),b=this.play(r.id,{n:1}),c=this.play(r.id,{n:4,chef:true});return`${a.res.length} steps ${Math.round(a.t)} s, ${a.sc.total} · again ${b.sc.total} · chef's way ${c.res.length} steps, ${c.sc.total}`;});});
    t('Kind','doing nothing at all still ends with a dish and a medal',()=>{const a=this.play('pancakes',{n:0,idle:true});return a.sc.m>=1&&a.res.length===5?`${Math.round(a.t)} s`:false;});
    t('Kind','the self-test leaves the save alone',()=>JSON.stringify(S)===S0);
    this.ms=Math.round(performance.now()-T0);this.ran=true;return this.ok();},
  ok(){return this.ran&&this.rows.every(r=>r.ok);},fails(){return this.rows.filter(r=>!r.ok);}
};
/* the pantry a new player would see on another day, without touching the save */
function pantryAt(d){S.pantry={d:'',ing:[],tools:[]};const k=dayKeyOver;dayKeyOver=d;try{return clone(pantryToday());}finally{dayKeyOver=k;}}
RS.qa=function(){const w=$('#s-qa');const draw=()=>{const g={};QA.rows.forEach(r=>(g[r.g]=g[r.g]||[]).push(r));const p=QA.rows.filter(r=>r.ok).length;
    w.innerHTML=`<div class="pane" style="bottom:0"><div class="scroll"><div class="pad"><h2>${QA.ran?p+' of '+QA.rows.length+' checks pass':'Self-test'}</h2><p style="margin:6px 0 12px"><small>${QA.ran?'Took '+(QA.ms/1000).toFixed(1)+' s. ':''}Plays every kind of step and every dish with the same finger movements a player makes. It never touches your save.</small></p>
      <button class="btn w" id="qaRun">${QA.ran?'Run again':'Run'}</button>${Object.entries(g).map(([k,v])=>`<h3 style="margin:18px 0 6px">${k} ${v.filter(r=>r.ok).length}/${v.length}</h3>${v.map(r=>`<div class="qr ${r.ok?'':'bad'}"><i></i><span>${esc(r.n)}<small>${esc(r.d)}</small></span></div>`).join('')}`).join('')}</div></div></div>`;
    on($('#qaRun'),'click',()=>{$('#qaRun').textContent='Cooking everything…';setTimeout(()=>{QA.run();draw();},60);});};draw();};
