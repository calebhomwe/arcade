/* Screen furniture: our own icons, piece art for choices and avatars, the slim action row with "More". */
(function () {
  'use strict';
  const $ = id => document.getElementById(id);
  const S = d => '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>';
  const I = {
    menu: S('<path d="M4 11.5 12 5l8 6.5"/><path d="M6.5 10v9h11v-9"/>'),
    gear: S('<circle cx="12" cy="12" r="3"/><path d="M12 2.8v3M12 18.2v3M2.8 12h3M18.2 12h3M5.5 5.5l2.1 2.1M16.4 16.4l2.1 2.1M18.5 5.5l-2.1 2.1M7.6 16.4l-2.1 2.1"/>'),
    on: S('<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4Z"/><path d="M16 9.5a3.5 3.5 0 0 1 0 5M18.5 7a7 7 0 0 1 0 10"/>'),
    off: S('<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4Z"/><path d="m16 9.5 5 5m0-5-5 5"/>'),
    close: S('<path d="M6 6l12 12M18 6 6 18"/>'),
    more: S('<circle cx="5" cy="12" r="1.4" fill="currentColor"/><circle cx="12" cy="12" r="1.4" fill="currentColor"/><circle cx="19" cy="12" r="1.4" fill="currentColor"/>'),
    left: S('<path d="m14.5 6-6 6 6 6"/>'), right: S('<path d="m9.5 6 6 6-6 6"/>'),
    puzzle: S('<path d="M10 3.5h4v2a1.5 1.5 0 0 0 3 0v-2h3v4h-2a1.5 1.5 0 0 0 0 3h2v4h-4v2a1.5 1.5 0 0 1-3 0v-2h-4v-4h-2a1.5 1.5 0 0 1 0-3h2v-4Z"/>'),
    learn: S('<path d="M4 4.5h6a3 3 0 0 1 2 1 3 3 0 0 1 2-1h6v13h-6a3 3 0 0 0-2 1 3 3 0 0 0-2-1H4Z"/><path d="M12 5.5v13"/>'),
    memes: S('<circle cx="12" cy="12" r="8.5"/><path d="M8.5 10h.01M15.5 10h.01"/><path d="M8.5 14.5a4 4 0 0 0 7 0"/>'),
    stats: S('<path d="M5 20v-8M12 20V4M19 20v-6"/>'),
    party: S('<path d="M12 3.5 14 9l5.5 2-5.5 2-2 5.5-2-5.5-5.5-2L10 9Z"/><path d="M19 17v4M17 19h4"/>')
  };
  const pic = k => '<img src="assets/pieces/' + k + '.webp" alt="" draggable="false">';

  // ---- start screen
  const brand = document.querySelector('.ss-brand');
  if (brand) brand.innerHTML = pic('w_knight') + '<span>Chess</span>';
  const art = { easy: pic('w_pawn'), medium: pic('w_knight'), hard: pic('w_queen'), off: pic('w_king') + pic('b_king') };
  document.querySelectorAll('.ss-mode').forEach(b => { b.querySelector('.ss-ico').innerHTML = art[b.dataset.mode]; });
  const times = document.querySelector('.ss-time[data-min="0"]'); if (times) times.textContent = 'No limit';
  [['ssPuzzles', 'puzzle', 'Puzzles'], ['ssLearn', 'learn', 'Learn'], ['ssMemes', 'memes', 'Memes'], ['ssStats', 'stats', 'Stats']].forEach(x => {
    const b = $(x[0]); if (b) b.innerHTML = I[x[1]] + '<span>' + x[2] + '</span>';
  });
  if ($('ssPlay')) $('ssPlay').textContent = 'Play';
  const look = document.querySelector('.ss-look');
  if (look) {
    const boards = { walnut: ['Walnut', '#ecd3a6', '#9b6840'], emerald: ['Emerald', '#e9ddbd', '#5d8560'], ocean: ['Ocean', '#e4dfcd', '#55809c'], rose: ['Rose', '#f4ded0', '#b06a70'], night: ['Night', '#a9abbd', '#4b4f6e'] };
    const sw = document.createElement('div'); sw.className = 'ss-swatches';
    sw.innerHTML = Object.keys(boards).map(k => '<button type="button" class="ss-swatch" data-board="' + k + '"><i style="--a:' + boards[k][1] + ';--b:' + boards[k][2] + '"></i>' + boards[k][0] + '</button>').join('');
    const st = document.createElement('div'); st.className = 'ss-style';
    st.innerHTML = '<button type="button" data-set="3d">Carved pieces</button><button type="button" data-set="classic">Flat pieces</button>';
    look.before(sw); look.after(st); look.style.display = 'none';
    const t = $('ssTheme'), p = $('ssPieces');
    const sync = () => {
      sw.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', document.body.classList.contains('th-' + b.dataset.board)));
      st.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', p.value === b.dataset.set));
    };
    const choose = (sel, v) => { sel.value = v; sel.dispatchEvent(new Event('change')); sync(); };
    sw.addEventListener('click', e => { const b = e.target.closest('button'); if (b) choose(t, b.dataset.board); });
    st.addEventListener('click', e => { const b = e.target.closest('button'); if (b) choose(p, b.dataset.set); });
    new MutationObserver(sync).observe(document.body, { attributes: true, attributeFilter: ['class'] });
    new MutationObserver(sync).observe($('ssPreview'), { childList: true });
    sync();
  }

  // ---- header
  const head = $('ccHeader');
  if (head) {
    $('btnMenu').innerHTML = 'Chess';
    const box = document.createElement('div'); box.className = 'cc-head-btns';
    box.innerHTML = '<button type="button" class="btn" id="hdHome" aria-label="Start screen">' + I.menu + '</button><button type="button" class="btn" id="hdSound" aria-label="Sound"></button>';
    head.appendChild(box);
    $('hdHome').onclick = () => $('btnMenu').click();
    $('hdSound').onclick = () => $('btnMute').click();
  }
  const sound = () => {
    const off = typeof muted !== 'undefined' && muted;
    if ($('hdSound')) $('hdSound').innerHTML = off ? I.off : I.on;
  };
  $('btnMute') && $('btnMute').addEventListener('click', () => setTimeout(sound, 0));
  sound();

  // ---- move strip
  const list = $('moveList');
  if (list) {
    const card = list.parentNode;
    const strip = document.createElement('div'); strip.id = 'moveStrip';
    const nav = card.querySelector('.ml-nav');
    strip.append(nav, list);
    $('boardCol').appendChild(strip);
    $('mlPrev').innerHTML = I.left; $('mlNext').innerHTML = I.right;
    new MutationObserver(() => { list.scrollLeft = list.scrollWidth; document.body.classList.toggle('playing', !!list.querySelector('.ml-mv')); }).observe(list, { childList: true, subtree: true });
    card.style.display = 'none';
  }

  // ---- four buttons in reach, the rest behind More
  const controls = $('controls');
  if (controls) {
    const bar = document.createElement('div'); bar.id = 'actionBar';
    ['btnHint', 'btnUndo', 'btnFlip', 'btnTeach'].forEach(id => bar.appendChild($(id)));
    bar.insertAdjacentHTML('beforeend', '<button type="button" class="btn" id="btnMore" aria-haspopup="dialog">' + I.more + '<span class="btn-label">More</span></button>');
    $('boardCol').appendChild(bar);
    const sheet = document.createElement('div'); sheet.id = 'moreSheet'; sheet.setAttribute('role', 'dialog'); sheet.setAttribute('aria-label', 'More actions');
    sheet.innerHTML = '<div id="moreCard"><h3><span>More</span><button type="button" class="btn panel-exit-btn" aria-label="Close">' + I.close + '</button></h3></div>';
    sheet.firstChild.appendChild(controls);
    document.body.appendChild(sheet);
    $('btnMore').onclick = () => sheet.classList.add('show');
    sheet.addEventListener('click', e => { if (e.target === sheet || e.target.closest('button')) sheet.classList.remove('show'); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') sheet.classList.remove('show'); });
    const tidy = () => controls.querySelectorAll('button').forEach(b => {
      if (b.id === 'btnReset' && !b.querySelector('svg')) b.insertAdjacentHTML('afterbegin', S('<path d="M12 5v14M5 12h14"/>'));
      const l = b.querySelector('.btn-label');
      if (!b.querySelector('svg')) b.insertAdjacentHTML('afterbegin', I.party);
      if (l && b.id === 'btnReset') l.textContent = 'New game';
    });
    tidy(); setTimeout(tidy, 700);
  }
  const reset = $('btnReset');
  if (reset && !reset.querySelector('.btn-label')) reset.innerHTML = '<span class="btn-label">New game</span>';

  // ---- close buttons
  document.querySelectorAll('.panel-exit-btn').forEach(b => { if (b.id) { b.innerHTML = I.close; b.setAttribute('aria-label', 'Close'); } });

  // ---- player pictures
  const faces = () => {
    const mode = $('botSel').value, flipped = typeof flip !== 'undefined' && flip;
    const top = $('ccAvTop'), bot = $('ccAvBot');
    const a = pic({ easy: 'b_pawn', medium: 'b_knight', hard: 'b_queen' }[mode] || 'b_king'), b = pic('w_king');
    if (top && top.innerHTML !== a) top.innerHTML = a;
    if (bot && bot.innerHTML !== b) bot.innerHTML = b;
  };
  faces();
  ['ccAvTop', 'ccAvBot'].forEach(id => new MutationObserver(faces).observe($(id), { childList: true }));

  // ---- promotion and game over show real pieces
  const promo = $('promoOverlay');
  if (promo) new MutationObserver(() => {
    if (!promo.classList.contains('show')) return;
    const c = typeof game !== 'undefined' && game.turn === 1 ? 'b_' : 'w_';
    const names = { 2: 'queen', 3: 'rook', 4: 'bishop', 5: 'knight' };
    promo.querySelectorAll('.promo-btn').forEach(b => { b.querySelector('.promo-glyph').innerHTML = '<img src="' + pieceURL(c + names[b.dataset.piece]) + '" alt="">'; });
  }).observe(promo, { attributes: true, attributeFilter: ['class'] });
  const over = $('overModal');
  if (over) {
    const a = document.createElement('div'); a.className = 'over-art';
    over.insertBefore(a, over.firstChild);
    new MutationObserver(() => {
      if (!over.classList.contains('show')) return;
      const r = $('overResult').className;
      a.innerHTML = /draw/.test(r) ? pic('w_king') + pic('b_king') : /loss/.test(r) ? pic('w_pawn') : pic('w_queen') + pic('w_king');
    }).observe(over, { attributes: true, attributeFilter: ['class'] });
  }

  // the board follows its box, whatever changed it
  if (window.ResizeObserver) {
    let w = 0;
    new ResizeObserver(() => { const n = $('gameWrap').clientWidth; if (n && n !== w) { w = n; resize(); draw(); } }).observe($('gameWrap'));
  }
  (document.fonts && document.fonts.ready || Promise.resolve()).then(() => draw());
})();
