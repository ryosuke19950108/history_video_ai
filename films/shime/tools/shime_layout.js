  shime(u, s, d) { // this film: schematics of straw rope and shimenawa (no figures). modes
    // 'rope' (a straw rope of two strands; dir 'right' 右縄 | 'left' 左縄 | 'both'; hi = 'right'|'left'; make = the two bundles winding as it plays; force = arrows of the strands pulling back),
    // 'rub' (two palms as bars rubbing: the easy stroke for a right-handed person vs the reversed one), 'shapes' (thick-to-thin, swollen middle, ring; hi index; shide),
    // 'bound' (a rope across a gateway: this side / the sacred side), 'giant' (Izumo's rope 13 m / 5 t against a 1.7 m scale), 'field' (1.5 ha against a baseball ground),
    // 'rice' (green stalks cut before the ears fill vs ripe stalks bowed; timing = early|just|late), 'pick' (dry stalks, the extra leaves stripped one by one),
    // 'bundle' (two 18 m bundles → one 13 m rope; crew = 80 dots, 2 cranes, 5 hours), 'jomon' (a twisted cord rolled over clay leaves its mark),
    // 'iwato' (a cave mouth, light coming back, a rope drawn across behind), 'snakes' (two strands wound like two snakes), 'mochi' (two stacked rice cakes as a coil),
    // 'door' (a doorway with a rope; boy = chili and charcoal, girl = pine needles and paper), 'kazari' (east: a ring with ornaments / west: a long rope with straw hanging),
    // 'izumo' (where the thick end goes: most shrines vs Izumo, seen from the front), 'lr' (everyday right / sacred left)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = '#E8C25A', STRAW = '#D9C27E', STRAW2 = '#B89A52', GREEN = '#9DB36A', GREEN2 = '#6F8A44', PAPER = '#F4F0E6', RED = '#C8503A';
    const cap = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 40, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'center', a, shadow: 10, id: o.id });
    const sub = (t, X, Y, a, id, al = 'center') => txt(t, X, Y, { s: 28, c: C.dim, al, a, shadow: 8, id });
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;
    const poly = (pts, col, st, lw = 3) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 8) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; poly([[x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6], [x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h], [x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h]], col); };
    const carc = (cx, cy, R, a0, a1, col = GOLD, lw = 6) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; x.beginPath(); x.arc(cx, cy, R, a0, a1, a1 < a0); x.stroke(); const an = a1, ex = cx + Math.cos(an) * R, ey = cy + Math.sin(an) * R, tg = an + (a1 > a0 ? Math.PI / 2 : -Math.PI / 2), h = lw * 3;
      poly([[ex + Math.cos(tg) * h * .7, ey + Math.sin(tg) * h * .7], [ex + Math.cos(tg + 2.5) * h, ey + Math.sin(tg + 2.5) * h], [ex + Math.cos(tg - 2.5) * h, ey + Math.sin(tg - 2.5) * h]], col); x.restore(); };
    // a straw rope along a path from X0 to X1 at height Y; rad(t) gives the half-thickness (t 0..1); sg = +1 / -1 mirrors the lay; ph moves the strands; prog draws only part of the twist
    const rope = (X0, X1, Y, rad, sg = 1, o = {}) => { const pitch = o.pitch || 70, prog = o.prog ?? 1, Xp = lerp(X0, X1, prog), N = 60;
      x.save(); x.globalAlpha *= o.a ?? 1;
      const tube = () => { x.beginPath(); for (let i = 0; i <= N; i++) { const t = i / N, X = lerp(X0, Xp, t), r = rad(lerp(0, prog, t)); i ? x.lineTo(X, Y - r) : x.moveTo(X, Y - r); } for (let i = N; i >= 0; i--) { const t = i / N, X = lerp(X0, Xp, t), r = rad(lerp(0, prog, t)); x.lineTo(X, Y + r); } x.closePath(); };
      const rmax = Math.max(...[0, .25, .5, .75, 1].map(rad));
      tube(); const g = x.createLinearGradient(0, Y - rmax, 0, Y + rmax); g.addColorStop(0, '#E9D490'); g.addColorStop(.45, '#F3E4AE'); g.addColorStop(1, '#9C8040'); x.fillStyle = g; x.fill();
      x.save(); tube(); x.clip(); const sl = rmax * 1.25 * sg;
      for (let X = X0 - pitch * 3; X < Xp + pitch * 2; X += pitch) { const gg = x.createLinearGradient(X, 0, X + pitch, 0); gg.addColorStop(0, 'rgba(110,80,30,.55)'); gg.addColorStop(.25, 'rgba(110,80,30,0)'); gg.addColorStop(.7, 'rgba(255,245,210,.25)'); gg.addColorStop(1, 'rgba(110,80,30,.5)');
        x.fillStyle = gg; x.beginPath(); x.moveTo(X - sl, Y - rmax); x.lineTo(X + pitch - sl, Y - rmax); x.lineTo(X + pitch + sl, Y + rmax); x.lineTo(X + sl, Y + rmax); x.closePath(); x.fill();
        x.strokeStyle = 'rgba(70,50,18,.7)'; x.lineWidth = 2.5; x.beginPath(); x.moveTo(X - sl, Y - rmax); x.quadraticCurveTo(X + sl * .15, Y, X + sl, Y + rmax); x.stroke();
        x.strokeStyle = 'rgba(120,92,40,.35)'; x.lineWidth = 1.2; for (let q = 1; q < 5; q++) { const dx = q * pitch / 5; x.beginPath(); x.moveTo(X + dx - sl, Y - rmax); x.quadraticCurveTo(X + dx + sl * .15, Y, X + dx + sl, Y + rmax); x.stroke(); } }
      x.restore(); tube(); x.strokeStyle = 'rgba(70,50,18,.6)'; x.lineWidth = 2; x.stroke();
      if (prog < 1) { const r = rad(prog); [-1, 1].forEach(sd => { x.fillStyle = sd > 0 ? STRAW : '#CDB26A'; x.strokeStyle = 'rgba(70,50,18,.5)'; x.lineWidth = 2; x.beginPath(); x.moveTo(Xp - 4, Y - r * .1 * sd); x.quadraticCurveTo(Xp + 140, Y + sd * (r + 20), X1, Y + sd * (r + 70)); x.lineTo(X1, Y + sd * (r * 1.6 + 70)); x.quadraticCurveTo(Xp + 140, Y + sd * (r * 1.8 + 20), Xp - 4, Y + sd * r); x.closePath(); x.fill(); x.stroke(); }); }
      x.restore(); };
    const shide = (X, Y, sc = 1, a = 1) => alpha(a, () => { x.save(); x.translate(X, Y); x.scale(sc, sc); poly([[-14, 0], [14, 0], [14, 40], [34, 40], [34, 90], [8, 90], [8, 140], [28, 140], [28, 190], [0, 190], [0, 140], [-20, 140], [-20, 90], [-6, 90], [-6, 40], [-14, 40]], PAPER, 'rgba(120,110,90,.6)', 1.5); x.restore(); });
    const tare = (X, Y, len, a = 1) => alpha(a, () => { x.save(); x.strokeStyle = STRAW; x.lineWidth = 3; for (let q = -6; q <= 6; q++) { x.beginPath(); x.moveTo(X + q * 3, Y); x.lineTo(X + q * 3.6, Y + len + Math.abs(q) * -2); x.stroke(); } x.restore(); });
    const L = s.labels || [];

    if (s.mode === 'rope') { const both = s.dir === 'both', rows = both ? ['right', 'left'] : [s.dir || 'left'];
      rows.forEach((w, j) => { const Y = both ? 450 + j * 300 : 600, ka = rise(u, .1 + j * .45), hi = !s.hi || s.hi === w, sg = w === 'right' ? 1 : -1;
        const mk = s.make ? eio(seg(u, .3, 3)) : 1;
        rope(480, 1500, Y, () => 52, sg, { a: ka * (hi ? 1 : .4), prog: mk, pitch: 80 });
        if (s.force) { const kf = rise(u, 1.2); alpha(kf, () => { carc(1600, Y, 54, -1.2 * sg, 1.2 * sg, GOLD, 6); }); }
        txt(w === 'right' ? '右縄' : '左縄', 250, Y - 14, { s: 56, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'rn' + j });
        txt(w === 'right' ? 'ふだんの縄' : 'しめ縄', 250, Y + 44, { s: 32, c: hi ? C.text : C.dim, al: 'left', a: ka, shadow: 8, id: 'rs' + j }); });
      L.forEach(lab); return; }

    if (s.mode === 'rub') { const rows = s.which === 'both' ? ['right', 'left'] : [s.which || 'right'];
      rows.forEach((w, j) => { const Y = rows.length > 1 ? 470 + j * 300 : 600, ka = rise(u, .1 + j * .5), hi = !s.hi || s.hi === w, q = Math.sin(FR / 30 * Math.PI * 1.2) * (w === 'right' ? 1 : -1);
        alpha(ka * (hi ? 1 : .4), () => { x.save(); x.fillStyle = '#8A6A48'; x.beginPath(); x.roundRect(760 + q * 90, Y - 70, 420, 52, 26); x.fill(); x.fillStyle = '#6E5238'; x.beginPath(); x.roundRect(760 - q * 90, Y + 18, 420, 52, 26); x.fill(); x.restore();
          rope(840, 1100, Y, () => 12, w === 'right' ? 1 : -1, { pitch: 22 });
          txt('右手', 740 + q * 90, Y - 44, { s: 28, c: C.text, al: 'right', a: 1, shadow: 8, id: 'rh' + j }); txt('左手', 740 - q * 90, Y + 44, { s: 28, c: C.text, al: 'right', a: 1, shadow: 8, id: 'lh' + j });
          arrow(1260, Y - 44, 1460, Y - 44, w === 'right' ? GOLD : '#BBB', 7); arrow(1460, Y + 44, 1260, Y + 44, w === 'right' ? GOLD : '#BBB', 7); if (w === 'left') { arrow(1460, Y - 44, 1260, Y - 44, GOLD, 7); arrow(1260, Y + 44, 1460, Y + 44, GOLD, 7); } });
        txt(w === 'right' ? '右縄' : '左縄', 250, Y - 14, { s: 52, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'un' + j });
        txt(w === 'right' ? '自然に力が入る向き' : '手の動きを裏返す', 250, Y + 42, { s: 30, c: hi ? C.text : C.dim, al: 'left', a: ka, shadow: 8, id: 'us' + j }); });
      L.forEach(lab); return; }

    if (s.mode === 'shapes') { const items = [{ n: '片側が太い', f: t => lerp(70, 18, t) }, { n: '真ん中がふくらむ', f: t => 18 + 60 * Math.sin(t * Math.PI) }, { n: '輪にした飾り', ring: 1 }];
      items.forEach((it, i) => { const ka = rise(u, .1 + i * .4), hi = s.hi === undefined || s.hi === i, Y = 360 + i * 230;
        alpha(ka * (hi ? 1 : .4), () => { if (it.ring) { x.save(); x.strokeStyle = STRAW; x.lineWidth = 26; x.beginPath(); x.arc(1000, Y + 10, 78, 0, Math.PI * 2); x.stroke(); x.strokeStyle = 'rgba(90,60,20,.5)'; x.lineWidth = 2; for (let q = 0; q < 24; q++) { const an = q / 24 * Math.PI * 2; x.beginPath(); x.moveTo(1000 + Math.cos(an) * 66, Y + 10 + Math.sin(an) * 66); x.lineTo(1000 + Math.cos(an + .2) * 90, Y + 10 + Math.sin(an + .2) * 90); x.stroke(); } x.restore(); tare(1000, Y + 90, 80); shide(1060, Y + 70, .45); }
          else { rope(640, 1360, Y, it.f, -1, { pitch: 60 }); if (s.shide) [0.3, 0.5, 0.7].forEach(t => shide(lerp(640, 1360, t), Y + it.f(t) - 6, .5)); } });
        txt(it.n, 250, Y + 10, { s: 40, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'left', a: ka, shadow: 10, id: 'sn' + i }); });
      L.forEach(lab); return; }

    if (s.mode === 'shide') { const kk = rise(u, .1, .6); rope(420, 1500, 420, () => 46, -1, { a: kk, pitch: 70 }); [.25, .5, .75].forEach((t, i) => shide(lerp(420, 1500, t), 460, 1.3, rise(u, .4 + i * .3)));
      if (s.bolt) { const kb = rise(u, 1.4); alpha(kb, () => ln([[1660, 330], [1610, 460], [1680, 470], [1600, 640], [1700, 650], [1590, 860]], GOLD, 6)); txt('稲妻', 1700, 860, { s: 36, w: 700, f: F.serif, c: GOLD, al: 'left', a: kb, shadow: 10, id: 'bt' }); }
      txt('しで', 960, 900, { s: 44, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .8), shadow: 10, id: 'sd' }); L.forEach(lab); return; }

    if (s.mode === 'bound') { const kk = rise(u, .1, .6), Y = 430;
      alpha(kk, () => { x.fillStyle = '#6E4A2A'; x.fillRect(560, 300, 44, 640); x.fillRect(1316, 300, 44, 640); });
      rope(560, 1360, Y, t => 30 + 10 * Math.sin(t * Math.PI), -1, { a: kk, pitch: 60 }); [.3, .5, .7].forEach(t => shide(lerp(560, 1360, t), Y + 30, .7, kk));
      alpha(rise(u, .6), () => { x.fillStyle = 'rgba(232,194,90,.10)'; x.fillRect(1380, 220, 540, 760); });
      txt('ふだんの場所', 300, 640, { s: 40, w: 700, f: F.serif, c: C.text, al: 'center', a: rise(u, .5), shadow: 10, id: 'b1' }); txt('神聖な場所', 1640, 640, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .7), shadow: 10, id: 'b2' });
      if (s.stop) { const q = loop(2.6), p = Math.min(q / .5, 1); alpha(rise(u, 1), () => { x.fillStyle = C.text; x.beginPath(); x.arc(lerp(240, 500, ss(p)), 820, 14, 0, Math.PI * 2); x.fill(); }); txt('足を止める', 960, 860, { s: 32, c: C.dim, al: 'center', a: rise(u, 1.2), shadow: 8, id: 'b3' }); }
      L.forEach(lab); return; }

    if (s.mode === 'giant') { const kk = rise(u, .1, .6), X0 = 300, X1 = 1560, Y = 520, m = (X1 - X0) / 13;
      rope(X0, X1, Y, t => lerp(40, 150, Math.sin(t * Math.PI) ** .7), -1, { a: kk, pitch: 110 }); [.3, .5, .7].forEach(t => shide(lerp(X0, X1, t), Y + 130, .6, kk));
      const kr = rise(u, .6); alpha(kr, () => { ln([[X0, 860], [X1, 860]], C.text, 3); for (let i = 0; i <= 13; i++) ln([[X0 + i * m, 850], [X0 + i * m, 870]], C.text, 2); });
      txt('長さ およそ13メートル', 930, 915, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: kr, shadow: 10, id: 'g1' });
      if (s.scale) { const ks = rise(u, 1); alpha(ks, () => { x.fillStyle = 'rgba(232,224,210,.7)'; x.fillRect(1640, 860 - 1.7 * m, 22, 1.7 * m); }); txt('1.7m', 1680, 860 - 1.7 * m - 10, { s: 26, c: C.dim, al: 'left', a: ks, shadow: 8, id: 'g2' }); txt('大人の背丈', 1680, 850, { s: 24, c: C.dim, al: 'left', a: ks, shadow: 8, id: 'g3' }); }
      if (s.weight) txt('重さ およそ5トン', 930, 300, { s: 44, w: 700, f: F.serif, c: C.text, al: 'center', a: rise(u, .9), shadow: 10, id: 'g4' });
      L.forEach(lab); return; }

    if (s.mode === 'field') { const kk = rise(u, .1, .6), sc = 4.2, side = Math.sqrt(15000) * sc, X = 960 - side / 2 - 260, Y = 560 - side / 2;
      alpha(kk, () => { x.fillStyle = 'rgba(157,179,106,.35)'; x.fillRect(X, Y, side, side); x.strokeStyle = GREEN; x.lineWidth = 3; x.strokeRect(X, Y, side, side);
        x.strokeStyle = 'rgba(111,138,68,.5)'; x.lineWidth = 2; for (let q = 1; q < 16; q++) ln([[X + q * side / 16, Y + 6], [X + q * side / 16, Y + side - 6]], 'rgba(111,138,68,.45)', 2); });
      txt('1.5ヘクタール', X + side / 2, Y + side + 60, { s: 42, w: 700, f: F.serif, c: GOLD, al: 'center', a: kk, shadow: 10, id: 'f1' }); txt('大しめ縄1本分の田', X + side / 2, Y + side + 106, { s: 28, c: C.dim, al: 'center', a: kk, shadow: 8, id: 'f2' });
      if (s.ball) { const kb = rise(u, .8), cx = 1340, cy = 820, R = 122 * sc * .5; alpha(kb, () => { x.save(); x.fillStyle = 'rgba(232,224,210,.12)'; x.strokeStyle = C.text; x.lineWidth = 3; x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, R, -Math.PI * .75, -Math.PI * .25); x.closePath(); x.fill(); x.stroke();
          x.strokeStyle = 'rgba(232,224,210,.6)'; x.beginPath(); const b = 27.4 * sc * .5; x.moveTo(cx, cy); x.lineTo(cx - b * .707, cy - b * .707); x.lineTo(cx, cy - b * 1.414); x.lineTo(cx + b * .707, cy - b * .707); x.closePath(); x.stroke(); x.restore(); });
        txt('野球のグラウンド（目安）', cx, cy + 60, { s: 30, c: C.text, al: 'center', a: kb, shadow: 8, id: 'f3' }); }
      L.forEach(lab); return; }

    if (s.mode === 'rice') { const kk = rise(u, .1, .6), tm = s.timing;
      const stalk = (X, ripe, a, h = 440) => alpha(a, () => { const top = 800 - h, bend = ripe ? 120 : 0; x.save(); x.strokeStyle = ripe ? '#C9A24A' : GREEN2; x.lineWidth = 6; x.beginPath(); x.moveTo(X, 800); x.quadraticCurveTo(X, top + 40, X + bend, top + bend * .9); x.stroke();
        x.strokeStyle = ripe ? '#D8B860' : GREEN; x.lineWidth = 4; [[.35, -1], [.55, 1], [.7, -1]].forEach(([f, sd]) => { const yy = 800 - h * f; x.beginPath(); x.moveTo(X, yy); x.quadraticCurveTo(X + sd * 60, yy - 50, X + sd * 110, yy - 30); x.stroke(); });
        for (let q = 0; q < 9; q++) { const t = q / 9, ex = lerp(X, X + bend, t + .1), ey = lerp(top + 40, top + bend * .9, t + .1) - (ripe ? -q * 10 : q * 26); x.fillStyle = ripe ? '#E0BE5C' : '#B9CC84'; x.beginPath(); x.ellipse(ex + (q % 2 ? 12 : -12), ey, ripe ? 13 : 9, ripe ? 20 : 14, ripe ? .5 : 0, 0, Math.PI * 2); x.fill(); } x.restore(); });
      if (!tm) { [600, 680, 760].forEach((X, i) => stalk(X, 0, kk)); [1160, 1240, 1320].forEach((X, i) => stalk(X, 1, rise(u, .5)));
        txt('実が入る前の青い稲', 680, 880, { s: 36, w: 700, f: F.serif, c: s.hi === 'ripe' ? C.text : GOLD, al: 'center', a: kk, shadow: 10, id: 'r1' }); txt('実った稲', 1240, 880, { s: 36, w: 700, f: F.serif, c: s.hi === 'ripe' ? GOLD : C.text, al: 'center', a: rise(u, .5), shadow: 10, id: 'r2' });
        if (s.hi === 'ripe') txt('穂が重く、茎が曲がる', 1240, 925, { s: 28, c: C.dim, al: 'center', a: rise(u, .8), shadow: 8, id: 'r3' }); }
      else { const xs = [520, 960, 1400], hs = [300, 440, 460]; xs.forEach((X, i) => { const hi = (tm === 'early' && i === 0) || (tm === 'just' && i === 1) || (tm === 'late' && i === 2) || tm === 'all'; stalk(X, i === 2, rise(u, .1 + i * .3) * (hi ? 1 : .4), hs[i]);
          txt(['早い', '青いうち', '遅い'][i], X, 875, { s: 38, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: rise(u, .1 + i * .3), shadow: 10, id: 'tm' + i }); txt(['丈が足りない', 'ちょうどよい', '色と形が悪い'][i], X, 920, { s: 26, c: C.dim, al: 'center', a: rise(u, .1 + i * .3), shadow: 8, id: 'tn' + i }); }); }
      L.forEach(lab); return; }

    if (s.mode === 'pick') { const kk = rise(u, .1, .6), n = 18, q = (FR / 30) / 0.6;
      for (let i = 0; i < n; i++) { const X = 520 + i * 50, done = i < q % (n + 4), bad = s.bad && (i === 4 || i === 11);
        alpha(kk * (bad && done ? .25 : 1), () => { ln([[X, 840], [X + 4, 300]], bad ? '#8C7A55' : STRAW, 8); if (!done) { ln([[X + 2, 640], [X - 34, 560]], '#C9B37A', 4); ln([[X + 2, 520], [X + 38, 450]], '#C9B37A', 4); } }); }
      txt('余分な葉を1本ずつ取る', 960, 900, { s: 36, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .4), shadow: 10, id: 'pk' }); L.forEach(lab); return; }

    if (s.mode === 'bundle') { const kk = rise(u, .1, .6), m = 1300 / 18, X0 = 300, tw = s.twist ? eio(seg(u, .4, 2.6)) : 0;
      if (!s.twist) { [440, 640].forEach((Y, i) => alpha(rise(u, .1 + i * .3), () => { const g = x.createLinearGradient(0, Y - 50, 0, Y + 50); g.addColorStop(0, '#E3CC86'); g.addColorStop(1, STRAW2); x.fillStyle = g; x.beginPath(); x.roundRect(X0, Y - 48, 18 * m, 96, 48); x.fill(); x.strokeStyle = 'rgba(90,60,20,.4)'; x.lineWidth = 2; for (let q = 0; q < 40; q++) ln([[X0 + q * 18 * m / 40, Y - 44], [X0 + q * 18 * m / 40 + 20, Y + 44]], 'rgba(90,60,20,.3)', 2); }));
        txt('およそ18メートル × 2本', 960, 820, { s: 42, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .6), shadow: 10, id: 'bu1' }); }
      else { const len = lerp(18, 13, tw); rope(X0, X0 + len * m, 560, t => 60 + 30 * Math.sin(t * Math.PI), -1, { a: kk, pitch: 110 });
        alpha(rise(u, .2), () => { ln([[X0, 760], [X0 + 18 * m, 760]], 'rgba(232,224,210,.35)', 3, [10, 8]); ln([[X0, 760], [X0 + len * m, 760]], GOLD, 5); });
        txt(tw > .98 ? 'およそ13メートル' : Math.round(len) + 'メートル', X0 + len * m, 820, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: kk, shadow: 10, id: 'bu2' }); txt('18メートル', X0 + 18 * m, 720, { s: 26, c: C.dim, al: 'center', a: kk, shadow: 8, id: 'bu3' }); }
      if (s.crew) { const kc = rise(u, .8); alpha(kc, () => { for (let i = 0; i < 80; i++) { const cx = 330 + (i % 40) * 32, cy = 900 + Math.floor(i / 40) * 34; x.fillStyle = C.text; x.beginPath(); x.arc(cx, cy, 9, 0, Math.PI * 2); x.fill(); } });
        txt('およそ80人・クレーン2台・5時間ほど', 960, 300, { s: 40, w: 700, f: F.serif, c: C.text, al: 'center', a: kc, shadow: 10, id: 'bu4' }); }
      L.forEach(lab); return; }

    if (s.mode === 'jomon') { const kk = rise(u, .1, .6), p = s.roll ? eio(seg(u, .3, 3)) : 1, X0 = 360, X1 = 1560, Y0 = 520, Hh = 260;
      alpha(kk, () => { const g = x.createLinearGradient(0, Y0, 0, Y0 + Hh); g.addColorStop(0, '#9A6A44'); g.addColorStop(1, '#7A5236'); x.fillStyle = g; x.beginPath(); x.roundRect(X0, Y0, X1 - X0, Hh, 18); x.fill();
        x.save(); x.beginPath(); x.rect(X0, Y0, (X1 - X0) * p, Hh); x.clip(); x.strokeStyle = 'rgba(40,24,12,.55)'; x.lineWidth = 5; for (let r = 0; r < 6; r++) for (let q = 0; q < 70; q++) { const cx = X0 + 10 + q * 18, cy = Y0 + 24 + r * 42; x.beginPath(); x.moveTo(cx, cy + (r % 2 ? 14 : -14)); x.lineTo(cx + 12, cy + (r % 2 ? -14 : 14)); x.stroke(); } x.restore(); });
      const cx = X0 + (X1 - X0) * p; alpha(rise(u, .2), () => { x.save(); x.translate(cx, Y0 - 50); x.rotate(Math.PI / 2); rope(-(Hh + 60), 40, 0, () => 22, -1, { pitch: 30 }); x.restore(); });
      txt('撚った縄を転がした跡', 960, 900, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .5), shadow: 10, id: 'jm' }); L.forEach(lab); return; }

    if (s.mode === 'iwato') { const kk = rise(u, .1, .6), lt = s.light ? eio(seg(u, .4, 2.4)) : 0, rp = s.rope ? eio(seg(u, .6, 2.2)) : (s.ropeOn ? 1 : 0);
      alpha(kk, () => { x.fillStyle = '#3A3128'; x.beginPath(); x.moveTo(300, 960); x.lineTo(420, 380); x.quadraticCurveTo(960, 120, 1500, 380); x.lineTo(1620, 960); x.closePath(); x.fill();
        x.fillStyle = '#0E0B08'; x.beginPath(); x.moveTo(640, 960); x.lineTo(700, 560); x.quadraticCurveTo(960, 400, 1220, 560); x.lineTo(1280, 960); x.closePath(); x.fill();
        if (lt > 0) { x.save(); x.globalAlpha *= lt; const g = x.createRadialGradient(960, 720, 20, 960, 720, 520); g.addColorStop(0, 'rgba(255,236,180,.95)'); g.addColorStop(1, 'rgba(255,220,140,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(640, 960); x.lineTo(700, 560); x.quadraticCurveTo(960, 400, 1220, 560); x.lineTo(1280, 960); x.closePath(); x.fill();
          for (let q = 0; q < 9; q++) { const an = -Math.PI / 2 + (q - 4) * .22; ln([[960, 700], [960 + Math.cos(an) * 900, 700 + Math.sin(an) * 900]], 'rgba(255,230,160,.18)', 26); } x.restore(); } });
      if (rp > 0) { rope(600, lerp(600, 1320, rp), 560, () => 16, -1, { pitch: 34 }); }
      if (s.ropeOn || s.rope) txt('しりくめ縄', 960, 470, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, 1.6), shadow: 10, id: 'iw' });
      L.forEach(lab); return; }

    if (s.mode === 'snakes') { const kk = rise(u, .1, .6), X0 = 360, X1 = 1500, Y = 560, ph = FR / 30 * .6;
      [0, 1].forEach(j => { alpha(kk, () => { x.save(); x.strokeStyle = j ? '#CDB26A' : STRAW; x.lineWidth = 46; x.lineCap = 'round'; x.beginPath(); for (let X = X0; X <= X1; X += 8) { const yy = Y + Math.sin((X - X0) / 150 * Math.PI + j * Math.PI + ph) * 50; X === X0 ? x.moveTo(X, yy) : x.lineTo(X, yy); } x.stroke();
        x.strokeStyle = 'rgba(80,58,24,.35)'; x.lineWidth = 2; for (let X = X0; X <= X1; X += 22) { const yy = Y + Math.sin((X - X0) / 150 * Math.PI + j * Math.PI + ph) * 50; x.beginPath(); x.arc(X, yy, 12, .3, 2.8); x.stroke(); }
        const hy = Y + Math.sin((X1 - X0) / 150 * Math.PI + j * Math.PI + ph) * 50; x.fillStyle = j ? '#CDB26A' : STRAW; x.beginPath(); x.ellipse(X1 + 34, hy, 50, 30, 0, 0, Math.PI * 2); x.fill(); x.fillStyle = '#2A2018'; x.beginPath(); x.arc(X1 + 52, hy - 10, 5, 0, Math.PI * 2); x.fill(); x.restore(); }); });
      if (s.scales) txt('鱗のように光る藁', 960, 860, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .8), shadow: 10, id: 'sk' });
      L.forEach(lab); return; }

    if (s.mode === 'mochi') { const kk = rise(u, .1, .6), cx = 700, cy = 700;
      alpha(kk, () => { x.fillStyle = '#7A5532'; x.fillRect(cx - 230, cy + 120, 460, 60); x.fillStyle = '#F4EFE2'; x.beginPath(); x.ellipse(cx, cy + 50, 210, 90, 0, 0, Math.PI * 2); x.fill(); x.beginPath(); x.ellipse(cx, cy - 70, 160, 72, 0, 0, Math.PI * 2); x.fill(); x.fillStyle = '#E8902A'; x.beginPath(); x.arc(cx, cy - 160, 48, 0, Math.PI * 2); x.fill(); });
      const kc = rise(u, .8); alpha(kc, () => { x.save(); x.strokeStyle = STRAW; x.lineWidth = 30; x.lineCap = 'round'; x.beginPath(); for (let t = 0; t <= 1; t += .01) { const an = t * Math.PI * 6, r = lerp(210, 40, t), cx2 = 1300; x.lineTo(cx2 + Math.cos(an) * r, cy + 80 - t * 260 + Math.sin(an) * r * .35); } x.stroke(); x.restore(); });
      txt('鏡餅', cx, 910, { s: 40, w: 700, f: F.serif, c: C.text, al: 'center', a: kk, shadow: 10, id: 'm1' }); txt('とぐろを巻いた蛇？', 1300, 910, { s: 40, w: 700, f: F.serif, c: GOLD, al: 'center', a: kc, shadow: 10, id: 'm2' });
      L.forEach(lab); return; }

    if (s.mode === 'door') { const kk = rise(u, .1, .6), rows = s.which === 'both' ? ['boy', 'girl'] : [s.which || 'none'];
      rows.forEach((w, j) => { const cx = rows.length > 1 ? 620 + j * 680 : 960, ka = rise(u, .1 + j * .4);
        alpha(ka, () => { x.fillStyle = '#5A4632'; x.fillRect(cx - 230, 340, 30, 520); x.fillRect(cx + 200, 340, 30, 520); x.fillRect(cx - 250, 320, 500, 34); x.fillStyle = 'rgba(20,14,10,.6)'; x.fillRect(cx - 200, 354, 400, 506); });
        rope(cx - 230, cx + 230, 400, () => 14, -1, { a: ka, pitch: 28 });
        for (let q = 0; q < 4; q++) { const X = cx - 150 + q * 100, Y = 418; alpha(ka, () => { if (w === 'boy') { if (q % 2 === 0) { x.fillStyle = RED; x.beginPath(); x.ellipse(X, Y + 50, 14, 44, .15, 0, Math.PI * 2); x.fill(); } else { x.fillStyle = '#1E1A16'; x.fillRect(X - 20, Y + 10, 40, 46); } }
          else if (w === 'girl') { if (q % 2 === 0) { x.strokeStyle = GREEN2; x.lineWidth = 3; for (let k = -2; k <= 2; k++) ln([[X, Y + 6], [X + k * 8, Y + 80]], GREEN2, 3); } else shide(X, Y + 4, .4); } }); }
        if (w !== 'none') { txt(w === 'boy' ? '男の子' : '女の子', cx, 920, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'center', a: ka, shadow: 10, id: 'dw' + j }); txt(w === 'boy' ? '唐辛子・炭' : '松葉・紙', cx, 300, { s: 30, c: C.text, al: 'center', a: ka, shadow: 8, id: 'dx' + j }); } });
      L.forEach(lab); return; }

    if (s.mode === 'kazari') { const ka = rise(u, .1), kb = rise(u, .5), hi = s.hi;
      alpha(ka * (hi === 'west' ? .4 : 1), () => { x.save(); x.strokeStyle = STRAW; x.lineWidth = 22; x.beginPath(); x.arc(560, 520, 110, 0, Math.PI * 2); x.stroke(); x.restore(); x.fillStyle = '#E8902A'; x.beginPath(); x.arc(560, 400, 42, 0, Math.PI * 2); x.fill();
        [-1, 1].forEach(sd => { x.fillStyle = '#5E7A3A'; x.beginPath(); x.ellipse(560 + sd * 70, 440, 70, 22, sd * .5, 0, Math.PI * 2); x.fill(); }); shide(540, 600, .6); tare(590, 630, 90); });
      alpha(kb * (hi === 'east' ? .4 : 1), () => { rope(1060, 1700, 460, t => 26 + 8 * Math.sin(t * Math.PI), -1, { pitch: 50 }); for (let q = 0; q < 7; q++) tare(1110 + q * 90, 486, 200); x.fillStyle = '#E8902A'; x.beginPath(); x.arc(1380, 420, 40, 0, Math.PI * 2); x.fill(); });
      txt('関東', 560, 860, { s: 46, w: 700, f: F.serif, c: hi === 'east' ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'kz1' }); txt('輪にした縄に飾り', 560, 912, { s: 28, c: C.dim, al: 'center', a: ka, shadow: 8, id: 'kz2' });
      txt('関西', 1380, 860, { s: 46, w: 700, f: F.serif, c: hi === 'west' ? GOLD : C.text, al: 'center', a: kb, shadow: 10, id: 'kz3' }); txt('横に長い縄に藁を垂らす', 1380, 912, { s: 28, c: C.dim, al: 'center', a: kb, shadow: 8, id: 'kz4' });
      L.forEach(lab); return; }

    if (s.mode === 'izumo') { const rows = ['most', 'izumo'];
      rows.forEach((w, j) => { const cx = 560 + j * 800, ka = rise(u, .1 + j * .5), hi = !s.hi || s.hi === w, f = w === 'most' ? (t => lerp(18, 62, t)) : (t => lerp(62, 18, t));
        alpha(ka * (hi ? 1 : .4), () => { x.fillStyle = '#5A4632'; x.fillRect(cx - 300, 420, 600, 20); x.fillRect(cx - 280, 440, 22, 420); x.fillRect(cx + 258, 440, 22, 420); });
        rope(cx - 260, cx + 260, 510, f, -1, { a: ka * (hi ? 1 : .4), pitch: 50 });
        const thick = w === 'most' ? cx + 230 : cx - 230; alpha(rise(u, .6 + j * .5) * (hi ? 1 : .4), () => arrow(thick, 690, thick, 600, GOLD, 6));
        txt(w === 'most' ? '多くの神社' : '出雲大社', cx, 350, { s: 44, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: ka, shadow: 10, id: 'iz' + j });
        txt(w === 'most' ? '向かって右が始まり' : '向かって左が始まり', cx, 905, { s: 32, c: hi ? C.text : C.dim, al: 'center', a: ka, shadow: 8, id: 'iy' + j }); });
      L.forEach(lab); return; }

    if (s.mode === 'lr') { const ka = rise(u, .1), kb = rise(u, .5), hi = s.hi;
      [['右', 'ふだん', '箸・道具・ふつうの縄', 'right'], ['左', 'ふだんと逆', '神を祭る場・しめ縄', 'left']].forEach(([a, b, c, w], j) => { const X = 600 + j * 720, kk = j ? kb : ka, on = !hi || hi === w;
        alpha(kk * (on ? 1 : .4), () => { x.strokeStyle = on ? GOLD : C.dim; x.lineWidth = 3; x.beginPath(); x.roundRect(X - 260, 330, 520, 440, 20); x.stroke(); });
        txt(a, X, 500, { s: 120, w: 700, f: F.serif, c: on ? GOLD : C.text, al: 'center', a: kk, shadow: 10, id: 'lr' + j }); txt(b, X, 640, { s: 42, w: 700, f: F.serif, c: C.text, al: 'center', a: kk, shadow: 10, id: 'ls' + j }); txt(c, X, 710, { s: 28, c: C.dim, al: 'center', a: kk, shadow: 8, id: 'lt' + j }); });
      L.forEach(lab); return; }
    L.forEach(lab);
  },
