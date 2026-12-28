  binchotan(u, s, d) { // this film: schematics of white charcoal (no figures). modes
    // 'burn' (open fire → ash vs closed → charcoal; hi), 'kiln' (cross-section; stage load|dry|seal|nerashi|out|kuro; gauge), 'two' (kuro vs shiro side by side; hi),
    // 'ring' (two sticks struck: dull vs ringing, with decaying waves; hi), 'koto' (charcoal xylophone), 'hard' (hardness scale lead 1 … steel 20; binchotan 15+),
    // 'grill' (gas steam vs charcoal infrared; hi), 'straight' (crooked trunk notched and wedged straight; fix), 'temp' (a 0–1200 °C bar with bands; hi, marks),
    // 'yield' (4 t of wood → about 12 % charcoal, the rest rises as water and smoke), 'cells' (bundle of tubes shrinking, shape kept; anim/p), 'carbon' (atoms tidying up; a lamp lights; lit, tag),
    // 'pores' (a magnified section full of holes; court), 'coppice' (a stump: cut only the thick stems | cut all; kind), 'four' (wood, fire, earth, people → one ringing stick; hi), 'hibachi' (item kettle|mochi|warm)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', WOOD = '#8B5E3C', BARK = '#5E3E26', CHAR = '#24211F', SHIRO = '#66625D', EARTH = '#8A5A3A', FIRE = '#E8823A', WATER = '#7FB6D9', ASH = '#BDB8AE', BLUE = '#5A8FE0';
    const t = FR / 30, L = s.labels || [];
    const poly = (pts, col, st, lw = 3) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 7) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; poly([[x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6], [x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h], [x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h]], col); };
    const rect = (X, Y, w, h, col, st, r = 0) => { x.beginPath(); x.roundRect(X, Y, w, h, r); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = 2; x.stroke(); } };
    const dot = (X, Y, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'center', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'center') => txt(tx, X, Y, { s: 28, c: C.dim, al, a, shadow: 8, id });
    const rnd = i => { const v = Math.sin(i * 127.1 + 311.7) * 43758.5453; return v - Math.floor(v); };
    const mix = (a, b, q) => { const h = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16)), A = h(a), B = h(b); return `rgb(${A.map((v, i) => Math.round(lerp(v, B[i], Math.max(0, Math.min(1, q))))).join(',')})`; };
    const ember = g => g < .6 ? mix(CHAR, '#E0441C', g / .6) : mix('#E0441C', '#FFD98A', (g - .6) / .4);
    const flame = (X, Y, w, h, k = 0) => { const f = Math.sin(t * 9 + k) * h * .18, f2 = Math.sin(t * 7 + k * 2) * w * .12; poly([[X - w / 2, Y], [X - w * .25 + f2, Y - h * .55], [X + f2 * .5, Y - h - f], [X + w * .25 + f2, Y - h * .5], [X + w / 2, Y]], '#F2B14A');
      poly([[X - w * .3, Y], [X - w * .1 + f2 * .5, Y - h * .45], [X + f2 * .3, Y - h * .7 - f * .6], [X + w * .15, Y - h * .35], [X + w * .3, Y]], FIRE); };
    const smoke = (X, Y, col, n = 8, sp = 1, rise_ = 260, w = 1) => { for (let i = 0; i < n; i++) { const q = (t * .25 * sp + i / n) % 1; x.fillStyle = col.replace('A', ((1 - q) * .55).toFixed(3)); x.beginPath(); x.arc(X + Math.sin(q * 5 + i) * 30 * q * w + q * 40 * w, Y - q * rise_, (14 + q * 46) * w, 0, Math.PI * 2); x.fill(); } };
    const stick = (X, Y, len, an, kind = 'shiro', g = 0, th = 34) => { x.save(); x.translate(X, Y); x.rotate(an); const base = kind === 'kuro' ? CHAR : SHIRO;
      rect(-len / 2, -th / 2, len, th, g > 0 ? ember(g) : base, 'rgba(0,0,0,.55)', th / 2.4);
      if (kind === 'shiro' && g < .3) { ln([[-len / 2 + 14, -th / 2 + 7], [len / 2 - 14, -th / 2 + 7]], 'rgba(235,235,240,.55)', 3); for (let i = 0; i < 10; i++) dot(-len / 2 + 10 + rnd(i + len) * (len - 20), -th / 2 + 4 + rnd(i + 3) * (th - 8), 2.2, 'rgba(220,216,206,.6)'); }
      if (kind === 'kuro' && g < .3) for (let i = 0; i < 4; i++) ln([[-len / 2 + 30 + i * len / 4.5, -th / 2 + 4], [-len / 2 + 36 + i * len / 4.5, th / 2 - 4]], 'rgba(90,85,80,.6)', 2);
      if (g > .2) { x.globalAlpha = Math.min(1, g) * .5 * (.8 + .2 * Math.sin(t * 6 + X)); x.shadowColor = '#FF8A3A'; x.shadowBlur = 30; rect(-len / 2, -th / 2, len, th, 'rgba(255,160,80,.35)', null, th / 2.4); }
      x.restore(); };
    const log = (X, Y, len, an, th = 44, col = WOOD) => { x.save(); x.translate(X, Y); x.rotate(an); rect(-len / 2, -th / 2, len, th, col, 'rgba(30,15,5,.6)', 10);
      for (let i = 0; i < 5; i++) ln([[-len / 2 + 10 + i * len / 5, -th / 2 + 6], [-len / 2 + 40 + i * len / 5, -th / 2 + 6]], 'rgba(40,20,5,.45)', 3); x.fillStyle = '#C9A37A'; x.beginPath(); x.ellipse(len / 2, 0, 9, th / 2, 0, 0, Math.PI * 2); x.fill(); x.restore(); };
    // the kiln, cross-section: floor at Y; mouth on the left, chimney on the right. o: open (mouth 0..1), logs (0..9 shown), char (0..1 wood → charcoal), glow (0..1), fire, smoke colour, cap (chimney closed), rake (0..1), pile
    const kiln = (X, Y, sc, o) => { x.save(); x.translate(X, Y); x.scale(sc, sc);
      rect(-560, 0, 1120, 26, '#5A4636'); // ground
      x.fillStyle = EARTH; x.beginPath(); x.ellipse(0, 0, 410, 330, 0, Math.PI, 0); x.closePath(); x.fill(); // outer dome
      const gi = o.glow || 0; x.fillStyle = gi > 0 ? mix('#2A1C16', '#B8501E', gi * .9) : (o.hot ? '#3A2218' : '#241914'); x.beginPath(); x.ellipse(0, 0, 360, 285, 0, Math.PI, 0); x.closePath(); x.fill();
      for (let i = 0; i < 16; i++) { const a = Math.PI + (i + .5) / 16 * Math.PI; ln([[Math.cos(a) * 362, Math.sin(a) * 287], [Math.cos(a) * 408, Math.sin(a) * 328]], 'rgba(60,30,15,.35)', 2); }
      const n = o.logs ?? 9; for (let i = 0; i < 9; i++) { if (i >= n) break; const dx = -290 + i * 68, h = 285 * Math.sqrt(Math.max(0, 1 - (dx / 360) ** 2)) - 28, slide = o.slide && i === Math.floor(n - 1e-6) ? o.slide : 0;
        x.save(); x.translate(dx - slide * 200, 0); const c = (o.char || 0); rect(-24, -h, 48, h, gi > .05 ? ember(gi * (.8 + .2 * rnd(i))) : mix(WOOD, CHAR, c), 'rgba(0,0,0,.5)', 8);
        if (c < .5 && !gi) for (let q = 0; q < 4; q++) ln([[-14, -h + 20 + q * h / 4], [-14, -h + 40 + q * h / 4]], 'rgba(40,20,5,.35)', 3); x.restore(); }
      if (gi > .3) { x.save(); x.globalAlpha = (gi - .3) * .6; x.shadowColor = '#FF9A40'; x.shadowBlur = 60; x.fillStyle = 'rgba(255,170,90,.25)'; x.beginPath(); x.ellipse(0, 0, 340, 260, 0, Math.PI, 0); x.fill(); x.restore(); }
      // mouth (left wall): stones fill it from the bottom; open = how much is cleared from the top
      const op = o.open ?? 1; x.fillStyle = o.hot || gi ? mix('#3A2218', '#C85A20', gi) : '#241914'; x.fillRect(-412, -150, 56, 150);
      const shut = 1 - op; for (let r = 0; r < 5; r++) { if ((r + 1) / 5 > shut + 1e-6 && shut < 1) continue; for (let c = 0; c < 2; c++) rect(-412 + c * 28, -30 - r * 30, 27, 29, '#8E8478', 'rgba(30,25,20,.6)', 4); }
      if (o.air) for (let i = 0; i < 3; i++) { const q = (t * .8 + i / 3) % 1; alpha(Math.sin(q * Math.PI), () => arrow(-560 + q * 120, -100 + i * 30, -470 + q * 120, -100 + i * 30, 'rgba(200,230,255,.9)', 5)); }
      if (o.fire) for (let i = 0; i < 4; i++) flame(-470 + i * 26, 0, 46, 90 + rnd(i) * 30, i);
      // chimney
      rect(400, -430, 48, 430, '#7A4E32', 'rgba(30,15,5,.6)'); rect(352, -40, 60, 40, '#3A2218');
      if (o.cap) rect(388, -448, 72, 22, '#8E8478', 'rgba(30,25,20,.6)', 4);
      else if (o.smoke) smoke(424, -440, o.smoke, 9, 1, 300, 1.1);
      // raking out: glowing sticks travel out of the mouth onto the ground, then the powder covers them
      if (o.rake !== undefined) { const r = o.rake; ln([[-660 + r * 0, -60], [-300, -60]], '#6B6B70', 8); rect(-310, -80, 14, 40, '#6B6B70');
        for (let i = 0; i < 6; i++) { const q = Math.min(1, Math.max(0, r * 6 - i)); if (q <= 0) break; const px = lerp(-380, -720 + i * 22, q), py = lerp(-30, 6 - (i % 3) * 22, q);
          stick(px, py, 150, .1 * (i % 2 ? 1 : -1), 'shiro', 1 - (o.pile || 0) * .9, 26); }
        if (o.pile) { x.fillStyle = `rgba(200,195,185,${o.pile})`; x.beginPath(); x.ellipse(-650, 0, 150, 70 * o.pile, 0, Math.PI, 0); x.fill(); } }
      x.restore(); };
    const gauge = (X, Y, v, a, lo = 0, hi = 1200) => { alpha(a, () => { rect(X - 22, Y - 360, 44, 380, 'rgba(255,255,255,.08)', 'rgba(232,194,90,.6)', 22); const f = (v - lo) / (hi - lo);
        rect(X - 14, Y + 12 - 360 * f, 28, 360 * f, mix('#E0441C', '#FFD98A', f), null, 14); dot(X, Y + 20, 30, mix('#E0441C', '#FFD98A', f));
        [0, 400, 800, 1200].forEach(q => { const yy = Y + 12 - 360 * (q - lo) / (hi - lo); ln([[X + 26, yy], [X + 44, yy]], 'rgba(255,255,255,.6)', 2); txt(q + '℃', X + 54, yy + 9, { s: 24, c: C.dim, al: 'left', a, id: 'gq' + q }); }); });
      T2(Math.round(v / 50) * 50 + '度', X, Y + 100, a, { s: 40, c: GOLD, id: 'gv' }); };

    if (s.mode === 'burn') { const ka = rise(u, .1), kb = rise(u, .5), p = eio(seg(u, .5, 3.2)), on = s.hi;
      [[0, 520, ka], [1, 1400, kb]].forEach(([i, X, k]) => { const lit = on === undefined || on === i; alpha(k * (lit ? 1 : .35), () => {
        rect(X - 300, 320, 600, 440, 'rgba(255,255,255,.04)', 'rgba(232,194,90,' + (lit ? .55 : .2) + ')', 16);
        if (i === 0) { const lg = 1 - p; if (lg > .02) { x.save(); x.globalAlpha *= lg; log(X - 40, 680, 300, -.06); log(X + 30, 650, 260, .1); x.restore(); }
            for (let q = 0; q < 6; q++) flame(X - 130 + q * 52, 690, 60, (150 + rnd(q) * 60) * (1 - p * .8), q);
            x.fillStyle = ASH; x.beginPath(); x.ellipse(X, 740, 200 * (.3 + p * .7), 40 * (.3 + p * .7), 0, Math.PI, 0); x.fill(); }
        else { rect(X - 220, 470, 440, 270, '#6E4A32', 'rgba(30,15,5,.7)', 14); rect(X - 196, 494, 392, 222, '#241914', null, 8);
            x.save(); x.beginPath(); x.rect(X - 196, 494, 392, 222); x.clip(); log(X - 20, 650, 300, -.04, 48, mix(WOOD, CHAR, p)); log(X + 20, 590, 280, .05, 44, mix(WOOD, CHAR, p)); x.restore();
            smoke(X, 470, 'rgba(225,225,230,A)', 7, 1, 160, .8); for (let q = 0; q < 6; q++) { const qq = (t * .5 + q / 6) % 1; alpha((1 - qq) * (1 - p * .7), () => dot(X - 60 + q * 24, 470 - qq * 120, 6, WATER)); } } });
        T2(i === 0 ? 'そのまま燃やす' : '空気を断って蒸し焼き', X, 830, k * (lit ? 1 : .4), { s: 40, c: lit && on !== undefined ? GOLD : C.text, id: 'bn' + i });
        S2(i === 0 ? '炎を上げて、灰になる' : '水分と煙が抜け、黒い塊が残る', X, 880, k * (lit ? 1 : .4), 'bs' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'kiln') { const st = s.stage || 'seal', kk = rise(u, .1, .6), X = s.gauge ? 820 : 900, Y = 760, sc = .82; let o = {};
      if (st === 'load') { const p = eio(seg(u, .2, 3.2)) * 9; o = { logs: Math.max(1, Math.ceil(p)), slide: 1 - (p - Math.floor(p) || 1), open: 1, hot: 1 }; }
      if (st === 'dry') o = { open: 1, fire: 1, smoke: 'rgba(235,235,238,A)', hot: 1 };
      if (st === 'seal') { const c = eio(seg(u, .2, 3.4)); o = { open: 0, char: .2 + c * .6, hot: 1, smoke: s.smoke || (c < .4 ? 'rgba(240,240,240,A)' : c < .75 ? 'rgba(215,205,160,A)' : 'rgba(150,175,215,A)') }; }
      if (st === 'nerashi') { const p = s.p ?? eio(seg(u, .3, 3.4)); o = { open: .25 + p * .6, char: 1, glow: .35 + p * .65, air: 1, smoke: 'rgba(200,210,230,A)' }; }
      if (st === 'out') { const r = s.pile ? 1 : seg(u, .3, 4.5); o = { open: 1, char: 1, glow: 1, rake: r, pile: s.pile ? eio(seg(u, .3, 2.6)) : 0 }; }
      if (st === 'kuro') { const p = eio(seg(u, .3, 3)); o = { open: 0, cap: 1, char: 1, glow: .6 * (1 - p) }; }
      alpha(kk, () => kiln(X, Y, sc, o));
      if (s.gauge) { const v = st === 'nerashi' ? lerp(600, 1050, o.glow > .35 ? (o.glow - .35) / .65 : 0) : st === 'seal' ? 500 : st === 'kuro' ? lerp(650, 200, eio(seg(u, .3, 3))) : 1000; gauge(1560, 690, v, rise(u, .3)); }
      const NM = { load: ['熱い窯に、木を立てて並べる', '前の炭を出したばかりの窯'], dry: ['口で雑木を燃やし、乾かす', ''], seal: ['口をふさいで蒸し焼き', '煙の色・匂い・勢いで中を読む'],
        nerashi: ['ねらし　口を少しずつ広げる', '空気を送り込み、1000度以上へ'], out: s.pile ? ['灰と土を混ぜた粉をかぶせて消す', '表面が白っぽくなる'] : ['真っ赤な炭を、外へかき出す', '窯出しは7時間から12時間'], kuro: ['黒炭　口をふさぎ、窯の中で火を消す', ''] }[st];
      T2(s.cap || NM[0], 960, 880, rise(u, .4), { s: 40, c: GOLD, id: 'kc' }); if (s.sub ?? NM[1]) S2(s.sub ?? NM[1], 960, 928, rise(u, .6), 'ks');
      L.forEach(lab); return; }

    if (s.mode === 'two') { const on = s.hi, ka = rise(u, .1), kb = rise(u, .5);
      [[0, 500, ka, { open: 0, cap: 1, char: 1, glow: 0 }, '黒炭', '窯の中で火を消す', '400〜700度ほど'], [1, 1420, kb, { open: 1, char: 1, glow: 1, rake: 1, pile: (Math.sin(t * .8) + 1) / 2 * .0 + .55 }, '白炭', '外へかき出し、粉で消す', '最後は1000度以上']].forEach(([i, X, k, o, nm, sb, tp]) => {
        const lit = on === undefined || on === i; alpha(k * (lit ? 1 : .35), () => kiln(X + 40, 660, .5, o));
        T2(nm, X, 760, k * (lit ? 1 : .4), { s: 46, c: lit && on !== undefined ? GOLD : C.text, id: 'tn' + i }); S2(sb, X, 812, k * (lit ? 1 : .4), 'ts' + i); S2(tp, X, 856, k * (lit ? 1 : .4), 'tt' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'ring') { const on = s.hi, per = 2.4, q = (t % per) / per, hit = q < .08 ? q / .08 : 1, age = q * per;
      const cols = s.only === 'shiro' ? [[1, 960]] : s.only === 'kuro' ? [[0, 960]] : [[0, 520], [1, 1400]];
      cols.forEach(([i, X], j) => { const k = rise(u, .1 + j * .4), lit = on === undefined || on === i, kind = i ? 'shiro' : 'kuro', sw = (1 - hit) * .5;
        alpha(k * (lit ? 1 : .3), () => { stick(X - 40, 420, 300, .35, kind); x.save(); x.translate(X + 80, 330); x.rotate(-sw); stick(-100, 60, 280, -.25, kind); x.restore();
          const n = i ? 7 : 2, life = i ? 2.2 : .45; for (let r = 0; r < n; r++) { const a0 = age - r * .12; if (a0 < 0 || a0 > life) continue; const rr = 30 + a0 * (i ? 160 : 120), al = (1 - a0 / life) * (i ? .8 : .5);
            x.strokeStyle = i ? `rgba(232,194,90,${al})` : `rgba(180,175,170,${al})`; x.lineWidth = i ? 4 : 6; x.beginPath(); x.arc(X + 10, 380, rr, -2.6, -.5); x.stroke(); }
          // waveform: a short dull thud vs a long bright ring
          const W = 560, Y0 = 640; ln([[X - W / 2, Y0], [X + W / 2, Y0]], 'rgba(255,255,255,.15)', 2); x.strokeStyle = i ? GOLD : '#B4AFA8'; x.lineWidth = 3; x.beginPath();
          for (let p = 0; p <= W; p += 2) { const tt = p / W, env = i ? Math.exp(-tt * 2.2) : Math.exp(-tt * 14), yy = Y0 - 80 * env * Math.sin(tt * (i ? 160 : 30)); x[p ? 'lineTo' : 'moveTo'](X - W / 2 + p, yy); } x.stroke(); });
        T2(s.words ? s.words[i] : i ? 'キーン' : 'こつん', X + 230, 345, k * (lit ? (1 - Math.min(1, age / (i ? 2 : .6))) * .7 + .3 : .3), { s: 44, c: i ? GOLD : '#C8C2BA', id: 'rw' + i });
        T2(s.names ? s.names[i] : i ? '白炭（備長炭）' : '黒炭', X, 790, k * (lit ? 1 : .4), { s: 44, c: lit && on !== undefined ? GOLD : C.text, id: 'rn' + i });
        S2(s.subs ? s.subs[i] : i ? '金属のように高く、長く響く' : '素焼きの器のように鈍い', X, 842, k * (lit ? 1 : .4), 'rs' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'koto') { const kk = rise(u, .1, .6), N = 9, X0 = 520, per = .55, cur = Math.floor(t / per) % (N * 2 - 2), idx = cur < N ? cur : 2 * N - 2 - cur, q = (t % per) / per;
      alpha(kk, () => { ln([[X0 - 40, 520], [X0 + 900, 470]], '#6B4A2E', 14); ln([[X0 - 40, 680], [X0 + 900, 600]], '#6B4A2E', 14);
        for (let i = 0; i < N; i++) { const len = 330 - i * 22, X = X0 + i * 104; stick(X, 590 - i * 6, len, Math.PI / 2, 'shiro', 0, 40);
          if (i === idx) { const al = 1 - q; x.strokeStyle = `rgba(232,194,90,${al * .8})`; x.lineWidth = 3; x.beginPath(); x.arc(X, 590 - i * 6 - len / 2, 20 + q * 80, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); } }
        const Xm = X0 + idx * 104, ym = 590 - idx * 6 - (330 - idx * 22) / 2 - 30 - Math.abs(Math.sin(q * Math.PI)) * 50; ln([[Xm + 30, ym - 10], [Xm + 160, ym - 120]], '#B98A55', 6); dot(Xm + 22, ym, 18, '#D8C8A8'); });
      T2(s.cap || '炭琴　音は木琴よりも鉄琴に近い', 960, 860, rise(u, .4), { s: 40, c: GOLD, id: 'oc' });
      L.forEach(lab); return; }

    if (s.mode === 'hard') { const kk = rise(u, .1, .6), X0 = 380, X1 = 1540, Y = 600, px = v => lerp(X0, X1, v / 20), f = eio(seg(u, .6, 2.4)) * 15;
      alpha(kk, () => { rect(X0, Y - 22, X1 - X0, 44, 'rgba(255,255,255,.08)', 'rgba(255,255,255,.35)', 22); rect(X0, Y - 22, px(f) - X0, 44, GOLD, null, 22);
        for (let v = 0; v <= 20; v++) ln([[px(v), Y + 30], [px(v), Y + (v % 5 ? 44 : 56)]], 'rgba(255,255,255,.55)', 2);
        [0, 5, 10, 15, 20].forEach(v => txt(String(v), px(v), Y + 92, { s: 28, c: C.dim, al: 'center', a: kk, id: 'hv' + v }));
        if (f >= 14.9) ln([[px(15), Y], [px(19), Y]], 'rgba(232,194,90,.9)', 6, [10, 10]); });
      [[1, '鉛', 'やわらかい金属'], [20, '鋼', 'はがね']].forEach(([v, nm, sb], i) => { const k = rise(u, .3 + i * .3); alpha(k, () => { ln([[px(v), Y + 110], [px(v), Y + 140]], C.text, 3); }); T2(nm, px(v), Y + 190, k, { s: 40, id: 'hn' + i }); S2(sb, px(v), Y + 234, k, 'hs' + i); });
      const kb = rise(u, 2.4); alpha(kb, () => poly([[px(15), Y - 34], [px(15) - 16, Y - 64], [px(15) + 16, Y - 64]], GOLD)); T2('備長炭　15以上', px(15), Y - 90, kb, { s: 44, c: GOLD, id: 'hb' });
      if (s.cap) T2(s.cap, 960, 340, rise(u, .5), { s: 38, id: 'hc' });
      L.forEach(lab); return; }

    if (s.mode === 'grill') { const on = s.hi;
      [[0, 520, rise(u, .1)], [1, 1400, rise(u, .5)]].forEach(([i, X, k]) => { const lit = on === undefined || on === i; alpha(k * (lit ? 1 : .3), () => {
        rect(X - 200, 380, 400, 90, '#E2B07E', 'rgba(80,40,10,.6)', 30); for (let q = 0; q < 4; q++) ln([[X - 140 + q * 90, 392], [X - 100 + q * 90, 458]], 'rgba(90,45,15,.6)', 6);
        ln([[X - 260, 490], [X + 260, 490]], '#777', 4); for (let q = 0; q < 9; q++) ln([[X - 240 + q * 60, 484], [X - 240 + q * 60, 496]], '#777', 3);
        if (i === 0) { for (let q = 0; q < 7; q++) { const f = Math.sin(t * 10 + q) * 8; poly([[X - 180 + q * 60 - 16, 720], [X - 180 + q * 60, 640 - f], [X - 180 + q * 60 + 16, 720]], BLUE); poly([[X - 180 + q * 60 - 8, 720], [X - 180 + q * 60, 680 - f], [X - 180 + q * 60 + 8, 720]], '#BFD8FF'); }
            rect(X - 230, 720, 460, 26, '#555'); for (let q = 0; q < 14; q++) { const qq = (t * .6 + q / 14) % 1; alpha(Math.sin(qq * Math.PI), () => dot(X - 200 + rnd(q) * 400, lerp(640, 480, qq), 7, 'rgba(210,235,255,.85)')); }
            for (let q = 0; q < 6; q++) dot(X - 160 + q * 64, 474 + Math.sin(t * 2 + q) * 2, 7, 'rgba(160,200,235,.9)'); }
        else { rect(X - 240, 700, 480, 60, '#3A2E26', null, 8); for (let q = 0; q < 6; q++) stick(X - 200 + q * 80, 690, 70, Math.PI / 2, 'shiro', .75 + .25 * Math.sin(t * 3 + q), 40);
            for (let q = 0; q < 5; q++) { x.strokeStyle = `rgba(255,110,60,${.45 + .2 * Math.sin(t * 4 + q)})`; x.lineWidth = 3; x.beginPath(); for (let p = 0; p <= 1; p += .05) { const yy = lerp(640, 500, p), xx = X - 160 + q * 80 + Math.sin(p * 18 - t * 8) * 10; x[p ? 'lineTo' : 'moveTo'](xx, yy); } x.stroke(); } } });
        T2(i ? '備長炭' : 'ガス', X, 820, k * (lit ? 1 : .4), { s: 44, c: lit && on !== undefined ? GOLD : C.text, id: 'gn' + i });
        S2(i ? '水蒸気はほとんど出ず、赤外線をたっぷり' : '燃えると水蒸気が出て、表面が湿りやすい', X, 872, k * (lit ? 1 : .4), 'gs' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'straight') { const kk = rise(u, .1, .6), p = s.fix ? eio(seg(u, 1.0, 3.4)) : 0, X0 = 420, X1 = 1500, Y = 560, A = 110 * (1 - p), bends = [.25, .5, .75];
      const yAt = q => Y + A * Math.sin(q * Math.PI * 3) * (.6 + .4 * Math.sin(q * 7));
      alpha(kk, () => { x.strokeStyle = WOOD; x.lineWidth = 60; x.lineCap = 'round'; x.beginPath(); for (let q = 0; q <= 1; q += .01) x[q ? 'lineTo' : 'moveTo'](lerp(X0, X1, q), yAt(q)); x.stroke();
        x.strokeStyle = 'rgba(60,35,15,.5)'; x.lineWidth = 3; for (let r = -1; r <= 1; r += 2) { x.beginPath(); for (let q = 0; q <= 1; q += .01) x[q ? 'lineTo' : 'moveTo'](lerp(X0, X1, q), yAt(q) + r * 18); x.stroke(); }
        if (s.fix) bends.forEach((b, i) => { const k = rise(u, .4 + i * .2), X = lerp(X0, X1, b), yy = yAt(b), up = Math.sin(b * Math.PI * 3) > 0 ? -1 : 1; alpha(k, () => {
          poly([[X - 16, yy + up * 30], [X, yy + up * 4], [X + 16, yy + up * 30]], '#241914'); if (p > .05) poly([[X - 10 * p - 4, yy + up * (30 + 40 * p)], [X, yy + up * 6], [X + 10 * p + 4, yy + up * (30 + 40 * p)]], '#D8B98A', 'rgba(60,35,15,.7)', 2); }); }); });
      T2(s.cap || (s.fix ? '切り込みを入れ、木の楔を打って伸ばす' : '幹は細く、くねくねと曲がる'), 960, 820, rise(u, .4), { s: 40, c: GOLD, id: 'sc' }); if (s.sub) S2(s.sub, 960, 872, rise(u, .6), 'ss');
      L.forEach(lab); return; }

    if (s.mode === 'temp') { const kk = rise(u, .1, .6), X0 = 320, X1 = 1600, Y = 560, px = v => lerp(X0, X1, v / 1200);
      alpha(kk, () => { const g = x.createLinearGradient(X0, 0, X1, 0); g.addColorStop(0, '#4A2A20'); g.addColorStop(.45, '#C0461C'); g.addColorStop(.8, '#F2A040'); g.addColorStop(1, '#FFE6A8'); rect(X0, Y - 20, X1 - X0, 40, g, null, 20);
        for (let v = 0; v <= 1200; v += 100) { ln([[px(v), Y + 28], [px(v), Y + (v % 200 ? 40 : 50)]], 'rgba(255,255,255,.55)', 2); if (v % 200 === 0) txt(v + '度', px(v), Y + 86, { s: 26, c: C.dim, al: 'center', a: kk, id: 'tv' + v }); } });
      const bands = [['kuro', 400, 700, '黒炭', 'rgba(200,200,200,.9)', -1], ['shiro', 600, 1100, '白炭の仕上げ（ねらし）', GOLD, 1]];
      bands.forEach(([id, a, b, nm, col, side], i) => { if (s.hi && s.hi !== id && s.hi !== 'both') return; const k = rise(u, .4 + i * .5), w = eio(seg(u, .4 + i * .5, 1.4 + i * .5)), yy = Y + side * 90 - (side < 0 ? 40 : -60);
        alpha(k, () => { rect(px(a), yy - 14, (px(b) - px(a)) * w, 28, col, null, 14); if (id === 'shiro') arrow(px(a) + 20, yy, px(a) + (px(b) - px(a)) * w, yy, '#FFF2C8', 4); });
        T2(nm, (px(a) + px(b)) / 2, yy + side * 56 + (side < 0 ? 0 : 20), k, { s: 36, c: id === 'shiro' ? GOLD : C.text, id: 'tb' + i }); });
      (s.marks || []).forEach(([v, tx], i) => { const k = rise(u, .8 + i * .5); alpha(k, () => { ln([[px(v), Y - 170], [px(v), Y - 24]], GOLD, 3); dot(px(v), Y, 12, GOLD); }); T2(tx, px(v), Y - 190, k, { s: 32, c: GOLD, id: 'tm' + i }); });
      if (s.cap) T2(s.cap, 960, 880, rise(u, .6), { s: 38, c: GOLD, id: 'tc' });
      L.forEach(lab); return; }

    if (s.mode === 'yield') { const kk = rise(u, .1, .6), p = eio(seg(u, .8, 3.4)), X = 960, W = 420, H = 420, Y0 = 360, keep = .12;
      alpha(kk, () => { rect(X - W / 2, Y0 + H * (1 - keep), W, H * keep, CHAR, 'rgba(255,255,255,.3)'); x.save(); x.globalAlpha *= 1 - p; rect(X - W / 2, Y0, W, H * (1 - keep), WOOD, 'rgba(255,255,255,.2)');
        for (let i = 0; i < 12; i++) x.fillStyle = 'rgba(0,0,0,0)'; for (let r = 0; r < 6; r++) for (let c = 0; c < 6; c++) { x.strokeStyle = 'rgba(60,35,15,.5)'; x.lineWidth = 2; x.beginPath(); x.arc(X - W / 2 + 35 + c * 70, Y0 + 32 + r * 60, 26, 0, Math.PI * 2); x.stroke(); } x.restore();
        if (p > .02 && p < .999) for (let i = 0; i < 30; i++) { const q = (t * .3 + i / 30) % 1, X1 = X - W / 2 + rnd(i) * W, Yb = Y0 + rnd(i + 4) * H * (1 - keep); alpha(Math.sin(q * Math.PI) * Math.min(1, p * 3) * (1 - p * .5), () => i % 2 ? dot(X1, Yb - q * 260, 8, WATER) : dot(X1, Yb - q * 260, 16 + q * 18, 'rgba(200,200,205,.45)')); } });
      T2('生の木　4トン', X - W / 2 - 60, Y0 + 60, kk, { s: 40, al: 'right', id: 'y1' }); T2('水と煙になって空へ', X + W / 2 + 60, Y0 + 120, rise(u, 1.2), { s: 38, al: 'left', id: 'y2' });
      T2('炭　12パーセントほど', X + W / 2 + 60, Y0 + H - 14, rise(u, 2.2), { s: 44, c: GOLD, al: 'left', id: 'y3' });
      if (s.cap) T2(s.cap, 960, 880, rise(u, .6), { s: 38, c: GOLD, id: 'yc' });
      L.forEach(lab); return; }

    if (s.mode === 'cells') { const kk = rise(u, .1, .6), p = s.p ?? (s.anim ? eio(seg(u, .6, 3.4)) : 0), sc = lerp(1, .74, p), X = 960, Y = 520;
      alpha(kk, () => { x.save(); x.translate(X, Y); x.scale(sc, sc); const R = 34, cols = 13, rows = 8;
        for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const cx = (c - (cols - 1) / 2) * R * 1.8 + (r % 2) * R * .9, cy = (r - (rows - 1) / 2) * R * 1.56, rr = R * (.82 + .18 * rnd(r * 31 + c));
          x.fillStyle = mix('#C9A37A', '#3A3330', p); x.beginPath(); x.arc(cx, cy, rr, 0, Math.PI * 2); x.fill(); x.fillStyle = mix('#5A3A20', '#0E0C0B', p); x.beginPath(); x.arc(cx, cy, rr * .66, 0, Math.PI * 2); x.fill(); }
        x.restore(); if (s.anim && p > .02 && p < .98) for (let i = 0; i < 24; i++) { const q = (t * .45 + i / 24) % 1; alpha(Math.sin(q * Math.PI), () => i % 2 ? dot(X - 360 + rnd(i) * 720, Y - 200 - q * 160, 7, WATER) : dot(X - 360 + rnd(i) * 720, Y - 200 - q * 160, 14 + q * 12, 'rgba(200,200,205,.45)')); } });
      T2(s.cap || (s.anim ? '縮んでも、管の形は残る' : '木は、細い管を束ねたような造り'), 960, 860, rise(u, .4), { s: 40, c: GOLD, id: 'cc' }); if (s.sub) S2(s.sub, 960, 912, rise(u, .6), 'cs');
      L.forEach(lab); return; }

    if (s.mode === 'carbon') { const kk = rise(u, .1, .6), p = s.p ?? eio(seg(u, .5, 3)), lit = s.lit ?? p, X = 560, Y = 520;
      alpha(kk, () => { rect(X - 260, Y - 260, 520, 520, 'rgba(255,255,255,.04)', 'rgba(232,194,90,.4)', 16); let n = 0;
        for (let r = 0; r < 7; r++) for (let c = 0; c < 7; c++, n++) { const gx = X - 195 + c * 65 + (r % 2) * 32, gy = Y - 200 + r * 66, rx = X - 230 + rnd(n) * 460, ry = Y - 230 + rnd(n + 50) * 460;
          dot(lerp(rx, gx, p), lerp(ry, gy, p), 13, '#3A3632'); dot(lerp(rx, gx, p) - 4, lerp(ry, gy, p) - 4, 4, 'rgba(255,255,255,.35)'); }
        if (p > .6) for (let r = 0; r < 7; r++) ln([[X - 200 + (r % 2) * 32, Y - 200 + r * 66], [X + 200 + (r % 2) * 32, Y - 200 + r * 66]], `rgba(232,194,90,${(p - .6) * .8})`, 2);
        // circuit: battery, a piece of charcoal, a lamp
        const cx = 1360; ln([[cx - 260, 360], [cx + 260, 360], [cx + 260, 700], [cx - 260, 700], [cx - 260, 360]], '#C8C2BA', 5); rect(cx - 300, 480, 80, 120, '#4A5E9A', 'rgba(0,0,0,.6)', 8); rect(cx - 280, 470, 40, 14, '#aaa');
        stick(cx, 700, 220, 0, lit > .3 ? 'shiro' : 'kuro', 0, 50); x.save(); if (lit > .02) { x.shadowColor = '#FFE08A'; x.shadowBlur = 80 * lit; } dot(cx, 340, 56, mix('#55524E', '#FFF1B8', lit)); x.restore(); rect(cx - 30, 390, 60, 40, '#888', null, 6);
        if (lit > .05) for (let i = 0; i < 8; i++) { const q = (t * .9 * lit + i / 8) % 1; const per = [[cx - 260, 360], [cx + 260, 360], [cx + 260, 700], [cx - 260, 700]], seg_ = Math.floor(q * 4), f = q * 4 - seg_, a = per[seg_], b = per[(seg_ + 1) % 4]; dot(lerp(a[0], b[0], f), lerp(a[1], b[1], f), 7, GOLD); } });
      T2(s.tag || '高い温度で、炭素の並び方が整う', 960, 860, rise(u, .4), { s: 40, c: GOLD, id: 'ct' }); if (s.sub) S2(s.sub, 960, 912, rise(u, .6), 'cs');
      L.forEach(lab); return; }

    if (s.mode === 'pores') { const kk = rise(u, .1, .6), X = 820, Y = 520, R = 280;
      alpha(kk, () => { stick(330, 540, 300, -.4, 'shiro'); ln([[420, 470], [X - R * .8, Y - R * .55]], 'rgba(255,255,255,.4)', 2); ln([[430, 560], [X - R * .8, Y + R * .55]], 'rgba(255,255,255,.4)', 2);
        x.save(); x.beginPath(); x.arc(X, Y, R, 0, Math.PI * 2); x.clip(); rect(X - R, Y - R, R * 2, R * 2, '#4A4642');
        for (let i = 0; i < 70; i++) { const px_ = X - R + rnd(i) * R * 2, py = Y - R + rnd(i + 70) * R * 2, rr = 8 + rnd(i + 140) * 30; dot(px_, py, rr, '#121110'); for (let j = 0; j < 3; j++) dot(px_ + Math.cos(j * 2.1 + i) * rr * 1.1, py + Math.sin(j * 2.1 + i) * rr * 1.1, rr * .3, '#151413'); }
        x.restore(); x.strokeStyle = GOLD; x.lineWidth = 5; x.beginPath(); x.arc(X, Y, R, 0, Math.PI * 2); x.stroke(); });
      if (s.court) { const kc = rise(u, .8), X2 = 1440, Y2 = 520, w = 300, h = 520 * eio(seg(u, .8, 2.4)) + 1; alpha(kc, () => { rect(X2 - w / 2, Y2 - 260, w, h, '#3E7E5A', 'rgba(255,255,255,.9)'); if (h > 500) { ln([[X2 - w / 2, Y2], [X2 + w / 2, Y2]], '#fff', 4); ln([[X2, Y2 - 160], [X2, Y2 + 160]], '#fff', 3); ln([[X2 - w / 2 + 34, Y2 - 260], [X2 - w / 2 + 34, Y2 + 260]], '#fff', 3); ln([[X2 + w / 2 - 34, Y2 - 260], [X2 + w / 2 - 34, Y2 + 260]], '#fff', 3); } });
        T2('1グラムでテニスコート1面ほど', 960, 880, kc, { s: 42, c: GOLD, id: 'pc2' }); }
      else T2(s.cap || '目に見えない、細かな穴', 960, 880, rise(u, .4), { s: 42, c: GOLD, id: 'pc' });
      L.forEach(lab); return; }

    if (s.mode === 'coppice') { const kk = rise(u, .1, .6), kind = s.kind || 'select', X = 960, Y = 780, cut = eio(seg(u, .8, 2)), grow = s.grow ? eio(seg(u, 2.2, 4.4)) : 0;
      const ST = [[-130, 30, -.28], [-60, 12, -.12], [0, 34, .02], [60, 11, .14], [130, 26, .3]];
      alpha(kk, () => { rect(300, Y, 1320, 40, '#4A3A2A'); x.fillStyle = BARK; x.beginPath(); x.ellipse(X, Y, 200, 40, 0, Math.PI, 0); x.fill();
        ST.forEach(([dx, w, an], i) => { const thick = w > 20, gone = kind === 'clear' ? 1 : thick ? 1 : 0, ww = thick ? w : w + grow * 14, H = 430, x0 = X + dx, y0 = Y - 30, x1 = x0 + Math.sin(an) * H, y1 = y0 - Math.cos(an) * H;
          const hgt = gone ? lerp(1, .12, cut) : 1; ln([[x0, y0], [lerp(x0, x1, hgt), lerp(y0, y1, hgt)]], WOOD, ww); if (!gone || cut < .99) { x.save(); x.globalAlpha *= gone ? 1 - cut : 1; for (let q = 0; q < 7; q++) dot(x1 + Math.cos(q * 2.4) * 50 * (q ? 1 : 0), y1 - 20 + Math.sin(q * 2.4) * 34 * (q ? 1 : 0), 38 + rnd(q + i) * 18, ['#3E6A3A', '#4E7A40', '#355E34'][q % 3]); x.restore(); }
          if (gone && cut > .5) { x.fillStyle = '#D8B98A'; x.beginPath(); x.ellipse(lerp(x0, x1, .12), lerp(y0, y1, .12), ww / 2, 7, an, 0, Math.PI * 2); x.fill(); } });
        if (kind === 'clear' && s.grow) ST.forEach(([dx], i) => { const g = grow * .25; ln([[X + dx, Y - 40], [X + dx * 1.1, Y - 40 - 160 * g]], '#6B8A3A', 6); }); });
      const NM = kind === 'clear' ? ['株ごと切れば早いが', '山の回復は遅れる'] : ['太い幹だけを切り、細い幹を残す', s.grow ? '残した幹が、次の炭になる' : 'およそ300年前からの知恵'];
      T2(s.cap || NM[0], 960, 870, rise(u, .4), { s: 40, c: GOLD, id: 'oc' }); S2(s.sub || NM[1], 960, 922, rise(u, .6), 'os');
      if (s.grow) T2(Math.round(grow * 20) + '年', 1500, 420, rise(u, 2.2), { s: 60, c: GOLD, id: 'oy' });
      L.forEach(lab); return; }

    if (s.mode === 'four') { const on = s.hi, X = 960, Y = 520, P = [[-430, -150, '木', '岩場の緻密な木'], [430, -150, '火', '最後の炎'], [-430, 190, '土', '熱に耐える窯'], [430, 190, '人', '値打ちをわかる客']];
      P.forEach(([dx, dy, nm, sb], i) => { const k = rise(u, .1 + i * .35), lit = on === undefined || on === i || on === 'all', X1 = X + dx, Y1 = Y + dy;
        alpha(k * (lit ? 1 : .3), () => { rect(X1 - 150, Y1 - 110, 300, 220, 'rgba(255,255,255,.05)', 'rgba(232,194,90,' + (lit ? .6 : .2) + ')', 16);
          if (i === 0) { log(X1, Y1 - 10, 190, -.2); } if (i === 1) for (let q = 0; q < 3; q++) flame(X1 - 40 + q * 40, Y1 + 40, 50, 110, q);
          if (i === 2) { x.fillStyle = EARTH; x.beginPath(); x.ellipse(X1, Y1 + 40, 110, 90, 0, Math.PI, 0); x.fill(); x.fillStyle = '#241914'; x.beginPath(); x.ellipse(X1, Y1 + 40, 85, 66, 0, Math.PI, 0); x.fill(); }
          if (i === 3) { poly([[X1 - 70, Y1 + 50], [X1 - 80, Y1 - 30], [X1, Y1 - 60], [X1 + 80, Y1 - 30], [X1 + 70, Y1 + 50]], '#B89A6A', 'rgba(60,40,10,.6)'); for (let q = 0; q < 4; q++) ln([[X1 - 70, Y1 - 20 + q * 20], [X1 + 70, Y1 - 20 + q * 20]], 'rgba(90,60,20,.5)', 3); } });
        T2(nm, X1, Y1 + 160, k * (lit ? 1 : .4), { s: 46, c: lit && on !== undefined ? GOLD : C.text, id: 'fn' + i }); S2(sb, X1, Y1 + 206, k * (lit ? 1 : .4), 'fs' + i);
        if (on === 'all') { const ka = rise(u, 1.6); alpha(ka, () => arrow(X1 - dx * .35, Y1 - dy * .35, X + dx * .14, Y + dy * .14 - 10, 'rgba(232,194,90,.8)', 5)); } });
      if (on === 'all') { const kc = rise(u, 2.2); alpha(kc, () => { stick(X, Y + 10, 170, -.3, 'shiro'); const q = (t % 2) / 2; x.strokeStyle = `rgba(232,194,90,${(1 - q) * .8})`; x.lineWidth = 3; x.beginPath(); x.arc(X, Y, 40 + q * 90, 0, Math.PI * 2); x.stroke(); }); }
      L.forEach(lab); return; }

    if (s.mode === 'hibachi') { const kk = rise(u, .1, .6), item = s.item || 'kettle', X = 960, Y = 700;
      alpha(kk, () => { rect(X - 300, Y - 60, 600, 240, '#7A5634', 'rgba(30,15,5,.7)', 18); for (let i = 1; i < 6; i++) ln([[X - 300 + i * 100, Y - 50], [X - 300 + i * 100, Y + 170]], 'rgba(40,20,5,.3)', 2); rect(X - 270, Y - 60, 540, 34, ASH, null, 8);
        for (let i = 0; i < 4; i++) stick(X - 120 + i * 80, Y - 66, 70, .2 * (i % 2 ? 1 : -1), 'shiro', .7 + .3 * Math.sin(t * 2 + i), 34);
        if (item === 'kettle') { ln([[X - 130, Y - 90], [X - 130, Y - 70]], '#333', 8); ln([[X + 130, Y - 90], [X + 130, Y - 70]], '#333', 8); x.fillStyle = '#5A5652'; x.strokeStyle = 'rgba(220,215,205,.5)'; x.lineWidth = 3; x.beginPath(); x.ellipse(X, Y - 170, 170, 100, 0, 0, Math.PI * 2); x.fill(); x.stroke(); rect(X - 60, Y - 290, 120, 40, '#5A5652', 'rgba(220,215,205,.5)', 10); for (let q = 0; q < 5; q++) for (let r = 0; r < 3; r++) dot(X - 100 + q * 50, Y - 200 + r * 34, 6, 'rgba(30,28,26,.6)');
          x.strokeStyle = '#8A8680'; x.lineWidth = 8; x.beginPath(); x.arc(X, Y - 250, 130, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); ln([[X + 160, Y - 190], [X + 240, Y - 250]], '#5A5652', 22); smoke(X + 250, Y - 262, 'rgba(240,240,245,A)', 6, 1.4, 180, .6); }
        if (item === 'mochi') { ln([[X - 260, Y - 110], [X + 260, Y - 110]], '#888', 4); for (let i = 0; i < 12; i++) ln([[X - 240 + i * 44, Y - 116], [X - 240 + i * 44, Y - 104]], '#888', 3);
          for (let i = 0; i < 3; i++) { const pf = (Math.sin(t * .9 + i * 1.3) + 1) / 2; x.fillStyle = '#F6F0E2'; x.beginPath(); x.ellipse(X - 160 + i * 160, Y - 140 - pf * 18, 64, 28 + pf * 22, 0, 0, Math.PI * 2); x.fill(); x.strokeStyle = 'rgba(190,150,100,.7)'; x.lineWidth = 3; x.stroke(); } }
        if (item === 'warm') for (let i = 0; i < 6; i++) { x.strokeStyle = 'rgba(255,170,110,.35)'; x.lineWidth = 4; x.beginPath(); for (let p = 0; p <= 1; p += .05) { const yy = lerp(Y - 90, Y - 360, p), xx = X - 200 + i * 80 + Math.sin(p * 10 - t * 3 + i) * 12; x[p ? 'lineTo' : 'moveTo'](xx, yy); } x.stroke(); } });
      if (s.cap) T2(s.cap, 960, 300, rise(u, .4), { s: 40, c: GOLD, id: 'hc' });
      L.forEach(lab); return; }
    L.forEach(lab);
  },
