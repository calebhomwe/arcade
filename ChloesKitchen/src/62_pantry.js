/* ---------- the pantry table: "What shall we make?" ----------
   two or three things and one tool on the board; it says at once what they make and whether it is new */
const PAN={ing:[],tool:null,hit:null,hl:[],hn:0,drag:null};
RS.pantry=function(o){const w=$('#s-pantry'),p=pantryToday();if(!o||!o.again){PAN.ing=[];PAN.tool=null;PAN.hit=null;PAN.hl=[];PAN.hn=0;}save();
  const it=(id,k)=>`<button class="pi ${k}" data-id="${id}" data-k="${k}"><span class="pim"><img src="${ART.url(id)}" alt=""></span><small>${k==='t'?TOOLS[id]:INGR[id]}</small></button>`;
  w.innerHTML=`<div class="pwrap"><div class="ptop"><div class="pcard" id="pCard"></div><div class="pboard" id="pBoard"><span class="ps" data-s="0"></span><span class="ps" data-s="1"></span><span class="ps" data-s="2"></span><i>+</i><span class="ps tl" data-s="t"></span></div></div>
   <div class="pshelf"><div class="pg ing c${pcols(p.ing.length)}" style="--c:${pcols(p.ing.length)}">${p.ing.map(i=>it(i,'i')).join('')}</div><div class="pg tls">${p.tools.map(t=>it(t,'t')).join('')}</div></div></div><img id="pGhost" alt="">`;
  on(w,'pointerdown',e=>{const b=e.target.closest('.pi');if(!b||PAN.drag)return;e.preventDefault();A.unlock();PAN.drag={b,id:b.dataset.id,k:b.dataset.k,x:e.clientX,y:e.clientY,m:0,pid:e.pointerId};try{b.setPointerCapture(e.pointerId);}catch(x){}
    const g=$('#pGhost');g.src=ART.url(b.dataset.id);g.style.transform=`translate(${e.clientX-46}px,${e.clientY-62}px) scale(.7)`;A.sfx.pop();});
  on(w,'pointermove',e=>{const d=PAN.drag;if(!d||e.pointerId!==d.pid)return;d.m+=Math.abs(e.clientX-d.x)+Math.abs(e.clientY-d.y);d.x=e.clientX;d.y=e.clientY;if(d.m>9){const g=$('#pGhost');g.classList.add('on');d.b.classList.add('go');g.style.transform=`translate(${d.x-46}px,${d.y-62}px) scale(1.12)`;const r=$('#pBoard').getBoundingClientRect();$('#pBoard').classList.toggle('hot',inBox(d,r,26));}});
  const up=e=>{const d=PAN.drag;if(!d||e.pointerId!==d.pid)return;PAN.drag=null;const g=$('#pGhost');if(g)g.classList.remove('on');d.b.classList.remove('go');const bd=$('#pBoard');if(!bd)return;bd.classList.remove('hot');if(e.type==='pointercancel')return;
    if(d.m<=9)panToggle(d.id,d.k);else if(inBox(d,bd.getBoundingClientRect(),30))panPut(d.id,d.k);};
  on(w,'pointerup',up);on(w,'pointercancel',up);on(w,'keydown',e=>{const b=e.target.closest&&e.target.closest('.pi');if(b&&(e.key==='Enter'||e.key===' ')){e.preventDefault();panToggle(b.dataset.id,b.dataset.k);}});
  on($('#pBoard'),'click',e=>{const s=e.target.closest('.ps');if(!s||!s.dataset.id)return;panToggle(s.dataset.id,s.dataset.s==='t'?'t':'i');});panDraw();panLoop();};
const pcols=n=>LY.land||innerWidth>innerHeight?5:n<=8?4:n===9?3:5;
const inBox=(d,r,m)=>d.x>r.left-m&&d.x<r.right+m&&d.y>r.top-m&&d.y<r.bottom+m;
function panPut(id,k){if(k==='t'){if(PAN.tool===id)return;PAN.tool=id;}else{if(PAN.ing.includes(id))return;if(PAN.ing.length>=3)PAN.ing.shift();PAN.ing.push(id);}A.sfx.place(k==='t'?'pan':'board');vib(8);panCheck();}
function panToggle(id,k){if(k==='t'&&PAN.tool===id){PAN.tool=null;A.sfx.tap();panCheck();}else if(k==='i'&&PAN.ing.includes(id)){PAN.ing=PAN.ing.filter(i=>i!==id);A.sfx.tap();panCheck();}else panPut(id,k);}
function panCheck(){const c=PAN.ing.length&&(PAN.tool||PAN.ing.length>1)?combo(PAN.ing,PAN.tool):{};const was=PAN.hit;PAN.hit=c.r&&PAN.tool?c.r:null;PAN.near=c.near||null;
  if(PAN.hit&&PAN.hit!==was){const r=PAN.hit,nw=!S.found[r.id]&&!mOf(r.id);PAN.isNew=nw;if(nw){S.found[r.id]=dayKey();save();A.sfx.ding();A.sfx.clap('few');}else A.sfx.good();ART.need(r.id);PAN.hl=[];PAN.hn=0;vib(14);}
  panDraw();}
