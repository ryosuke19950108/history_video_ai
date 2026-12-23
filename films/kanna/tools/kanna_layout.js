  kanna(u, s, d) { // this film: schematics of the Japanese hand plane (no figures). modes
    // 'dir' (push vs pull: a plane sliding on a board, away from or toward 手前; which = both | push | pull; saw = saws instead of planes),
    // 'plane' (a cross-section: oak block, blade, mouth, shaving; chip thin | thick | broken | none; mallet taps; sole = contact points; cap = chip breaker; show = labels),
    // 'thin' (a tissue against a shaving one tenth as thick; news = the shaving over newsprint), 'yari' (a spear plane scooping a timber; waves = ripples under raking light),
    // 'blade' (laminated steel and iron; forge | quench | ura | stones), 'grain' (fibres: with the grain clean, against it torn; cap = chip breaker),
    // 'saw' (pushed saw buckles and must be thick, pulled saw stays straight and thin), 'branch' (one block plane → 12 lines → 26 kinds),
    // 'flows' (Eurasia: box planes in the west, spear planes in the east, Japan in the east), 'low' (timber on the ground vs a workbench), 'tools' (tools that work toward 手前)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', OAK = '#B48A58', OAK2 = '#8E6A40', WOOD = '#D9BC8C', WOOD2 = '#C4A06A', STEEL = '#D8DEE4', IRON = '#5C6168', HINOKI = '#E6CFA2';
    const cap = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: 'center', a, shadow: 10, id: o.id });
    const sub = (t, X, Y, a, id) => txt(t, X, Y, { s: 28, c: C.dim, al: 'center', a, shadow: 8, id });
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;
    const rr = (X, Y, W, H, r, col) => { x.fillStyle = col; x.beginPath(); x.roundRect(X, Y, W, H, r); x.fill(); };
    const poly = (pts, col, st, lw = 3) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 8) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; poly([[x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6], [x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h], [x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h]], col); };
    const board = (X0, X1, Y, H, col = WOOD, seed = 3) => { const g = x.createLinearGradient(0, Y, 0, Y + H); g.addColorStop(0, col); g.addColorStop(1, WOOD2); x.fillStyle = g; x.fillRect(X0, Y, X1 - X0, H);
      const r = rnd(seed); x.strokeStyle = 'rgba(120,80,40,.35)'; x.lineWidth = 2; for (let i = 0; i < Math.max(3, H / 14); i++) { const yy = Y + 6 + r() * (H - 12); x.beginPath(); x.moveTo(X0, yy); for (let p = X0; p <= X1; p += 40) x.lineTo(p, yy + Math.sin(p * .01 + i) * 3); x.stroke(); } };
    const curl = (cx, cy, R, a, col = 'rgba(244,228,196,.85)', lw = 6) => { x.save(); x.globalAlpha *= a; x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; x.beginPath();
      for (let t = 0; t <= 1; t += .02) { const an = Math.PI * 1.0 + t * Math.PI * 2.6, r = R * (1 - t * .55); x[t ? 'lineTo' : 'moveTo'](cx + Math.cos(an) * r, cy + Math.sin(an) * r); } x.stroke(); x.restore(); };
    const block = (X, Y, W, H, o = {}) => { // a plane in side view on a board: X is the block's left edge, Y its sole
      const g = x.createLinearGradient(0, Y - H, 0, Y); g.addColorStop(0, OAK); g.addColorStop(1, OAK2); x.fillStyle = g; x.beginPath(); x.roundRect(X, Y - H, W, H, 10); x.fill();
      const bx = X + W * (o.flip ? .62 : .38); ln([[bx - (o.flip ? -1 : 1) * H * .55, Y - H - 26], [bx, Y + 2]], '#9AA3AC', 14); ln([[bx - (o.flip ? -1 : 1) * H * .55, Y - H - 26], [bx, Y + 2]], STEEL, 4);
      if (o.chip) curl(bx + (o.flip ? -1 : 1) * 30, Y - H - 30, 30, o.chip, 'rgba(244,228,196,.9)', 5); };

    const L = s.labels || [];

    if (s.mode === 'dir') { // push vs pull; 手前 (the body side) is always on the left
      const rows = s.which === 'push' ? [0] : s.which === 'pull' ? [1] : [0, 1], X0 = 520, X1 = 1600, W = s.saw ? 300 : 240;
      rows.forEach((w, j) => { const Y = rows.length > 1 ? 470 + j * 300 : 640, ka = rise(u, .1 + j * .45), hi = s.hi === w || s.hi === undefined;
        alpha(ka * (hi ? 1 : .45), () => { board(X0, X1, Y, 46, WOOD, 4 + w);
          const q = loop(3.2, w * .7), m = ss(clamp(q / .8, 0, 1)), px = w === 0 ? lerp(X0 + 40, X1 - W - 40, m) : lerp(X1 - W - 40, X0 + 40, m);
          if (s.saw) { const thick = w === 0 ? 12 : 5; rr(px, Y - 70, W, 70, 4, 'rgba(0,0,0,0)'); x.fillStyle = '#AEB6BE'; x.beginPath(); x.moveTo(px, Y - 64); x.lineTo(px + W, Y - 64); x.lineTo(px + W, Y + 30); x.lineTo(px, Y + 30); x.closePath(); x.fill();
            x.fillStyle = '#7C858E'; for (let t = 0; t < W; t += 16) poly([[px + t, Y + 30], [px + t + 8, Y + 44], [px + t + 16, Y + 30]], '#7C858E'); rr(w === 0 ? px - 120 : px + W, Y - 80, 120, 44, 12, '#6E4A2A'); }
          else block(px, Y, W, 84, { flip: w === 1, chip: q > .1 && q < .85 ? 1 : 0 });
          arrow(w === 0 ? 860 : 1260, Y + 110, w === 0 ? 1260 : 860, Y + 110, hi ? GOLD : '#BBB', 9); });
        txt(w === 0 ? '西洋' : '日本', 250, Y - 20, { s: 50, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'dn' + w });
        txt(w === 0 ? (s.saw ? '押して切る' : '押して削る') : (s.saw ? '引いて切る' : '引いて削る'), 250, Y + 40, { s: 36, c: hi ? C.text : C.dim, al: 'left', a: ka, shadow: 8, id: 'dv' + w }); });
      txt('← 手前（体のほう）', X0, rows.length > 1 ? 330 : 500, { s: 28, c: C.dim, al: 'left', a: rise(u, .3), shadow: 8, id: 'te' });
      L.forEach(lab); return; }

    if (s.mode === 'plane') { const kk = rise(u, .05, .6), X = 560, W = 800, Y = 640, H = 230, bx = X + W * .42, ang = .66, top = [bx + Math.tan(ang) * (H + 90), Y - H - 90];
      const show = s.show || [], an = (s.anim ?? 1) ? FR / 30 : 0;
      const pro = s.chip === 'none' ? -4 : s.chip === 'thick' ? 18 : 6, tip = [bx - pro * .4, Y + pro], bw = 56;
      alpha(kk, () => {
        board(260, 1660, Y + 4, 70, HINOKI, 7);
        if (s.against) { x.strokeStyle = 'rgba(110,70,30,.9)'; x.lineWidth = 3; for (let i = 0; i < 7; i++) { const p = bx - 40 - i * 34; x.beginPath(); x.moveTo(p, Y + 6); x.lineTo(p - 26, Y - 8 - (i % 3) * 8); x.stroke(); } }
        const g = x.createLinearGradient(0, Y - H, 0, Y); g.addColorStop(0, OAK); g.addColorStop(1, OAK2); x.fillStyle = g; x.beginPath(); x.roundRect(X, Y - H, W, H, 14); x.fill();
        const r = rnd(9); x.strokeStyle = 'rgba(70,45,20,.3)'; x.lineWidth = 2; for (let i = 0; i < 9; i++) { const yy = Y - H + 18 + r() * (H - 36); x.beginPath(); x.moveTo(X + 10, yy); x.lineTo(X + W - 10, yy + (r() - .5) * 10); x.stroke(); }
        poly([[bx - 76, Y], [bx + 4, Y], [bx + 4 + Math.tan(ang) * H * .6, Y - H * .6], [bx - 76 + Math.tan(ang) * H * .25, Y - H * .6]], '#2A2018');   // the throat
        if (s.sole) { x.fillStyle = 'rgba(20,14,10,.9)'; x.fillRect(X + 4, Y - 10, W - 8, 10); [[X + 8, 70], [bx - 70, 50], [bx + 30, 50], [X + W - 78, 70]].forEach(([p, w]) => { x.fillStyle = GOLD; x.fillRect(p, Y - 6, w, 8); }); }
        poly([[top[0] - bw / 2, top[1]], [top[0] + bw / 2, top[1]], [tip[0] + bw / 2 - 4, tip[1] - 24], [tip[0], tip[1]], [tip[0] - bw / 2 + 6, tip[1] - 30]], IRON);
        poly([[top[0] - bw / 2, top[1]], [top[0] - bw / 2 + 14, top[1]], [tip[0] - 4, tip[1] - 4], [tip[0] - bw / 2 + 6, tip[1] - 30]], STEEL);   // steel on the flat back (ura), the face toward the shaving
        if (s.cap) poly([[top[0] - bw / 2 - 30, top[1] + 30], [top[0] - bw / 2 - 2, top[1] + 30], [tip[0] - bw / 2 + 2, tip[1] - 36], [tip[0] - bw / 2 - 24, tip[1] - 44]], '#8D959D', '#C9D0D6', 2);
        if (s.mallet) { const q = loop(1.1), hit = q < .15 ? q / .15 : 0, my = top[1] - 70 - (q < .15 ? (1 - hit) * 40 : Math.sin((q - .15) / .85 * Math.PI) * 60);
          x.save(); x.translate(top[0], my); x.rotate(ang); rr(-80, -36, 160, 72, 14, '#7A5532'); rr(-14, -36, 28, -150, 6, '#5C3F24'); x.restore(); }
        if (s.chip !== 'none') { const th = s.chip === 'thick' ? 14 : 5, n = s.chip === 'broken' ? 3 : 1;
          for (let i = 0; i < n; i++) { const t = (an * .5 + i * .33) % 1, R = 34 + (s.chip === 'broken' ? 0 : t * 30), cxx = tip[0] - 70 - (s.chip === 'broken' ? i * 120 + t * 60 : 0), cyy = Y - H * .6 - R * .6 - (s.chip === 'broken' ? t * 60 : 0);
            curl(cxx, cyy, R, s.chip === 'broken' ? 1 - t : 1, s.chip === 'thick' ? 'rgba(214,186,140,.95)' : 'rgba(250,238,210,.7)', th); } }
        if (s.pull !== false) arrow(X + W + 40, Y + 120, X + W - 240, Y + 120, GOLD, 8);
      });
      const tag = (t, X1, Y1, X2, Y2, i, hi) => { const ka = rise(u, .5 + i * .3); alpha(ka, () => ln([[X1, Y1], [X2, Y2]], hi ? GOLD : 'rgba(255,255,255,.6)', 2)); txt(t, X2, Y2 + 12, { s: 38, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: X2 < X1 ? 'right' : 'left', a: ka, shadow: 10, id: 'pt' + i }); };
      const H2 = s.hi || [];
      show.forEach((k, i) => { const hi = H2.includes(k);
        if (k === '台') tag('台（樫の木）', X + 120, Y - H + 60, X - 60, Y - H - 40, i, hi);
        if (k === '刃') tag('刃', top[0] + 10, top[1] + 60, top[0] + 160, top[1] + 10, i, hi);
        if (k === '刃口') tag('刃口', bx - 36, Y - 4, bx - 300, Y + 170, i, hi);
        if (k === '削りくず') tag('削りくず', tip[0] - 100, Y - H * .6 - 70, tip[0] - 320, Y - H - 50, i, hi);
        if (k === '裏金') tag('裏金', top[0] - bw / 2 - 20, top[1] + 60, top[0] - 280, top[1] + 60, i, hi);
        if (k === '刃先') tag('刃先', tip[0] - 2, tip[1], tip[0] - 240, Y + 170, i, hi); });
      txt('← 引く', X + W - 120, Y + 186, { s: 30, c: C.dim, al: 'center', a: s.pull === false ? 0 : rise(u, .4), shadow: 8, id: 'pl' });
      L.forEach(lab); return; }

    if (s.mode === 'thin') { const kk = rise(u, .1, .6);
      if (s.news) { alpha(kk, () => { rr(460, 330, 1000, 560, 6, '#E9E4D8'); const r = rnd(4);
          for (let c = 0; c < 5; c++) for (let l = 0; l < 13; l++) for (let k = 0; k < 9; k++) if (r() > .12) { x.fillStyle = 'rgba(30,30,30,.82)'; x.fillRect(500 + c * 192 + k * 19, 370 + l * 38, 15, 17); }
          const m = eo(seg(u, .5, 2.5)), sx = lerp(1500, 620, m); x.save(); x.globalAlpha *= .55; const g = x.createLinearGradient(sx, 0, sx + 640, 0); g.addColorStop(0, 'rgba(240,214,160,.9)'); g.addColorStop(1, 'rgba(230,196,130,.75)');
          x.fillStyle = g; x.beginPath(); x.moveTo(sx, 420); x.bezierCurveTo(sx + 200, 380, sx + 460, 460, sx + 680, 410); x.lineTo(sx + 700, 760); x.bezierCurveTo(sx + 460, 800, sx + 220, 730, sx, 780); x.closePath(); x.fill(); x.restore(); });
        L.forEach(lab); return; }
      const items = s.items || [{ n: 'ティッシュ1枚', v: 10, sub: '' }, { n: '削りくず', v: 1, sub: 'その10ぶんの1ほど', hi: 1 }];
      items.forEach((it, i) => { const ka = rise(u, .2 + i * .6), Y = 430 + i * 230, h = it.v * 12, w = eo(seg(u, .2 + i * .6, 1.2 + i * .6)) * 1100;
        alpha(ka, () => { const g = x.createLinearGradient(0, Y - h / 2, 0, Y + h / 2); g.addColorStop(0, it.hi ? '#F4DEB0' : '#F2F0EA'); g.addColorStop(1, it.hi ? '#D8B57A' : '#CFCBC2'); x.fillStyle = g; x.fillRect(640, Y - h / 2, w, Math.max(3, h)); });
        txt(it.n, 600, Y + 14, { s: 42, w: 700, f: F.serif, c: it.hi ? GOLD : C.text, al: 'right', a: ka, shadow: 10, id: 'tn' + i }); if (it.sub) txt(it.sub, 640, Y + 90, { s: 30, c: C.dim, al: 'left', a: ka, shadow: 8, id: 'ts' + i }); });
      txt('厚さ（模式図）', 640, 300, { s: 28, c: C.dim, al: 'left', a: rise(u, .1), shadow: 8, id: 'tt' });
      L.forEach(lab); return; }

    if (s.mode === 'yari') { const kk = rise(u, .05, .6);
      if (s.waves) { const lx = Math.sin(FR / 30 * .5) * .5 + .5; alpha(kk, () => { const X = 760, W = 400; rr(X, 150, W, 780, 4, '#C9A877');
          for (let i = 0; i < 34; i++) { const yy = 170 + i * 22, g = x.createLinearGradient(X, yy, X + W, yy + 22); const b = .25 + .55 * Math.max(0, Math.sin(i * 1.7 + lx * 3)); g.addColorStop(0, `rgba(255,240,205,${b * .6})`); g.addColorStop(.5, `rgba(90,60,30,${.35 - b * .2})`); g.addColorStop(1, `rgba(255,240,205,${b * .3})`);
            x.fillStyle = g; x.beginPath(); x.ellipse(X + W / 2, yy + 11, W / 2, 13, 0, 0, Math.PI * 2); x.fill(); }
          const lg = x.createLinearGradient(X - 300, 0, X + W, 0); lg.addColorStop(0, 'rgba(255,220,150,.35)'); lg.addColorStop(1, 'rgba(255,220,150,0)'); x.fillStyle = lg; x.fillRect(X - 300, 150, 300 + W, 780); });
        txt('光 →', 520, 540, { s: 36, c: GOLD, al: 'center', a: kk, shadow: 8, id: 'yl' }); L.forEach(lab); return; }
      const q = loop(2.6), m = q < .7 ? ss(q / .7) : 1 - ss((q - .7) / .3), tx = lerp(1300, 700, m), ty = 640;
      alpha(kk, () => { board(380, 1560, 660, 120, WOOD, 11);
        const done = clamp((FR / 30) / 8, 0, 1); for (let i = 0; i < 22; i++) { const p = 1540 - i * 52; if (p < 1540 - done * 1100) continue; x.strokeStyle = 'rgba(255,240,210,.45)'; x.lineWidth = 4; x.beginPath(); x.arc(p, 700, 26, Math.PI * 1.15, Math.PI * 1.85); x.stroke(); }
        x.save(); x.translate(tx, ty); x.rotate(-.42); rr(0, -9, 620, 18, 8, '#6E4A2A'); x.fillStyle = '#A9B2BA'; x.beginPath(); x.moveTo(-6, -14); x.quadraticCurveTo(-90, -30, -170, 0); x.quadraticCurveTo(-90, 22, -6, 14); x.closePath(); x.fill();
        x.strokeStyle = STEEL; x.lineWidth = 3; x.stroke(); x.restore();
        if (q < .7) curl(tx - 120, 600, 22, .9, 'rgba(250,236,206,.85)', 5); });
      if (s.arrow !== false) arrow(1250, 860, 850, 860, GOLD, 8);
      L.forEach(lab); return; }

    if (s.mode === 'blade') { const kk = rise(u, .05, .6), X = 560, Y = 420, W = 800, H = 230;
      if (s.ura) { alpha(kk, () => { rr(760, 250, 400, 640, 18, '#AEB7C0'); const g = x.createRadialGradient(960, 520, 20, 960, 520, 220); g.addColorStop(0, '#4E555C'); g.addColorStop(1, '#8B949D');
          x.fillStyle = g; x.beginPath(); x.ellipse(960, 520, 150, 230, 0, 0, Math.PI * 2); x.fill(); const sh = .6 + .4 * Math.sin(FR / 30 * 2); x.fillStyle = `rgba(255,255,255,${sh})`; x.fillRect(772, 830, 376, 48);
          x.strokeStyle = GOLD; x.lineWidth = 4; x.strokeRect(768, 826, 384, 56); });
        txt('くぼみ', 960, 530, { s: 34, c: C.text, al: 'center', a: rise(u, .5), shadow: 8, id: 'bu1' }); txt('刃先の縁だけが平ら', 1210, 868, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'left', a: rise(u, .9), shadow: 10, id: 'bu2' });
        L.forEach(lab); return; }
      if (s.stones) { const ST = s.stones; ST.forEach((st, i) => { const ka = rise(u, .2 + i * .45), X2 = 360 + i * (1200 / ST.length), on = Math.floor((FR / 30) / 2.2) % ST.length === i;
          alpha(ka, () => { rr(X2, 560, 1200 / ST.length - 60, 150, 12, st.c); if (on) { x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(X2 - 6, 554, 1200 / ST.length - 48, 162); } });
          txt(st.n, X2 + (1200 / ST.length - 60) / 2, 790, { s: 40, w: 700, f: F.serif, c: on ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'sn' + i }); });
        arrow(380, 480, 1500, 480, 'rgba(232,194,90,.7)', 6); txt('粗い → 細かい', 960, 440, { s: 32, c: C.dim, al: 'center', a: rise(u, .3), shadow: 8, id: 'sa' }); L.forEach(lab); return; }
      const heat = s.forge ? .5 + .5 * Math.sin(FR / 30 * 1.3) : 0, cool = s.quench ? eo(seg(u, .8, 2.6)) : 0;
      alpha(kk, () => { const ironC = s.forge ? `rgb(${Math.round(lerp(150, 235, heat))},${Math.round(lerp(60, 120, heat))},40)` : IRON;
        const steelC = s.forge ? `rgb(255,${Math.round(lerp(170, 220, heat))},90)` : s.quench ? `rgb(${Math.round(lerp(230, 240, cool))},${Math.round(lerp(120, 246, cool))},${Math.round(lerp(60, 252, cool))})` : STEEL;
        poly([[X, Y], [X + W, Y], [X + W, Y + H * .72], [X, Y + H * .72]], s.quench ? `rgb(${Math.round(lerp(220, 92, cool))},${Math.round(lerp(110, 97, cool))},${Math.round(lerp(50, 104, cool))})` : ironC);
        poly([[X, Y + H * .72], [X + W, Y + H * .72], [X + W, Y + H], [X + 80, Y + H]], steelC);
        if (s.forge) { const q = loop(.9); if (q < .12) { const r = rnd(Math.floor(FR / 27) + 1); for (let i = 0; i < 26; i++) { const a2 = r() * Math.PI, R = 60 + r() * 220; x.fillStyle = 'rgba(255,200,90,.9)'; x.fillRect(X + W / 2 + Math.cos(a2) * R, Y - Math.sin(a2) * R * .7, 5, 5); } }
          x.save(); x.translate(X + W / 2, Y - 40 - (q < .12 ? 0 : Math.sin((q - .12) / .88 * Math.PI) * 120)); rr(-90, -60, 180, 60, 10, '#3A3F45'); rr(-14, -60, 28, -160, 6, '#5C3F24'); x.restore(); }
        if (s.quench) { rr(X - 60, Y + H * .55, W + 120, 260, 12, 'rgba(90,130,160,.55)'); for (let i = 0; i < 10; i++) { const q = loop(2, i * .37), sx = X + 60 + i * 72; alpha((1 - q) * (1 - cool * .7) * .7, () => ln([[sx, Y - q * 160], [sx + Math.sin(q * 6 + i) * 20, Y - 40 - q * 200]], 'rgba(235,235,235,.7)', 8)); } }
      });
      const tg = (t, Y2, hi, i) => { const ka = rise(u, .6 + i * .4); txt(t[0], X + W + 50, Y2, { s: 42, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'bt' + i }); if (t[1]) txt(t[1], X + W + 50, Y2 + 46, { s: 28, c: C.dim, al: 'left', a: ka, shadow: 8, id: 'bs' + i }); };
      if (s.tags !== false) { tg(['鉄', '軟らかく粘り強い'], Y + 70, s.hi === 0, 0); tg(['鋼', '硬く鋭い'], Y + H - 6, s.hi === 1, 1); }
      L.forEach(lab); return; }

    if (s.mode === 'grain') { const kk = rise(u, .05, .6), Y0 = 560, X0 = 300, X1 = 1620, bad = !!s.against && !s.cap, q = loop(4), bx = lerp(X1 - 160, X0 + 220, q);
      alpha(kk, () => { rr(X0, Y0, X1 - X0, 300, 6, HINOKI);
        for (let i = 0; i < 12; i++) { const yy = Y0 + 12 + i * 24; x.strokeStyle = 'rgba(140,96,52,.75)'; x.lineWidth = 4; x.beginPath();
          for (let p = X0; p <= X1; p += 20) { const tilt = s.against || s.cap ? (p - X0) * .06 : 0, y2 = yy + ((tilt + i * 24) % 300) - i * 24; const lift = bad && p < bx && p > bx - 220 && i < 2 ? (bx - p) * .5 : 0; x[p === X0 ? 'moveTo' : 'lineTo'](p, Math.min(Y0 + 296, Math.max(Y0 + 4, y2)) - lift); } x.stroke(); }
        x.save(); x.translate(bx, Y0 - 2); x.rotate(-.7); rr(-20, -260, 40, 260, 4, IRON); x.fillStyle = STEEL; x.fillRect(12, -260, 8, 260); if (s.cap) rr(-46, -240, 26, 228, 4, '#8D959D'); x.restore();
        const cy0 = Y0 - 60; if (bad) { const r = rnd(Math.floor(FR / 9)); for (let i = 0; i < 8; i++) { x.strokeStyle = 'rgba(200,150,90,.95)'; x.lineWidth = 4; const px = bx - 30 - r() * 200; x.beginPath(); x.moveTo(px, Y0); x.lineTo(px - 20 - r() * 30, Y0 - 20 - r() * 50); x.stroke(); } }
        else curl(bx - 40, cy0, 40, 1, 'rgba(250,236,206,.85)', 6); });
      arrow(1300, 940, 900, 940, GOLD, 7); L.forEach(lab); return; }

    if (s.mode === 'saw') { [0, 1].forEach(w => { const ka = rise(u, .15 + w * .5), Y = 430 + w * 320, hi = s.hi === undefined || s.hi === w, th = w === 0 ? 22 : 8, q = loop(2.4, w * .5);
        alpha(ka * (hi ? 1 : .5), () => { x.save(); x.translate(560, Y); const bend = w === 0 ? (q < .5 ? Math.sin(q * 2 * Math.PI) * 30 : 0) : 0; x.fillStyle = '#AEB6BE'; x.beginPath();
          for (let p = 0; p <= 900; p += 30) x.lineTo(p, -50 + Math.sin(p / 900 * Math.PI) * bend); for (let p = 900; p >= 0; p -= 30) x.lineTo(p, 50 + Math.sin(p / 900 * Math.PI) * bend); x.closePath(); x.fill();
          x.fillStyle = '#6E4A2A'; w === 0 ? rr(-160, -30, 160, 60, 14, '#6E4A2A') : rr(900, -30, 160, 60, 14, '#6E4A2A'); x.restore();
          rr(1560, Y - 70, 30, 140, 4, '#3A2A1A'); rr(1575 - th / 2, Y - 70, th, 140, 2, '#E9D4A8');
          arrow(w === 0 ? 900 : 1300, Y + 100, w === 0 ? 1300 : 900, Y + 100, hi ? GOLD : '#BBB', 7); });
        txt(w === 0 ? '押す' : '引く', 300, Y - 90, { s: 50, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'sw' + w });
        txt(w === 0 ? '曲がりやすい → 厚い刃' : 'ぴんと張る → 薄い刃', 420, Y - 94, { s: 30, c: C.dim, al: 'left', a: ka, shadow: 8, id: 'ss' + w });
        txt(w === 0 ? '切り口が太い' : '切り口が細い', 1660, Y + 10, { s: 30, c: hi ? C.text : C.dim, al: 'left', a: ka, shadow: 8, id: 'sk' + w }); });
      L.forEach(lab); return; }

    if (s.mode === 'branch') { const kk = rise(u, .05, .6), m1 = eo(seg(u, .3, 2)), m2 = eo(seg(u, 1.6, 3.6)), RX = 380, RY = 600;
      alpha(kk, () => { rr(RX - 150, RY - 50, 200, 100, 14, OAK); }); cap('台がんな', RX - 50, RY + 14, kk, { s: 38, id: 'br0', c: '#1A120A' });
      const n1 = 12, n2 = 26; let k2 = 0;
      for (let i = 0; i < n1; i++) { const Y = 310 + i * 52, X = 940; alpha(m1, () => ln([[RX + 50, RY], [lerp(RX + 50, X, m1), lerp(RY, Y, m1)]], 'rgba(232,194,90,.7)', 4));
        const nk = i < 2 ? 3 : 2; for (let j = 0; j < nk && k2 < n2; j++, k2++) { const Y2 = 300 + k2 * 22.5, X2 = 1460; alpha(m2, () => { ln([[X, Y], [lerp(X, X2, m2), lerp(Y, Y2, m2)]], 'rgba(255,255,255,.4)', 2); x.fillStyle = WOOD; x.fillRect(X2, Y2 - 6, 70 * m2, 12); }); }
        alpha(m1, () => { x.fillStyle = GOLD; x.beginPath(); x.arc(X, Y, 10, 0, Math.PI * 2); x.fill(); }); }
      txt('12の系統', 940, 920, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: m1, shadow: 10, id: 'b12' }); txt('26種類', 1500, 920, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: m2, shadow: 10, id: 'b26' });
      L.forEach(lab); return; }

    if (s.mode === 'flows') { const kk = rise(u, .05);
      [{ X: 540, n: '大陸の西側', t: '箱に刃を据えたかんな', w: 0 }, { X: 1380, n: '大陸の東側', t: '槍の穂先の形のかんな', w: 1 }].forEach((g, i) => { const ka = rise(u, .2 + i * .6), hi = s.hi === undefined || s.hi === i;
        alpha(ka * (hi ? 1 : .45), () => { rr(g.X - 300, 330, 600, 420, 24, 'rgba(20,16,12,.72)'); x.strokeStyle = hi ? GOLD : 'rgba(255,255,255,.3)'; x.lineWidth = 3; x.beginPath(); x.roundRect(g.X - 300, 330, 600, 420, 24); x.stroke();
          if (g.w === 0) { block(g.X - 130, 600, 260, 90, {}); board(g.X - 220, g.X + 220, 600, 26, WOOD, 2); }
          else { x.save(); x.translate(g.X - 200, 600); x.rotate(-.3); rr(0, -8, 380, 16, 8, '#6E4A2A'); x.fillStyle = '#A9B2BA'; x.beginPath(); x.moveTo(-4, -12); x.quadraticCurveTo(-70, -26, -130, 0); x.quadraticCurveTo(-70, 20, -4, 12); x.fill(); x.restore(); } });
        txt(g.n, g.X, 410, { s: 44, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'fn' + i }); txt(g.t, g.X, 710, { s: 32, c: C.text, al: 'center', a: ka, shadow: 8, id: 'ft' + i }); });
      if (s.japan) { const ka = rise(u, 1.4); alpha(ka, () => arrow(1380, 780, 1380, 850, GOLD, 7)); txt('日本はこちらの流れ', 1380, 910, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: ka, shadow: 10, id: 'fj' }); }
      L.forEach(lab); return; }

    if (s.mode === 'low') { [0, 1].forEach(w => { const ka = rise(u, .15 + w * .6), X = w ? 1380 : 540, hi = s.hi === undefined || s.hi === w;
        alpha(ka * (hi ? 1 : .45), () => { ln([[X - 340, 860], [X + 340, 860]], 'rgba(255,255,255,.35)', 3);
          if (w === 0) { const g = x.createLinearGradient(0, 760, 0, 860); g.addColorStop(0, '#C9A877'); g.addColorStop(1, '#8E6A40'); x.fillStyle = g; x.beginPath(); x.roundRect(X - 300, 770, 600, 90, 40); x.fill(); block(X - 60, 770, 170, 64, { flip: 1 }); arrow(X + 200, 700, X - 140, 700, hi ? GOLD : '#BBB', 7); }
          else { rr(X - 280, 560, 560, 40, 6, '#7A5532'); rr(X - 260, 600, 30, 260, 4, '#5C3F24'); rr(X + 230, 600, 30, 260, 4, '#5C3F24'); board(X - 260, X + 260, 530, 30, WOOD, 5); block(X - 60, 530, 170, 64, { flip: 1 }); arrow(X + 200, 440, X - 140, 440, hi ? GOLD : '#BBB', 7); } });
        txt(w ? '高い作業台' : '地面近くの材木', X, 330, { s: 44, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'lw' + w });
        if (s.subs) txt(s.subs[w], X, 380, { s: 30, c: C.dim, al: 'center', a: ka, shadow: 8, id: 'lws' + w }); });
      L.forEach(lab); return; }

    if (s.mode === 'tools') { const T = [{ n: 'のこぎり' }, { n: 'かんな' }, { n: 'のみ' }, { n: 'けびき' }];
      T.forEach((t, i) => { const ka = rise(u, .2 + i * .4), X = 360 + i * 400, Y = 560, hi = s.hi === undefined || (Array.isArray(s.hi) ? s.hi.includes(i) : s.hi === i), q = loop(2.4, i * .3), dx = -ss(q < .7 ? q / .7 : 1 - (q - .7) / .3) * 70;
        alpha(ka * (hi ? 1 : .45), () => { rr(X - 170, Y - 210, 340, 400, 20, 'rgba(20,16,12,.7)'); x.save(); x.translate(X + dx, Y);
          if (i === 0) { x.fillStyle = '#AEB6BE'; x.fillRect(-120, -30, 200, 60); rr(80, -16, 80, 32, 8, '#6E4A2A'); }
          if (i === 1) { block(-90, 30, 180, 70, { flip: 1 }); }
          if (i === 2) { rr(-130, -10, 120, 20, 4, '#AEB6BE'); rr(-10, -16, 140, 32, 8, '#6E4A2A'); }
          if (i === 3) { rr(-110, -40, 60, 80, 6, '#B48A58'); rr(-60, -10, 190, 20, 4, '#8E6A40'); x.fillStyle = '#ddd'; x.fillRect(120, 8, 6, 20); }
          x.restore(); arrow(X + 80, Y + 120, X - 80, Y + 120, hi ? GOLD : '#BBB', 6); });
        txt(t.n, X, Y - 130, { s: 42, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'tn' + i }); });
      txt('← 手前に引いて使う', 960, 860, { s: 36, c: GOLD, al: 'center', a: rise(u, 1.8), shadow: 8, id: 'tt' });
      L.forEach(lab); return; }
    L.forEach(lab);
  },
