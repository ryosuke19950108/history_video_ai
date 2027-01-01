  kintai(u, s, d) { // this film: schematics of the Kintai Bridge (no figures). modes
    // 'bridge' (elevation: 4 stone piers, 3 arches, 2 end spans on posts; show[], hi 'arch'|'pier'|'ends'|'span'|'width'),
    // 'posts' (old bridge: many posts in the river catch driftwood), 'piertop' (boat-shaped pier from above, flow parts; stones),
    // 'stack' (迫り出し: n layers, each shifted 1/3 forward; wedge → gentler each layer; both → from both piers; key → 棟木),
    // 'bind' (close-up: だぼ, 鉄の帯, かすがい; hi), 'kuragi' (鞍木 + 助木 on the side; compare → with / without under load),
    // 'load' (loads flow along the arch into the piers), 'island' (wide river → islands + short bridges),
    // 'saruhashi' (cantilevers from rock cliffs; hi 'rock'), 'megane' (two stone arches; stage 1 reflection, 2 thrust balance, 3 chain),
    // 'skills' (four crafts: stone walls, bound columns, temple eaves, ship planks), 'pier53' (1953 pier: concrete core, stone facing)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const WOOD = '#C79A5B', WOOD2 = '#A97C43', WOODD = '#7E5A2E', STONE = '#9C978C', STONE2 = '#7D786E', WATER = '#3F6F8C', WATER2 = '#5D8FAD', IRON = '#34373B', GOLD = '#E8C25A', RED = '#C0574A', BLUE = '#7FB6D9', ROCK = '#6F6A60', GREEN = '#7E9350';
    const t = FR / 30;
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; x.lineJoin = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 42, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'left', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'left') => txt(tx, X, Y, { s: 30, c: C.dim, al, a, shadow: 8, id });
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 6) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; x.fillStyle = col; x.beginPath(); x.moveTo(x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6); x.lineTo(x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h); x.lineTo(x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h); x.closePath(); x.fill(); };
    // a timber seen from the side: from (ax,ay) along angle an (radians, up positive), length L, thickness T (drawn upward from the line)
    const beam = (ax, ay, an, L, T, col = WOOD, st = 'rgba(30,20,10,.85)') => { const c = Math.cos(an), s_ = Math.sin(an), nx = -s_, ny = -c; // normal pointing up on screen
      poly([[ax, ay], [ax + c * L, ay - s_ * L], [ax + c * L + nx * T, ay - s_ * L + ny * T], [ax + nx * T, ay + ny * T]], col, st, 2); };
    const water = (X0, X1, Y, a = 1, flow = 1) => alpha(a, () => { x.fillStyle = 'rgba(63,111,140,.55)'; x.fillRect(X0, Y, X1 - X0, 1080 - Y); for (let j = 0; j < 5; j++) { const yy = Y + 14 + j * 24; const off = ((t * 60 * flow) + j * 70) % 140; for (let q = X0 - 140 + off; q < X1; q += 140) ln([[Math.max(X0, q), yy], [Math.min(X1, q + 60), yy]], 'rgba(160,200,225,.35)', 3); } ln([[X0, Y], [X1, Y]], WATER2, 3); });
    const L = s.labels || [];
    L.forEach((l, i) => { const ka = rise(u, l.t ?? (.5 + i * .3)); T2(l.text, l.x, l.y, ka, { s: l.s || 40, c: l.hi ? C.gold : C.text, al: l.al, id: 'lb' + i }); if (l.sub) S2(l.sub, l.x, l.y + 46, ka, 'ls' + i, l.al || 'left'); });

    // ---- shared: the elevation of the whole bridge -------------------------------------------------------------
    const BR = { x0: 70, end: 236, pier: 56, arch: 370, top: 640, wl: 760, bed: 830, rise: 150 };
    const spans = () => { const o = []; let X = BR.x0; o.push(['end', X, X + BR.end]); X += BR.end; for (let i = 0; i < 3; i++) { o.push(['pier', X, X + BR.pier]); X += BR.pier; o.push(['arch', X, X + BR.arch]); X += BR.arch; } o.push(['pier', X, X + BR.pier]); X += BR.pier; o.push(['end', X, X + BR.end]); return o; };
    const archPath = (a, b, h, Y = BR.top) => { const pts = []; for (let i = 0; i <= 40; i++) { const f = i / 40; pts.push([a + (b - a) * f, Y - h * Math.sin(Math.PI * f)]); } return pts; };
    const drawPier = (X, w, a = 1, hi = false) => alpha(a, () => { poly([[X - 8, BR.bed], [X + w + 8, BR.bed], [X + w, BR.top + 6], [X, BR.top + 6]], STONE, hi ? GOLD : 'rgba(30,26,20,.8)', hi ? 5 : 2);
      for (let r = BR.top + 30; r < BR.bed; r += 28) ln([[X + 2, r], [X + w - 2, r]], 'rgba(40,36,30,.5)', 2); });
    const drawArch = (a, b, k = 1, hi = false) => { const P = archPath(a - 6, b + 6, BR.rise); const n = Math.max(2, Math.round(P.length * k)); const Q = P.slice(0, n);
      ln(Q, hi ? GOLD : WOOD2, 30); ln(Q, hi ? '#F3D98A' : WOOD, 20); ln(Q.map(([p, q]) => [p, q - 22]), 'rgba(60,40,20,.9)', 4); };
    const drawEnd = (a, b, k = 1, hi = false) => { alpha(k, () => { const P = archPath(a, b, 36); ln(P, hi ? GOLD : WOOD2, 18); ln(P, hi ? '#F3D98A' : WOOD, 10); for (let i = 1; i < 4; i++) { const px = a + (b - a) * i / 4; const py = BR.top - 36 * Math.sin(Math.PI * i / 4); ln([[px, py + 6], [px, BR.bed - 20]], hi ? GOLD : WOOD2, 10); } }); };

    if (s.mode === 'bridge') {
      const sh = s.show || ['piers', 'arches', 'ends'], hi = s.hi; const S = spans();
      water(0, 1920, BR.wl, rise(u, .02)); alpha(rise(u, .02), () => { x.fillStyle = 'rgba(70,60,45,.7)'; x.fillRect(0, BR.bed, 1920, 1080 - BR.bed); });
      let ai = 0, pi = 0;
      S.forEach(([ty, a, b]) => {
        if (ty === 'pier' && sh.includes('piers')) drawPier(a, b - a, rise(u, .1 + pi++ * .08), hi === 'pier');
        if (ty === 'arch' && sh.includes('arches')) { const k = seg(u, .5 + ai * .35, 1.3 + ai * .35); drawArch(a, b, eo(k), hi === 'arch' || (hi === 'span' && ai === 0)); ai++; }
        if (ty === 'end' && sh.includes('ends')) drawEnd(a, b, rise(u, 1.6), hi === 'ends');
      });
      if (hi === 'span') { const [, a, b] = S[2]; const k = rise(u, 1.2); alpha(k, () => { ln([[a, BR.top + 60], [b, BR.top + 60]], GOLD, 4); ln([[a, BR.top + 40], [a, BR.top + 80]], GOLD, 4); ln([[b, BR.top + 40], [b, BR.top + 80]], GOLD, 4); ln([[a, BR.top - BR.rise - 30], [b, BR.top - BR.rise - 30]], 'rgba(232,194,90,.5)', 2, [8, 8]); });
        T2(s.spanText || 'およそ35メートル', (a + b) / 2, BR.top - BR.rise - 90, k, { c: C.gold, al: 'center', s: 40, id: 'sp' }); S2(s.spanSub || '間に柱は1本もない', (a + b) / 2, BR.top - BR.rise - 44, k, 'sps', 'center'); }
      if (hi === 'width') { const k = rise(u, 1.2); alpha(k, () => { ln([[BR.x0, 330], [1850, 330]], GOLD, 4); ln([[BR.x0, 310], [BR.x0, 350]], GOLD, 4); ln([[1850, 310], [1850, 350]], GOLD, 4); }); T2(s.widthText || '川幅 およそ200メートル', 960, 310, k, { c: C.gold, al: 'center', s: 42, id: 'wd' }); }
      const names = s.names ?? true; if (names) { const k = rise(u, 2.0); const S2a = S;
        if (sh.includes('arches')) T2('木のアーチ（3つ）', (S2a[2][1] + S2a[6][2]) / 2, 420, k * (hi && hi !== 'arch' ? .55 : 1), { al: 'center', c: hi === 'arch' ? C.gold : C.text, id: 'na', s: 40 });
        if (sh.includes('piers')) T2('石の橋脚（4つ）', 960, 900, k * (hi && hi !== 'pier' ? .55 : 1), { al: 'center', c: hi === 'pier' ? C.gold : C.text, id: 'np', s: 40 });
        if (sh.includes('ends')) { T2('柱で支える反り橋', BR.x0 + BR.end / 2 + 40, 520, k * (hi && hi !== 'ends' ? .55 : 1), { al: 'center', c: hi === 'ends' ? C.gold : C.text, s: 32, id: 'ne' }); } }
      S2(s.note || '錦帯橋の側面（模式図・縮尺は正確ではない）', 80, 1000 - 0, rise(u, .3), 'bn');
    }

    if (s.mode === 'posts') { // a plain beam bridge on many posts; driftwood piles up against the posts, the water rises behind them
      const Y = 620, wl = 760; water(0, 1920, wl, 1, 1.6);
      const P = []; for (let X = 180; X <= 1740; X += 130) P.push(X);
      const tilt = s.fail ? eo(seg(u, 2.4, 4.2)) * .05 : 0;
      x.save(); x.translate(960, 830); x.rotate(tilt); x.translate(-960, -830);
      P.forEach(X => { fill(X - 9, Y, 18, 830 - Y, WOOD2); }); fill(120, Y - 26, 1680, 26, WOOD); ln([[120, Y - 26], [1800, Y - 26]], 'rgba(40,25,10,.9)', 3);
      x.restore();
      const pile = eo(seg(u, .6, 3.2)); P.forEach((X, i) => { const n = Math.round(pile * 5); for (let j = 0; j < n; j++) { const yy = wl - 6 - j * 10, ww = 60 + j * 8; alpha(.9, () => { x.save(); x.translate(X - 14 - ww / 2, yy); x.rotate(((i * 7 + j * 3) % 5 - 2) * .12); x.fillStyle = j % 2 ? '#5B4630' : '#6E5638'; x.fillRect(-ww / 2, -5, ww, 10); x.restore(); }); } });
      alpha(rise(u, .3), () => { for (let j = 0; j < 4; j++) arrow(60 + j * 30 - 200 + ((t * 120) % 400), wl + 40 + j * 40, 200 + j * 30 - 200 + ((t * 120) % 400), wl + 40 + j * 40, 'rgba(180,215,235,.8)', 5); });
      T2(s.title || '川の中の柱に流木がかかる', 960, 330, rise(u, .9), { al: 'center', id: 'pt', s: 46 }); S2(s.sub || '水の力が橋ごと押し流す', 960, 390, rise(u, 1.6), 'ps', 'center');
    }

    if (s.mode === 'piertop') { // seen from above: the pier's pointed prow parts the current; stones laid around the base
      const cx = 960, cy = 560; alpha(1, () => { x.fillStyle = 'rgba(63,111,140,.45)'; x.fillRect(0, 220, 1920, 700); });
      const k = rise(u, .2); const prow = [[cx - 420, cy], [cx - 250, cy - 95], [cx + 250, cy - 95], [cx + 420, cy], [cx + 250, cy + 95], [cx - 250, cy + 95]];
      if (s.stones) { const ks = rise(u, 1.0); alpha(ks, () => { for (let i = 0; i < 120; i++) { const an = i / 120 * Math.PI * 2, r = 1 + (i % 3) * .06; const px = cx + Math.cos(an) * 520 * r, py = cy + Math.sin(an) * 190 * r; x.fillStyle = i % 2 ? '#8E887C' : '#A39D90'; x.beginPath(); x.ellipse(px, py, 22, 14, an, 0, Math.PI * 2); x.fill(); } }); T2('川底に石を敷き詰める', cx, 860, ks, { al: 'center', c: C.gold, id: 'st' }); }
      alpha(k, () => poly(prow, STONE, 'rgba(30,26,20,.9)', 3));
      // flow lines bend round the prow
      const kf = rise(u, .6); alpha(kf, () => { for (let j = -4; j <= 4; j++) { if (j === 0) continue; const y0 = cy + j * 62; const pts = []; for (let X = 0; X <= 1920; X += 20) { const d_ = Math.abs(X - cx) < 520 ? Math.cos((X - cx) / 520 * Math.PI / 2) : 0; const push = Math.sign(j) * Math.max(0, 150 - Math.abs(j) * 18) * d_; pts.push([X, y0 + push]); } const dash = [40, 30]; x.save(); x.lineDashOffset = -t * 90; ln(pts, 'rgba(190,225,245,.75)', 4, dash); x.restore(); } });
      alpha(kf, () => arrow(80, cy, 340, cy, 'rgba(190,225,245,.9)', 8)); T2('流れ', 80, cy - 40, kf, { id: 'fl', s: 36 });
      T2('舟のように先をとがらせた橋脚', cx, 300, rise(u, .4), { al: 'center', id: 'pn', c: C.gold });
      S2('上から見た橋脚（模式図）', 80, 1000, rise(u, .3), 'pv');
    }

    if (s.mode === 'stack' || s.mode === 'stackboth') { // 迫り出し: timbers stacked, each shifted 1/3 forward; wedges make each layer lie flatter
      const n = s.n ?? 11, wedge = s.wedge ?? true, both = s.both ?? false, key = s.key ?? false;
      const Lb = 1, sh = 1 / 3, T = .14; const A = i => wedge ? (34 - 31 * i / 10) * Math.PI / 180 : 30 * Math.PI / 180;
      // chain in unit coordinates
      const chain = []; let sx = 0, sy = 0; for (let i = 0; i < 11; i++) { const an = A(i); chain.push([sx, sy, an]); const c = Math.cos(an), s_ = Math.sin(an); sx += c * sh + (-s_) * -T * 0; sy += s_ * sh + T; sx += -Math.sin(an) * 0; }
      const endX = chain[10][0] + Math.cos(A(10)) * Lb; const half = both ? 700 : 860; const sc = half / (endX + (both ? .3 : 0)); const X0 = both ? 960 - half - 40 : 300, Y0 = 820;
      const P = (ux, uy) => [X0 + ux * sc, Y0 - uy * sc];
      // pier
      poly([[X0 - 170, 1080], [X0 + 30, 1080], [X0 + 30, Y0 + 4], [X0 - 170, Y0 + 4]], STONE, 'rgba(30,26,20,.8)'); T2('橋脚', X0 - 70, Y0 + 80, rise(u, .1), { al: 'center', id: 'pr', s: 36 });
      if (both) { const XR = 1920 - X0; poly([[XR + 170, 1080], [XR - 30, 1080], [XR - 30, Y0 + 4], [XR + 170, Y0 + 4]], STONE, 'rgba(30,26,20,.8)'); }
      const per = s.per ?? .42, t0 = s.start ?? .3;
      const drawSide = (mir) => chain.forEach(([ux, uy, an], i) => { if (i >= n) return; const k = eo(seg(u, t0 + i * per, t0 + i * per + .35)); if (k <= 0) return;
        let [ax, ay] = P(ux, uy); let a2 = an; if (mir) { ax = 1920 - ax; a2 = Math.PI - an; }
        const drop = (1 - k) * 60; const col = i % 2 ? WOOD : '#D2A866'; alpha(k, () => beam(ax, ay - drop, a2, Lb * sc, T * sc, col));
        if (wedge && i > 0 && s.showWedge !== false) { const [px, py] = P(ux + Math.cos(an) * .75, uy + Math.sin(an) * .75); const wx = mir ? 1920 - px : px; alpha(k, () => poly([[wx, py - 2], [wx + (mir ? 26 : -26), py - 2], [wx, py - 14]], RED, 'rgba(40,10,10,.9)', 1.5)); } });
      drawSide(false); if (both) drawSide(true);
      if (key) { const kk = rise(u, s.keyAt ?? (t0 + n * per + .2)); const [ex, ey] = P(chain[10][0] + Math.cos(A(10)) * Lb, chain[10][1] + Math.sin(A(10)) * Lb); const w_ = 1920 - 2 * ex + 140;
        alpha(kk, () => { const yy = ey - T * sc * .2 - (1 - kk) * 50; poly([[960 - w_ / 2, yy], [960 + w_ / 2, yy], [960 + w_ / 2, yy - T * sc * 1.1], [960 - w_ / 2, yy - T * sc * 1.1]], GOLD, 'rgba(40,25,10,.9)', 2); });
        T2('棟木', 960, ey - T * sc * 1.1 - 40, kk, { al: 'center', c: C.gold, id: 'kw' }); }
      // labels
      const lab = s.lab ?? true; if (lab) {
        if (n >= 2 && !both) { const k = rise(u, t0 + per * 1.5); const [ax, ay] = P(chain[1][0], chain[1][1]); const [bx] = P(chain[0][0], 0); alpha(k, () => { ln([[bx, ay + 40], [ax, ay + 40]], GOLD, 3); }); T2('長さの3ぶんの1ずらす', bx, ay + 90, k, { c: C.gold, s: 34, id: 'l3' }); }
        if (wedge && n >= 3 && !both && s.showWedge !== false) { const k = rise(u, t0 + per * 3); T2('くさび', 1250, 470, k, { c: '#E58A7C', s: 40, id: 'lw' }); S2('挟むたびに傾きがゆるやかに', 1250, 516, k, 'lws'); }
        if (n >= 11 && !both) { const k = rise(u, t0 + per * 11); T2('11段で弓の線になる', 1250, 330, k, { c: C.gold, s: 44, id: 'l11' }); }
        if (!wedge) { const k = rise(u, t0 + per * Math.min(n, 6)); T2('重ねるだけでは まっすぐ斜めに伸びる', 960, 300, k, { al: 'center', s: 40, id: 'lnw' }); }
      }
      S2(s.note || '錦帯橋の迫り出しの模式図（縮尺・段数の角度は簡略化）', 330, 1000, rise(u, .3), 'sn');
    }

    if (s.mode === 'bind') { // close-up: three stacked timbers; dowels hidden between them, iron bands round them, staples across joints
      const X = 360, Y = 700, W = 1200, T = 110, hi = s.hi;
      [0, 1, 2].forEach(i => { const k = rise(u, .1 + i * .15); alpha(k, () => { const off = i * 140; poly([[X + off, Y - i * T], [X + off + W - 280, Y - i * T], [X + off + W - 280, Y - (i + 1) * T], [X + off, Y - (i + 1) * T]], i % 2 ? WOOD : '#D2A866', 'rgba(40,25,10,.9)', 3);
        for (let g = 0; g < 6; g++) ln([[X + off + 10, Y - i * T - 18 - g * 15], [X + off + W - 300, Y - i * T - 22 - g * 15]], 'rgba(90,60,25,.35)', 2); }); });
      const kd = rise(u, .8), dim = q => hi && hi !== q ? .4 : 1;
      alpha(kd * dim('dabo'), () => { [[560, 1], [820, 1], [700, 2], [960, 2]].forEach(([dx, lv]) => { x.save(); x.setLineDash([10, 6]); x.strokeStyle = hi === 'dabo' ? GOLD : '#F0E0C0'; x.lineWidth = 4; x.strokeRect(dx - 16, Y - lv * T - 34, 32, 68); x.restore(); }); });
      T2('だぼ（木の栓）', 360, Y - 3 * T - 150, kd * dim('dabo'), { c: hi === 'dabo' ? C.gold : C.text, id: 'bd' }); S2('木と木のすべりを止める', 360, Y - 3 * T - 104, kd * dim('dabo'), 'bds');
      const kb = rise(u, 1.5); alpha(kb * dim('band'), () => { [1080, 1180].forEach(bx => { poly([[bx, Y + 14], [bx + 34, Y + 14], [bx + 34, Y - 3 * T - 14], [bx, Y - 3 * T - 14]], hi === 'band' ? '#6B6F75' : IRON, hi === 'band' ? GOLD : 'rgba(0,0,0,.9)', hi === 'band' ? 4 : 2); }); });
      T2('鉄の帯', 1100, Y - 3 * T - 150, kb * dim('band'), { c: hi === 'band' ? C.gold : C.text, id: 'bb' }); S2('ぐるりと巻いて束ねる', 1100, Y - 3 * T - 104, kb * dim('band'), 'bbs');
      const kk = rise(u, 2.2); alpha(kk * dim('kasugai'), () => { [[470, 1], [640, 2], [900, 1]].forEach(([kx, lv]) => { const yy = Y - lv * T; ln([[kx - 8, yy + 30], [kx - 8, yy - 30], [kx + 52, yy - 30], [kx + 52, yy + 30]].map(([p, q]) => [p, q]), hi === 'kasugai' ? GOLD : '#2A2C30', 9); }); });
      T2('かすがい', 420, Y + 120, kk * dim('kasugai'), { c: hi === 'kasugai' ? C.gold : C.text, id: 'bk' }); S2('継ぎ目を縫いとめる鉄の金具', 420, Y + 166, kk * dim('kasugai'), 'bks');
      if (s.count) { const kc = rise(u, 2.8); T2('釘とかすがい 2万8000本あまり', 1500, Y + 140, kc, { al: 'center', c: C.gold, s: 40, id: 'bc' }); S2('平成の架け替え（5つの橋の合計）', 1500, Y + 186, kc, 'bcs', 'center'); }
      S2('重ねた木をつなぐ部材（模式図）', 80, 1000, rise(u, .3), 'bn');
    }

    if (s.mode === 'kuragi' || s.mode === 'compare') { // the side of one arch: V-shaped 鞍木 and thin 助木; compare: with / without, under the same load
      const one = (cx, w, h, opts, a) => alpha(a, () => { const Y = 720, a0 = cx - w / 2, b0 = cx + w / 2; const sag = opts.sag || 0;
        const P = archPath(a0, b0, h, Y).map(([p, q], i, A) => [p, q + sag * Math.sin(Math.PI * i / (A.length - 1))]);
        poly([[a0 - 60, 1080], [a0 + 10, 1080], [a0 + 10, Y + 6], [a0 - 60, Y + 6]], STONE); poly([[b0 + 60, 1080], [b0 - 10, 1080], [b0 - 10, Y + 6], [b0 + 60, Y + 6]], STONE);
        ln(P, WOOD2, 44); ln(P, WOOD, 32); ln(P.map(([p, q]) => [p, q - 40]), 'rgba(60,40,20,.9)', 5);
        if (opts.suke) { const ks = opts.ks ?? 1; alpha(ks, () => ln(P.map(([p, q]) => [p, q + 30]), opts.hiS ? GOLD : '#B98E52', 10)); }
        if (opts.kura) { const kk = opts.kk ?? 1; alpha(kk, () => { for (let i = 4; i < 37; i += 4) { const [p1, q1] = P[i], [p2, q2] = P[i + 2], [p3, q3] = P[i + 4]; ln([[p1, q1 - 30], [p2, q2 + 40], [p3, q3 - 30]], opts.hiK ? GOLD : '#C9A062', 10); } }); }
        if (opts.faint) alpha(.5, () => { for (let i = 4; i < 37; i += 4) { const [p1, q1] = P[i], [p2, q2] = P[i + 2], [p3, q3] = P[i + 4]; ln([[p1, q1 - 30], [p2, q2 + 40], [p3, q3 - 30]], 'rgba(232,194,90,.6)', 4, [10, 8]); } });
        if (opts.load) { for (let j = -2; j <= 2; j++) { const [p, q] = P[20 + j * 5]; arrow(p, q - 170, p, q - 60, 'rgba(232,194,90,.85)', 6); } }
      });
      if (s.mode === 'kuragi') { const kk = rise(u, .9), ks = rise(u, 1.7);
        one(960, 1300, 260, { kura: true, suke: true, kk, ks, hiK: s.hi === 'kuragi', hiS: s.hi === 'suke' }, 1);
        T2('鞍木', 960, 300, kk * (s.hi === 'suke' ? .5 : 1), { al: 'center', c: s.hi === 'kuragi' ? C.gold : C.text, id: 'kk', s: 48 }); S2('V字の形に並ぶ木', 960, 350, kk * (s.hi === 'suke' ? .5 : 1), 'kks', 'center');
        T2('助木', 1520, 650, ks * (s.hi === 'kuragi' ? .5 : 1), { c: s.hi === 'suke' ? C.gold : C.text, id: 'ks', s: 44 }); S2('骨組みに沿わせた細い木', 1520, 696, ks * (s.hi === 'kuragi' ? .5 : 1), 'kss');
        if (s.later) { const kl = rise(u, 2.4); S2('創建からおよそ10年後に考え出され、次の架け替えで加えられた', 960, 880, kl, 'kl', 'center'); }
      } else { const osc = .5 + .5 * Math.sin(t * 2.2); const k2 = rise(u, .8), kl = rise(u, 1.6);
        one(500, 760, 200, { kura: true, suke: true, load: kl > .5, sag: kl * 10 * osc }, rise(u, .1)); one(1420, 760, 200, { faint: true, load: kl > .5, sag: kl * 28 * osc }, k2);
        T2('鞍木・助木あり', 500, 330, rise(u, .1), { al: 'center', id: 'c1' }); T2('外すと', 1420, 330, k2, { al: 'center', id: 'c2' });
        T2(s.big || '変形が2倍から3倍に', 1420, 880, kl, { al: 'center', c: C.gold, id: 'c3', s: 44 }); S2(s.small || '足した木は全体の重さのおよそ12パーセント', 500, 880, kl, 'c4', 'center'); }
      S2('アーチの側面（模式図）', 80, 1000, rise(u, .3), 'kn');
    }

    if (s.mode === 'load') { // the push of people on the deck runs along the arch into the piers; the timbers press together
      const Y = 760, a0 = 320, b0 = 1600, h = 320; const P = archPath(a0, b0, h, Y);
      poly([[a0 - 150, 1080], [a0 + 20, 1080], [a0 + 20, Y + 6], [a0 - 150, Y + 6]], STONE, 'rgba(30,26,20,.8)'); poly([[b0 + 150, 1080], [b0 - 20, 1080], [b0 - 20, Y + 6], [b0 + 150, Y + 6]], STONE, 'rgba(30,26,20,.8)');
      ln(P, WOOD2, 60); ln(P, WOOD, 46);
      const kl = rise(u, .4); alpha(kl, () => { for (let j = -3; j <= 3; j++) { const [p, q] = P[20 + j * 4]; arrow(p, q - 130, p, q - 50, 'rgba(232,194,90,.9)', 7); } });
      T2(s.top || '橋の上から押す力', 960, 260, kl, { al: 'center', c: C.gold, id: 'l1' });
      const kf = rise(u, 1.2); alpha(kf, () => { for (let side = 0; side < 2; side++) for (let q = 0; q < 6; q++) { const f = ((t * .35 + q / 6) % 1); const idx = side ? Math.round(20 + f * 20) : Math.round(20 - f * 20); const [p, qq] = P[Math.min(40, Math.max(0, idx))]; x.fillStyle = 'rgba(243,217,138,.95)'; x.beginPath(); x.arc(p, qq - 2, 11, 0, Math.PI * 2); x.fill(); } });
      const kp = rise(u, 2.0); alpha(kp, () => { arrow(a0 + 60, Y - 40, a0 - 40, Y + 60, RED, 9); arrow(b0 - 60, Y - 40, b0 + 40, Y + 60, RED, 9); });
      T2('木の中を伝わって橋脚へ', 960, 880, kf, { al: 'center', id: 'l2' }); S2(s.sub || '人が渡るほど、木と木は押し合い締まる', 960, 930, kp, 'l3', 'center');
      if (s.sand) { const ks = rise(u, 2.6); T2('1つのアーチが60トンの重さに耐えた', 960, 320, ks, { al: 'center', s: 38, id: 'l4' }); }
    }

    if (s.mode === 'island') { // plan view: one wide river; then small islands (piers) and short bridges from island to island
      const top = 380, bot = 760; alpha(1, () => { x.fillStyle = 'rgba(63,111,140,.55)'; x.fillRect(0, top, 1920, bot - top); x.fillStyle = 'rgba(120,110,80,.55)'; x.fillRect(0, 250, 1920, top - 250); x.fillRect(0, bot, 1920, 880 - bot); });
      const st = s.stage ?? 2;
      if (st === 1 || s.fail) { const k = eo(seg(u, .3, 1.6)); alpha(1, () => { const P = []; for (let i = 0; i <= 30; i++) { const f = i / 30 * k; P.push([960 + 110 * Math.sin(f * Math.PI), top - 20 + (bot - top + 40) * f]); } ln(P, 'rgba(232,194,90,.9)', 10, [24, 16]); }); T2('一度に越えるのは難しい', 1180, 570, rise(u, 1.2), { c: C.gold, id: 'i1' }); }
      if (st === 2) { const X = 960, ys = [top + 66, top + 160, top + 254, bot - 66].slice(0, 4);
        const Y = [top, top + 95, top + 190, top + 285, bot]; // islands as ovals between banks
        [0, 1, 2, 3].forEach(i => { const k = rise(u, .2 + i * .25); const cy = top + (bot - top) * (i + 1) / 5; alpha(k, () => { x.fillStyle = STONE; x.beginPath(); x.ellipse(X, cy, 90, 26, 0, 0, Math.PI * 2); x.fill(); x.strokeStyle = 'rgba(30,26,20,.8)'; x.lineWidth = 2; x.stroke(); }); });
        for (let i = 0; i < 5; i++) { const k = rise(u, 1.3 + i * .25); const y0 = i === 0 ? top - 10 : top + (bot - top) * i / 5 + 20, y1 = i === 4 ? bot + 10 : top + (bot - top) * (i + 1) / 5 - 20; alpha(k, () => { fill(X - 22, y0, 44, y1 - y0, i === 0 || i === 4 ? WOOD2 : WOOD); x.strokeStyle = 'rgba(40,25,10,.9)'; x.lineWidth = 2; x.strokeRect(X - 22, y0, 44, y1 - y0); }); }
        T2('川の中に小さな島をいくつも造る', 1100, 470, rise(u, .6), { c: C.gold, s: 40, id: 'i2' }); S2('島から島へ、順に橋を架ける', 1100, 520, rise(u, 1.6), 'i3'); }
      S2(s.note || '上から見た考え方（模式図）', 80, 1000, rise(u, .3), 'in');
    }

    if (s.mode === 'saruhashi') { // a deep gorge; timbers set into holes in the rock, each longer and further out; a short beam in the middle
      const Y = 440, gap = 760; const a0 = 960 - gap / 2, b0 = 960 + gap / 2;
      alpha(1, () => { poly([[0, 1080], [0, Y], [a0, Y], [a0 + 30, 700], [a0 - 20, 1080]], ROCK, 'rgba(20,18,14,.9)', 3); poly([[1920, 1080], [1920, Y], [b0, Y], [b0 - 30, 700], [b0 + 20, 1080]], ROCK, 'rgba(20,18,14,.9)', 3);
        for (let i = 0; i < 14; i++) { ln([[a0 - 40 - (i * 97) % 380, Y + 40 + (i * 53) % 500], [a0 - 10 - (i * 97) % 380, Y + 60 + (i * 53) % 500]], 'rgba(40,36,30,.6)', 3); ln([[b0 + 40 + (i * 97) % 380, Y + 40 + (i * 53) % 500], [b0 + 10 + (i * 97) % 380, Y + 60 + (i * 53) % 500]], 'rgba(40,36,30,.6)', 3); } });
      const n = 4, T = 30; for (let i = 0; i < n; i++) { const k = rise(u, .3 + i * .35); const out = 90 + i * 70, inn = 240; const yy = Y + 130 - i * T;
        alpha(k, () => { fill(a0 - inn, yy - T, inn + out, T, i % 2 ? WOOD : '#D2A866'); x.strokeStyle = 'rgba(40,25,10,.9)'; x.lineWidth = 2; x.strokeRect(a0 - inn, yy - T, inn + out, T); fill(b0 - out, yy - T, inn + out, T, i % 2 ? WOOD : '#D2A866'); x.strokeRect(b0 - out, yy - T, inn + out, T); }); }
      const km = rise(u, .3 + n * .35 + .2); const yT = Y + 130 - n * T; alpha(km, () => { fill(a0 + 90 + (n - 1) * 70 - 40, yT - 30, gap - 2 * (90 + (n - 1) * 70) + 80, 30, GOLD); });
      T2('猿橋（山梨）', 960, 250, rise(u, .1), { al: 'center', id: 's0', s: 46 }); S2(s.sub || '両岸から木を迫り出し、真ん中に橋を渡す', 960, 300, rise(u, .2), 's1', 'center');
      if (s.hi === 'rock') { const kr = rise(u, 1.2); alpha(kr, () => { for (let i = 0; i < n; i++) { const yy = Y + 130 - i * T; arrow(a0 - 160, yy - T - 60, a0 - 160, yy - T - 6, RED, 6); arrow(b0 + 160, yy - T - 60, b0 + 160, yy - T - 6, RED, 6); } x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(a0 - 250, Y - 20, 250, 170); x.strokeRect(b0, Y - 20, 250, 170); });
        T2('根元を岩が押さえる', 960, 880, kr, { al: 'center', c: C.gold, id: 's2' }); S2('錦川の河原に、そんな岩はない', 960, 930, rise(u, 2.0), 's3', 'center'); }
      S2('猿橋の組み方（模式図）', 80, 1000, rise(u, .3), 'sn');
    }

    if (s.mode === 'megane') { // two stone arches; their reflections make two circles; at the middle pier the two arches push against each other
      const st = s.stage ?? 1, Y = 600, R = 250, cxs = st === 3 ? [420, 960, 1500] : [700, 1220], r = st === 3 ? 210 : R;
      water(0, 1920, Y, 1, .5);
      const vous = (cx, rr, a = 1, refl = false) => alpha(a, () => { for (let i = 0; i < 15; i++) { const a1 = Math.PI + i / 15 * Math.PI, a2 = Math.PI + (i + 1) / 15 * Math.PI; const sgn = refl ? -1 : 1;
        poly([[cx + Math.cos(a1) * rr, Y + sgn * Math.sin(a1) * rr], [cx + Math.cos(a2) * rr, Y + sgn * Math.sin(a2) * rr], [cx + Math.cos(a2) * (rr + 60), Y + sgn * Math.sin(a2) * (rr + 60)], [cx + Math.cos(a1) * (rr + 60), Y + sgn * Math.sin(a1) * (rr + 60)]], refl ? 'rgba(156,151,140,.35)' : (i % 2 ? STONE : '#AAA598'), refl ? null : 'rgba(30,26,20,.8)'); } });
      cxs.forEach((cx, i) => { const k = rise(u, .2 + i * .3); vous(cx, r, k); if (st === 1) vous(cx, r, k * rise(u, 1.0), true); });
      if (st === 1) { T2('川面に映ると、2つの丸が眼鏡のように', 960, 250, rise(u, 1.2), { al: 'center', id: 'm1' }); }
      if (st === 2) { const k = rise(u, .9); const mx = (cxs[0] + cxs[1]) / 2; alpha(k, () => { arrow(mx - 200, Y - 150, mx - 40, Y - 60, RED, 9); arrow(mx + 200, Y - 150, mx + 40, Y - 60, RED, 9); });
        T2('左右の弓が押し合い、つり合う', 960, 250, k, { al: 'center', c: C.gold, id: 'm2' }); S2('真ん中の橋脚の上で', 960, 300, k, 'm3', 'center'); }
      if (st === 3) { const k = rise(u, 1.2); T2('3つ、4つとつなげれば広い川も渡れる', 960, 250, k, { al: 'center', c: C.gold, id: 'm4' }); }
      S2(s.note || '長崎・眼鏡橋の石のアーチ（模式図）', 80, 1000, rise(u, .3), 'mn');
    }

    if (s.mode === 'skills') { // four crafts of the age, converging on the bridge
      const items = [['城の石垣', '石を高く積む', 'wall'], ['束ねた柱', '細い木を鉄の帯で束ねる', 'bundle'], ['寺の軒', '短い木を迫り出して組む', 'eave'], ['船大工', 'まっすぐな板から丸みを造る', 'ship']];
      items.forEach(([nm, sub, ty], i) => { const cx = 300 + i * 440, cy = 520, k = rise(u, .15 + i * .3), on = s.hi == null || s.hi === i;
        alpha(k * (on ? 1 : .45), () => { x.strokeStyle = on && s.hi != null ? GOLD : 'rgba(232,194,90,.45)'; x.lineWidth = on && s.hi != null ? 4 : 2; x.strokeRect(cx - 180, cy - 190, 360, 300);
          if (ty === 'wall') { for (let r = 0; r < 5; r++) for (let c = 0; c < 4 - (r > 2 ? 1 : 0); c++) { const w_ = 70, h_ = 42; const ox = cx - 150 + r * 14 + c * (w_ + 6) + (r % 2) * 30; poly([[ox, cy + 80 - r * (h_ + 4)], [ox + w_, cy + 80 - r * (h_ + 4)], [ox + w_ - 4, cy + 80 - r * (h_ + 4) - h_], [ox + 4, cy + 80 - r * (h_ + 4) - h_]], r % 2 ? STONE : '#AAA598', 'rgba(30,26,20,.8)'); } }
          if (ty === 'bundle') { for (let c = 0; c < 4; c++) fill(cx - 76 + c * 38, cy - 150, 34, 240, c % 2 ? WOOD : '#D2A866'); [cy - 100, cy - 10, cy + 60].forEach(by => fill(cx - 86, by, 172, 18, IRON)); }
          if (ty === 'eave') { for (let r = 0; r < 4; r++) { fill(cx - 150 + r * 40, cy + 60 - r * 46, 150, 40, r % 2 ? WOOD : '#D2A866'); x.strokeStyle = 'rgba(40,25,10,.9)'; x.lineWidth = 2; x.strokeRect(cx - 150 + r * 40, cy + 60 - r * 46, 150, 40); } fill(cx - 170, cy + 100, 40, 10, STONE); }
          if (ty === 'ship') { for (let r = 0; r < 5; r++) { const P = []; for (let q = 0; q <= 20; q++) { const f = q / 20; P.push([cx - 150 + 300 * f, cy - 60 + r * 30 + 70 * Math.sin(Math.PI * f) * (1 - r * .12)]); } ln(P, r % 2 ? WOOD : '#D2A866', 24); } } });
        T2(nm, cx, cy + 170, k * (on ? 1 : .5), { al: 'center', id: 'kn' + i, s: 40, c: on && s.hi != null ? C.gold : C.text }); S2(sub, cx, cy + 214, k * (on ? 1 : .5), 'ks' + i, 'center'); });
      if (s.join) { const k = rise(u, 1.6); T2('別々の仕事で磨かれた知恵を組み合わせる', 960, 250, k, { al: 'center', c: C.gold, id: 'kj' }); }
    }

    if (s.mode === 'pier53') { // the 1953 pier: concrete inside, stone facing outside
      const X = 760, W = 400, Y = 360, H = 560; const k1 = rise(u, .1), k2 = rise(u, .7);
      water(0, 1920, 640, 1, .6);
      alpha(k1, () => { poly([[X - 20, Y + H], [X + W + 20, Y + H], [X + W, Y], [X, Y]], STONE, 'rgba(30,26,20,.9)', 3); for (let r = Y + 40; r < Y + H; r += 44) for (let c = X; c < X + W; c += 90) x.strokeRect(c + ((r / 44) % 2) * 45, r - 40, 90, 44); });
      alpha(k2, () => { poly([[X + 60, Y + H - 30], [X + W - 60, Y + H - 30], [X + W - 70, Y + 40], [X + 70, Y + 40]], '#C9C6BE', 'rgba(30,26,20,.9)', 3); for (let i = 0; i < 60; i++) { x.fillStyle = 'rgba(110,105,95,.5)'; x.beginPath(); x.arc(X + 90 + (i * 53) % (W - 180), Y + 70 + (i * 37) % (H - 130), 4, 0, Math.PI * 2); x.fill(); } });
      T2('内側はコンクリート', X + W + 80, Y + 240, k2, { c: C.gold, id: 'p1' }); T2('外には石を張る', X + W + 80, Y + 120, k1, { id: 'p2' });
      S2('1953年に再建された橋脚（断面の模式図）', 80, 1000, rise(u, .3), 'pn');
    }
  },
