  sumi(u, s, d) { // this film: schematics of sumi ink (no figures). modes
    // 'stick' (an ink stick, front: chars in gold; worn 0..1 = corners rounded and shorter; crack; two = [left, right] with label/hi),
    // 'grind' (an inkstone from above, the stick circling; the pool darkens over anim seconds; scent wisps),
    // 'parts' (a magnified circle: state dry | glue | even | mixed; light rays; two = side by side; sizes = 油煙 vs 松煙 grain sizes),
    // 'chain' (glue as long chains, water drops cutting them as the years count up to s.years; viscosity bar),
    // 'lamp' (oil dishes with wicks and clay lids catching soot; n; brush = sweep), 'hut' (a pine-burning hut: coarse soot near the fire, fine at the back),
    // 'fade' (two lines over the years: iron-gall ink browns and eats the paper, soot ink stays black), 'water' (moisture % falling over the years),
    // 'swatch' (diluted strips: 松煙 bluish vs 油煙 warm; or 青墨/茶墨), 'season' (a year ring: autumn–winter lit, summer barred), 'dry' (quick drying cracks vs slow)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', INK = '#16120F', INK2 = '#2B2521', PAPER = '#EDE6D6', BLUEK = '#1D2633', BROWN = '#7A5332';
    const ell = (cx, cy, rx, ry, col) => { x.fillStyle = col; x.beginPath(); x.ellipse(cx, cy, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); x.fill(); };
    const cap = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: 'center', a, shadow: 10, id: o.id });
    const sub = (t, X, Y, a, id) => txt(t, X, Y, { s: 28, c: C.dim, al: 'center', a, shadow: 8, id });
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;
    const rr = (X, Y, W, H, r, col) => { x.fillStyle = col; x.beginPath(); x.roundRect(X, Y, W, H, r); x.fill(); };
    const stick = (cx, cy, W, H, o = {}) => { // ink stick standing upright, centred on cx, cy
      const wn = o.worn || 0, h2 = H * (1 - .28 * wn), top = cy + H / 2 - h2, rad = 6 + wn * W * .35;
      x.save(); x.beginPath(); x.roundRect(cx - W / 2, top, W, h2, [rad, rad, 6, 6]); x.clip();
      const g = x.createLinearGradient(cx - W / 2, 0, cx + W / 2, 0); g.addColorStop(0, '#0E0C0B'); g.addColorStop(.35, o.blue ? '#2A303A' : '#34302C'); g.addColorStop(.7, '#1A1715'); g.addColorStop(1, '#0B0A09');
      x.fillStyle = g; x.fillRect(cx - W / 2, top, W, h2); const r = rnd(o.seed || 5); x.fillStyle = 'rgba(255,255,255,.035)'; for (let i = 0; i < 260; i++) x.fillRect(cx - W / 2 + r() * W, top + r() * h2, 2, 2);
      x.strokeStyle = 'rgba(232,194,90,.55)'; x.lineWidth = 3; x.strokeRect(cx - W / 2 + 16, top + 16, W - 32, h2 - 32);
      if (o.crack) { x.strokeStyle = 'rgba(0,0,0,.95)'; x.lineWidth = 9; x.beginPath(); x.moveTo(cx - W / 2, top + h2 * .3); x.lineTo(cx - W * .1, top + h2 * .38); x.lineTo(cx + W * .05, top + h2 * .52); x.lineTo(cx + W / 2, top + h2 * .58); x.stroke();
        x.strokeStyle = 'rgba(230,220,200,.55)'; x.lineWidth = 2; x.stroke(); }
      x.restore();
      const ch = o.chars || '奈良', fs = Math.min(W * .55, (h2 - 80) / ch.length * .9); [...ch].forEach((c, i) => txt(c, cx, top + 60 + fs * .85 + i * fs * 1.02, { s: fs, w: 700, f: F.serif, c: wn > .5 ? 'rgba(232,194,90,.55)' : GOLD, al: 'center', a: o.a ?? 1, id: 'sc' + cx + i }));
    };
    const L = s.labels || [];

    if (s.mode === 'stick') { const kk = rise(u, .05, .6);
      if (s.two) s.two.forEach((o, i) => { const X = 960 + (i ? 1 : -1) * 360, ka = rise(u, .1 + i * .5); alpha(ka, () => stick(X, 590, 190, 500, { ...o, seed: i + 3, a: ka })); if (o.label) cap(o.label, X, 920, ka, { s: 42, c: o.hi ? GOLD : C.text, id: 'tl' + i }); if (o.sub) sub(o.sub, X, 966, ka, 'ts' + i); });
      else alpha(kk, () => stick(s.cx ?? 960, 590, s.w ?? 220, s.h ?? 600, { ...s, a: kk, worn: s.worn === 'anim' ? eo(seg(u, .4, 3)) : s.worn }));
      L.forEach(lab); return; }

    if (s.mode === 'grind') { const kk = rise(u, .05, .6), cx = s.cx ?? 960, cy = 620, an = s.anim ? eo(seg(u, .3, s.anim)) : (s.dark ?? .8);
      alpha(kk, () => { rr(cx - 240, cy - 330, 480, 680, 56, '#2A2724'); rr(cx - 212, cy - 302, 424, 624, 44, '#3B3733');   // stone, flat (陸) and well (海)
        const r = rnd(2); x.fillStyle = 'rgba(255,255,255,.04)'; for (let i = 0; i < 400; i++) x.fillRect(cx - 212 + r() * 424, cy - 302 + r() * 624, 2, 2);
        ell(cx, cy - 210, 170, 64, '#1F1C1A'); const wc = `rgba(${Math.round(lerp(150, 14, an))},${Math.round(lerp(175, 12, an))},${Math.round(lerp(190, 11, an))},${lerp(.55, .97, an)})`;
        ell(cx, cy - 210, 158, 54, wc); x.save(); x.globalAlpha *= .35; ell(cx - 60, cy - 228, 44, 10, '#FFFFFF'); x.restore();
        const sp = lerp(.15, .9, an); x.save(); x.fillStyle = `rgba(14,12,11,${sp})`; x.beginPath(); x.ellipse(cx, cy + 90, 150, 190, 0, 0, Math.PI * 2); x.fill(); x.restore(); });
      if (s.rub !== false) { const t = loop(2.2) * Math.PI * 2, px = cx + Math.cos(t) * 80, py = cy + 90 + Math.sin(t) * 100;
        alpha(kk, () => { x.save(); x.translate(px, py); x.rotate(-.25); rr(-55, -190, 110, 230, 10, '#1A1715'); x.strokeStyle = 'rgba(232,194,90,.6)'; x.lineWidth = 2; x.strokeRect(-45, -180, 90, 200); x.restore(); }); }
      if (s.scent) for (let i = 0; i < 4; i++) { const q = loop(4, i), X = cx - 160 + i * 110; alpha(kk * Math.sin(q * Math.PI) * .6, () => { x.save(); x.strokeStyle = 'rgba(220,210,190,.5)'; x.lineWidth = 3; x.beginPath(); for (let j = 0; j < 20; j++) { const yy = cy - 290 - q * 100 - j * 8; x[j ? 'lineTo' : 'moveTo'](X + Math.sin(j * .5 + q * 6 + i) * 18, yy); } x.stroke(); x.restore(); }); }
      L.forEach(lab); return; }

    if (s.mode === 'parts') { // magnified circles of soot grains
      const circle = (X, Y, R, st, ka, key) => { alpha(ka, () => { x.save(); x.beginPath(); x.arc(X, Y, R, 0, Math.PI * 2); x.clip();
          x.fillStyle = st === 'dry' ? '#D9CFBC' : '#9DB7C6'; x.fillRect(X - R, Y - R, 2 * R, 2 * R);
          const r = rnd(key.length + 7), n = st === 'dry' ? 150 : 110, T = FR / 30;
          if (st === 'dry') { for (let i = 0; i < n; i++) { const c = Math.floor(r() * 6), cxx = X - R * .6 + (c % 3) * R * .6, cyy = Y - R * .3 + Math.floor(c / 3) * R * .55; const fall = st === 'dry' && s.fall ? eo(seg(u, .6, 2.2)) * (R * .6) : 0;
              ell(cxx + (r() - .5) * 70, cyy + (r() - .5) * 60 + fall * (.4 + r() * .6), 7, 7, INK); } }
          else { const pts = []; for (let i = 0; i < n; i++) { let px = X + (r() - .5) * 2 * R, py = Y + (r() - .5) * 2 * R; const sz = st === 'mixed' ? (r() < .25 ? 13 + r() * 8 : 4 + r() * 3) : 7;
              if (st === 'mixed' && i % 5 < 3) { const g = Math.floor(i / 5) % 8; px = X + Math.cos(g * 2.4) * R * .55 + (r() - .5) * 46; py = Y + Math.sin(g * 2.4) * R * .55 + (r() - .5) * 46; }
              px += Math.sin(T * 1.3 + i) * 3; py += Math.cos(T * 1.1 + i * 2) * 3; pts.push([px, py, sz]); }
            if (st !== 'bare') pts.forEach(([px, py, sz]) => ell(px, py, sz + 6, sz + 6, 'rgba(214,170,90,.55)'));
            pts.forEach(([px, py, sz]) => ell(px, py, sz, sz, INK)); }
          if (s.light && st !== 'dry') { const q = loop(2.5); x.strokeStyle = 'rgba(255,240,190,.85)'; x.lineWidth = 4; for (let i = 0; i < 3; i++) { const yy = Y - R * .5 + i * R * .5, kx = X - R + q * R * 1.2;
              x.beginPath(); x.moveTo(X - R, yy); x.lineTo(Math.min(kx, X), yy); if (q > .83) { const t2 = (q - .83) / .17; if (st === 'mixed') { x.moveTo(X, yy); x.lineTo(X + Math.cos(i * 2 + 1) * R * t2 * .25, yy + Math.sin(i * 2 + 1) * R * t2 * .25); } else { x.moveTo(X, yy); x.lineTo(X - R * t2 * .8, yy - R * t2 * .3); } } x.stroke(); } }
          x.restore(); x.strokeStyle = 'rgba(232,194,90,.8)'; x.lineWidth = 5; x.beginPath(); x.arc(X, Y, R, 0, Math.PI * 2); x.stroke(); }); };
      if (s.sizes) { [{ n: '油煙', sub: '30ナノメートル前後', sz: 9, c: 220 }, { n: '松煙', sub: '50ナノメートル以上', sz: 16, c: 90 }].forEach((p, i) => { const X = 960 + (i ? 1 : -1) * 380, Y = 560, ka = rise(u, .2 + i * .5), hi = s.hi === i;
          alpha(ka, () => { x.save(); x.beginPath(); x.arc(X, Y, 250, 0, Math.PI * 2); x.clip(); x.fillStyle = PAPER; x.fillRect(X - 250, Y - 250, 500, 500); const r = rnd(i + 4);
            for (let j = 0; j < p.c; j++) ell(X + (r() - .5) * 480, Y + (r() - .5) * 480, p.sz * (.8 + r() * .5), p.sz * (.8 + r() * .5), i ? BLUEK : INK); x.restore();
            x.strokeStyle = hi ? GOLD : 'rgba(232,194,90,.6)'; x.lineWidth = 5; x.beginPath(); x.arc(X, Y, 250, 0, Math.PI * 2); x.stroke(); });
          cap(p.n, X, Y + 320, ka, { s: 48, c: hi ? GOLD : C.text, id: 'zn' + i }); sub(p.sub, X, Y + 368, ka, 'zs' + i); }); L.forEach(lab); return; }
      if (s.two) s.two.forEach((o, i) => { const X = 960 + (i ? 1 : -1) * 400, ka = rise(u, .1 + i * .5); circle(X, 590, 260, o.state, ka, 'p' + i + o.state); if (o.label) cap(o.label, X, 908, ka, { s: 44, c: o.hi ? GOLD : C.text, id: 'pl' + i }); if (o.sub) sub(o.sub, X, 952, ka, 'ps' + i); });
      else { circle(960, 610, 300, s.state, rise(u, .05, .6), 'p' + s.state); }
      L.forEach(lab); return; }

    if (s.mode === 'chain') { const kk = rise(u, .05, .6), yrs = s.years ?? 50, t = eo(seg(u, .4, s.anim ?? 4)), yr = Math.round(t * yrs), cut = Math.min(1, t * (s.fast ?? 1.6));
      alpha(kk, () => { rr(360, 300, 1200, 520, 30, 'rgba(30,26,22,.85)'); x.strokeStyle = 'rgba(232,194,90,.5)'; x.lineWidth = 3; x.strokeRect(360, 300, 1200, 520);
        const r = rnd(12); for (let c = 0; c < 7; c++) { const y0 = 360 + c * 66, nseg = 1 + Math.floor(cut * (2 + c % 3) * 2), segs = []; let pos = 0; const cutsAt = Array.from({ length: nseg - 1 }, () => .1 + r() * .8).sort();
            [0, ...cutsAt, 1].forEach((v, j, A) => { if (j) segs.push([A[j - 1] + .012, v - .012]); });
            segs.forEach(([a, b], j) => { x.strokeStyle = '#D9A75A'; x.lineWidth = 7; x.lineCap = 'round'; x.beginPath(); for (let q = a; q <= b; q += .004) { const X = 420 + q * 1080, Y = y0 + Math.sin(q * 40 + c) * 14 + (j % 2 ? 6 : 0) * cut; q === a ? x.moveTo(X, Y) : x.lineTo(X, Y); } x.stroke(); }); }
        for (let i = 0; i < 14; i++) { const q = loop(3, i * .21), X = 430 + ((i * 97) % 1060), Y = 320 + q * 480; alpha(Math.sin(q * Math.PI) * .9, () => ell(X, Y, 9, 12, 'rgba(140,190,230,.9)')); } });
      const vb = lerp(1, s.low ?? .35, Math.min(1, t * (s.fast ?? 1.6)));
      alpha(kk, () => { fill(1640, 320, 60, 480, 'rgba(255,255,255,.08)'); fill(1640, 320 + 480 * (1 - vb), 60, 480 * vb, GOLD); });
      txt('粘り', 1670, 860, { s: 32, w: 700, f: F.serif, c: C.text, al: 'center', a: kk, id: 'vb' }); txt(yr + '年', 1670, 290, { s: 44, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .4), shadow: 10, id: 'yr' });
      cap('膠の鎖', 260, 570, kk, { s: 36, id: 'cg' }); L.forEach(lab); return; }

    if (s.mode === 'lamp') { const n = s.n ?? 3, kk = rise(u, .05, .6), soot = s.anim ? eo(seg(u, .3, s.anim)) : (s.soot ?? .7);
      for (let i = 0; i < n; i++) { const X = 960 + (i - (n - 1) / 2) * (n > 3 ? 330 : 420), Y = 760, ka = rise(u, .1 + i * .2);
        alpha(ka, () => { ell(X, Y + 30, 150, 34, '#6E5A44'); ell(X, Y + 18, 130, 26, '#8A7256'); ell(X, Y + 16, 112, 20, '#3B2A12');   // dish with oil
          x.strokeStyle = '#D8CBB0'; x.lineWidth = 6; x.beginPath(); x.moveTo(X - 60, Y + 16); x.lineTo(X - 6, Y - 6); x.stroke();
          const fl = 1 + Math.sin(FR * .7 + i * 2) * .12 + Math.sin(FR * 1.9 + i) * .06; x.save(); x.shadowColor = 'rgba(255,190,90,.9)'; x.shadowBlur = 40;
          x.fillStyle = '#FFB64A'; x.beginPath(); x.moveTo(X - 18, Y - 6); x.quadraticCurveTo(X - 22, Y - 60 * fl, X, Y - 110 * fl); x.quadraticCurveTo(X + 22, Y - 60 * fl, X + 18, Y - 6); x.fill();
          x.fillStyle = '#FFF0C0'; x.beginPath(); x.ellipse(X, Y - 30, 8, 26 * fl, 0, 0, Math.PI * 2); x.fill(); x.restore();
          for (let j = 0; j < 6; j++) { const q = loop(1.6, j * .27 + i); alpha(Math.sin(q * Math.PI) * .5, () => ell(X + Math.sin(q * 8 + j) * 10, Y - 120 - q * 150, 6 + q * 10, 6 + q * 10, 'rgba(40,36,34,.7)')); }
          const LY = Y - 330; x.save(); x.beginPath(); x.ellipse(X, LY, 170, 70, 0, 0, Math.PI); x.closePath(); const g = x.createLinearGradient(0, LY, 0, LY + 70); g.addColorStop(0, '#9A6E4C'); g.addColorStop(1, '#6E4A30'); x.fillStyle = g; x.fill();
          x.clip(); x.fillStyle = `rgba(12,10,9,${.25 + soot * .72})`; x.beginPath(); x.ellipse(X, LY + 6, 150, 56, 0, 0, Math.PI); x.fill(); x.restore(); fill(X - 175, LY - 8, 350, 14, '#7E5A3C');
          if (s.brush && i === Math.floor(n / 2)) { const q = loop(2.2); x.save(); x.translate(X - 120 + q * 240, LY + 50); x.rotate(-.3); fill(-10, 0, 20, 110, '#B89466'); fill(-16, -26, 32, 30, '#3A332E'); x.restore(); } }); }
      L.forEach(lab); return; }

    if (s.mode === 'hut') { const kk = rise(u, .05, .6), X0 = 380, X1 = 1540, Y0 = 420, Y1 = 880;
      alpha(kk, () => { x.fillStyle = '#4A3A2C'; x.beginPath(); x.moveTo(X0 - 40, Y0 + 20); x.lineTo((X0 + X1) / 2, Y0 - 120); x.lineTo(X1 + 40, Y0 + 20); x.closePath(); x.fill();
        fill(X0, Y0, X1 - X0, Y1 - Y0, '#2D241D'); fill(X0, Y1, X1 - X0, 16, '#5A4636');
        for (let i = 0; i < 160; i++) { const r = rnd(i + 2), q = r(), px = X0 + 260 + q * (X1 - X0 - 300), py = Y0 + 10 + r() * 120 + (i % 3) * 4; ell(px, py, lerp(11, 3, q), lerp(11, 3, q), INK); }   // soot on the ceiling: coarse near the fire, fine at the back
        const fx = X0 + 120, fy = Y1 - 40; for (let j = 0; j < 3; j++) { const fl = 1 + Math.sin(FR * .6 + j * 2) * .15; x.save(); x.shadowColor = 'rgba(255,150,60,.9)'; x.shadowBlur = 50; x.fillStyle = j ? '#FFD27A' : '#FF8A2A';
          x.beginPath(); x.moveTo(fx - 70 + j * 30, fy); x.quadraticCurveTo(fx - 50 + j * 20, fy - 120 * fl, fx - 20 + j * 25, fy - 220 * fl * (1 - j * .2)); x.quadraticCurveTo(fx + 10 + j * 20, fy - 100 * fl, fx + 40 + j * 10, fy); x.fill(); x.restore(); }
        fill(fx - 110, fy, 180, 24, '#5B3A22'); fill(fx - 90, fy - 10, 150, 18, '#6E4628');
        for (let i = 0; i < 22; i++) { const q = loop(3.5, i * .16), px = fx + q * (X1 - X0 - 200), py = fy - 160 - Math.sin(q * Math.PI * .9) * 300 + Math.sin(i) * 30; alpha(Math.sin(q * Math.PI) * .6, () => ell(px, Math.max(Y0 + 40, py), 30 + q * 50, 16 + q * 24, 'rgba(60,54,50,.6)')); } });
      const ka = rise(u, .6); txt('粗い煤', X0 + 300, Y0 - 30, { s: 38, w: 700, f: F.serif, c: C.text, al: 'center', a: ka, shadow: 10, id: 'hc' }); txt('細かい煤', X1 - 180, Y0 - 30, { s: 38, w: 700, f: F.serif, c: C.gold, al: 'center', a: ka, shadow: 10, id: 'hf' });
      alpha(ka, () => line(X0 + 420, Y0 - 44, X1 - 330, Y0 - 44, C.dim, 2)); txt('火', X0 + 120, Y1 + 70, { s: 34, f: F.serif, c: C.dim, al: 'center', a: ka, id: 'hfire' }); txt('小屋の奥', X1 - 180, Y1 + 70, { s: 34, f: F.serif, c: C.dim, al: 'center', a: ka, id: 'hback' });
      L.forEach(lab); return; }

    if (s.mode === 'fade') { const kk = rise(u, .05, .6), t = eo(seg(u, .5, s.anim ?? 4)), yr = Math.round(t * (s.years ?? 300));
      [{ n: '没食子インク', sub: '鉄と木のこぶの成分', ink: 'gall' }, { n: '墨', sub: '煤と膠', ink: 'soot' }].forEach((p, i) => { const X = 960 + (i ? 1 : -1) * 400, ka = rise(u, .1 + i * .3), hi = s.hi === i;
        alpha(ka, () => { const pc = i ? PAPER : `rgb(${Math.round(lerp(237, 214, t))},${Math.round(lerp(230, 196, t))},${Math.round(lerp(214, 160, t))})`; fill(X - 300, 300, 600, 480, pc);
          const col = i ? INK : `rgb(${Math.round(lerp(20, 128, t))},${Math.round(lerp(18, 86, t))},${Math.round(lerp(22, 48, t))})`; x.save(); x.strokeStyle = col; x.lineCap = 'round';
          for (let j = 0; j < 4; j++) { x.lineWidth = 16 - j * 2; x.beginPath(); const y0 = 380 + j * 100; for (let q = 0; q <= 1.0001; q += .02) { const X2 = X - 240 + q * 480, Y2 = y0 + Math.sin(q * 9 + j) * 18; q ? x.lineTo(X2, Y2) : x.moveTo(X2, Y2); } x.stroke(); }
          x.restore(); if (!i && t > .6) { const r = rnd(5); for (let j = 0; j < 9; j++) { const q = r(), jj = Math.floor(r() * 4), X2 = X - 240 + q * 480, Y2 = 380 + jj * 100 + Math.sin(q * 9 + jj) * 18; ell(X2, Y2, 14 * (t - .6) / .4 + 2, 9 * (t - .6) / .4 + 2, '#1E1915'); } }
          if (hi) box(X - 316, 284, 632, 512, GOLD, 4); });
        cap(p.n, X, 860, ka, { s: 44, c: hi ? GOLD : C.text, id: 'fn' + i }); sub(p.sub, X, 906, ka, 'fs' + i); });
      txt(yr + '年後', 960, 262, { s: 52, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .5), shadow: 10, id: 'fy' }); L.forEach(lab); return; }

    if (s.mode === 'water') { const kk = rise(u, .05, .6), t = eo(seg(u, .4, s.anim ?? 4)), p0 = s.p0 ?? 20, p1 = s.p1 ?? 8, pc = lerp(p0, p1, t), yrs = s.years ?? 5;
      alpha(kk, () => stick(700, 560, 220, 560, { worn: 0, chars: s.chars || '奈良', a: kk }));
      for (let i = 0; i < 10; i++) { const q = loop(2.6, i * .26); alpha(Math.sin(q * Math.PI) * .7 * (1 - t * .7), () => ell(700 + (i - 5) * 22, 260 - q * 120, 8, 11, 'rgba(140,190,230,.9)')); }
      alpha(kk, () => { fill(1060, 300, 80, 520, 'rgba(255,255,255,.08)'); const h = 520 * pc / 25; fill(1060, 820 - h, 80, h, '#8CBEE6'); });
      txt(s.ptext || '墨の中の水', 1180, 560, { s: 52, w: 700, f: F.serif, c: C.text, a: kk, shadow: 10, id: 'wp' }); txt(s.note || '（量は目安の模式）', 1180, 610, { s: 26, c: C.dim, a: kk, id: 'wn' });
      if (yrs) txt(Math.round(t * yrs) + '年', 1180, 440, { s: 60, w: 700, f: F.serif, c: GOLD, a: rise(u, .4), shadow: 10, id: 'wy' }); L.forEach(lab); return; }

    if (s.mode === 'swatch') { const P = s.pair || [{ n: '松煙墨', sub: '薄めると青み', c: [30, 38, 52] }, { n: '油煙墨', sub: '艶のある深い黒', c: [26, 20, 16] }];
      P.forEach((p, i) => { const Y = 360 + i * 270, ka = rise(u, .2 + i * .5), hi = s.hi === i;
        alpha(ka, () => { for (let j = 0; j < 8; j++) { const a = 1 - j / 8.5, [r0, g0, b0] = p.c, mix = (v, w) => Math.round(v * a + w * (1 - a)); const tint = p.tint || [0, 0, 0];
            fill(620 + j * 130, Y - 80, 126, 170, `rgb(${mix(r0, 237 + tint[0])},${mix(g0, 230 + tint[1])},${mix(b0, 214 + tint[2])})`); } if (hi) box(610, Y - 92, 1060, 194, GOLD, 4); });
        txt(p.n, 560, Y + 6, { s: 50, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'right', a: ka, shadow: 10, id: 'wn' + i }); txt(p.sub, 560, Y + 56, { s: 28, c: C.dim, al: 'right', a: ka, shadow: 8, id: 'ws' + i }); });
      txt('濃い', 683, 860, { s: 28, c: C.dim, al: 'center', a: rise(u, .6), id: 'wk' }); txt('薄い', 1593, 860, { s: 28, c: C.dim, al: 'center', a: rise(u, .6), id: 'wu' }); L.forEach(lab); return; }

    if (s.mode === 'season') { const kk = rise(u, .05, .6), cx = 960, cy = 600, R = 240, M = ['1月', '2月', '3月', '4月', '5月', '6月', '7月', '8月', '9月', '10月', '11月', '12月'];
      const on = s.on || [10, 11, 12, 1, 2, 3], hot = s.hot || [6, 7, 8];
      M.forEach((m, i) => { const a0 = -Math.PI / 2 + i / 12 * Math.PI * 2, a1 = a0 + Math.PI * 2 / 12 - .03, ka = rise(u, .1 + i * .05), lit = on.includes(i + 1), hs = hot.includes(i + 1);
        alpha(ka, () => { x.save(); x.strokeStyle = lit ? GOLD : hs ? 'rgba(190,80,60,.75)' : 'rgba(255,255,255,.18)'; x.lineWidth = 70; x.beginPath(); x.arc(cx, cy, R, a0, a1); x.stroke(); x.restore(); });
        const am = (a0 + a1) / 2; txt(m, cx + Math.cos(am) * (R + 80), cy + Math.sin(am) * (R + 80) + 12, { s: 32, w: 700, f: F.serif, c: lit ? GOLD : hs ? '#E08A70' : C.dim, al: 'center', a: ka, id: 'mo' + i }); });
      cap(s.center || '寒い時期だけ', cx, cy - 10, rise(u, .7), { s: 50, c: GOLD, id: 'sc0' }); sub(s.center2 || '暑いと膠が傷む', cx, cy + 50, rise(u, .9), 'sc1'); L.forEach(lab); return; }

    if (s.mode === 'dry') { [{ n: '急いで乾かす', sub: '表面だけ縮んで割れる', crack: 1 }, { n: 'ゆっくり乾かす', sub: '形が落ち着く', crack: 0 }].forEach((p, i) => { const X = 960 + (i ? 1 : -1) * 380, ka = rise(u, .2 + i * .6), hi = s.hi === i;
        alpha(ka, () => stick(X, 520, 190, 520, { crack: p.crack && rise(u, 1.2) > .5, seed: i + 8, a: ka })); if (hi) alpha(ka, () => box(X - 140, 240, 280, 560, GOLD, 4));
        cap(p.n, X, 880, ka, { s: 44, c: hi ? GOLD : C.text, id: 'dn' + i }); sub(p.sub, X, 926, ka, 'ds' + i); }); L.forEach(lab); return; }
  },
