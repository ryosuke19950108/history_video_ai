  mizuhiki(u, s, d) { // this film: schematics of mizuhiki cords, knots and their making (no figures). modes
    // 'noshi' (a gift envelope with a band of cords and a knot; knot = cho|kiri|awaji; printed = flat print; bare = no cord), 'ribbon' (cloth ribbon vs paper cord),
    // 'share' (about 7 of 10 made in Iida), 'koyori' (a paper strip twisted into a cord; glue; bend), 'cord' (n cords side by side, coloured in two halves),
    // 'colors' (which colours for which occasion; hi row), 'knot' (kind cho|kiri|awaji; pull = untie / tighten as it plays), 'knots' (the three side by side; hi),
    // 'line18' (cords stretched 18 m outdoors, a maker walking with the cloth and rod; passes; dist), 'shigoki' (close-up: cloth and iron rod squeezing glue in),
    // 'fiber' (loose fibres vs twisted; force spread), 'box' (a wooden box tied with red and white; kind sui|ming; tag), 'sheaf' (rice sheaf tied as an offering),
    // 'motoyui' (a bundle bound at the root by paper cord; cut = the bundle let go), 'people' (200 home workers → about 30), 'twist4' (four thin cords twisted into one)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', RED = '#C8323A', WHITE = '#F4F0E6', SILVER = '#C3C7CE', BLACK = '#2A282E', YEL = '#E2C548', KIN = '#D9AE45', PAPER = '#F2ECDD', WOOD = '#8A6440', STRAW = '#D9C27E';
    const PAL = { kohaku: [RED, WHITE], kingin: [KIN, SILVER], kurogin: [BLACK, WHITE], gin: [SILVER, SILVER], kiiro: [YEL, WHITE], aka: [RED, RED], shiro: ['#FBF8F0', '#FBF8F0'] };
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;
    const poly = (pts, col, st, lw = 3) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const path = pts => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); path(pts); x.stroke(); x.restore(); };
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 8) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; poly([[x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6], [x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h], [x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h]], col); };
    const T2 = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'center', a, shadow: 10, id: o.id });
    const S2 = (t, X, Y, a, id, al = 'center') => txt(t, X, Y, { s: 28, c: C.dim, al, a, shadow: 8, id });
    // a band of n glossy cords along a dense polyline P; col(t) gives the colour at t (0..1 along the path)
    const band = (P, n, w, col) => { const N = P.length; if (N < 2) return;
      const nm = P.map((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(N - 1, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [-dy / l, dx / l]; });
      x.save(); x.lineCap = 'round'; x.lineJoin = 'round';
      for (let j = 0; j < n; j++) { const off = (j - (n - 1) / 2) * w; let st = 0;
        for (let i = 1; i <= N; i++) { const c0 = col(st / (N - 1)); if (i < N && col(i / (N - 1)) === c0) continue;
          const sg = []; for (let q = st; q < Math.min(i + 1, N); q++) sg.push([P[q][0] + nm[q][0] * off, P[q][1] + nm[q][1] * off]);
          x.strokeStyle = 'rgba(30,20,10,.6)'; x.lineWidth = w + 1.5; path(sg); x.stroke(); x.strokeStyle = c0; x.lineWidth = w * .82; path(sg); x.stroke();
          x.strokeStyle = 'rgba(255,255,255,.32)'; x.lineWidth = Math.max(1, w * .2); path(sg); x.stroke(); st = i; } }
      x.restore(); };
    const half = (pal, cut = .5) => t => (t < cut ? pal[0] : pal[1]);
    const dense = (pts, k = 6) => { const o = []; for (let i = 0; i < pts.length - 1; i++) for (let q = 0; q < k; q++) o.push([lerp(pts[i][0], pts[i + 1][0], q / k), lerp(pts[i][1], pts[i + 1][1], q / k)]); o.push(pts[pts.length - 1]); return o; };
    // knot shapes in units (1 unit ≈ the knot's half width); each returns polylines [{P, col}] in units
    const KN = {
      cho: (p = 0) => { const A = [], seg = (a, n) => { for (let i = 0; i <= n; i++) A.push(a(i / n)); };
        seg(t => [lerp(-.6, -.08, t), lerp(1.3, .1, t)], 14);
        seg(t => { const a = t * Math.PI * 2; return [-.88 + .8 * Math.cos(a), -.12 - .5 * Math.sin(a)]; }, 60);
        seg(t => { const a = Math.PI + t * Math.PI * 2; return [.88 + .8 * Math.cos(a), -.12 + .5 * Math.sin(a)]; }, 60);
        seg(t => [lerp(.08, .6, t), lerp(.1, 1.3, t)], 14);
        const n = A.length, B = A.map((q, i) => [lerp(-2.6, 2.6, i / (n - 1)), .25]); return [{ P: A.map((q, i) => [lerp(q[0], B[i][0], p), lerp(q[1], B[i][1], p)]), half: 1 }]; },
      kiri: (p = 0) => { const e = 1 + .25 * p, c = lerp(.16, .08, p);
        return [{ P: dense([[-2.6, .25], [-c, .12], [.95 * e, -1.05 * e]], 20), side: 0 }, { P: dense([[2.6, .25], [c, .12], [-.95 * e, -1.05 * e]], 20), side: 1 }]; },
      awaji: () => { const A = [], t0 = .42;
        for (let i = 0; i <= 160; i++) { const t = lerp(t0, Math.PI * 2 - t0, i / 160); A.push([(Math.sin(t) + 2 * Math.sin(2 * t)) * .36, -(Math.cos(t) - 2 * Math.cos(2 * t)) * .36 - .55]); }
        const a = A[0], b = A[A.length - 1]; return [{ P: [...dense([[a[0] + 1.6, a[1] + 1.1], a], 16), ...A, ...dense([b, [b[0] - 1.6, b[1] + 1.1]], 16).slice(1)], half: 1 }]; },
    };
    const knot = (kind, cx, cy, sc, n, w, pal, o = {}) => { const ps = KN[kind](o.p || 0);
      ps.forEach(q => band(q.P.map(([a, b]) => [cx + a * sc, cy + b * sc]), n, w, q.half ? half(pal) : () => pal[q.side]));
      if (kind !== 'awaji') { const kw = (kind === 'kiri' ? lerp(.42, .3, o.p || 0) : .34) * sc, kh = n * w * 1.05; x.save(); x.translate(cx, cy + .11 * sc); x.rotate(kind === 'kiri' ? 0 : 0);
        x.fillStyle = pal[0]; x.strokeStyle = 'rgba(30,20,10,.6)'; x.lineWidth = 2; x.beginPath(); x.roundRect(-kw / 2, -kh / 2, kw, kh, 6); x.fill(); x.stroke();
        x.fillStyle = pal[1]; x.beginPath(); x.roundRect(0, -kh / 2, kw / 2, kh, [0, 6, 6, 0]); x.fill(); x.stroke(); x.restore(); } };
    const noshiOrn = (X, Y, sc = 1, a = 1) => alpha(a, () => { x.save(); x.translate(X, Y); x.rotate(-.18); x.scale(sc, sc);
      poly([[0, -70], [26, -40], [26, 60], [0, 78], [-26, 60], [-26, -40]], '#FBF8F0', 'rgba(90,70,40,.5)', 2); poly([[0, -44], [12, -28], [12, 40], [0, 50], [-12, 40], [-12, -28]], RED); poly([[0, -30], [5, -20], [5, 32], [0, 38], [-5, 32], [-5, -20]], YEL); x.restore(); });
    const envelope = (X, Y, W, H, a = 1) => alpha(a, () => { x.save(); x.shadowColor = 'rgba(0,0,0,.45)'; x.shadowBlur = 30; x.fillStyle = PAPER; x.fillRect(X - W / 2, Y - H / 2, W, H); x.restore();
      x.strokeStyle = 'rgba(120,100,70,.35)'; x.lineWidth = 2; ln([[X - W / 2 + 30, Y - H / 2], [X - W / 2 + 30, Y + H / 2]], 'rgba(150,130,100,.25)', 2); });
    const box = (X, Y, W, H, a = 1, aged = 0) => alpha(a, () => { x.save(); x.fillStyle = WOOD; x.fillRect(X - W / 2, Y - H / 2, W, H); x.fillStyle = 'rgba(0,0,0,.18)'; x.fillRect(X - W / 2, Y - H / 2 + H * .22, W, 6);
      x.strokeStyle = 'rgba(60,40,20,.5)'; x.lineWidth = 1.5; for (let q = 1; q < 9; q++) { x.beginPath(); x.moveTo(X - W / 2, Y - H / 2 + q * H / 9 + Math.sin(q) * 6); x.bezierCurveTo(X - W / 6, Y - H / 2 + q * H / 9 - 8, X + W / 6, Y - H / 2 + q * H / 9 + 8, X + W / 2, Y - H / 2 + q * H / 9); x.stroke(); }
      if (aged) { x.fillStyle = 'rgba(20,10,0,.35)'; [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => { x.beginPath(); x.arc(X + sx * W / 2, Y + sy * H / 2, 40, 0, Math.PI * 2); x.fill(); }); }
      x.strokeStyle = 'rgba(40,25,10,.8)'; x.lineWidth = 3; x.strokeRect(X - W / 2, Y - H / 2, W, H); x.restore(); });
    const L = s.labels || [];

    if (s.mode === 'noshi') { const ka = rise(u, .1, .6), X = s.x || 960, Y = 560, W = 430, H = 620, pal = PAL[s.pal || 'kohaku'], kind = s.knot || 'cho';
      envelope(X, Y, W, H, ka); noshiOrn(X + W / 2 - 70, Y - H / 2 + 110, 1, ka);
      if (!s.bare) alpha(rise(u, .35, .6) * (s.printed ? .8 : 1), () => { const w = s.printed ? 9 : 11, n = s.n || 5, sc = kind === 'awaji' ? 100 : kind === 'cho' ? 78 : 100, by = Y + 30;
        band(dense([[X - W / 2, by], [X, by]], 20), n, w, () => pal[0]); band(dense([[X, by], [X + W / 2, by]], 20), n, w, () => pal[1]);
        knot(kind, X, by - .25 * sc, sc, n, w, pal); });
      if (s.bare) { const kb = rise(u, .8); alpha(kb, () => { x.setLineDash([10, 10]); x.strokeStyle = 'rgba(232,194,90,.7)'; x.lineWidth = 3; x.strokeRect(X - W / 2 - 10, Y - 20, W + 20, 100); x.setLineDash([]); }); }
      if (s.printed) T2('印刷された水引', X, Y + H / 2 + 60, rise(u, .7), { s: 34, c: GOLD, id: 'np' });
      if (s.cap) T2(s.cap, X, Y + H / 2 + 60, rise(u, .7), { s: 34, c: GOLD, id: 'nc' });
      L.forEach(lab); return; }

    if (s.mode === 'ribbon') { const ka = rise(u, .1), kb = rise(u, .5), hi = s.hi;
      alpha(ka * (hi === 'm' ? .4 : 1), () => { const cx = 560, cy = 540, B = '#5A7FB8'; x.save(); x.fillStyle = B; x.strokeStyle = 'rgba(20,20,40,.5)'; x.lineWidth = 2;
        [-1, 1].forEach(sd => { x.beginPath(); x.moveTo(cx, cy); x.bezierCurveTo(cx + sd * 120, cy - 170, cx + sd * 260, cy - 90, cx + sd * 200, cy + 10); x.bezierCurveTo(cx + sd * 150, cy + 60, cx + sd * 60, cy + 20, cx, cy); x.fill(); x.stroke();
          x.beginPath(); x.moveTo(cx - sd * 10, cy + 10); x.lineTo(cx + sd * 90, cy + 230); x.lineTo(cx + sd * 140, cy + 210); x.lineTo(cx + sd * 30, cy + 5); x.closePath(); x.fill(); x.stroke(); });
        x.beginPath(); x.roundRect(cx - 34, cy - 30, 68, 60, 14); x.fill(); x.stroke(); x.restore(); });
      T2('リボン', 560, 830, ka, { s: 46, c: hi === 'r' ? GOLD : C.text, id: 'r1' }); S2('多くは布・形や色は好みで', 560, 885, ka, 'r2');
      alpha(kb * (hi === 'r' ? .4 : 1), () => knot('cho', 1360, 520, 120, 5, 11, PAL.kohaku));
      T2('水引', 1360, 830, kb, { s: 46, c: hi === 'm' ? GOLD : C.text, id: 'm1' }); S2('紙・色と結び方に決まり', 1360, 885, kb, 'm2');
      L.forEach(lab); return; }

    if (s.mode === 'share') { const kk = rise(u, .1, .6);
      for (let i = 0; i < 10; i++) { const on = i < 7, kq = rise(u, .3 + i * .08, .3), X = 420 + i * 112;
        alpha(kq, () => { x.fillStyle = on ? GOLD : 'rgba(255,255,255,.14)'; x.beginPath(); x.roundRect(X, 470, 92, 150, 10); x.fill(); if (on) { x.strokeStyle = 'rgba(80,60,20,.6)'; x.lineWidth = 2; x.stroke(); } }); }
      T2('およそ7割', 960, 720, rise(u, 1.2), { s: 64, c: GOLD, id: 's1' }); S2('長野県 飯田で作られているといわれる', 960, 790, rise(u, 1.3), 's2');
      L.forEach(lab); return; }

    if (s.mode === 'koyori') { const kk = rise(u, .1, .6), mk = s.make ? eio(seg(u, .2, 2.6)) : 1, X0 = 360, X1 = 1560, Y = 560, Xm = lerp(X0 + 80, X1, mk);
      alpha(kk, () => { // the flat strip (still untwisted) to the right of Xm, the twisted cord to the left
        poly([[Xm, Y - 46], [X1, Y - 46], [X1, Y + 46], [Xm, Y + 46]], PAPER, 'rgba(120,100,70,.5)', 2);
        x.save(); x.strokeStyle = 'rgba(150,130,100,.25)'; x.lineWidth = 1; for (let q = 0; q < 40; q++) { const X = Xm + (X1 - Xm) * q / 40; x.beginPath(); x.moveTo(X, Y - 40); x.lineTo(X + 12, Y + 40); x.stroke(); } x.restore();
        if (Xm > X0 + 4) { poly([[Xm, Y - 46], [Xm - 60, Y - 9], [Xm - 60, Y + 9], [Xm, Y + 46]], PAPER, 'rgba(120,100,70,.5)', 2);
          const cw = s.glue ? 15 : 17; band(dense([[X0, Y], [Xm - 58, Y]], 30), 1, cw, () => (s.glue ? '#FFFDF6' : '#E9E1CF'));
          x.save(); x.strokeStyle = 'rgba(110,90,60,.45)'; x.lineWidth = 1.5; for (let X = X0; X < Xm - 64; X += 11) { x.beginPath(); x.moveTo(X, Y - 7); x.lineTo(X + 7, Y + 7); x.stroke(); }
          if (!s.glue) for (let X = X0 + 6; X < Xm - 64; X += 23) { x.beginPath(); x.moveTo(X, Y - 8); x.lineTo(X - 4, Y - 15); x.stroke(); }
          x.restore(); } });
      if (s.make) { const q = Math.sin(FR / 30 * 6) * 18; alpha(kk, () => { arrow(Xm - 30, Y - 90 + q * .2, Xm + 30, Y - 90 - q * .2, GOLD, 5); arrow(Xm + 30, Y + 90, Xm - 30, Y + 90, GOLD, 5); }); }
      T2('和紙', 1460, Y - 90, kk, { s: 36, id: 'kw' }); T2(s.glue ? '糊を引いた水引' : 'こより', 460, Y - 90, rise(u, .6), { s: 40, c: GOLD, id: 'ky' });
      if (s.bend) { const kb = rise(u, .8), q = (Math.sin(FR / 30 * 2.2) + 1) / 2; alpha(kb, () => { const P = []; for (let i = 0; i <= 40; i++) { const t = i / 40; P.push([700 + t * 520, 820 - Math.sin(t * Math.PI) * 120 * q]); } band(P, 1, 15, () => '#FFFDF6'); });
        S2('曲げれば形が残り、離せば戻ろうとする', 960, 900, kb, 'kb'); }
      L.forEach(lab); return; }

    if (s.mode === 'cord') { const n = s.n || 1, pal = PAL[s.pal || 'kohaku'], kk = rise(u, .1, .6), w = 20, Y = 560;
      alpha(kk, () => band(dense([[360, Y], [1560, Y]], 40), n, w, half(pal)));
      if (s.cap) T2(s.cap, 960, Y + n * w / 2 + 90, rise(u, .6), { s: 44, c: GOLD, id: 'cc' });
      if (s.sub) S2(s.sub, 960, Y + n * w / 2 + 150, rise(u, .8), 'cs');
      L.forEach(lab); return; }

    if (s.mode === 'colors') { const rows = [['祝いごと', [['kohaku', '紅白'], ['kingin', '金銀']]], ['悲しみの席', [['kurogin', '黒白'], ['gin', '銀']]], ['関西の一部', [['kiiro', '黄白']]]];
      rows.forEach(([nm, it], j) => { const Y = 350 + j * 200, ka = rise(u, .1 + j * .4), on = s.hi === undefined || s.hi === j;
        txt(nm, 250, Y + 12, { s: 44, w: 700, f: F.serif, c: on ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'cn' + j });
        it.forEach(([p, t], i) => { const X0 = 680 + i * 560; alpha(ka * (on ? 1 : .35), () => band(dense([[X0, Y], [X0 + 400, Y]], 20), 5, 12, half(PAL[p]))); txt(t, X0 + 200, Y + 80, { s: 30, c: on ? C.text : C.dim, al: 'center', a: ka, shadow: 8, id: 'ct' + j + i }); }); });
      L.forEach(lab); return; }

    if (s.mode === 'knot') { const kind = s.kind || 'cho', kk = rise(u, .1, .6), p = s.pull ? eio(seg(u, .6, 2.4)) : 0, pal = PAL[s.pal || 'kohaku'];
      alpha(kk, () => knot(kind, 960, 520, 150, 5, 13, pal, { p: kind === 'awaji' ? 0 : p }));
      if (s.pull) { const ka = rise(u, .5); alpha(ka, () => { arrow(560, 620, 360, 620, GOLD, 7); arrow(1360, 620, 1560, 620, GOLD, 7); }); }
      const NM = { cho: ['蝶結び', '引けばほどけ、何度でも結び直せる'], kiri: ['結び切り', '引くほど固く締まる'], awaji: ['あわじ結び', '結び切りの仲間'] }[kind];
      T2(NM[0], 960, 840, rise(u, .3), { s: 52, c: GOLD, id: 'kn' }); S2(s.sub || NM[1], 960, 900, rise(u, .5), 'ks');
      L.forEach(lab); return; }

    if (s.mode === 'knots') { const K = [['cho', '蝶結び', '何度あってもうれしい祝い'], ['kiri', '結び切り', '一度きりであってほしい祝い'], ['awaji', 'あわじ結び', '結び切りの仲間']].slice(0, s.count || 3);
      K.forEach(([k, n, sb], i) => { const X = K.length === 2 ? 640 + i * 640 : 420 + i * 540, ka = rise(u, .1 + i * .35), on = s.hi === undefined || s.hi === i;
        alpha(ka * (on ? 1 : .35), () => knot(k, X, 520, 95, 5, 9, PAL.kohaku)); T2(n, X, 790, ka, { s: 44, c: on ? GOLD : C.text, id: 'kq' + i }); S2(sb, X, 850, ka, 'kr' + i); });
      L.forEach(lab); return; }

    if (s.mode === 'line18') { const kk = rise(u, .1, .6), X0 = 220, X1 = 1700, Y0 = 420, n = 14;
      alpha(kk, () => { x.fillStyle = '#6E4A2A'; x.fillRect(X0 - 24, Y0 - 60, 24, 380); x.fillRect(X1, Y0 - 60, 24, 380);
        for (let i = 0; i < n; i++) { const Y = Y0 + i * 20, sw = Math.sin(FR / 30 * 1.3 + i) * 3; x.strokeStyle = s.glue ? '#FFFDF6' : '#E4DCC8'; x.lineWidth = 4; x.beginPath(); x.moveTo(X0, Y); x.quadraticCurveTo((X0 + X1) / 2, Y + 6 + sw, X1, Y); x.stroke(); } });
      if (s.walk) { const per = 7, q = loop(per), dir = q < .5 ? 1 : -1, p = q < .5 ? q * 2 : 2 - q * 2, X = lerp(X0 + 30, X1 - 30, ss(p));
        alpha(kk, () => { x.fillStyle = '#8A6A48'; x.beginPath(); x.roundRect(X - 16, Y0 - 30, 32, 340, 10); x.fill(); x.fillStyle = '#9EA4AC'; x.beginPath(); x.roundRect(X + 18 * dir, Y0 - 30, 12, 340, 6); x.fill();
          x.fillStyle = 'rgba(255,253,246,.5)'; x.fillRect(Math.min(X, dir > 0 ? X0 : X), Y0 - 6, Math.abs(X - (dir > 0 ? X0 : X1)), 0); }); }
      const kr = rise(u, .5); alpha(kr, () => { ln([[X0, 750], [X1, 750]], C.text, 3); [0, 1].forEach(e => ln([[e ? X1 : X0, 738], [e ? X1 : X0, 762]], C.text, 3)); });
      T2('およそ18メートル', 960, 805, kr, { s: 40, c: GOLD, id: 'lm' });
      if (s.passes) { for (let i = 0; i < 4; i++) { const kp = rise(u, .8 + i * .3); alpha(kp, () => { x.fillStyle = GOLD; x.beginPath(); x.arc(1480 + i * 50, 300, 14, 0, Math.PI * 2); x.fill(); }); } S2('4往復', 1555, 350, rise(u, 1), 'lp'); }
      if (s.dist) T2(s.dist, 960, 880, rise(u, .9), { s: 34, id: 'ld' });
      L.forEach(lab); return; }

    if (s.mode === 'shigoki') { const kk = rise(u, .1, .6), Y = 560, sh = (FR / 30 * 90) % 60;
      alpha(kk, () => { band(dense([[300, Y], [1620, Y]], 40), 1, 46, () => '#EEE6D2'); x.save(); x.strokeStyle = 'rgba(120,100,70,.4)'; x.lineWidth = 2; for (let X = 300 - sh; X < 1620; X += 30) { if (X < 300) continue; x.beginPath(); x.moveTo(X, Y - 20); x.lineTo(X + 16, Y + 20); x.stroke(); } x.restore();
        x.fillStyle = 'rgba(255,255,250,.55)'; x.fillRect(300, Y - 22, 660, 44);
        x.fillStyle = '#C9B79A'; x.beginPath(); x.roundRect(900, Y - 150, 140, 120, 16); x.fill(); x.fillStyle = '#9EA4AC'; x.beginPath(); x.arc(970, Y + 86, 60, 0, Math.PI * 2); x.fill(); x.strokeStyle = 'rgba(30,30,30,.5)'; x.lineWidth = 3; x.stroke();
        for (let i = 0; i < 6; i++) { const t = ((FR / 30 * .8 + i / 6) % 1), dx = 1060 + t * 140, dy = Y - 30 - Math.sin(t * Math.PI) * 50; x.fillStyle = 'rgba(245,240,225,' + (1 - t) + ')'; x.beginPath(); x.arc(dx, dy, 8, 0, Math.PI * 2); x.fill(); } });
      arrow(1300, Y + 200, 640, Y + 200, GOLD, 6);
      T2('布', 970, Y - 180, kk, { s: 36, id: 'g1' }); T2('鉄の棒', 970, Y + 190, kk, { s: 32, id: 'g2' }); S2('糊が奥まで押し込まれる', 560, Y - 70, rise(u, .5), 'g3'); S2('余分な糊は外へ', 1300, Y - 120, rise(u, .7), 'g4');
      L.forEach(lab); return; }

    if (s.mode === 'fiber') { const ka = rise(u, .1), kb = rise(u, .5);
      alpha(ka, () => { x.save(); x.strokeStyle = '#E9E1CF'; x.lineWidth = 2.5; for (let i = 0; i < 26; i++) { const y0 = 430 + (i * 37) % 260, ph = i * 1.7; x.beginPath(); x.moveTo(260, y0); x.bezierCurveTo(400, y0 + Math.sin(ph) * 60, 560, y0 - Math.cos(ph) * 60, 760, y0 + Math.sin(ph * 2) * 30); x.stroke(); } x.restore(); });
      T2('ねじる前', 510, 790, ka, { s: 40, id: 'f1' }); S2('長い繊維が絡み合う', 510, 845, ka, 'f2');
      alpha(kb, () => { band(dense([[1100, 560], [1700, 560]], 30), 1, 60, () => '#E9E1CF'); x.save(); x.strokeStyle = 'rgba(110,90,60,.6)'; x.lineWidth = 2; for (let X = 1090; X < 1700; X += 18) { x.beginPath(); x.moveTo(X, 530); x.quadraticCurveTo(X + 8, 560, X + 22, 590); x.stroke(); } x.restore(); });
      if (s.force) { const kf = rise(u, 1); alpha(kf, () => { arrow(1090, 560, 990, 560, GOLD, 6); arrow(1710, 560, 1810, 560, GOLD, 6); for (let i = 0; i < 5; i++) ln([[1180 + i * 110, 500], [1180 + i * 110, 470]], GOLD, 4); }); S2('力が全体に散らばる', 1400, 680, kf, 'f5'); }
      if (s.glue) { const kg = rise(u, 1); alpha(kg, () => { x.fillStyle = 'rgba(255,255,255,.28)'; x.fillRect(1100, 538, 600, 10); }); S2('毛羽が寝て、光をそろえて返す', 1400, 680, kg, 'f6'); }
      T2('ねじった後', 1400, 790, kb, { s: 40, c: GOLD, id: 'f3' }); S2(s.glue ? '糊がねじれを固定する' : '引っ張られても切れにくい', 1400, 845, kb, 'f4');
      L.forEach(lab); return; }

    if (s.mode === 'box') { const kk = rise(u, .1, .6), kind = s.kind || 'sui', X = 960, Y = 560, W = 560, H = 360, pal = kind === 'ming' ? [RED, '#EDE6D6'] : PAL.kohaku;
      box(X, Y, W, H, kk, s.aged); alpha(rise(u, .4, .6), () => { if (kind === 'ming') { band(dense([[X - W / 2, Y - 10], [X + W / 2, Y - 10]], 20), 2, 14, half(pal)); band(dense([[X + 40, Y - H / 2], [X + 40, Y + H / 2]], 20), 2, 14, half(pal)); }
        else { band(dense([[X - W / 2, Y + 20], [X + W / 2, Y + 20]], 20), 3, 13, half(pal)); knot('kiri', X, Y + 20 - .25 * 80, 80, 3, 13, pal); } });
      if (s.tag) { const kt = rise(u, .9); alpha(kt, () => { x.fillStyle = '#E8DCC0'; x.beginPath(); x.roundRect(X + 260, Y - 160, 170, 90, 8); x.fill(); ln([[X + 60, Y - 10], [X + 270, Y - 120]], '#C9B79A', 3); });
        txt('輸出の印', X + 345, Y - 104, { s: 28, w: 700, c: '#3A2A18', al: 'center', a: kt, id: 'bt' }); }
      T2(kind === 'ming' ? '明から届いた箱の縄' : '紅白に染め分けた麻の紐', X, Y + H / 2 + 70, rise(u, .5), { s: 38, c: GOLD, id: 'bc' });
      L.forEach(lab); return; }

    if (s.mode === 'sheaf') { const kk = rise(u, .1, .6), X = 960, Y = 560, tie = s.tie ? eio(seg(u, .5, 2)) : 1;
      alpha(kk, () => { poly([[X - 260, Y + 250], [X + 260, Y + 250], [X + 200, Y + 330], [X - 200, Y + 330]], '#C9B08A', 'rgba(60,40,20,.5)', 2);
        x.save(); x.strokeStyle = STRAW; x.lineWidth = 4; for (let q = -14; q <= 14; q++) { x.beginPath(); x.moveTo(X + q * 9, Y + 240); x.quadraticCurveTo(X + q * 3, Y, X + q * 14, Y - 230); x.stroke(); x.fillStyle = '#C9A648'; x.beginPath(); x.ellipse(X + q * 14, Y - 236, 6, 16, q * .05, 0, Math.PI * 2); x.fill(); } x.restore();
        x.save(); x.strokeStyle = '#B08A3A'; x.lineWidth = 12; x.lineCap = 'round'; x.beginPath(); x.ellipse(X, Y + 40, 70 * tie + 4, 16, 0, 0, Math.PI * 2 * tie); x.stroke(); x.restore(); });
      T2(s.cap || '藁で束ねた供え物', X, Y + 390, rise(u, .6), { s: 38, c: GOLD, id: 'sc' });
      L.forEach(lab); return; }

    if (s.mode === 'motoyui') { const kk = rise(u, .1, .6), X = 960, Y = 600, cut = s.cut ? eio(seg(u, .6, 2.4)) : 0;
      alpha(kk, () => { x.save(); x.strokeStyle = '#4A4552'; x.lineWidth = 6; for (let q = -10; q <= 10; q++) { x.beginPath(); x.moveTo(X + q * 9, Y + 260); x.quadraticCurveTo(X + q * 4, Y + 60, X + q * 2, Y); x.stroke(); } x.restore();
        x.save(); x.globalAlpha *= 1 - cut; x.translate(0, -cut * 60); x.strokeStyle = '#4A4552'; x.lineWidth = 6; for (let q = -6; q <= 6; q++) { x.beginPath(); x.moveTo(X + q * 3, Y - 10); x.quadraticCurveTo(X + q * 6 + 120, Y - 140, X + 330 + q * 4, Y - 120); x.stroke(); } x.restore();
        for (let i = 0; i < 6; i++) band(dense([[X - 70, Y - 8 + i * 14], [X + 70, Y - 8 + i * 14]], 6), 1, 11, () => '#FBF8F0'); });
      T2('もとゆい', X - 300, Y - 20, rise(u, .5), { s: 48, c: GOLD, id: 'mt' }); S2('根元をきつく縛る紙の紐', X - 300, Y + 40, rise(u, .6), 'ms');
      if (s.cut) T2('1871年　髪を切る自由', X + 330, Y + 160, rise(u, .9), { s: 34, id: 'mc' });
      L.forEach(lab); return; }

    if (s.mode === 'people') { const kk = rise(u, .1, .6), st = s.stage || 0, kp = st ? rise(u, .5, 1) : 0;
      for (let i = 0; i < 200; i++) { const c = i % 20, r = Math.floor(i / 20), on = i < 30, X = 480 + c * 50, Y = 330 + r * 46;
        alpha(kk, () => { x.fillStyle = st && !on ? 'rgba(255,255,255,' + lerp(.6, .12, kp) + ')' : st && on ? GOLD : 'rgba(255,255,255,.6)'; x.beginPath(); x.arc(X, Y, 13, 0, Math.PI * 2); x.fill(); }); }
      T2(st ? '力になってくれるのは30人いるかどうか' : 'かつて200人ほどいた内職の仲間', 960, 850, rise(u, .3), { s: 38, c: st ? GOLD : C.text, id: 'pp' }); S2('2018年の取材（ある店の話）', 960, 905, rise(u, .5), 'ps');
      L.forEach(lab); return; }

    if (s.mode === 'twist4') { const kk = rise(u, .1, .6), mk = s.make ? eio(seg(u, .4, 2.6)) : 1, cols = [RED, WOOD, STRAW, WHITE], nm = s.names || ['紅白の麻紐', '箱の縄', '供え物の結び目', 'もとゆいの技'];
      cols.forEach((c, i) => { const P = []; for (let q = 0; q <= 80; q++) { const t = q / 80, X = lerp(520, 1640, t), conv = Math.min(1, t / .45), Yb = lerp(360 + i * 120, 600, ss(conv)), tw = t > .45 && t <= mk ? Math.sin((t - .45) * 40 + i * Math.PI / 2) * 22 : 0; if (t > mk + .001 && t > .45) break; P.push([X, Yb + tw]); }
        alpha(kk, () => band(P, 1, 16, () => c)); txt(nm[i], 480, 372 + i * 120, { s: 32, w: 700, f: F.serif, c: C.text, al: 'right', a: rise(u, .2 + i * .2), shadow: 8, id: 'tw' + i }); });
      L.forEach(lab); return; }
    L.forEach(lab);
  },
