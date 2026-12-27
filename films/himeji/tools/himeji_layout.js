  himeji(u, s, d) { // this film: schematics of lime plaster with seaweed glue (no figures). modes
    // 'cycle' (limestone → burnt lime → slaked lime → back to stone; hi step), 'mix' (a tub and what goes in: n items shown; hi), 'world' (what each land mixed in: Rome ash / China rice / Japan seaweed; hi),
    // 'seaweed' (a branching red seaweed; dry), 'pot' (stage boil | sieve | glue), 'wall' (cross-section: lath, 4 earth coats, 2 plaster coats; build; thick; focus),
    // 'trowel' (a trowel drawing a shining stroke; seam), 'water' (kind brick | earth | glue: where the water goes), 'glue2' (rice glue vs seaweed glue in lime; ph),
    // 'pores' (tiny pores breathing moisture), 'makers' (several makers → 1), 'castle' (a keep turning white: p; age = greying; repaint), 'cut' (one coat on stone with paint on top)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', LIME = '#F6F3EA', STONE = '#9C9A93', EARTH = '#8E6A45', EARTH2 = '#A77E52', BAMBOO = '#C9B07A', SEA = '#9A3F52', SEA2 = '#6E7A3A', WOOD = '#6B4A2E', FIRE = '#E8823A', WATER = '#7FB6D9';
    const t = FR / 30;
    const poly = (pts, col, st, lw = 3) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 7) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; poly([[x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6], [x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h], [x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h]], col); };
    const rect = (X, Y, w, h, col, st, r = 0) => { x.beginPath(); x.roundRect(X, Y, w, h, r); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = 2; x.stroke(); } };
    const dot = (X, Y, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'center', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'center') => txt(tx, X, Y, { s: 28, c: C.dim, al, a, shadow: 8, id });
    const rnd = i => { const v = Math.sin(i * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
    // small icons, centred on X, Y (about 160 px wide)
    const rock = (X, Y, sc = 1, col = STONE) => { x.save(); x.translate(X, Y); x.scale(sc, sc); poly([[-80, 40], [-60, -20], [-20, -50], [30, -45], [75, -5], [80, 40]], col, 'rgba(40,35,30,.6)', 3);
      ln([[-30, -20], [0, 10], [40, 0]], 'rgba(60,55,50,.5)', 3); x.restore(); };
    const lump = (X, Y, sc = 1) => { x.save(); x.translate(X, Y); x.scale(sc, sc); poly([[-70, 40], [-55, -15], [-10, -40], [40, -30], [70, 5], [65, 40]], '#FBFAF4', 'rgba(120,110,90,.6)', 3); x.restore(); };
    const powder = (X, Y, sc = 1) => { x.save(); x.translate(X, Y); x.scale(sc, sc); poly([[-90, 40], [-40, -10], [0, -30], [40, -10], [90, 40]], '#F3F1EA', 'rgba(120,110,90,.4)', 2);
      for (let i = 0; i < 26; i++) dot(-80 + rnd(i) * 160, 30 - rnd(i + 9) * 50 * (1 - Math.abs(rnd(i) - .5) * 1.6), 3, 'rgba(200,195,180,.9)'); x.restore(); };
    const shell = (X, Y, sc = 1) => { x.save(); x.translate(X, Y); x.scale(sc, sc); x.fillStyle = '#E2DCCD'; x.strokeStyle = 'rgba(90,80,60,.7)'; x.lineWidth = 3; x.beginPath(); x.ellipse(0, 0, 70, 46, -.3, 0, Math.PI * 2); x.fill(); x.stroke();
      for (let i = 0; i < 5; i++) { x.beginPath(); x.ellipse(-8, 4, 60 - i * 11, 38 - i * 7, -.3, 0, Math.PI * 2); x.strokeStyle = 'rgba(120,110,90,.35)'; x.stroke(); } x.restore(); };
    const fibers = (X, Y, sc = 1) => { x.save(); x.translate(X, Y); x.scale(sc, sc); x.strokeStyle = '#D8C59A'; x.lineWidth = 2.5; for (let i = 0; i < 18; i++) { const y0 = -40 + i * 5; x.beginPath(); x.moveTo(-80, y0); x.bezierCurveTo(-30, y0 + Math.sin(i) * 25, 30, y0 - Math.cos(i) * 25, 80, y0 + Math.sin(i * 2) * 10); x.stroke(); } x.restore(); };
    // a branching red seaweed (forked like antlers); sway with time unless dry
    const weed = (X, Y, sc = 1, dry = 0, col) => { x.save(); x.translate(X, Y); x.scale(sc, sc); x.lineCap = 'round'; const c = col || (dry ? '#6A4A3A' : SEA);
      if (dry) x.rotate(-Math.PI / 2 + .08);
      const br = (x0, y0, an, len, w, dp) => { if (dp > 3) { x.fillStyle = c; x.beginPath(); x.ellipse(x0, y0, w * .9, w * 1.5, an + Math.PI / 2, 0, Math.PI * 2); x.fill(); return; }
        const sw = dry ? 0 : Math.sin(t * 1.3 + dp + x0 * .02) * .1, a2 = an + sw, x1 = x0 + Math.cos(a2) * len, y1 = y0 + Math.sin(a2) * len;
        x.strokeStyle = c; x.lineWidth = w; x.beginPath(); x.moveTo(x0, y0); x.quadraticCurveTo(x0 + Math.cos(a2 + .3) * len * .5, y0 + Math.sin(a2 + .3) * len * .5, x1, y1); x.stroke();
        br(x1, y1, a2 - .5, len * .72, w * .9, dp + 1); br(x1, y1, a2 + .5, len * .72, w * .9, dp + 1); };
      [-.3, .05, .35].forEach((o, i) => br(i * 16 - 16, 0, -Math.PI / 2 + o, 62, 16, 0)); x.restore(); };
    const tub = (X, Y, w = 360, h = 200, fill = LIME) => { poly([[X - w / 2, Y - h / 2], [X + w / 2, Y - h / 2], [X + w / 2 - 30, Y + h / 2], [X - w / 2 + 30, Y + h / 2]], '#7A5634', 'rgba(30,20,10,.7)', 3);
      for (let i = 1; i < 7; i++) ln([[X - w / 2 + i * w / 7 + (i - 3.5) * -4, Y - h / 2], [X - w / 2 + i * w / 7 + (i - 3.5) * -12, Y + h / 2]], 'rgba(30,20,10,.35)', 2);
      ln([[X - w / 2 + 6, Y - h / 2 + 40], [X + w / 2 - 6, Y - h / 2 + 40]], '#3B2A1A', 8); ln([[X - w / 2 + 22, Y + h / 2 - 30], [X + w / 2 - 22, Y + h / 2 - 30]], '#3B2A1A', 8);
      x.fillStyle = fill; x.beginPath(); x.ellipse(X, Y - h / 2, w / 2 - 6, 26, 0, 0, Math.PI * 2); x.fill(); };
    const trowel = (X, Y, an = 0, sc = 1) => { x.save(); x.translate(X, Y); x.rotate(an); x.scale(sc, sc); poly([[-110, 0], [100, -8], [118, 0], [100, 8]], '#B9C0C8', 'rgba(30,30,40,.7)', 2);
      ln([[0, -6], [0, -40], [60, -40]], '#555', 6); rect(56, -52, 90, 24, WOOD, 'rgba(20,10,0,.6)', 10); x.restore(); };
    const L = s.labels || [];

    if (s.mode === 'cycle') { const N = [['石灰岩', '山の石', rock], ['生石灰', '窯で焼いた白い塊', lump], ['消石灰', '水をかけて粉に', powder], ['石に戻る', '壁の中で、ゆっくり', (X, Y) => { rect(X - 80, Y - 55, 160, 110, LIME, 'rgba(120,110,90,.6)', 6); rock(X, Y + 2, .55, '#DAD6CC'); }]];
      const P = [[420, 430], [960, 430], [1500, 430], [960, 720]], E = [['焼く', 690, 370], ['水', 1230, 370], ['塗る', 1300, 650], ['二酸化炭素を吸う', 540, 650]];
      N.forEach(([nm, sb, f], i) => { const ka = rise(u, .1 + i * .45), on = s.hi === undefined || s.hi === i, [X, Y] = P[i]; alpha(ka * (on ? 1 : .35), () => f(X, Y, 1));
        T2(nm, X, Y + (i === 3 ? 100 : 105), ka, { s: 40, c: on && s.hi !== undefined ? GOLD : C.text, id: 'cn' + i }); S2(sb, X, Y + (i === 3 ? 148 : 152), ka, 'cs' + i); });
      const ka = rise(u, .4); alpha(ka, () => { arrow(530, 430, 820, 430); arrow(1070, 430, 1360, 430); arrow(1500, 560, 1110, 710); arrow(810, 720, 430, 570); });
      E.forEach(([e, X, Y], i) => S2(e, X, Y, rise(u, .5 + i * .45), 'ce' + i));
      if (s.hi === 0 || s.hi === 1) { const fl = Math.sin(t * 9) * 6; alpha(rise(u, .6), () => { for (let i = 0; i < 3; i++) poly([[640 + i * 40, 430], [655 + i * 40, 390 - fl - i * 4], [670 + i * 40, 430]], FIRE); }); }
      L.forEach(lab); return; }

    if (s.mode === 'mix') { const I = [['石灰', '山の石を焼いて', powder], ['貝灰', '牡蠣などの貝殻を焼いて', shell], ['すさ', '麻の繊維', fibers], ['海藻の糊', '煮て作る', (X, Y, sc) => weed(X, Y + 50, sc * .9)]];
      const n = s.n || 4, X0 = 330, kk = rise(u, .1, .6);
      I.slice(0, n).forEach(([nm, sb, f], i) => { const ka = rise(u, .2 + i * .35), on = s.hi === undefined || s.hi === i, Y = 330 + i * 160;
        alpha(ka * (on ? 1 : .35), () => f(X0, Y, .55)); txt(nm, X0 + 90, Y - 4, { s: 38, w: 700, f: F.serif, c: on && s.hi !== undefined ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'mn' + i });
        txt(sb, X0 + 90, Y + 38, { s: 26, c: C.dim, al: 'left', a: ka, shadow: 8, id: 'ms' + i }); });
      alpha(kk, () => { tub(1320, 640, 420, 230, n >= 4 ? '#EFEDE2' : LIME); const sp = t * 1.6; for (let i = 0; i < 8; i++) { const a = sp + i * .8; ln([[1320 + Math.cos(a) * (60 + i * 18), 525 + Math.sin(a) * 9], [1320 + Math.cos(a + .5) * (60 + i * 18), 525 + Math.sin(a + .5) * 9]], 'rgba(150,140,120,.6)', 3); } });
      for (let i = 0; i < n; i++) { const ka = rise(u, .4 + i * .35); alpha(ka, () => arrow(900, 330 + i * 160, 1150, 520 - (n - 1 - i) * 4, 'rgba(232,194,90,.75)', 5)); }
      if (s.cap) T2(s.cap, 1320, 840, rise(u, .9), { s: 38, c: GOLD, id: 'mc' });
      L.forEach(lab); return; }

    if (s.mode === 'world') { const K = [['古代ローマ', '火山の灰', (X, Y) => { poly([[X - 130, Y + 70], [X - 30, Y - 60], [X + 30, Y - 60], [X + 130, Y + 70]], '#6E625A', 'rgba(20,15,10,.6)'); for (let i = 0; i < 9; i++) dot(X - 30 + rnd(i) * 60 + Math.sin(t + i) * 8, Y - 80 - ((t * 20 + i * 14) % 80), 8 + rnd(i + 3) * 6, 'rgba(140,130,125,.55)'); }],
      ['中国', 'もち米の粥', (X, Y) => { for (let i = 0; i < 34; i++) { x.save(); x.translate(X - 110 + rnd(i) * 220, Y - 40 + rnd(i + 7) * 100); x.rotate(rnd(i + 2) * 3); x.fillStyle = '#F7F4EA'; x.strokeStyle = 'rgba(140,130,110,.6)'; x.lineWidth = 1.5; x.beginPath(); x.ellipse(0, 0, 13, 7, 0, 0, Math.PI * 2); x.fill(); x.stroke(); x.restore(); } }],
      ['日本', '海藻', (X, Y) => weed(X, Y + 80, 1.1)]];
      K.forEach(([nm, sb, f], i) => { const X = 420 + i * 540, ka = rise(u, .1 + i * .45), on = s.hi === undefined || s.hi === i;
        alpha(ka * (on ? 1 : .3), () => { rect(X - 210, 330, 420, 330, 'rgba(255,255,255,.05)', 'rgba(232,194,90,' + (on ? .6 : .2) + ')', 16); f(X, 500); });
        T2(sb, X, 730, ka, { s: 46, c: on ? GOLD : C.text, id: 'wn' + i }); S2(nm, X, 790, ka, 'ws' + i); });
      if (!L.length) S2('石灰に混ぜたもの', 960, 290, rise(u, .2), 'wt');
      L.forEach(lab); return; }

    if (s.mode === 'seaweed') { const kk = rise(u, .1, .6), dry = s.dry;
      alpha(kk, () => { if (!dry) { const g = x.createLinearGradient(0, 300, 0, 900); g.addColorStop(0, 'rgba(60,110,140,.0)'); g.addColorStop(1, 'rgba(60,110,140,.28)'); x.fillStyle = g; x.fillRect(260, 300, 1400, 600);
          poly([[260, 900], [420, 790], [640, 830], [900, 760], [1180, 820], [1420, 770], [1660, 830], [1660, 900]], '#4E4A46', 'rgba(20,20,20,.5)'); }
        else rect(560, 690, 800, 40, '#B9A27A', 'rgba(60,40,20,.5)', 6);
        (dry ? [[760, 660, 1.5], [1060, 650, 1.8], [1360, 665, 1.5]] : [[700, 800, 1.5], [960, 790, 2], [1220, 805, 1.6]]).forEach(([X, Y, sc], i) => weed(X, Y, dry ? sc * .8 : sc, dry, i === 1 ? undefined : (dry ? '#5E4234' : '#8A3448'))); });
      if (!dry) { const ka = rise(u, .7); alpha(ka, () => { ln([[1060, 420], [1200, 330]], GOLD, 3); }); T2('鹿の角に似た枝分かれ', 1230, 320, ka, { s: 34, c: GOLD, al: 'left', id: 'sw' }); }
      T2(s.cap || (dry ? '2年以上乾かす' : 'ツノマタ'), 960, 880, rise(u, .4), { s: 44, c: GOLD, id: 'sc' });
      L.forEach(lab); return; }

    if (s.mode === 'pot') { const kk = rise(u, .1, .6), st = s.stage || 'boil', X = 960, Y = 530;
      alpha(kk, () => { // fire, then the cauldron
        if (st !== 'glue') { for (let i = 0; i < 7; i++) { const h = 50 + Math.sin(t * 8 + i * 1.7) * 14 + (s.low ? -20 : 0); poly([[X - 150 + i * 50, Y + 210], [X - 125 + i * 50, Y + 210 - h], [X - 100 + i * 50, Y + 210]], i % 2 ? FIRE : '#F2B14A'); }
          rect(X - 260, Y + 210, 520, 30, '#3A2E26'); }
        x.fillStyle = '#2E2B29'; x.strokeStyle = 'rgba(0,0,0,.7)'; x.lineWidth = 3; x.beginPath(); x.moveTo(X - 260, Y - 110); x.bezierCurveTo(X - 260, Y + 230, X + 260, Y + 230, X + 260, Y - 110); x.closePath(); x.fill(); x.stroke();
        const liq = st === 'boil' ? '#6E4A40' : '#8C7A5C'; x.fillStyle = liq; x.beginPath(); x.ellipse(X, Y - 110, 250, 40, 0, 0, Math.PI * 2); x.fill();
        if (st === 'boil') { for (let i = 0; i < 4; i++) { x.save(); x.beginPath(); x.ellipse(X, Y - 110, 245, 36, 0, 0, Math.PI * 2); x.clip(); weed(X - 150 + i * 100, Y - 70, .45, 1, '#5A3A32'); x.restore(); }
          for (let i = 0; i < 10; i++) { const q = (t * .7 + rnd(i)) % 1; dot(X - 200 + rnd(i + 4) * 400, Y - 110 + (rnd(i + 2) - .5) * 40, 4 + q * 7, 'rgba(255,240,220,' + (1 - q) * .5 + ')'); }
          for (let i = 0; i < 4; i++) { const q = (t * .3 + i / 4) % 1; x.strokeStyle = 'rgba(255,255,255,' + (1 - q) * .25 + ')'; x.lineWidth = 10; x.beginPath(); x.moveTo(X - 120 + i * 80, Y - 160 - q * 160); x.quadraticCurveTo(X - 90 + i * 80, Y - 200 - q * 160, X - 120 + i * 80, Y - 240 - q * 160); x.stroke(); } }
        if (st === 'sieve') { rect(X - 210, Y - 330, 420, 40, '#B89A6A', 'rgba(40,30,10,.7)', 8); x.save(); x.strokeStyle = 'rgba(40,30,10,.5)'; x.lineWidth = 1; for (let q = -200; q < 200; q += 10) { x.beginPath(); x.moveTo(X + q, Y - 330); x.lineTo(X + q, Y - 290); x.stroke(); } x.restore();
          for (let i = 0; i < 8; i++) { const q = (t * .9 + i / 8) % 1; dot(X - 160 + i * 45, lerp(Y - 285, Y - 130, q), 6, 'rgba(210,200,170,.85)'); }
          for (let i = 0; i < 6; i++) dot(X - 150 + rnd(i) * 300, Y - 340 + rnd(i + 5) * 20, 7, '#4A3A30'); }
        if (st === 'glue') { const q = (Math.sin(t * 1.4) + 1) / 2, sy = Y - 260 - q * 90; ln([[X - 40, sy], [X - 40, sy - 160]], WOOD, 16);
          x.strokeStyle = 'rgba(225,212,170,.9)'; x.lineWidth = 10; x.beginPath(); x.moveTo(X - 40, sy); x.bezierCurveTo(X - 30, sy + 50, X - 50, Y - 160, X - 40, Y - 120); x.stroke(); dot(X - 40, sy, 14, 'rgba(225,212,170,.95)'); } });
      const NM = { boil: ['弱火でゆっくり煮溶かす', '焦がせば白い壁が濁る'], sieve: ['ふるいでこし、滓を取る', 'とろりとした汁が糊になる'], glue: ['糸を引く海藻の糊', ''] }[st];
      T2(s.cap || NM[0], X, 860, rise(u, .4), { s: 42, c: GOLD, id: 'pc' }); if (s.sub ?? NM[1]) S2(s.sub ?? NM[1], X, 912, rise(u, .6), 'ps');
      L.forEach(lab); return; }

    if (s.mode === 'wall') { const b = s.build ? eio(seg(u, .2, 3.2)) : 1, X0 = 590, Y0 = 250, H = 470; // left to right: lath (core), 4 earth coats, 2 plaster coats
      const C6 = [['竹小舞', 170, BAMBOO], ['土 1', 110, '#7E5C3B'], ['土 2', 110, EARTH], ['土 3', 110, '#9B7349'], ['土 4', 110, EARTH2], ['漆喰 1', 56, '#E9E5DA'], ['漆喰 2', 56, LIME]];
      let Xc = X0; const nShow = Math.ceil(b * C6.length - 1e-6);
      C6.forEach(([nm, w, col], i) => { const ka = Math.min(1, Math.max(0, b * C6.length - i)), hi = s.focus === 'shikkui' ? i >= 5 : s.focus === 'earth' ? i >= 1 && i <= 4 : false, dim = s.focus && !hi ? .45 : 1;
        alpha(ka * dim, () => { rect(Xc, Y0, w, H, col, 'rgba(30,20,10,.5)'); if (i === 0) { x.save(); x.strokeStyle = '#7A6238'; x.lineWidth = 6; for (let q = 0; q < 9; q++) ln([[Xc + 10, Y0 + 30 + q * 52], [Xc + w - 10, Y0 + 30 + q * 52]], '#8C7444', 8); [Xc + 45, Xc + 125].forEach(v => ln([[v, Y0 + 10], [v, Y0 + H - 10]], '#6E5A30', 10)); x.restore(); }
          if (i >= 1 && i <= 4) for (let q = 0; q < 30; q++) dot(Xc + 8 + rnd(q + i * 40) * (w - 16), Y0 + 10 + rnd(q + i * 40 + 3) * (H - 20), 2.5, 'rgba(40,25,10,.35)'); });
        txt(nm, Xc + w / 2, Y0 + H + 44 + (i % 2) * 34, { s: 24, c: hi ? GOLD : C.text, al: 'center', a: ka * dim, shadow: 8, id: 'wn' + i }); Xc += w + 2; });
      T2('外', Xc + 70, Y0 + H / 2, rise(u, .3), { s: 34, id: 'wo' }); T2('内', X0 - 70, Y0 + H / 2, rise(u, .3), { s: 34, id: 'wi' });
      if (s.thick) { const kt = rise(u, s.build ? 2.8 : .6); alpha(kt, () => { ln([[X0, Y0 - 50], [Xc - 2, Y0 - 50]], GOLD, 3); ln([[X0, Y0 - 64], [X0, Y0 - 36]], GOLD, 3); ln([[Xc - 2, Y0 - 64], [Xc - 2, Y0 - 36]], GOLD, 3); });
        T2(s.thick, (X0 + Xc) / 2, Y0 - 80, kt, { s: 36, c: GOLD, id: 'wt' }); }
      if (s.focus === 'shikkui' && s.nums) { const kf = rise(u, .7); T2('外側 約3センチ', Xc + 280, Y0 + 120, kf, { s: 34, c: GOLD, id: 'wf1' }); T2('内側 2〜3ミリ', X0 - 290, Y0 + 120, kf, { s: 34, c: GOLD, id: 'wf2' });
        S2('（実際の内側は図よりずっと薄い）', X0 - 290, Y0 + 170, kf, 'wf3'); }
      if (s.cap) T2(s.cap, 960, 880, rise(u, .6), { s: 38, c: GOLD, id: 'wc' });
      L.forEach(lab); return; }

    if (s.mode === 'trowel') { const kk = rise(u, .1, .6), X0 = 300, X1 = 1620, Y = 560, per = 5, q = ((t + (s.off || 0)) % per) / per, p = Math.min(1, q * 1.25), Xt = lerp(X0 + 120, X1 - 120, ss(p));
      alpha(kk, () => { rect(X0, 300, X1 - X0, 520, '#E6E1D3', 'rgba(60,50,30,.4)');
        for (let i = 0; i < 40; i++) dot(X0 + rnd(i) * (X1 - X0), 300 + rnd(i + 2) * 520, 18 + rnd(i + 5) * 22, 'rgba(160,150,130,.08)');
        const g = x.createLinearGradient(0, Y - 60, 0, Y + 60); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.75)'); g.addColorStop(1, 'rgba(255,255,255,0)');
        x.fillStyle = g; x.fillRect(X0 + 10, Y - 60, Xt - X0 - 10, 120);
        if (s.seam) { x.fillStyle = 'rgba(150,140,115,.35)'; x.fillRect(X0 + (X1 - X0) * .55, 300, 6, 520); }
        trowel(Xt, Y + 10, 0, 1.2); });
      T2(s.cap || 'ひと息に引く', 960, 875, rise(u, .5), { s: 40, c: GOLD, id: 'tc' }); if (s.sub) S2(s.sub, 960, 925, rise(u, .7), 'ts');
      L.forEach(lab); return; }

    if (s.mode === 'water') { const kk = rise(u, .1, .6), kind = s.kind || 'earth', X0 = 560, Y0 = 300, H = 520; // a wall section: core on the left, thin lime on the right
      alpha(kk, () => { if (kind === 'brick') { for (let r = 0; r < 10; r++) for (let c = 0; c < 4; c++) rect(X0 + c * 100 + (r % 2) * 50 - 50, Y0 + r * 52, 96, 48, '#A35A3E', 'rgba(40,20,10,.5)', 3); x.fillStyle = 'rgba(0,0,0,0)'; }
        else rect(X0 - 50, Y0, 400, H, EARTH, 'rgba(30,20,10,.5)');
        rect(X0 + 350, Y0, 40, H, LIME, 'rgba(90,80,60,.5)'); });
      const n = 14;
      for (let i = 0; i < n; i++) { const q = (t * .45 + i / n) % 1, Y = Y0 + 20 + rnd(i) * (H - 40);
        if (kind === 'brick') { const X = lerp(1100, X0 + 360, q); alpha(kk * (q < .9 ? 1 : (1 - q) * 10), () => dot(X, Y, 8, WATER)); }
        else if (kind === 'earth') { const X = lerp(X0 + 375, X0 - 20, q); alpha(kk * (1 - q), () => dot(X, Y, 8, WATER)); }
        else { const X = X0 + 360 + Math.sin(t * 2 + i) * 12; alpha(kk, () => dot(X + 10, Y, 7, WATER)); } }
      if (kind === 'glue') alpha(kk, () => { x.save(); x.strokeStyle = 'rgba(154,63,82,.6)'; x.lineWidth = 2; for (let i = 0; i < 14; i++) { const Y = Y0 + 20 + i * 36; x.beginPath(); x.moveTo(X0 + 352, Y); x.bezierCurveTo(X0 + 370, Y + 10, X0 + 360, Y + 20, X0 + 388, Y + 30); x.stroke(); } x.restore(); });
      if (kind === 'brick') { const ka = rise(u, .4); alpha(ka, () => arrow(1180, 300, 1080, 360, WATER, 6)); }
      if (kind === 'earth') { const kc = rise(u, 1.2); alpha(kc, () => { x.strokeStyle = 'rgba(60,50,40,.8)'; x.lineWidth = 3; [[0, 120], [0, 330], [0, 470]].forEach(([, Y]) => { x.beginPath(); x.moveTo(X0 + 390, Y0 + Y); x.lineTo(X0 + 372, Y0 + Y + 20); x.lineTo(X0 + 384, Y0 + Y + 40); x.lineTo(X0 + 362, Y0 + Y + 64); x.stroke(); }); }); }
      const NM = { brick: ['石や煉瓦の壁', '塗る前にたっぷり水を打つ'], earth: ['乾いた土の壁', '薄い漆喰の水を吸い取ってしまう'], glue: ['海藻の糊', '水を抱え込んで離さない'] }[kind];
      T2(s.cap || NM[0], 1380, 480, rise(u, .3), { s: 44, c: GOLD, id: 'wn' }); S2(s.sub || NM[1], 1380, 540, rise(u, .5), 'ws');
      S2(kind === 'brick' ? '下地' : '土', X0 + 150, Y0 + H + 50, kk, 'wl1'); S2('漆喰', X0 + 370, Y0 + H + 50, kk, 'wl2');
      L.forEach(lab); return; }

    if (s.mode === 'glue2') { const ka = rise(u, .1), kb = rise(u, .5), on = s.hi;
      if (s.ph) { const kp = rise(u, .1); alpha(kp, () => { for (let i = 0; i < 14; i++) rect(360 + i * 86, 400, 84, 60, `hsl(${lerp(0, 260, i / 13)},55%,55%)`); dot(360 + 12.5 * 86, 380, 14, GOLD); });
        txt('酸性', 360, 510, { s: 28, c: C.dim, al: 'left', a: kp, id: 'p1' }); txt('アルカリ性', 1564, 510, { s: 28, c: C.dim, al: 'right', a: kp, id: 'p2' });
        T2('石灰を水で練ると、強いアルカリ性', 960, 620, rise(u, .5), { s: 42, c: GOLD, id: 'p3' }); S2('素手で触れ続ければ、肌が荒れるほど', 960, 680, rise(u, .7), 'p4'); L.forEach(lab); return; }
      [[0, 560, '米の糊 ＋ 石灰', '粘りを失い、さらさらに', ka], [1, 1360, '海藻の糊 ＋ 石灰', '粘りを保ち、寒さでも固まらない', kb]].forEach(([i, X, nm, sb, k]) => { const lit = on === undefined || on === i;
        alpha(k * (lit ? 1 : .35), () => { trowel(X + 30, 470, 0, 1.3);
          if (i === 0) { for (let q = 0; q < 6; q++) { const p = (t * .8 + q / 6) % 1; dot(X - 60 + q * 24, 480 + p * 260, 8, 'rgba(240,236,225,.85)'); } x.fillStyle = 'rgba(240,236,225,.8)'; x.beginPath(); x.ellipse(X, 760, 150, 18, 0, 0, Math.PI * 2); x.fill(); }
          else { const w = Math.sin(t * 3) * 6; x.fillStyle = 'rgba(244,240,228,.95)'; x.beginPath(); x.moveTo(X - 100, 470); x.bezierCurveTo(X - 80, 420 + w, X + 60, 410 - w, X + 110, 470); x.closePath(); x.fill(); } });
        T2(nm, X, 840, k, { s: 40, c: lit && on !== undefined ? GOLD : C.text, id: 'gn' + i }); S2(sb, X, 895, k, 'gs' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'pores') { const kk = rise(u, .1, .6), Y = 640;
      alpha(kk, () => { rect(300, Y, 1320, 220, LIME, 'rgba(90,80,60,.5)'); for (let i = 0; i < 90; i++) { const X = 320 + rnd(i) * 1280, yy = Y + 10 + rnd(i + 3) * 200; x.fillStyle = 'rgba(150,140,120,.6)'; x.beginPath(); x.ellipse(X, yy, 5 + rnd(i + 7) * 5, 3 + rnd(i + 8) * 3, 0, 0, Math.PI * 2); x.fill(); }
        for (let i = 0; i < 18; i++) { const q = (t * .35 + i / 18) % 1, dir = i % 2 ? 1 : -1, X = 340 + rnd(i + 20) * 1240, yy = dir > 0 ? lerp(380, Y + 40, q) : lerp(Y + 40, 380, q); alpha(Math.sin(q * Math.PI), () => dot(X, yy, 7, WATER)); } });
      T2(s.cap || '目に見えない細かな穴', 960, 300, rise(u, .4), { s: 42, c: GOLD, id: 'pc' }); S2(s.sub || '湿気が多いと吸い、乾くと吐き出す', 960, 360, rise(u, .6), 'ps');
      L.forEach(lab); return; }

    if (s.mode === 'makers') { const n = s.from || 5, kk = rise(u, .1, .6), kp = rise(u, .6, 1.2);
      for (let i = 0; i < n; i++) { const X = 960 + (i - (n - 1) / 2) * 200, keep = i === Math.floor(n / 2); alpha(kk * (keep ? 1 : lerp(1, .15, kp)), () => { poly([[X - 60, 560], [X - 60, 470], [X - 20, 440], [X - 20, 470], [X + 20, 440], [X + 20, 470], [X + 60, 440], [X + 60, 560]], keep ? GOLD : 'rgba(255,255,255,.65)'); rect(X + 30, 380, 18, 70, keep ? GOLD : 'rgba(255,255,255,.65)'); }); }
      T2(s.cap || 'かつては全国に数社', 960, 700, kk, { s: 40, id: 'mc' }); T2(s.cap2 || '残るのは1社だけ', 960, 770, kp, { s: 46, c: GOLD, id: 'mc2' });
      L.forEach(lab); return; }

    if (s.mode === 'castle') { const kk = rise(u, .1, .6), p = s.p !== undefined ? s.p : s.whiten ? eio(seg(u, .4, 2.6)) : 1, age = s.repaint ? 1 : s.age ? eio(seg(u, .4, 2.8)) : 0, rp = s.repaint ? eio(seg(u, .4, 2.6)) : 0, X = 960, Y = 760;
      const wall = () => { const g = Math.round(lerp(lerp(90, 246, p), 175, age * (1 - rp))); return `rgb(${g},${Math.round(g * .98)},${Math.round(g * .93)})`; };
      alpha(kk, () => { const col = p < .02 ? '#5A4636' : wall(); poly([[X - 420, Y + 40], [X + 420, Y + 40], [X + 360, Y - 90], [X - 360, Y - 90]], '#7E7A72', 'rgba(30,30,30,.5)'); // stone base
        const tiers = [[640, 100], [520, 92], [400, 84], [280, 76], [180, 68]]; let yy = Y - 90;
        tiers.forEach(([w, h], i) => { rect(X - w / 2, yy - h, w, h, col, 'rgba(40,35,30,.6)'); for (let q = 1; q < 5; q++) rect(X - w / 2 + q * w / 5 - 12, yy - h + h * .35, 24, h * .3, 'rgba(40,35,30,.65)');
          poly([[X - w / 2 - 50, yy - h + 6], [X + w / 2 + 50, yy - h + 6], [X + w / 2 - 20, yy - h - 34], [X - w / 2 + 20, yy - h - 28]], '#4A4E56', 'rgba(20,20,25,.6)'); yy -= h + 28; });
        poly([[X - 90, yy + 6], [X, yy - 50], [X + 90, yy + 6]], '#4A4E56', 'rgba(20,20,25,.6)'); });
      if (s.cap) T2(s.cap, 960, 880, rise(u, .6), { s: 40, c: GOLD, id: 'cc' });
      L.forEach(lab); return; }

    if (s.mode === 'cut') { const kk = rise(u, .1, .6), X0 = 460, X1 = 1460;
      alpha(kk, () => { rect(X0, 560, X1 - X0, 240, '#8E8A82', 'rgba(30,30,30,.5)'); for (let i = 0; i < 20; i++) dot(X0 + rnd(i) * (X1 - X0), 580 + rnd(i + 1) * 200, 10 + rnd(i + 2) * 16, 'rgba(60,58,54,.25)');
        rect(X0, 500, X1 - X0, 60, LIME, 'rgba(90,80,60,.5)'); [['#C8504A', 600], ['#3E7E6A', 820], ['#C8A040', 1040], ['#4A5E9A', 1240]].forEach(([c, X]) => rect(X, 494, 120, 10, c)); });
      T2('漆喰（一度に塗られた1層）', 960, 440, rise(u, .4), { s: 38, c: GOLD, id: 'ct' }); S2('石の壁', 960, 860, kk, 'cs'); S2('絵の具', 1300, 470, rise(u, .6), 'cp');
      if (s.cap) T2(s.cap, 960, 340, rise(u, .7), { s: 36, id: 'cc' });
      L.forEach(lab); return; }
    L.forEach(lab);
  },