function panSay(){const n=PAN.ing.length,t=PAN.tool;if(!n&&!t)return S.st.meals<1?'Drag two or three things and a tool onto the board. Try the eggs!':'Put two or three things and one tool on the board.';
  if(PAN.near&&t&&n>=1)return n>=2?'Ooh, nearly! One more thing…':'That could turn into something. What goes with it?';if(n&&!t)return PAN.near?'Those like each other. Which tool?':'Now a tool from the bottom row.';if(t&&!n)return `The ${TOOLS[t].toLowerCase()}! And what goes in?`;return n>=2?pick(['Hmm, not those together. Swap one!','Not a dish I know. Try another tool?']):'And something to go with it?';}
function panDraw(){const card=$('#pCard');if(!card)return;const left=dishesIn(S.pantry).filter(r=>!mOf(r.id)&&!S.found[r.id]).length,r=PAN.hit;
  $$('#s-pantry .ps').forEach(s=>{const id=s.dataset.s==='t'?PAN.tool:PAN.ing[+s.dataset.s];if((s.dataset.id||'')===(id||''))return;if(id){s.dataset.id=id;s.innerHTML=`<img src="${ART.url(id)}" alt="${s.dataset.s==='t'?TOOLS[id]:INGR[id]}">`;}else{delete s.dataset.id;s.innerHTML='';}});
  $$('#s-pantry .pi').forEach(b=>{const id=b.dataset.id,on1=b.dataset.k==='t'?PAN.tool===id:PAN.ing.includes(id);b.classList.toggle('used',on1);b.classList.toggle('hl',PAN.hl.includes(id)&&!on1);});
  $('#pBoard').classList.toggle('yes',!!r);
  if(r){const k=mOf(r.id),ok=canCook(r);card.className='pcard hit';card.innerHTML=`${dishImg(r.id,'pd')}<span class="pct">${k?`<span class="chip l">${mIcon(k,18)} cooked ${playsOf(r.id)}×</span>`:`<span class="newb s">${PAN.isNew?'New dish!':'Not cooked yet'}</span>`}<b>${r.n}</b><button class="btn ${k?'':'gr'}" id="pCook">${k?'Cook it again':'Cook it!'}</button></span>`;on($('#pCook'),'click',()=>{A.sfx.tap();openDish(r.id,{found:1,isNew:!k});});}
  else{card.className='pcard';card.innerHTML=`<span class="pph" id="pPal">${PERSON.head(pal(),PAN.near?'wow':PAN.ing.length>1?'think':'happy',72)}</span><span class="pct"><b class="say">${panSay()}</b><span class="plr"><span class="chip ${left?'':'l'}">${left?`${left} new to find`:'All found today!'}</span>${left?`<button class="btn sm gh" id="pHint">${ICON('help',22)}Hint</button>`:''}</span></span>`;
    const h=$('#pHint');if(h)on(h,'click',panHint);}}
/* a gentle hint: first the tool, then one thing, then the next */
function panHint(){const L=dishesIn(S.pantry).filter(r=>!mOf(r.id)&&!S.found[r.id]);if(!L.length)return;const r=PAN.hr&&L.includes(PAN.hr)?PAN.hr:L[0];if(PAN.hr!==r){PAN.hr=r;PAN.hn=0;PAN.hl=[];}
  const seq=[r.tool,...r.need],id=seq[Math.min(PAN.hn,seq.length-1)];if(PAN.hn<seq.length)PAN.hn++;PAN.hl=seq.slice(0,PAN.hn);A.sfx.pop();panDraw();const s=$('#pCard .say');if(s)s.textContent=PAN.hn===1?`I would start with the ${TOOLS[r.tool].toLowerCase()}…`:`…and ${PAN.hn>2?'then ':''}${INGR[id].toLowerCase()}!`;}
/* the table behind the pantry, on the stage canvas */
let panR=0;
function panLoop(){cancelAnimationFrame(panR);const f=()=>{if(scr!=='pantry')return;panR=requestAnimationFrame(f);const n=performance.now();if(n-(f.t||0)<120)return;f.t=n;gx.setTransform(LY.dpr,0,0,LY.dpr,0,0);try{SCENE(gx,'pantry',LY.W,LY.H,{xmas:!!seasonNow()});}catch(e){}};layout();f();}
