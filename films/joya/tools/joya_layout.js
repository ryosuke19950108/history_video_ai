  joya(u, s, d) { // this film: schematics of a Japanese temple bell (no figures). modes
    // 'parts' (the bell from the side: dragon loop, nipples, striking seat, mouth; show[], strike, waves), 'env' (the three parts of one strike over 60 s; hi 0|1|2, beat),
    // 'beat' (two close tones and their sum; show 1|2|'sum'), 'oval' (the mouth seen from below, swaying round ↔ oval; two, thick), 'top' (two striking seats make a heavy and a light direction),
    // 'mold' (casting mould in section; stage empty|pour|cool|out, gap), 'evol' (old bell vs Edo bell: seat lower, rim flared; hi 0|1), 'req' (ten bells, nine taken; p)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', BRONZE = '#7C6A48', BRONZE2 = '#9A8458', PATINA = '#5F6E58', DARK = '#2A2620', WOOD = '#8B5E3C', SAND = '#8C7458', CLAY = '#A8885E', MOLTEN = '#FF8A2A', BLUE = '#7FB6D9';
    const t = FR / 30, L = s.labels || [];
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const dot = (X, Y, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 42, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'center', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'center') => txt(tx, X, Y, { s: 30, c: C.dim, al, a, shadow: 8, id });
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 6) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; x.fillStyle = col; x.beginPath(); x.moveTo(x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6); x.lineTo(x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h); x.lineTo(x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h); x.closePath(); x.fill(); };
    // bell outline seen from the side: X centre, Y mouth, h height (without the dragon loop); o.fl rim flare (0..1), sc width scale
    const bpath = (X, Y, h, o = {}) => { const w = h * .64 * (o.sc || 1), fl = (o.fl || 0) * w * .07, r = w * .14; x.beginPath();
      x.moveTo(X - w / 2 - fl, Y); x.quadraticCurveTo(X - w / 2, Y - h * .1, X - w / 2, Y - h * .2); x.lineTo(X - w / 2 + w * .02, Y - h + r); x.quadraticCurveTo(X - w / 2 + w * .03, Y - h, X - w / 2 + r + w * .03, Y - h);
      x.lineTo(X + w / 2 - r - w * .03, Y - h); x.quadraticCurveTo(X + w / 2 - w * .03, Y - h, X + w / 2 - w * .02, Y - h + r); x.lineTo(X + w / 2, Y - h * .2); x.quadraticCurveTo(X + w / 2, Y - h * .1, X + w / 2 + fl, Y); x.closePath(); return w; };
    // the whole bell: bands, nipples, striking seat (tz = height of its centre, 0 mouth … 1 top), dragon loop; o.col, o.a
    const bell = (X, Y, h, o = {}) => { const tz = o.tz ?? .3; x.save(); x.globalAlpha *= o.a ?? 1;
      const w = bpath(X, Y, h, o); const g = x.createLinearGradient(X - w / 2, 0, X + w / 2, 0); g.addColorStop(0, '#3E3628'); g.addColorStop(.35, o.col || BRONZE2); g.addColorStop(.7, o.col || BRONZE); g.addColorStop(1, '#2E281E');
      x.fillStyle = g; x.fill(); x.strokeStyle = 'rgba(20,16,10,.8)'; x.lineWidth = 3; x.stroke();
      x.save(); bpath(X, Y, h, o); x.clip();
      for (const q of [.06, .14, .52, .6, .94]) ln([[X - w, Y - h * q], [X + w, Y - h * q]], 'rgba(30,24,16,.55)', q === .52 || q === .6 ? 5 : 3);
      for (const f of [-.25, .25]) { ln([[X + w * f - 7, Y - h * .14], [X + w * f - 7, Y - h * .94]], 'rgba(30,24,16,.5)', 3); ln([[X + w * f + 7, Y - h * .14], [X + w * f + 7, Y - h * .94]], 'rgba(30,24,16,.5)', 3); }
      // nipples (乳) in the upper panels
      for (const side of [-1, 1]) for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const px = X + side * (w * .29 + c * w * .065) * 1, py = Y - h * (.66 + r * .075); const hi = o.chi; x.fillStyle = hi ? GOLD : 'rgba(40,32,20,.75)'; x.beginPath(); x.arc(px, py, w * .022, 0, Math.PI * 2); x.fill(); x.fillStyle = 'rgba(220,200,150,.35)'; x.beginPath(); x.arc(px - 2, py - 2, w * .009, 0, Math.PI * 2); x.fill(); }
      x.restore();
      // striking seat: an eight-petal lotus
      const zr = w * (o.zr || .085), zx = X + (o.zx || 0) * w, zy = Y - h * tz; x.save(); x.translate(zx, zy);
      for (let i = 0; i < 8; i++) { x.save(); x.rotate(i * Math.PI / 4); x.fillStyle = o.za ? GOLD : '#B39A64'; x.beginPath(); x.ellipse(0, -zr * .58, zr * .3, zr * .5, 0, 0, Math.PI * 2); x.fill(); x.restore(); }
      dot(0, 0, zr * .34, o.za ? '#F6DE8E' : '#6E5C3C'); x.restore();
      // dragon loop on top
      x.strokeStyle = o.col || BRONZE2; x.lineWidth = h * .035; x.lineCap = 'round'; x.beginPath(); x.moveTo(X - w * .16, Y - h); x.bezierCurveTo(X - w * .2, Y - h * 1.16, X + w * .2, Y - h * 1.16, X + w * .16, Y - h); x.stroke();
      x.strokeStyle = 'rgba(20,16,10,.6)'; x.lineWidth = 2; x.stroke(); x.restore(); return { w, zx, zy, zr }; };
    const waves = (X, Y, k, amp = 1, n = 5) => { for (let i = 0; i < n; i++) { const q = (t * .45 + i / n) % 1, a = (1 - q) * k * amp; if (a <= .01) continue; x.save(); x.globalAlpha *= a * .7; x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(X, Y, 60 + q * 520, -1.1, 1.1); x.stroke(); x.beginPath(); x.arc(X, Y, 60 + q * 520, Math.PI - 1.1, Math.PI + 1.1); x.stroke(); x.restore(); } };
    const beatAmp = (tt, per = 1.1) => .55 + .45 * Math.cos(2 * Math.PI * tt / per);
    const kk = rise(u, .1, .6);

    if (s.mode === 'parts') { // the bell, side view, with the striking log on the right
      const X = s.bx || 900, Y = 900, h = 560; const sh = s.show || [];
      let swing = 0; if (s.strike) { const q = (t % 3.2) / 3.2; swing = q < .18 ? -eio(q / .18) : q < .3 ? -1 + eio((q - .18) / .12) : 0; }
      const hitAge = s.strike ? ((t % 3.2) - .58 + 3.2) % 3.2 : 9;
      alpha(kk, () => { const b = bell(X, Y, h, { tz: .3, za: sh.includes('za'), chi: sh.includes('chi') });
        if (s.waves || s.strike) waves(X, Y - h * .45, kk, s.strike ? Math.max(.25, 1 - hitAge / 3) * beatAmp(t) : beatAmp(t));
        // the log (しゅもく) hangs from two ropes
        const lx = X + b.w / 2 + 70 + 170 + swing * 150, ly = b.zy; ln([[lx - 110, 250], [lx - 110, ly - 26]], '#B8A27A', 3); ln([[lx + 110, 250], [lx + 110, ly - 26]], '#B8A27A', 3);
        x.save(); x.fillStyle = WOOD; x.beginPath(); x.roundRect(lx - 170, ly - 30, 340, 60, 28); x.fill(); x.strokeStyle = 'rgba(30,15,5,.7)'; x.lineWidth = 2; x.stroke();
        x.fillStyle = '#C9A37A'; x.beginPath(); x.ellipse(lx - 170, ly, 10, 30, 0, 0, Math.PI * 2); x.fill(); x.restore();
        const call = (key, px, py, tx, sub, side, i) => { if (!sh.includes(key)) return; const ka = rise(u, .4 + i * .3); const ex = side < 0 ? 380 : 1500;
          alpha(ka, () => { ln([[px, py], [ex + (side < 0 ? 40 : -40), py]], GOLD, 3); dot(px, py, 8, GOLD); }); T2(tx, ex, py + 14, ka, { al: side < 0 ? 'right' : 'left', c: GOLD, id: 'c' + key, s: 46 }); if (sub) S2(sub, ex, py + 58, ka, 'cs' + key, side < 0 ? 'right' : 'left'); };
        let i = 0;
        call('ryu', X, Y - h * 1.09, '竜頭', 'つり手', -1, i++); call('chi', X - b.w * .42, Y - h * .76, '乳', '小さな突起', -1, i++); call('za', b.zx, b.zy, 'つきざ', '蓮の花の飾り', -1, i++);
        call('kuchi', X - b.w / 2 + 10, Y - 6, '口', '下が開いている', -1, i++); if (sh.includes('shumoku')) { const ka = rise(u, .5); T2('しゅもく', lx, ly - 70, ka, { c: GOLD, id: 'sm' }); S2('丸太', lx, ly + 80, ka, 'sms'); }
      });
    }

    if (s.mode === 'env') { // one strike, 60 s: アタリ / オシ / オクリ; time axis stretched at the start
      const X0 = 240, X1 = 1680, YB = 620, AMP = 260; const tx = q => q <= 1 ? X0 + q * 130 : q <= 10 ? X0 + 130 + (q - 1) / 9 * 420 : X0 + 550 + (q - 10) / 50 * (X1 - X0 - 550);
      const env = q => q < .05 ? q / .05 : q < 1 ? 1 - .45 * (q - .05) / .95 : q < 10 ? .55 - .2 * (q - 1) / 9 : .35 * Math.exp(-(q - 10) / 16) * (s.beat === false ? 1 : beatAmp(q));
      const rev = s.full ? 1 : eio(seg(u, .05, .8)); const qmax = 60 * rev;
      const REG = [[0, 1, 'アタリ', '当たった瞬間'], [1, 10, 'オシ', '高めの音が数秒〜10秒'], [10, 60, 'オクリ', '低い音が数十秒']];
      REG.forEach(([a, b, nm, sub], i) => { const on = s.hi === undefined || s.hi === i; const xa = tx(a), xb = tx(b), ka = rise(u, .3 + i * .25);
        if (s.hi === i) alpha(ka * .12, () => fill(xa, YB - AMP - 30, xb - xa, AMP * 2 + 60, GOLD));
        T2(nm, (xa + xb) / 2, YB - AMP - 80, ka * (on ? 1 : .45), { c: s.hi === i ? GOLD : C.text, id: 'rn' + i, s: i === 0 ? 38 : 46 }); if (s.hi === i) S2(sub, (xa + xb) / 2, YB - AMP - 30, ka, 'rs' + i); });
      alpha(kk, () => { x.save(); x.beginPath(); for (let q = 0; q <= qmax; q += .02) x.lineTo(tx(q), YB - env(q) * AMP); for (let q = qmax; q >= 0; q -= .02) x.lineTo(tx(q), YB + env(q) * AMP); x.closePath();
        const g = x.createLinearGradient(X0, 0, X1, 0); g.addColorStop(0, 'rgba(232,194,90,.9)'); g.addColorStop(1, 'rgba(232,194,90,.55)'); x.fillStyle = g; x.fill(); x.restore();
        ln([[X0, YB], [X1, YB]], 'rgba(255,255,255,.35)', 2); for (const q of [0, 1, 10, 30, 60]) { ln([[tx(q), YB + AMP + 8], [tx(q), YB + AMP + 22]], C.dim, 2); }
        if (s.mark) { const a = rise(u, .7); alpha(a, () => { ln([[tx(40), YB - 160], [tx(40), YB + 160]], BLUE, 3, [10, 8]); ln([[tx(50), YB - 160], [tx(50), YB + 160]], BLUE, 3, [10, 8]); }); T2(s.mark, tx(45), YB - 190, a, { c: BLUE, id: 'mk', s: 38 }); } });
      for (const q of [0, 1, 10, 30, 60]) txt(q + '秒', tx(q), YB + AMP + 56, { s: 26, f: F.mono, c: C.dim, al: 'center', a: kk, id: 'tk' + q, pass: true });
    }

    if (s.mode === 'beat') { // two tones a little apart, and what you hear when both sound
      const X0 = 260, X1 = 1660, f1 = 11, f2 = 12.2, sp = t * 1.6, show = s.show ?? 'sum'; const rows = [[380, f1, '音 1'], [560, f2, '音 2']];
      const wave = (Y, fn, amp, col, lw, a) => alpha(a, () => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.beginPath(); for (let X = X0; X <= X1; X += 3) { const q = (X - X0) / (X1 - X0); x.lineTo(X, Y - fn(q) * amp); } x.stroke(); x.restore(); });
      rows.forEach(([Y, f, nm], i) => { if (show === 1 && i) return; const a = rise(u, .1 + i * .35); wave(Y, q => Math.sin(2 * Math.PI * (f * q - sp)), 52, i ? BLUE : GOLD, 4, a); txt(nm, X0 - 30, Y + 10, { s: 30, c: i ? BLUE : GOLD, al: 'right', a, id: 'bn' + i, w: 700 }); });
      if (show === 'sum') { const a = rise(u, .9); const fn = q => (Math.sin(2 * Math.PI * (f1 * q - sp)) + Math.sin(2 * Math.PI * (f2 * q - sp))) / 2;
        wave(820, fn, 120, '#F4E4C0', 4, a); alpha(a * .8, () => { for (const sg of [1, -1]) { x.save(); x.strokeStyle = 'rgba(232,194,90,.8)'; x.setLineDash([10, 8]); x.lineWidth = 3; x.beginPath(); for (let X = X0; X <= X1; X += 6) { const q = (X - X0) / (X1 - X0); x.lineTo(X, 820 - sg * 120 * Math.abs(Math.cos(Math.PI * (f2 - f1) * q))); } x.stroke(); x.restore(); } });
        txt('重なると', X0 - 30, 830, { s: 30, c: C.text, al: 'right', a, id: 'bs', w: 700 }); }
    }

    if (s.mode === 'oval') { // the mouth seen from below: round → oval → round → oval turned
      const draw = (X, Y, R, rot, f, e, col, a, lbl, sub, i) => alpha(a, () => { const ph = Math.cos(2 * Math.PI * f * t), ex = e * ph;
        x.save(); x.translate(X, Y); x.rotate(rot); x.strokeStyle = 'rgba(255,255,255,.25)'; x.lineWidth = 2; x.setLineDash([8, 8]); x.beginPath(); x.arc(0, 0, R, 0, Math.PI * 2); x.stroke(); x.setLineDash([]);
        x.strokeStyle = col; x.lineWidth = 16; x.beginPath(); x.ellipse(0, 0, R * (1 + ex), R * (1 - ex), 0, 0, Math.PI * 2); x.stroke();
        if (s.thick && i === 0) { x.fillStyle = GOLD; x.beginPath(); x.ellipse(R * (1 + ex) , 0, 22, 34, 0, 0, Math.PI * 2); x.fill(); }
        x.restore(); if (lbl) T2(lbl, X, Y + R + 110, a, { c: col === BLUE ? BLUE : GOLD, id: 'ol' + i }); if (sub) S2(sub, X, Y + R + 156, a, 'os' + i); });
      if (s.two) { draw(620, 560, 190, 0, .9, .13, GOLD, rise(u, .1), s.l1 ?? 'この向きに揺れる', s.s1, 0); draw(1300, 560, 190, Math.PI / 4, .9 * (s.same ? 1 : 1.12), .13, BLUE, rise(u, .5), s.l2 ?? '45度ずれた向き', s.s2, 1); }
      else { const ph = (t * .45) % 2; draw(960, 560, 250, ph < 1 ? 0 : Math.PI / 4, 1.1, .12, GOLD, kk, null, null, 0); }
    }

    if (s.mode === 'top') { // seen from above: two striking seats opposite each other → one direction heavier
      const X = 960, Y = 580, R = 250; alpha(kk, () => { x.strokeStyle = BRONZE2; x.lineWidth = 34; x.beginPath(); x.arc(X, Y, R, 0, Math.PI * 2); x.stroke();
        for (const sd of [-1, 1]) { x.fillStyle = s.hi ? GOLD : '#B39A64'; x.beginPath(); x.ellipse(X + sd * (R + 26), Y, 24, 56, 0, 0, Math.PI * 2); x.fill(); } });
      const a1 = rise(u, .45), a2 = rise(u, .8); alpha(a1, () => { ln([[X - R - 120, Y], [X + R + 120, Y]], GOLD, 4, [14, 10]); }); T2(s.l1 ?? 'つきざのある向き：重い', X, Y - R - 70, a1, { c: GOLD, id: 'tl1' });
      alpha(a2, () => { ln([[X, Y - R - 30], [X, Y + R + 30]], BLUE, 4, [14, 10]); }); T2(s.l2 ?? 'もう一方：軽い', X + R + 60, Y + R + 40, a2, { c: BLUE, id: 'tl2', al: 'left' });
      if (s.sub) S2(s.sub, X, 980 - 70, rise(u, 1.1), 'tsb');
    }

    if (s.mode === 'mold') { // casting mould, section: outer mould + inner core; the gap is the bell's wall
      const X = 960, Y = 880, h = 600, st = s.stage || 'empty'; const lvl = st === 'pour' ? eio(seg(u, .1, .95)) : (st === 'cool' || st === 'out') ? 1 : 0;
      const mk = st === 'out' ? 1 - rise(u, .1, .8) : 1;
      alpha(kk * mk, () => { x.fillStyle = SAND; x.fillRect(X - 380, Y - h - 70, 760, h + 70); for (let i = 0; i < 40; i++) ln([[X - 380 + i * 22, Y - h - 70], [X - 380 + i * 22 - 60, Y]], 'rgba(60,45,30,.18)', 2);
        bpath(X, Y, h, { sc: 1 }); x.fillStyle = '#17130F'; x.fill(); });
      // molten bronze in the gap (fills from the mouth up), or the bell itself once out
      if (lvl > 0) { x.save(); bpath(X, Y, h, { sc: 1 }); x.clip(); const top = Y - (h + 20) * lvl; const glow = st === 'pour' ? 1 : st === 'cool' ? 1 - rise(u, .1, .9) : 0;
        x.fillStyle = glow > 0 ? `rgb(${Math.round(lerp(124, 255, glow))},${Math.round(lerp(106, 138, glow))},${Math.round(lerp(72, 42, glow))})` : BRONZE2; x.fillRect(X - 400, top, 800, Y - top + 4);
        if (glow > .2) { x.globalAlpha = glow * .5; x.shadowColor = '#FF9A40'; x.shadowBlur = 50; x.fillStyle = 'rgba(255,190,90,.4)'; x.fillRect(X - 400, top, 800, Y - top); } x.restore(); }
      alpha(kk * mk, () => { bpath(X, Y + 2, h * .9, { sc: .93 / .9 * .9 }); x.fillStyle = CLAY; x.fill(); for (let i = 0; i < 12; i++) ln([[X - 160, Y - 40 - i * 42], [X + 160, Y - 40 - i * 42]], 'rgba(80,55,30,.25)', 2);
        if (st === 'pour') { const q = seg(u, .05, .95); if (q < 1) { ln([[X + 300, Y - h - 200], [X + 300, Y - h - 70]], MOLTEN, 18); x.fillStyle = MOLTEN; x.fillRect(X + 286, Y - h - 70, 28, 70); } } });
      if (st === 'out') bell(X, Y, h * .98, { tz: .3, a: rise(u, .3, .8) });
      if (s.gap) { const a = rise(u, .5); const wv = h * .64, gx = X - wv / 2 + 18; alpha(a, () => { arrow(gx - 200, Y - h * .45, gx - 8, Y - h * .45, GOLD, 5); }); T2(s.gap, gx - 220, Y - h * .45 + 14, a, { al: 'right', c: GOLD, id: 'gp' }); if (s.gsub) S2(s.gsub, gx - 220, Y - h * .45 + 62, a, 'gps', 'right'); }
      if (s.tags) { const a = rise(u, .35); T2('外側の型', X + 420, Y - h + 40, a, { al: 'left', id: 'tg1' }); T2('内側の型', X + 420, Y - 160, a, { al: 'left', id: 'tg2' }); alpha(a, () => { ln([[X + 400, Y - h + 26], [X + 330, Y - h + 60]], C.dim, 2); ln([[X + 400, Y - 174], [X + 120, Y - 200]], C.dim, 2); }); }
    }

    if (s.mode === 'evol') { // the oldest dated bell (698) beside an Edo-period bell
      const B2 = [[600, { tz: .44, fl: 0 }, '古い鐘', '698年ごろ'], [1320, { tz: .27, fl: 1 }, '今の鐘', '江戸時代のころから']];
      B2.forEach(([X, o, nm, sub], i) => { const a = rise(u, .1 + i * .4), on = s.hi === undefined || s.hi === i; alpha(a * (on ? 1 : .55), () => { const b = bell(X, 880, 500, { ...o, za: s.hi === i }); if (s.arrow && i === 1) { arrow(X + b.w / 2 + 60, 880 - 500 * .44, X + b.w / 2 + 60, b.zy - 10, GOLD, 6); } if (s.rim && i === 1) { x.save(); x.strokeStyle = GOLD; x.lineWidth = 5; x.beginPath(); x.arc(X - b.w / 2 - 8, 872, 44, 0, Math.PI * 2); x.stroke(); x.restore(); } });
        T2(nm, X, 280, a, { c: s.hi === i ? GOLD : C.text, id: 'en' + i, s: 46 }); S2(sub, X, 330, a, 'es' + i); });
    }

    if (s.mode === 'req') { // ten bells; about nine were taken in the war
      const p = s.p ?? 1; for (let i = 0; i < 10; i++) { const X = 380 + (i % 5) * 290, Y = 570 + Math.floor(i / 5) * 290, a = rise(u, .05 + i * .04); const gone = i > 0 && p > 0 ? rise(u, .5 + (i - 1) * .07) : 0;
        alpha(a * (1 - gone * .82), () => bell(X, Y, 190, { tz: .3, za: i === 0 && p > 0 })); if (gone > .05) alpha(a * gone, () => { x.save(); x.setLineDash([8, 8]); x.strokeStyle = 'rgba(255,255,255,.45)'; x.lineWidth = 2; bpath(X, Y, 190); x.stroke(); x.restore(); }); }
      if (p > 0) T2(s.cap || 'およそ9割が失われた', 960, 300, rise(u, 1.1), { c: GOLD, id: 'rq', s: 50 });
    }
    L.forEach(lab);
  },
