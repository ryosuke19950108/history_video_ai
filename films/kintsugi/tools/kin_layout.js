  kin(u, s, d) { // this film: schematics of kintsugi (no figures). modes
    // 'bowl' (a tea bowl from the side: tone white|celadon|raku|black|earth|blue; cracks = list of preset names a|b|c|base; fin = gold|silver|black|red|hidden|none (anim = the line drawn in);
    //   chip = a chip at the rim (filled with the finish); split = pieces apart → together (0..1 over the scene); staple = metal staples across crack a; rope = cord tied round; tape;
    //   yobi = the middle piece from another ware; two = [left opts, right opts] side by side; label under each),
    // 'layers' (the crack in section: 麦漆 → 錆漆 → 塗り → 金粉; upto = how many layers, hi = the one in gold), 'muro' (a damp box: 20 °C, 70–80 %, days counting up),
    // 'timing' (three panels: too early / just right / too late; hi), 'tree' (an urushi trunk with horizontal cuts and sap; n cuts), 'powder' (fine vs coarse gold powder; hi)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', GOLD2 = '#FFF1B8', SILVER = '#D6DCE2', URU = '#2A1712', URUR = '#9E2B22';
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const pl = (pts, col, w, k = 1) => { if (k <= 0 || pts.length < 2) return; let L = 0; const sg = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); sg.push(l); L += l; }
      let rem = L * clamp(k); x.strokeStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < pts.length && rem > 0; i++) { const q = Math.min(1, rem / sg[i - 1]); x.lineTo(lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q)); rem -= sg[i - 1]; } x.stroke(); };
    const ell = (cx, cy, rx, ry, col) => { x.fillStyle = col; x.beginPath(); x.ellipse(cx, cy, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); x.fill(); };
    const cap = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 36, w: 700, f: F.serif, c: o.c || C.text, al: 'center', a, shadow: 10, id: o.id });
    const sh = (c, f) => { const m = c.match(/\w\w/g).map(h => parseInt(h, 16)); return `rgb(${m.map(v => Math.round(clamp(v * f, 0, 255))).join(',')})`; };
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;
    const TONE = { white: ['#F1ECE0', '#CFC6B4'], celadon: ['#B8D4C0', '#7FA592'], raku: ['#C8664A', '#8A3524'], black: ['#4A3D36', '#211A16'], earth: ['#C9A57C', '#8E6A48'], blue: ['#EEF0F2', '#B9C2CC'] };
    const CR = { a: [[-.2, 0], [-.13, .17], [-.21, .35], [-.09, .55], [-.14, .76], [.0, 1.02]], b: [[.44, 0], [.37, .14], [.42, .27], [.26, .41], [-.1, .52]],
      c: [[.66, 0], [.6, .12], [.64, .24], [.57, .33]], base: [[-.45, .62], [-.2, .7], [.1, .66], [.42, .74]] };
    const bowl = (cx, by, w, h, o = {}) => { // returns nothing; draws a chawan standing on by
      const top = by - h, fw = w * .34, fh = h * .1, [c1, c2] = TONE[o.tone || 'white'];
      const N = (nx, ny) => [cx + nx * w / 2 * (1 - .32 * Math.pow(clamp(ny / .9), 2.2)), top + ny * (h - fh)];   // body narrows toward the foot
      const bodyP = () => { const p = new Path2D(); p.moveTo(cx - w / 2, top); for (let i = 0; i <= 20; i++) p.lineTo(...N(-1, i / 20 * .9 + .1 * (i / 20))); p.lineTo(cx - fw / 2, by - fh); p.lineTo(cx - fw / 2 + 6, by); p.lineTo(cx + fw / 2 - 6, by); p.lineTo(cx + fw / 2, by - fh);
        for (let i = 20; i >= 0; i--) p.lineTo(...N(1, i / 20)); p.closePath(); return p; };
      const paint = (o2 = {}) => { const p = bodyP(), [c1, c2] = TONE[o2.tone || o.tone || 'white']; const g = x.createLinearGradient(cx - w / 2, 0, cx + w / 2, 0); g.addColorStop(0, c2); g.addColorStop(.35, c1); g.addColorStop(.6, c1); g.addColorStop(1, c2); x.fillStyle = g; x.fill(p);
        x.save(); x.clip(p); const r = rnd(7); x.fillStyle = 'rgba(60,40,30,.10)'; for (let i = 0; i < 300; i++) x.fillRect(cx - w / 2 + r() * w, top + r() * h, 2, 2);
        if ((o2.tone || o.tone) === 'blue') { x.strokeStyle = 'rgba(40,70,150,.75)'; x.lineWidth = 5; for (let i = 0; i < 5; i++) { x.beginPath(); const yy = top + h * (.2 + i * .15); for (let j = 0; j <= 30; j++) { const xx = cx - w / 2 + j / 30 * w; x[j ? 'lineTo' : 'moveTo'](xx, yy + Math.sin(j * .9 + i) * 10); } x.stroke(); } }
        const gs = x.createLinearGradient(0, top, 0, by); gs.addColorStop(0, 'rgba(255,255,255,.18)'); gs.addColorStop(.3, 'rgba(255,255,255,0)'); gs.addColorStop(1, 'rgba(0,0,0,.25)'); x.fillStyle = gs; x.fillRect(cx - w, top, w * 2, h); x.restore();
        x.save(); x.strokeStyle = 'rgba(20,14,10,.55)'; x.lineWidth = 2; x.stroke(p); x.restore();
        ell(cx, top, w / 2, h * .07, sh(c2, .55)); ell(cx, top + h * .012, w / 2 * .965, h * .055, sh(c2, .38)); };
      const pieces = o.split !== undefined && o.split < 1;
      if (pieces) { const sp = 1 - eo(o.split); [[0, -1], [1, 0], [2, 1]].forEach(([r, dx]) => { x.save(); x.translate(dx * 90 * sp, (r === 1 ? -70 : 30) * sp); x.rotate(dx * .08 * sp); x.beginPath();
          const reg = r === 0 ? [[cx - 3 * w, top - 3 * w], ...CR.a.map(([a, b]) => N(a, b)), [cx - 3 * w, by + 3 * w]]
            : r === 1 ? [...CR.a.slice(0, 4).map(([a, b]) => N(a, b)), ...CR.b.slice().reverse().map(([a, b]) => N(a, b)), [N(.44, 0)[0], top - 3 * w], [N(-.2, 0)[0], top - 3 * w]]
            : [[N(.44, 0)[0], top - 3 * w], [cx + 3 * w, top - 3 * w], [cx + 3 * w, by + 3 * w], ...CR.a.slice(3).reverse().map(([a, b]) => N(a, b)), ...CR.b.slice().reverse().map(([a, b]) => N(a, b))];
          reg.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); x.clip(); paint(r === 1 && o.yobi ? { tone: 'blue' } : {}); x.restore(); }); }
      else { paint(); if (o.yobi) { x.save(); x.clip(bodyP()); x.beginPath(); [...CR.a.slice(0, 4).map(([a, b]) => N(a, b)), ...CR.b.slice().reverse().map(([a, b]) => N(a, b)), [N(.44, 0)[0], top - 40], [N(-.2, 0)[0], top - 40]].forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); x.clip(); x.globalAlpha *= o.yobi; paint({ tone: 'blue' }); x.restore(); } }
      // the lines
      const fin = o.fin || 'none', k = o.k ?? 1;
      const col = fin === 'gold' ? GOLD : fin === 'silver' ? SILVER : fin === 'black' ? URU : fin === 'red' ? URUR : fin === 'hidden' ? sh(c1, .86) : 'rgba(25,18,14,.85)';
      const lw = fin === 'none' ? 3 : fin === 'hidden' ? 3 : w * .014 + 4;
      if (!pieces || o.split >= 1) x.save(), x.clip(bodyP()), (o.cracks || []).forEach((cn, i) => { const pts = CR[cn].map(([a, b]) => N(a, b)), kk = clamp(k * 1.25 - i * .25);
        if (fin === 'gold' || fin === 'silver') { x.save(); x.shadowColor = fin === 'gold' ? 'rgba(255,214,120,.9)' : 'rgba(230,240,255,.8)'; x.shadowBlur = 18 * (o.glow ?? 1); pl(pts, col, lw, kk); x.restore(); pl(pts, fin === 'gold' ? GOLD2 : '#FFFFFF', lw * .3, kk); }
        else pl(pts, col, lw, kk); }), x.restore();
      if (o.chip) { const [px, py] = N(-.62, 0), cr = w * .06; x.save(); x.beginPath(); x.ellipse(px, py, cr * 1.3, cr, 0, 0, Math.PI); x.closePath(); x.clip();
        ell(px, py, cr * 1.3, cr, o.chip === 'open' ? 'rgba(30,22,18,1)' : fin === 'gold' ? GOLD : fin === 'silver' ? SILVER : col); if (fin === 'gold' && o.chip !== 'open') ell(px - cr * .3, py + cr * .25, cr * .5, cr * .25, 'rgba(255,245,200,.6)'); x.restore(); }
      if (o.staple) { const pts = CR.a.map(([a, b]) => N(a, b)); [.15, .38, .62, .85].slice(0, o.staple === true ? 4 : o.staple).forEach((q, i) => { const kq = clamp((o.sk ?? 1) * 4 - i), j = Math.min(pts.length - 2, Math.floor(q * (pts.length - 1))), f = q * (pts.length - 1) - j;
          const X = lerp(pts[j][0], pts[j + 1][0], f), Y = lerp(pts[j][1], pts[j + 1][1], f); alpha(kq, () => { x.save(); x.translate(X, Y); x.fillStyle = '#5C5F63'; x.fillRect(-w * .07, -9, w * .14, 18); x.fillStyle = '#8B9096'; x.fillRect(-w * .07, -9, w * .14, 6);
            ell(-w * .06, 0, 6, 6, '#2B2D30'); ell(w * .06, 0, 6, 6, '#2B2D30'); x.restore(); }); }); }
      if (o.rope) { const ka = o.rope; [.3, .62].forEach(q => { const [lx, ly] = N(-1, q), [rx] = N(1, q); alpha(ka, () => { x.save(); x.strokeStyle = '#9B7A4A'; x.lineWidth = 12; x.beginPath(); x.moveTo(lx, ly); x.quadraticCurveTo(cx, ly + 26, rx, ly); x.stroke(); x.strokeStyle = 'rgba(60,40,20,.5)'; x.lineWidth = 2; x.setLineDash([8, 8]); x.stroke(); x.restore(); }); }); ell(N(.2, .3)[0], N(.2, .3)[1] + 20, 14, 10, '#7D5F36'); }
      if (o.tape) [[-.5, .2], [.1, .35], [.55, .5]].forEach(([a, b], i) => { const [X, Y] = N(a, b); alpha(clamp(o.tape * 3 - i), () => { x.save(); x.translate(X, Y); x.rotate(-.5 + i * .4); x.fillStyle = 'rgba(232,222,190,.85)'; x.fillRect(-60, -16, 120, 32); x.restore(); }); });
    };

    if (s.mode === 'bowl') { const kk = rise(u, .05, .6), anim = s.anim ? eo(seg(u, .4, s.anim)) : 1, sp = s.split !== undefined ? (s.split === 'join' ? eo(seg(u, .3, 2.2)) : s.split) : undefined;
      const one = (o, cx, by, w, h, lb) => { alpha(kk, () => bowl(cx, by, w, h, { ...o, k: o.anim === false ? 1 : anim, split: sp, sk: s.staple ? eo(seg(u, .4, 2)) : 1, rope: o.rope ? rise(u, .4, 1) : 0, tape: o.tape ? eo(seg(u, .4, 1.5)) : 0 })); if (lb) cap(lb, cx, by + 70, rise(u, .7), { s: 38, c: o.hi ? GOLD : C.text, id: 'bl' + cx }); };
      if (s.two) s.two.forEach((o, i) => one(o, 960 + (i ? 1 : -1) * 420, 830, 620, 380, o.label));
      else one(s, s.cx ?? 960, s.by ?? 860, s.w ?? 880, s.h ?? 520, s.label);
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'layers') { const kk = rise(u, .05, .6), X0 = 560, X1 = 1360, Y0 = 380, Y1 = 900, gx = 960, gw = 60;
      const LY = [{ n: '麦漆', sub: '小麦粉＋生漆で貼る', c: '#6B3B22' }, { n: '錆漆', sub: '砥の粉＋漆で埋める', c: '#8A7A66' }, { n: '塗り', sub: '黒や赤の漆', c: URU }, { n: '金粉', sub: '半乾きに蒔く', c: GOLD }];
      alpha(kk, () => { const g = x.createLinearGradient(0, Y0, 0, Y1); g.addColorStop(0, '#E9E2D2'); g.addColorStop(1, '#BDB29C'); x.fillStyle = g;
        poly([[X0, Y0], [gx - gw, Y0], [gx - 14, Y1], [X0, Y1]], g); poly([[gx + gw, Y0], [X1, Y0], [X1, Y1], [gx + 14, Y1]], g);
        x.fillStyle = 'rgba(90,70,50,.18)'; const r = rnd(4); for (let i = 0; i < 500; i++) { const px = X0 + r() * (X1 - X0), py = Y0 + r() * (Y1 - Y0); if (Math.abs(px - gx) > gw + 4) x.fillRect(px, py, 3, 3); }
        txt('器', X0 + 90, Y1 - 40, { s: 40, w: 700, f: F.serif, c: '#5A4A3A', al: 'center', id: 'kL' }); txt('器', X1 - 90, Y1 - 40, { s: 40, w: 700, f: F.serif, c: '#5A4A3A', al: 'center', id: 'kR' }); });
      const up = s.upto ?? 4;
      for (let i = 0; i < up; i++) { const ka = rise(u, .3 + i * (s.dt ?? .45), .5);
        alpha(ka, () => { if (i === 0) poly([[gx - 22, Y1 - 420], [gx + 22, Y1 - 420], [gx + 14, Y1], [gx - 14, Y1]], LY[0].c);
          if (i === 1) poly([[gx - gw, Y0 + 20], [gx + gw, Y0 + 20], [gx + 22, Y1 - 420], [gx - 22, Y1 - 420]], LY[1].c);
          if (i === 2) x.fillStyle = URU, x.fillRect(gx - gw - 30, Y0 - 4, (gw + 30) * 2, 24);
          if (i === 3) { x.save(); x.shadowColor = 'rgba(255,214,120,.9)'; x.shadowBlur = 20; x.fillStyle = GOLD; x.fillRect(gx - gw - 30, Y0 - 14, (gw + 30) * 2, 12); x.restore(); const r = rnd(9); for (let j = 0; j < 40; j++) ell(gx - gw - 30 + r() * (gw + 30) * 2, Y0 - 12 + r() * 8, 2.5, 2.5, GOLD2); } });
        const ly = [Y1 - 140, Y0 + 230, Y0 + 50, Y0 - 110][i], hi = s.hi === i, lx = X1 + 60;
        alpha(ka, () => line(gx + gw + 40, ly, lx - 10, ly, hi ? GOLD : C.dim, 2));
        txt(LY[i].n, lx, ly + 12, { s: 44, w: 700, f: F.serif, c: hi ? GOLD : C.text, a: ka, shadow: 10, id: 'ln' + i }); txt(LY[i].sub, lx, ly + 56, { s: 28, c: C.dim, a: ka, shadow: 8, id: 'lsb' + i }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'muro') { const kk = rise(u, .05, .6), X0 = 560, Y0 = 330, BW = 800, BH = 560;
      alpha(kk, () => { x.fillStyle = '#6A4A30'; x.fillRect(X0, Y0, BW, BH); x.fillStyle = '#2E2219'; x.fillRect(X0 + 26, Y0 + 26, BW - 52, BH - 52);
        x.strokeStyle = 'rgba(0,0,0,.35)'; x.lineWidth = 2; for (let i = 1; i < 6; i++) line(X0, Y0 + i * BH / 6, X0 + 26, Y0 + i * BH / 6, 'rgba(0,0,0,.3)', 2);
        fill(X0 + 26, Y0 + BH - 150, BW - 52, 10, '#8A6A48'); bowl(X0 + BW / 2, Y0 + BH - 150, 330, 200, { tone: s.tone || 'white', cracks: ['a', 'b'], fin: 'none', tape: s.tape ? 1 : 0 });
        x.fillStyle = 'rgba(160,190,210,.35)'; x.fillRect(X0 + 40, Y0 + BH - 80, BW - 80, 34); });
      const ph = loop(3); for (let i = 0; i < 9; i++) { const q = (ph + i / 9) % 1; alpha(kk * Math.sin(q * Math.PI) * .7, () => ell(X0 + 90 + i * 78, Y0 + BH - 90 - q * 340, 22 + q * 26, 12 + q * 12, 'rgba(200,220,235,.22)')); }
      const kg = rise(u, .5); txt('20℃前後', X0 - 60, Y0 + 150, { s: 54, w: 700, f: F.serif, c: C.text, al: 'right', a: kg, shadow: 10, id: 'tC' }); txt('温かさ', X0 - 60, Y0 + 200, { s: 28, c: C.dim, al: 'right', a: kg, id: 'tC2' });
      txt('70〜80%', X0 + BW + 60, Y0 + 150, { s: 54, w: 700, f: F.serif, c: '#BFDCEB', a: kg, shadow: 10, id: 'hU' }); txt('湿り気', X0 + BW + 60, Y0 + 200, { s: 28, c: C.dim, a: kg, id: 'hU2' });
      if (s.days) { const n = Math.min(s.days, Math.floor(1 + eo(seg(u, .6, 3)) * (s.days - .01))); txt(n + '日目', X0 + BW + 60, Y0 + 380, { s: 64, w: 700, f: F.serif, c: GOLD, a: rise(u, .6), shadow: 10, id: 'dy' }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'timing') { const P = [{ n: '早すぎ', sub: '金が沈む' }, { n: 'ちょうど', sub: 'わずかな粘り' }, { n: '遅すぎ', sub: '金がつかない' }];
      P.forEach((p, i) => { const X = 960 + (i - 1) * 520, Y = 640, ka = rise(u, .2 + i * .4), hi = s.hi === i;
        alpha(ka, () => { fill(X - 200, Y, 400, 120, '#E4DCCB'); fill(X - 200, Y - 30, 400, 30, i === 0 ? '#3A1F18' : i === 1 ? '#2C1A14' : '#1E1411');
          if (i === 0) x.fillStyle = 'rgba(58,31,24,.6)', x.fillRect(X - 200, Y - 46, 400, 16);
          const r = rnd(i + 3), fall = loop(2.4, i * .3);
          for (let j = 0; j < 46; j++) { const px = X - 180 + r() * 360; let py;
            if (i === 0) py = Y - 120 + Math.min(1, fall * 1.6 + r() * .3) * 112; else if (i === 1) py = Y - 160 + Math.min(1, fall * 1.6 + r() * .2) * 126; else { const q = fall * 1.6 + r() * .2; py = q < 1 ? Y - 160 + q * 126 : Y - 34 - (q - 1) * 140; }
            ell(px, Math.min(py, i === 0 ? Y - 6 : Y - 34), 3.5, 3.5, i === 0 && py > Y - 40 ? 'rgba(232,194,90,.35)' : GOLD); }
          if (i === 1) { x.save(); x.shadowColor = 'rgba(255,214,120,.9)'; x.shadowBlur = 16; fill(X - 200, Y - 38, 400, 8, GOLD); x.restore(); }
          if (hi) box(X - 220, Y - 200, 440, 360, GOLD, 4); });
        cap(p.n, X, Y + 190, ka, { s: 46, c: hi ? GOLD : C.text, id: 'tn' + i }); txt(p.sub, X, Y + 240, { s: 30, c: C.dim, al: 'center', a: ka, shadow: 8, id: 'ts' + i }); });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'tree') { const kk = rise(u, .05, .6), cx = 960, X0 = cx - 120, X1 = cx + 120;
      alpha(kk, () => { const g = x.createLinearGradient(X0, 0, X1, 0); g.addColorStop(0, '#3E3026'); g.addColorStop(.5, '#6F5A47'); g.addColorStop(1, '#3A2C22'); x.fillStyle = g; x.fillRect(X0, 120, X1 - X0, 960);
        const r = rnd(3); x.strokeStyle = 'rgba(20,14,10,.4)'; x.lineWidth = 3; for (let i = 0; i < 26; i++) { const px = X0 + r() * 240; line(px, 120, px + (r() - .5) * 10, 1080, 'rgba(20,14,10,.25)', 2); } });
      const n = s.n ?? 6; for (let i = 0; i < n; i++) { const ka = s.anim ? rise(u, .3 + i * .35, .3) : kk, Y = 900 - i * 90;
        alpha(ka, () => { x.save(); x.strokeStyle = '#E9DCC0'; x.lineWidth = 7; x.beginPath(); x.moveTo(X0 + 40, Y); x.quadraticCurveTo(cx, Y + 14, X1 - 40, Y); x.stroke(); x.restore();
          if (i === n - 1) { const dr = eo(seg(u, .6 + i * .35, 2.5 + i * .35)); ell(cx - 10, Y + 12 + dr * 40, 9, 12 + dr * 8, 'rgba(236,226,196,.95)'); } }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'powder') { [{ n: '細かな粉', sub: 'やわらかく光る', g: 2.2, c: 1200 }, { n: '粗い粉', sub: '強く輝く', g: 6.5, c: 260 }].forEach((p, i) => { const X = 960 + (i ? 1 : -1) * 380, Y = 640, ka = rise(u, .2 + i * .5), hi = s.hi === i;
        alpha(ka, () => { const r = rnd(i + 11); for (let j = 0; j < p.c; j++) { const a = r() * Math.PI * 2, rr = Math.sqrt(r()) * 200; const px = X + Math.cos(a) * rr * 1.3, py = Y + Math.sin(a) * rr * .45;
            const tw2 = i ? (Math.sin(FR * .2 + j) > .7 ? 1 : .65) : .85; ell(px, py, p.g, p.g, `rgba(232,194,90,${tw2})`); if (i && tw2 === 1) { x.save(); x.shadowColor = '#FFF1B8'; x.shadowBlur = 14; ell(px, py, p.g * .6, p.g * .6, '#FFF6D0'); x.restore(); } }
          if (!i) { const g = x.createRadialGradient(X, Y, 10, X, Y, 260); g.addColorStop(0, 'rgba(255,230,150,.25)'); g.addColorStop(1, 'rgba(255,230,150,0)'); x.fillStyle = g; x.fillRect(X - 300, Y - 200, 600, 400); } });
        cap(p.n, X, Y + 220, ka, { s: 46, c: hi ? GOLD : C.text, id: 'pn' + i }); txt(p.sub, X, Y + 270, { s: 30, c: C.dim, al: 'center', a: ka, shadow: 8, id: 'ps' + i }); });
      (s.labels || []).forEach(lab); return; }
  },
