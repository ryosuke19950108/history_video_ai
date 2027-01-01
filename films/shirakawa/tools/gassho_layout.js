  gassho(u, s, d) { // this film: schematics of a gassho-zukuri farmhouse (no figures). modes
    // 'pitch' (roof angles: ordinary thatch ~45° vs gassho ~60°; trend → old gentle … new steep), 'section' (cross-section: living floor, attic floors, under-floor pit; hi),
    // 'frame' (stage 1 two logs → 2 pointed foot in a socket → 3 tied with rope and neso → 4 lattice → 5 thatch), 'sew' (needle through the thatch and back, outside ↔ inside),
    // 'glass' (the glass-rod test: layers 1 / 2 / 3; water runs along the gaps), 'drop' (a drop clings, grows, falls into the gap below, runs down the slope),
    // 'orient' (village from above: ridges north–south, morning / afternoon sun on each face, the valley wind), 'snow' (snow slides off a steep roof, stays on a gentle one),
    // 'ensho' (saltpetre: stage 1 pit layers, 2 years, 3 wash out, 4 boil → crystals), 'yui' (houses help each other in turn)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const THATCH = '#B49A5E', THATCH2 = '#8E7845', THATCHD = '#6E5C33', WOOD = '#7A5632', WOOD2 = '#5E4226', ROPE = '#C8B07A', GLASS = 'rgba(200,230,245,.55)', WATER = '#6FB3DE', SNOW = '#F2F5F8', GOLD = '#E8C25A', RED = '#C0574A', SOIL = '#5B4632', SKY = '#7FB6D9';
    const t = FR / 30;
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; x.lineJoin = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 42, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'left', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'left') => txt(tx, X, Y, { s: 30, c: C.dim, al, a, shadow: 8, id });
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 6) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; x.fillStyle = col; x.beginPath(); x.moveTo(x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6); x.lineTo(x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h); x.lineTo(x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h); x.closePath(); x.fill(); };
    const dot = (X, Y, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); };
    const rad = a => a * Math.PI / 180;
    // a house in side view: ground Y, centre cx, half-width hw, pitch (deg), thatch thickness th
    const house = (cx, Y, hw, deg, o = {}) => { const h = hw * Math.tan(rad(deg)), wallH = o.wall ?? 90, top = Y - wallH - h;
      fill(cx - hw * .82, Y - wallH, hw * 1.64, wallH, o.wallCol || '#4A3A2A'); x.strokeStyle = 'rgba(20,14,8,.8)'; x.lineWidth = 2; x.strokeRect(cx - hw * .82, Y - wallH, hw * 1.64, wallH);
      poly([[cx - hw - 20, Y - wallH + 10], [cx, top - 12], [cx + hw + 20, Y - wallH + 10], [cx + hw + 20, Y - wallH + 26], [cx - hw - 20, Y - wallH + 26]], o.col || THATCH, 'rgba(40,30,12,.9)', 2);
      for (let i = 1; i < 9; i++) { const f = i / 9; ln([[cx - (hw + 10) * (1 - f), Y - wallH + 14 - (h + 20) * f], [cx - (hw + 10) * (1 - f) + 30, Y - wallH + 18 - (h + 20) * f]], 'rgba(90,70,30,.5)', 2); ln([[cx + (hw + 10) * (1 - f), Y - wallH + 14 - (h + 20) * f], [cx + (hw + 10) * (1 - f) - 30, Y - wallH + 18 - (h + 20) * f]], 'rgba(90,70,30,.5)', 2); }
      return { top, h, wallH }; };
    const L = s.labels || [];
    L.forEach((l, i) => { const ka = rise(u, l.t ?? (.5 + i * .3)); T2(l.text, l.x, l.y, ka, { s: l.s || 40, c: l.hi ? C.gold : C.text, al: l.al, id: 'lb' + i }); if (l.sub) S2(l.sub, l.x, l.y + 46, ka, 'ls' + i, l.al || 'left'); });

    if (s.mode === 'pitch') {
      const Y = 840; ln([[80, Y], [1840, Y]], 'rgba(200,190,160,.5)', 3);
      if (s.trend) { [[40, '古い家'], [50, ''], [58, '新しい家']].forEach(([dg, lab], i) => { const k = rise(u, .2 + i * .4); alpha(k, () => house(420 + i * 540, Y, 200, dg)); T2(lab, 420 + i * 540, Y + 70, k, { al: 'center', id: 'tr' + i, s: 38 }); });
        alpha(rise(u, 1.4), () => arrow(300, 330, 1620, 330, 'rgba(232,194,90,.8)', 6)); T2(s.trendText || '新しい家ほど屋根が急になる傾向', 960, 290, rise(u, 1.4), { al: 'center', c: C.gold, id: 'trt' }); }
      else { const a1 = rise(u, .2), a2 = rise(u, .8);
        alpha(a1, () => { const r = house(520, Y, 300, 40); x.save(); x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(520 - 300 - 20, Y - 90 + 10, 120, -rad(40), 0); x.stroke(); x.restore(); });
        alpha(a2, () => { const r = house(1360, Y, 260, 60, { col: '#C2A868' }); x.save(); x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(1360 - 260 - 20, Y - 90 + 10, 120, -rad(60), 0); x.stroke(); x.restore(); });
        T2('多くの農家', 520, Y + 70, a1, { al: 'center', id: 'p1' }); S2('45度より緩やか', 520, Y + 116, a1, 'p1s', 'center'); T2('合掌造り', 1360, Y + 70, a2, { al: 'center', c: C.gold, id: 'p2' }); S2('60度近くまで切り立つ', 1360, Y + 116, a2, 'p2s', 'center'); }
      S2('屋根の勾配（模式図）', 80, 1000, rise(u, .3), 'pn');
    }

    if (s.mode === 'section') { // a cross-section: living floor with hearth, attic floors narrowing upward, pit under the floor
      const cx = 960, Y = 800, hw = 340, deg = 58, h = hw * Math.tan(rad(deg)), wallH = 130, top = Y - wallH - h; const hi = s.hi;
      alpha(1, () => { poly([[cx - hw - 30, Y - wallH + 10], [cx, top - 20], [cx + hw + 30, Y - wallH + 10], [cx + hw - 20, Y - wallH + 44], [cx, top + 40], [cx - hw + 20, Y - wallH + 44]].map(([p, q], i) => i >= 3 ? [p + (cx - p) * .12, q + (i === 4 ? 60 : 30)] : [p, q]), THATCH, 'rgba(40,30,12,.9)', 3);
        fill(cx - hw * .9, Y - wallH, hw * 1.8, wallH, '#3E3124'); x.strokeStyle = 'rgba(20,14,8,.9)'; x.lineWidth = 3; x.strokeRect(cx - hw * .9, Y - wallH, hw * 1.8, wallH); });
      const floors = [Y - wallH - 8, Y - wallH - h * .36, Y - wallH - h * .62, Y - wallH - h * .84];
      floors.slice(1).forEach((fy, i) => { const w = (Y - wallH + 44 - fy) / Math.tan(rad(deg)); const k = rise(u, .3 + i * .2); alpha(k, () => { const xl = cx - (hw - 20) + w * .98, xr = cx + (hw - 20) - w * .98; fill(xl, fy - 8, xr - xl, 12, WOOD); if (hi === 'attic' || hi === 'silk') for (let q = xl + 30; q < xr - 30; q += 60) fill(q, fy - 30, 40, 6, hi === 'silk' ? '#E5DDB8' : 'rgba(229,221,184,.5)'); }); });
      alpha(rise(u, .2), () => { fill(cx - 60, Y - 40, 120, 18, '#2A2016'); for (let q = 0; q < 3; q++) { const f = (t * .4 + q / 3) % 1; alpha((1 - f) * .6, () => dot(cx + Math.sin(f * 6 + q) * 30, Y - 60 - f * (wallH + h * .6), 20 + f * 30, 'rgba(190,190,190,.45)')); } dot(cx, Y - 48, 12, '#E8733A'); });
      if (hi === 'pit') alpha(rise(u, .4), () => { fill(cx - 300, Y, 600, 120, SOIL); [['#6E5A3E', 0], ['#4E6A30', 1], ['#6E5A3E', 2], ['#3F3A2A', 3]].forEach(([c, j]) => fill(cx - 280, Y + 10 + j * 26, 560, 22, c)); x.strokeStyle = GOLD; x.lineWidth = 4; x.strokeRect(cx - 300, Y, 600, 120); });
      const lab = (tx, sub, X, yy, key, al = 'left') => { const on = !hi || hi === key; T2(tx, X, yy, rise(u, .6) * (on ? 1 : .45), { c: hi === key ? C.gold : C.text, id: 'sl' + key, s: 38, al }); if (sub) S2(sub, X, yy + 42, rise(u, .6) * (on ? 1 : .45), 'ss' + key, al); };
      lab('屋根裏', s.atticSub || '何層にも重なる', cx + hw - 40, floors[2] - 20, 'attic'); lab('住まい', '囲炉裏のある部屋', cx + hw + 40, Y - 60, 'living');
      if (hi === 'silk') lab('蚕の棚', '', cx - hw - 60, floors[1] - 20, 'silk', 'right');
      if (hi === 'pit') lab('床下の穴', '塩硝づくり', cx + 340, Y + 60, 'pit');
      if (hi === 'smoke') { T2('煙と熱が昇る', cx - hw - 60, floors[1], rise(u, .6), { c: C.gold, al: 'right', id: 'smk', s: 38 }); }
      S2('合掌造りの断面（模式図）', 80, 1000, rise(u, .3), 'sn');
    }

    if (s.mode === 'frame') { // the roof frame, built by the villagers
      const st = s.stage ?? 1, cx = 960, Y = 860, hw = 330, deg = 58, h = hw * Math.tan(rad(deg)); const L_ = [cx - hw, Y], R_ = [cx + hw, Y], Tp = [cx, Y - h];
      alpha(1, () => { fill(cx - hw - 80, Y, 2 * hw + 160, 34, WOOD2); x.strokeStyle = 'rgba(20,14,8,.9)'; x.lineWidth = 2; x.strokeRect(cx - hw - 80, Y, 2 * hw + 160, 34); });
      T2('1階の骨組み（大工）', cx, Y + 80, rise(u, .1), { al: 'center', s: 34, id: 'f0', c: C.dim });
      const k1 = st === 1 ? eo(seg(u, .2, 1.4)) : 1; const log = (A, a) => { const P = [A, [A[0] + (Tp[0] - A[0]) * a, A[1] + (Tp[1] - A[1]) * a]]; ln(P, WOOD2, 30); ln(P, WOOD, 22); };
      log(L_, k1); log(R_, k1);
      if (st >= 4) { const k = st === 4 ? eo(seg(u, .2, 1.8)) : 1; for (let i = 1; i < 9; i++) { const f = i / 9; if (f > k) break; const yy = Y - h * f, xw = hw * (1 - f); ln([[cx - xw - 10, yy], [cx + xw + 10, yy]], '#8C6A40', 9); } }
      if (st >= 2) { const kf = st === 2 ? rise(u, .3) : 1; alpha(kf, () => { [L_, R_].forEach(([px, py], j) => { x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(px, py + 6, 46, 0, Math.PI * 2); x.stroke(); poly([[px - 14, py - 10], [px + 14, py - 10], [px, py + 22]], WOOD, 'rgba(20,14,8,.9)'); }); });
        if (st === 2) { T2('根元は鉛筆のように細く削る', 960, 250, kf, { al: 'center', c: C.gold, id: 'f2' }); S2('受け木の穴に差し込むだけ（固めない）', 960, 296, kf, 'f2s', 'center'); } }
      if (st >= 3) { const kt = st === 3 ? rise(u, .3) : 1; alpha(kt, () => { [[cx, Y - h + 20], [cx - hw * .5, Y - h * .5], [cx + hw * .5, Y - h * .5]].forEach(([p, q]) => { for (let r = 0; r < 4; r++) ln([[p - 22, q - 14 + r * 9], [p + 22, q - 4 + r * 9]], r % 2 ? ROPE : '#6F7B3C', 5); }); });
        if (st === 3) { T2('縄とネソ（マンサクの若い枝）で縛る', 960, 250, kt, { al: 'center', c: C.gold, id: 'f3' }); S2('乾けばかたく締まる', 960, 296, kt, 'f3s', 'center'); } }
      if (st === 4) T2('細い丸太を渡して格子に', 960, 250, rise(u, .3), { al: 'center', c: C.gold, id: 'f4' });
      if (st >= 5) { const kk = eo(seg(u, .2, 2.4)); alpha(1, () => { for (let i = 0; i < 12; i++) { const f = i / 12; if (f > kk) break; const yy = Y - h * f, xw = hw * (1 - f); poly([[cx - xw - 40, yy + 20], [cx - xw + 40 - 0, yy - h / 12 + 10], [cx - xw + 100, yy - h / 12 + 24], [cx - xw + 20, yy + 34]], THATCH, 'rgba(40,30,12,.7)'); poly([[cx + xw + 40, yy + 20], [cx + xw - 40, yy - h / 12 + 10], [cx + xw - 100, yy - h / 12 + 24], [cx + xw - 20, yy + 34]], THATCH, 'rgba(40,30,12,.7)'); } });
        T2('軒先から上へ上へと茅を並べる', 960, 250, rise(u, .3), { al: 'center', c: C.gold, id: 'f5' }); }
      if (st === 1) { T2('2本の丸太の頭を合わせ、三角に立てる', 960, 250, rise(u, .3), { al: 'center', c: C.gold, id: 'f1' }); }
      S2('大屋根の骨組み（模式図）', 80, 1000, rise(u, .3), 'fn');
    }

    if (s.mode === 'sew') { // a cut through the thatch: the needle goes in from outside, the rope is looped round a pole inside, and sent back out
      const an = rad(-58), X0 = 520, Y0 = 820, Lg = 900, th = 170; const ux = Math.cos(an), uy = Math.sin(an), nx = -uy, ny = ux; // along the slope / into the roof
      const P = (a, b) => [X0 + ux * a + nx * b, Y0 + uy * a + ny * b];
      poly([P(0, 0), P(Lg, 0), P(Lg, th), P(0, th)], THATCH, 'rgba(40,30,12,.9)', 2);
      for (let i = 0; i < 40; i++) ln([P(i * 22, 8), P(i * 22 + 60, th - 8)], 'rgba(90,70,30,.45)', 2);
      [300, 600].forEach(a => { const [p, q] = P(a, th + 24); dot(p, q, 18, WOOD); }); const [op, oq] = P(300, -22); ln([P(160, -20), P(460, -20)], '#8C6A40', 12);
      const ph = (t * .35) % 1; const depth = ph < .5 ? ph * 2 : 2 - ph * 2; const [a0, b0] = P(300, -140 + depth * (th + 200)); const [a1, b1] = P(300, -140);
      ln([[a1, b1], [a0, b0]], ROPE, 5); ln([[a0 - ux * 10, b0 - uy * 10], [a0 + nx * 70, b0 + ny * 70]], '#D9D2C2', 10);
      T2('外', P(0, -160)[0] - 30, P(0, -160)[1], rise(u, .2), { id: 'so', s: 44, al: 'right' }); T2('屋根裏', P(Lg, th + 120)[0], P(Lg, th + 120)[1], rise(u, .2), { id: 'si', s: 44 });
      T2('大きな木の針で縄を刺し通す', 1300, 330, rise(u, .4), { id: 'st', c: C.gold }); S2('裏で骨組みに回し、外へ突き返す', 1300, 376, rise(u, .8), 'ss');
      S2('茅を縫いとめる（模式図）', 80, 1000, rise(u, .3), 'sn');
    }

    if (s.mode === 'glass' || s.mode === 'drop') { // glass rods in layers, tilted; water gathers in the gaps and runs down along them
      const layers = s.mode === 'drop' ? 2 : (s.layers ?? 1), an = rad(-24), cx = 960, cy = 560, r = s.mode === 'drop' ? 44 : 24, gap = s.mode === 'drop' ? 14 : 8;
      x.save(); x.translate(cx, cy); x.rotate(an);
      const rows = []; for (let j = 0; j < layers; j++) { const yy = -(layers - 1) * (r * 1.8) / 2 + j * r * 1.8; const off = (j % 2) * (r + gap / 2); const n = s.mode === 'drop' ? 7 : 18; for (let i = 0; i < n; i++) rows.push([-((n - 1) * (2 * r + gap)) / 2 + i * (2 * r + gap) + off, yy, j]); }
      rows.forEach(([p, q]) => { x.fillStyle = GLASS; x.beginPath(); x.arc(p, q, r, 0, Math.PI * 2); x.fill(); x.strokeStyle = 'rgba(230,245,255,.8)'; x.lineWidth = 2; x.stroke(); });
      if (s.mode === 'glass') { const k = rise(u, .6); if (layers === 1) { for (let q = 0; q < 10; q++) { const f = (t * .7 + q / 10) % 1; alpha(k, () => dot(-380 + q * 80, -120 + f * 320, 7, WATER)); } }
        else { alpha(k, () => { const j = layers - 1; rows.filter(rr => rr[2] === 1).forEach(([p, q], i) => { if (i % 2 === 0) { x.fillStyle = 'rgba(111,179,222,.85)'; x.beginPath(); x.ellipse(p - r - gap / 2, q - r * .3, gap * 1.2, r * .55, 0, 0, Math.PI * 2); x.fill(); } }); for (let q = 0; q < 8; q++) { const f = (t * .35 + q / 8) % 1; dot(-420 + f * 840, r * 1.8 * (layers - 1) / 2 - r * .9, 8, 'rgba(111,179,222,.95)'); } }); } }
      if (s.mode === 'drop') { const ph = (t * .4) % 1; const rows1 = rows.filter(rr => rr[2] === 0), rows2 = rows.filter(rr => rr[2] === 1); const [p0, q0] = rows1[3]; const [p2, q2] = rows2[2];
        if (ph < .35) { const g = 6 + ph / .35 * 14; dot(p0, q0 - r - g * .6, g, WATER); } else if (ph < .55) { const f = (ph - .35) / .2; dot(p0 + (p2 + r + gap / 2 - p0) * f, q0 - r + (q2 - r * .2 - q0 + r) * f, 16, WATER); }
        else { const f = (ph - .55) / .45; x.fillStyle = 'rgba(111,179,222,.9)'; x.beginPath(); x.ellipse(p2 + r + gap / 2 + f * 320, q2 - r * .2, gap * 1.6, r * .5, 0, 0, Math.PI * 2); x.fill(); } }
      x.restore();
      const TX = s.mode === 'drop' ? [s.title || '雨粒は棒に貼りつき、棒と棒の間にとどまる', s.sub || '傾いていれば、隙間を伝って下の端へ'] : layers === 1 ? ['1層だけ', '水はほとんど下へ落ちる'] : layers === 2 ? ['2層', '隙間がごく狭ければ漏れない'] : ['3層', '1.5ミリほどの隙間でも防げた'];
      T2(TX[0], 960, 250, rise(u, .2), { al: 'center', c: C.gold, id: 'gt' }); S2(TX[1], 960, 900, rise(u, .7), 'gs', 'center');
      S2(s.mode === 'drop' ? '水の動き（模式図）' : 'ガラス棒の実験（模式図）', 80, 1000, rise(u, .3), 'gn');
    }

    if (s.mode === 'orient') { // seen from above: houses with ridges running north–south; east face gets morning sun, west face afternoon sun
      const sunA = s.sun ?? 'both'; alpha(1, () => { x.fillStyle = 'rgba(70,90,60,.5)'; x.fillRect(0, 220, 1920, 700); x.fillStyle = 'rgba(111,179,222,.45)'; x.beginPath(); x.moveTo(1500, 220); x.bezierCurveTo(1440, 500, 1560, 700, 1480, 920); x.lineTo(1580, 920); x.bezierCurveTo(1660, 700, 1540, 500, 1600, 220); x.closePath(); x.fill(); });
      const Hs = [[520, 380], [820, 360], [660, 620], [980, 600], [1220, 420], [1200, 700]];
      const ph = .5 - .5 * Math.cos(t * .8);
      Hs.forEach(([p, q], i) => { const k = rise(u, .1 + i * .1); alpha(k, () => { const w = 130, h = 190; poly([[p - w / 2, q - h / 2], [p, q - h / 2], [p, q + h / 2], [p - w / 2, q + h / 2]], `rgba(${180 + 50 * (1 - ph)},${154 + 40 * (1 - ph)},${94},1)`, 'rgba(40,30,12,.9)'); poly([[p, q - h / 2], [p + w / 2, q - h / 2], [p + w / 2, q + h / 2], [p, q + h / 2]], `rgba(${180 + 50 * ph},${154 + 40 * ph},${94},1)`, 'rgba(40,30,12,.9)'); ln([[p, q - h / 2], [p, q + h / 2]], '#5E4A22', 4); }); });
      const sx = 200 + ph * 1520; alpha(rise(u, .5), () => { x.save(); x.shadowColor = 'rgba(255,210,120,.9)'; x.shadowBlur = 40; dot(sx, 250 - Math.sin(ph * Math.PI) * 0, 34, '#FFD27A'); x.restore(); });
      T2('東', 120, 590, rise(u, .3), { id: 'oe', s: 40 }); T2('西', 1800, 590, rise(u, .3), { id: 'ow', s: 40, al: 'right' }); T2('北', 960, 250, rise(u, .3), { id: 'on', s: 36, al: 'center' });
      T2(s.title || '朝は東の面に、午後は西の面に日が当たる', 960, 980 - 40, rise(u, .6), { al: 'center', c: C.gold, id: 'ot', s: 38 });
      if (s.wind) { const kw = rise(u, 1.2); alpha(kw, () => { for (let q = 0; q < 3; q++) { const f = (t * .5 + q / 3) % 1; arrow(1380, 240 + f * 600, 1380, 300 + f * 600, 'rgba(230,240,250,.8)', 6); } }); S2('谷を吹き抜ける風', 1250, 880, kw, 'owd', 'right'); }
      S2('上から見た集落（模式図）', 80, 1000, rise(u, .3), 'on2');
    }

    if (s.mode === 'snow') { // snow piles on a gentle roof; slides off a steep one
      const Y = 840; ln([[80, Y], [1840, Y]], 'rgba(200,190,160,.5)', 3); const ph = (t * .25) % 1;
      const a = house(520, Y, 300, 30), b = house(1360, Y, 240, 60, { col: '#C2A868' });
      alpha(1, () => { const h = 300 * Math.tan(rad(30)); poly([[520 - 320, Y - 80], [520, Y - 90 - h - 10], [520 + 320, Y - 80], [520 + 320, Y - 140], [520, Y - 90 - h - 70], [520 - 320, Y - 140]], SNOW, 'rgba(200,210,220,.9)'); });
      const h2 = 240 * Math.tan(rad(60)); alpha(1, () => { const f = ph; const P0 = [1360, Y - 90 - h2], P1 = [1360 + 260, Y - 80]; const sx = P0[0] + (P1[0] - P0[0]) * f, sy = P0[1] + (P1[1] - P0[1]) * f; poly([[sx - 40, sy - 10], [sx + 30, sy + 40], [sx + 10, sy + 60], [sx - 60, sy + 10]], SNOW); if (f > .8) dot(1660, Y - 20, 30 * (f - .8) * 5, SNOW); });
      for (let q = 0; q < 30; q++) { const f = (t * .15 + q / 30) % 1; dot((q * 137) % 1920, 220 + f * 620, 4, 'rgba(240,245,250,.7)'); }
      T2('緩やかな屋根', 520, Y + 70, 1, { al: 'center', id: 'n1' }); S2('雪がたまり、重みがかかる', 520, Y + 116, 1, 'n1s', 'center'); T2('急な屋根', 1360, Y + 70, 1, { al: 'center', c: C.gold, id: 'n2' }); S2('雪が自分の重みで滑り落ちる', 1360, Y + 116, 1, 'n2s', 'center');
      S2('屋根と雪（模式図）', 80, 1000, rise(u, .3), 'nn');
    }

    if (s.mode === 'ensho') { // saltpetre under the floor
      const st = s.stage ?? 1, cx = 700, Y = 460;
      alpha(1, () => { fill(cx - 420, Y - 30, 840, 30, WOOD); x.strokeStyle = 'rgba(20,14,8,.9)'; x.lineWidth = 2; x.strokeRect(cx - 420, Y - 30, 840, 30); fill(cx - 360, Y, 720, 340, '#3B2E20'); });
      const layersC = [['土', '#6E5A3E'], ['ヨモギなどの草', '#4E6A30'], ['土', '#6E5A3E'], ['蚕のふん', '#3F3A2A'], ['土', '#6E5A3E'], ['草', '#4E6A30']];
      layersC.forEach(([nm, c], j) => { const k = st === 1 ? rise(u, .2 + j * .25) : 1; alpha(k, () => fill(cx - 340, Y + 290 - j * 50, 680, 46, c)); if (st === 1 && (j === 0 || j === 1 || j === 3)) T2(nm, cx + 380, Y + 330 - j * 50, k, { id: 'el' + j, s: 34 }); });
      if (st === 1) T2('囲炉裏のそばの床下に穴を掘り、重ねて入れる', 960, 300, rise(u, .1), { al: 'center', c: C.gold, id: 'e1', s: 40 });
      if (st === 2) { const k = eo(seg(u, .2, 3)); for (let q = 0; q < 40 * k; q++) dot(cx - 320 + (q * 97) % 640, Y + 40 + (q * 53) % 280, 4, 'rgba(245,245,235,.9)'); T2('何年も寝かせると、塩硝のもとが育つ', 960, 300, rise(u, .1), { al: 'center', c: C.gold, id: 'e2' }); }
      if (st === 3) { for (let q = 0; q < 10; q++) { const f = (t * .5 + q / 10) % 1; dot(cx - 300 + q * 66, Y + f * 340, 7, WATER); } alpha(rise(u, .3), () => arrow(cx + 380, Y + 300, cx + 560, Y + 300, 'rgba(111,179,222,.9)', 8)); T2('水で取り出す', 960, 300, rise(u, .1), { al: 'center', c: C.gold, id: 'e3' }); }
      if (st === 4) { const k = rise(u, .2); alpha(k, () => { fill(1340, 520, 300, 160, '#2E2A26'); x.strokeStyle = '#8A8580'; x.lineWidth = 4; x.strokeRect(1340, 520, 300, 160); for (let q = 0; q < 6; q++) { const f = (t * .6 + q / 6) % 1; alpha(1 - f, () => dot(1380 + q * 45, 500 - f * 120, 16, 'rgba(220,220,220,.5)')); } dot(1490, 720, 24, '#E8733A'); for (let q = 0; q < 8; q++) { x.save(); x.translate(1380 + q * 32, 640); x.rotate(q * .7); fill(-8, -14, 16, 28, '#F6F6F0'); x.restore(); } });
        T2('煮詰めて白い結晶に', 960, 300, k, { al: 'center', c: C.gold, id: 'e4' }); }
      S2('塩硝づくり（模式図）', 80, 1000, rise(u, .3), 'en');
    }

    if (s.mode === 'yui') { // houses taking turns: today the neighbour's roof, in a few years one's own
      const n = 6, cx = 960, cy = 580, R = 300; const turn = Math.floor(t * .5) % n;
      for (let i = 0; i < n; i++) { const an = -Math.PI / 2 + i * 2 * Math.PI / n, px = cx + Math.cos(an) * R * 1.5, py = cy + Math.sin(an) * R; const on = i === turn;
        alpha(rise(u, .1 + i * .1), () => { poly([[px - 60, py + 40], [px, py - 60], [px + 60, py + 40]], on ? '#D8BC72' : THATCH, on ? GOLD : 'rgba(40,30,12,.9)', on ? 5 : 2); fill(px - 44, py + 40, 88, 40, '#4A3A2A'); });
        if (!on) alpha(.8, () => { const tp = -Math.PI / 2 + turn * 2 * Math.PI / n; const tx_ = cx + Math.cos(tp) * R * 1.5, ty = cy + Math.sin(tp) * R; const f = .25, g = .72; arrow(px + (tx_ - px) * f, py + (ty - py) * f, px + (tx_ - px) * g, py + (ty - py) * g, 'rgba(232,194,90,.55)', 4); }); }
      T2(s.title || '結（ゆい）', cx, cy - 10, rise(u, .3), { al: 'center', c: C.gold, id: 'yt', s: 52 }); S2(s.sub || '今日は隣の家、いつかは自分の家', cx, cy + 40, rise(u, .6), 'ys', 'center');
    }
  },
