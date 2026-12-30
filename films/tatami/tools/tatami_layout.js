  tatami(u, s, d) { // this film: schematics of a tatami mat (no figures). modes
    // 'parts' (exploded layers: 表 / 床 / 縁; show[] of 'omote','toko','heri','ura'; core 'makomo'|'wara'|'board'), 'core' (makomo sheets: stage 1 three sheets, 2 ends folded to the middle = 6 layers),
    // 'weave' (close-up: rush strands packed between warp threads; ruler 1 cm = about 20), 'splice' (中継ぎ: stage 'short' | 'taper' | 'join' | 'cut'),
    // 'bed' (the 御床 with its mat, measurements), 'heri' (edge patterns by rank; hi), 'room' (6畳 and 8畳 plans), 'renew' (裏返し → 表替え, core stays; hi)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const GREEN = '#9DB067', GREEN2 = '#7E9350', AMBER = '#C9A25E', AMBER2 = '#A8844A', STRAW = '#C8AE72', MAKO = '#9C9A62', BOARD = '#B9A98A', LINEN = '#D8CBB0', HERI = '#3A3550', GOLD = '#E8C25A', DARK = '#2A2620', BLUE = '#7FB6D9', RED = '#C0574A';
    const t = FR / 30, age = s.age ?? 0; // age 0 green … 1 amber
    const mix = (a, b, p) => { const h = q => [1, 3, 5].map(i => parseInt(q.slice(i, i + 2), 16)); const A = h(a), B = h(b); return `rgb(${A.map((v, i) => Math.round(v + (B[i] - v) * p)).join(',')})`; };
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 42, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'left', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'left') => txt(tx, X, Y, { s: 30, c: C.dim, al, a, shadow: 8, id });
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 6) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; x.fillStyle = col; x.beginPath(); x.moveTo(x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6); x.lineTo(x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h); x.lineTo(x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h); x.closePath(); x.fill(); };
    const DX = 150, DY = -80; // oblique depth
    // a slab in oblique view: front face X..X+w, Y..Y+th; o.top pattern 'rush' | 'core' | 'linen' | 'board'; o.heri band colour on the long (front/back) edges
    const slab = (X, Y, w, th, col, o = {}) => {
      const top = [[X, Y], [X + w, Y], [X + w + DX, Y + DY], [X + DX, Y + DY]];
      poly(top, col, 'rgba(20,16,10,.7)'); poly([[X, Y], [X + w, Y], [X + w, Y + th], [X, Y + th]], mix(col.startsWith('#') ? col : '#888888', '#000000', .28), 'rgba(20,16,10,.7)');
      poly([[X + w, Y], [X + w + DX, Y + DY], [X + w + DX, Y + DY + th], [X + w, Y + th]], mix(col.startsWith('#') ? col : '#888888', '#000000', .42), 'rgba(20,16,10,.7)');
      x.save(); poly(top); x.clip();
      if (o.top === 'rush') for (let i = 0; i <= 70; i++) { const f = i / 70; ln([[X + w * f, Y], [X + w * f + DX, Y + DY]], 'rgba(40,50,20,.35)', 1.5); }
      if (o.top === 'rush') for (let j = 1; j < 6; j++) { const f = j / 6; ln([[X + DX * f, Y + DY * f], [X + w + DX * f, Y + DY * f]], 'rgba(30,30,10,.35)', 2); }
      if (o.top === 'core') for (let j = 0; j < 14; j++) { const f = j / 14; ln([[X + DX * f, Y + DY * f], [X + w + DX * f, Y + DY * f]], 'rgba(60,50,20,.45)', 4, [18, 10]); }
      if (o.top === 'linen') for (let i = 0; i <= 40; i++) { const f = i / 40; ln([[X + w * f, Y], [X + w * f + DX, Y + DY]], 'rgba(90,80,60,.25)', 1); }
      x.restore();
      if (o.heri) { poly([[X, Y], [X + w, Y], [X + w + DX * .12, Y + DY * .12], [X + DX * .12, Y + DY * .12]], o.heri, 'rgba(20,16,10,.7)'); poly([[X + DX * .88, Y + DY * .88], [X + w + DX * .88, Y + DY * .88], [X + w + DX, Y + DY], [X + DX, Y + DY]], o.heri, 'rgba(20,16,10,.7)'); poly([[X, Y], [X + w, Y], [X + w, Y + th], [X, Y + th]], o.heri, 'rgba(20,16,10,.7)'); }
    };
    const L = s.labels || [];
    L.forEach((l, i) => { const ka = rise(u, l.t ?? (.5 + i * .3)); T2(l.text, l.x, l.y, ka, { s: l.s || 40, c: l.hi ? C.gold : C.text, al: l.al, id: 'lb' + i }); if (l.sub) S2(l.sub, l.x, l.y + 46, ka, 'ls' + i, l.al || 'left'); });

    if (s.mode === 'parts') { // exploded: 表 on top, 床 (core) in the middle, 裏 (backing) at the bottom; 縁 on the long edges
      const sh = s.show || ['omote', 'toko', 'heri'], hi = s.hi, X = 560, w = 760, ex = s.flat ? 0 : 1;
      const core = s.core || 'wara', CC = { wara: STRAW, makomo: MAKO, board: BOARD }[core];
      const gap = 130 * ex, k1 = rise(u, .1), k2 = rise(u, .25), k3 = rise(u, .4), k4 = rise(u, .55);
      const yB = 820, yT = yB - 150 - gap, yO = yT - 40 - gap;
      if (sh.includes('ura')) alpha(k1, () => slab(X, yB, w, 14, LINEN, { top: 'linen' }));
      alpha(k2 * (hi && hi !== 'toko' ? .55 : 1), () => slab(X, yT, w, 150, CC, { top: core === 'board' ? null : 'core' }));
      alpha(k3 * (hi && hi !== 'omote' && hi !== 'heri' ? .55 : 1), () => slab(X, yO, w, 30, mix(GREEN, AMBER, age), { top: 'rush', heri: sh.includes('heri') ? (s.heriCol || HERI) : null }));
      const R = X + w + DX + 40, lab = (tx, sub, Y, a, on, id) => { T2(tx, R, Y, a, { c: on ? C.gold : C.text, id }); if (sub) S2(sub, R, Y + 44, a, id + 's'); };
      lab('畳表', s.subs?.omote ?? 'い草を織った表面', yO + DY / 2 - 10, k3, hi === 'omote', 'po');
      lab(s.coreName || '畳床', s.subs?.toko ?? (core === 'makomo' ? 'マコモを編んだ芯' : core === 'board' ? '木の繊維の板・樹脂' : '藁を重ねた芯'), yT + DY / 2 + 40, k2, hi === 'toko', 'pt');
      if (sh.includes('heri')) { T2('畳縁', X - 40, yO + 30, k4, { c: hi === 'heri' ? C.gold : C.text, al: 'right', id: 'ph' }); S2(s.subs?.heri ?? '長い辺を包む布', X - 40, yO + 74, k4, 'phs', 'right'); }
      if (sh.includes('ura')) { T2(s.uraName || '裏', X - 40, yB + 10, k1, { al: 'right', id: 'pu' }); S2(s.subs?.ura ?? '麻布', X - 40, yB + 54, k1, 'pus', 'right'); }
      if (s.thick) { const a = rise(u, .7); alpha(a, () => { ln([[X - 30, yO], [X - 30, yB + 14]], GOLD, 4); ln([[X - 46, yO], [X - 14, yO]], GOLD, 4); ln([[X - 46, yB + 14], [X - 14, yB + 14]], GOLD, 4); }); T2(s.thick, X - 60, (yO + yB) / 2 + 20, a, { c: C.gold, al: 'right', id: 'pk' }); }
    }

    if (s.mode === 'core') { // マコモの芯: three woven sheets; then both ends folded back to meet in the middle → 6 layers
      const st = s.stage || 1, X = 420, w = 1080, th = 34, Y0 = 760, k = rise(u, .1), kf = st >= 2 ? rise(u, .3, 1.2) : 0;
      for (let i = 0; i < 3; i++) { const Y = Y0 - i * (th + 10) * (1 + kf); alpha(k, () => {
        if (kf < .02) slab(X, Y, w, th, MAKO, { top: 'core' });
        else { const hw = w / 2, fy = Y - (th + 4) * kf * 1.0; // lower layer full, upper half from each end folded over
          slab(X, Y, w, th, MAKO, { top: 'core' });
          slab(X, fy, hw - 6, th, mix(MAKO, '#FFFFFF', .12), { top: 'core' }); slab(X + hw + 6, fy, hw - 6, th, mix(MAKO, '#FFFFFF', .12), { top: 'core' });
        } }); }
      if (st >= 2) { const a = rise(u, .7); alpha(a, () => { ln([[X + w / 2, 300], [X + w / 2, 820]], GOLD, 3, [10, 10]); }); T2('真ん中で突き合わせる', X + w / 2, 290, a, { c: C.gold, al: 'center', s: 36, id: 'cm' }); }
      T2(st >= 2 ? '3枚 × 折り返し ＝ 6層' : '編んだマコモを3枚重ねる', 200, 960, rise(u, .2), { s: 44, id: 'cc' });
      S2('厚みと弾力を出す（推定・模式図）', 200, 1010, rise(u, .3), 'cs');
    }

    if (s.mode === 'weave') { // close-up of the surface: warp threads (vertical) and rush strands packed across (horizontal)
      const X0 = 300, Y0 = 250, Wd = 1000, Hd = 620, n = s.n || 20, per = Hd / (n * 1.0), k = rise(u, .1), cnt = Math.min(n, Math.floor(rise(u, .1, .9) * n + .001));
      x.save(); x.beginPath(); x.rect(X0, Y0, Wd, Hd); x.clip(); x.fillStyle = '#2E2A22'; x.fillRect(X0, Y0, Wd, Hd);
      for (let j = 0; j < n; j++) { const yy = Y0 + Hd - (j + .5) * per; const a = j < cnt ? 1 : .0; if (!a) continue;
        const g = x.createLinearGradient(0, yy - per / 2, 0, yy + per / 2); const c = mix(GREEN, AMBER, age); g.addColorStop(0, mix(c.startsWith('#') ? c : GREEN, '#000000', .35)); g.addColorStop(.5, '#C8D08A'); g.addColorStop(1, mix(GREEN2, '#000000', .3));
        x.fillStyle = s.amber ? AMBER : g; x.beginPath(); x.roundRect(X0 - 20, yy - per * .46, Wd + 40, per * .92, per * .45); x.fill(); }
      for (let i = 0; i < 6; i++) { const xx = X0 + Wd * (i + .5) / 6; ln([[xx, Y0], [xx, Y0 + Hd]], 'rgba(240,230,200,.85)', 5); }
      x.restore(); x.strokeStyle = 'rgba(232,194,90,.8)'; x.lineWidth = 3; x.strokeRect(X0, Y0, Wd, Hd);
      const ar = rise(u, .4); alpha(ar, () => { ln([[X0 + Wd + 50, Y0], [X0 + Wd + 50, Y0 + Hd]], GOLD, 5); ln([[X0 + Wd + 34, Y0], [X0 + Wd + 66, Y0]], GOLD, 5); ln([[X0 + Wd + 34, Y0 + Hd], [X0 + Wd + 66, Y0 + Hd]], GOLD, 5); });
      T2('1センチ', X0 + Wd + 80, Y0 + Hd / 2 - 10, ar, { c: C.gold, id: 'w1' }); T2(`い草 およそ${n}本`, X0 + Wd + 80, Y0 + Hd / 2 + 50, rise(u, .85), { s: 36, id: 'w2' });
      S2('縦の糸の間にい草を1本ずつ通し、打ち込んで詰める（模式図・拡大）', X0, Y0 + Hd + 60, rise(u, .2), 'ws');
    }

    if (s.mode === 'splice') { // 中継ぎ: one rush is shorter than the width; join rushes, using only their good middle parts
      const st = s.stage || 'short', X0 = 300, Wd = 1320, Y = 520, k = rise(u, .1);
      // the mat width
      alpha(k, () => { ln([[X0, 300], [X0, 820]], 'rgba(232,194,90,.6)', 3, [8, 8]); ln([[X0 + Wd, 300], [X0 + Wd, 820]], 'rgba(232,194,90,.6)', 3, [8, 8]); ln([[X0, 290], [X0 + Wd, 290]], GOLD, 4); });
      T2(s.width || '寝台の幅 およそ120センチ', X0 + Wd / 2, 270, k, { c: C.gold, al: 'center', s: 36, id: 'sw' });
      const rush = (x0, len, yy, a = 1, o = {}) => { // tapered: thick at the root (left) → thin tip
        alpha(a, () => { const r0 = o.r0 ?? 16, r1 = o.r1 ?? 4; x.beginPath(); x.moveTo(x0, yy - r0); x.quadraticCurveTo(x0 + len * .6, yy - r0 * .8, x0 + len, yy - r1); x.lineTo(x0 + len, yy + r1); x.quadraticCurveTo(x0 + len * .6, yy + r0 * .8, x0, yy + r0); x.closePath();
          const g = x.createLinearGradient(0, yy - r0, 0, yy + r0); g.addColorStop(0, GREEN2); g.addColorStop(.5, '#C9D58E'); g.addColorStop(1, '#5E7038'); x.fillStyle = o.col || g; x.fill(); x.strokeStyle = 'rgba(20,24,10,.6)'; x.lineWidth = 2; x.stroke(); }); };
      if (st === 'short') { rush(X0, Wd * .74, Y, rise(u, .2)); const a = rise(u, .45); alpha(a, () => { ln([[X0 + Wd * .74 + 10, Y], [X0 + Wd - 10, Y]], RED, 4, [12, 10]); }); T2('長さが足りない', X0 + Wd * .87, Y + 80, a, { c: '#E08A7A', al: 'center', s: 38, id: 'ss' }); }
      if (st === 'taper') { rush(X0, Wd * .74, Y, rise(u, .1)); const a = rise(u, .3), b = rise(u, .5), c = rise(u, .7);
        T2('根元は太い', X0, Y + 110, a, { s: 36, id: 'tr' }); T2('先は細い', X0 + Wd * .74, Y + 110, b, { s: 36, al: 'right', id: 'tt' });
        alpha(c, () => { x.strokeStyle = GOLD; x.lineWidth = 4; x.strokeRect(X0 + Wd * .2, Y - 40, Wd * .32, 80); }); T2('太さのそろった真ん中', X0 + Wd * .36, Y - 70, c, { s: 36, c: C.gold, al: 'center', id: 'tm' }); }
      if (st === 'join' || st === 'cut') { const seg = Wd / 3, ov = 70, ks = [rise(u, .1), rise(u, .3), rise(u, .5)];
        for (let i = 0; i < 3; i++) rush(X0 + i * (seg - ov / 2) - (i ? 0 : 20), seg + ov / 2 + (i === 2 ? 40 : 20), Y + (i % 2 ? 12 : -12), ks[i], { r0: 12, r1: 8 });
        const a = rise(u, .65); for (let i = 1; i < 3; i++) { const jx = X0 + i * (seg - ov / 2) + ov / 4; alpha(a, () => { x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(jx, Y, 64, 0, Math.PI * 2); x.stroke(); }); T2(`つなぎ目 ${i}`, jx, Y + 130, a, { c: C.gold, al: 'center', s: 34, id: 'sj' + i }); }
        if (st === 'cut') { const c2 = rise(u, .8); for (let i = 1; i < 3; i++) { const jx = X0 + i * (seg - ov / 2) + ov / 4; alpha(c2, () => { ln([[jx - 50, Y + 40], [jx + 20, Y - 50]], '#F0E6C8', 5); }); }
          T2('裏に出た端は刃物で斜めに削ぐ', W / 2, 860, c2, { c: C.text, al: 'center', s: 38, id: 'sc' }); }
        else T2('途中で重ねてつなぎながら織る', W / 2, 860, rise(u, .75), { al: 'center', s: 38, id: 'sn' });
      }
    }

    if (s.mode === 'bed') { // the 御床: a low frame of thin slats, the mat on top (dimensions as stated; drawn to one scale)
      const sc = 4.2, X = 470, Y = 800, Lw = 237 * sc, Hh = 38 * sc, k = rise(u, .1), km = rise(u, .35);
      alpha(k, () => { x.fillStyle = '#6B4A30'; x.fillRect(X, Y - Hh, Lw, 16); for (let i = 0; i < 4; i++) x.fillRect(X + 10 + i * (Lw - 46) / 3, Y - Hh, 26, Hh);
        for (let i = 0; i < 18; i++) x.fillRect(X + 10 + i * (Lw - 20) / 17, Y - Hh + 18, 6, 26); x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(X - 20, Y, Lw + 40, 8); });
      if (s.mat !== false) alpha(km, () => { slab(X + 6, Y - Hh - 6 * sc, Lw - 12, 6 * sc, mix(GREEN, AMBER, s.age ?? .85), { top: 'rush', heri: '#6A3C48' }); });
      const a1 = rise(u, .5), a2 = rise(u, .62), a3 = rise(u, .74);
      alpha(a1, () => { ln([[X, Y + 50], [X + Lw, Y + 50]], GOLD, 3); }); T2('長さ 237センチ余り', X + Lw / 2, Y + 100, a1, { c: C.gold, al: 'center', s: 36, id: 'b1' });
      alpha(a3, () => { ln([[X - 40, Y], [X - 40, Y - Hh]], GOLD, 3); }); T2('高さ 38センチ余り', X - 60, Y - Hh / 2 + 10, a3, { c: C.gold, al: 'right', s: 34, id: 'b3' });
      T2(s.w2 || '幅 118センチ余り', X + Lw / 2 + DX / 2, Y - Hh - 6 * sc + DY - 40, a2, { c: C.gold, s: 36, al: 'center', id: 'b2' });
      if (s.thick) { const a = rise(u, .82); T2('畳の厚さ およそ6センチ', X + Lw / 2 + DX / 2, Y - Hh - 6 * sc + DY - 100, a, { s: 36, al: 'center', id: 'b4' }); }
    }

    if (s.mode === 'heri') { // edge cloth by rank (Heian court; simplified)
      const R = s.rows || [['繧繝縁', '天皇・神仏など', 'ungen'], ['高麗縁（大紋）', '親王・大臣', 'korai'], ['高麗縁（小紋）', '公卿', 'korai2'], ['紫縁・黄縁', 'それ以下', 'plain']];
      R.forEach(([nm, who, ty], i) => { const Y = 300 + i * 165, a = rise(u, .1 + i * .15), on = s.hi === i; alpha(a * (s.hi != null && !on ? .5 : 1), () => {
        const X = 380, w = 640, h = 90; x.save(); x.beginPath(); x.rect(X, Y, w, h); x.clip();
        if (ty === 'ungen') { const cols = ['#F2E1A8', '#E2A35A', '#B5452F', '#E2A35A', '#F2E1A8', '#9CC0D9', '#2F5C8C', '#9CC0D9', '#F2E1A8']; cols.forEach((c, j) => { x.fillStyle = c; x.fillRect(X, Y + j * h / cols.length, w, h / cols.length + 1); });
          for (let q = 0; q < 8; q++) { x.fillStyle = 'rgba(80,140,90,.55)'; x.beginPath(); x.ellipse(X + 40 + q * 80, Y + h / 2, 14, 30, 0, 0, Math.PI * 2); x.fill(); } }
        else if (ty === 'korai' || ty === 'korai2') { x.fillStyle = '#ECE6D6'; x.fillRect(X, Y, w, h); const r = ty === 'korai' ? 30 : 14, step = ty === 'korai' ? 110 : 48;
          for (let q = 0; q * step < w + step; q++) { const cx = X + 30 + q * step, cy = Y + h / 2; x.fillStyle = '#2B2B33'; x.beginPath(); for (let p = 0; p < 4; p++) { const an = p * Math.PI / 2 + Math.PI / 4; x.ellipse(cx + Math.cos(an) * r * .5, cy + Math.sin(an) * r * .5, r * .42, r * .42, 0, 0, Math.PI * 2); } x.fill(); x.fillStyle = '#ECE6D6'; x.beginPath(); x.arc(cx, cy, r * .22, 0, Math.PI * 2); x.fill(); } }
        else { x.fillStyle = '#5B3A6E'; x.fillRect(X, Y, w / 2, h); x.fillStyle = '#C9A548'; x.fillRect(X + w / 2, Y, w / 2, h); }
        x.restore(); x.strokeStyle = on ? GOLD : 'rgba(232,194,90,.4)'; x.lineWidth = on ? 5 : 2; x.strokeRect(X, Y, w, h); });
        T2(nm, 1080, Y + 40, a * (s.hi != null && !on ? .6 : 1), { c: on ? C.gold : C.text, id: 'hn' + i, s: 40 }); S2(who, 1080, Y + 84, a * (s.hi != null && !on ? .6 : 1), 'hw' + i); });
      S2('平安時代の決まり（簡略化した模式図）', 380, 980, rise(u, .2), 'hs');
    }

    if (s.mode === 'room') { // floor plans: 6畳 and 8畳 (each mat 1 : 2)
      const u0 = 95; const plan = (X, Y, mats, lab, a, on) => { alpha(a, () => { mats.forEach(([c, r, v]) => { const w = v ? u0 : u0 * 2, h = v ? u0 * 2 : u0; x.fillStyle = mix(GREEN, AMBER, .35); x.fillRect(X + c * u0, Y + r * u0, w, h);
            x.fillStyle = HERI; if (v) { x.fillRect(X + c * u0, Y + r * u0, 8, h); x.fillRect(X + c * u0 + w - 8, Y + r * u0, 8, h); } else { x.fillRect(X + c * u0, Y + r * u0, w, 8); x.fillRect(X + c * u0, Y + r * u0 + h - 8, w, 8); }
            x.strokeStyle = 'rgba(20,16,10,.8)'; x.lineWidth = 3; x.strokeRect(X + c * u0, Y + r * u0, w, h); }); });
        T2(lab, X, Y - 40, a, { c: on ? C.gold : C.text, s: 48, id: 'rl' + X }); };
      plan(460, 300, [[0, 0, 1], [1, 0, 0], [1, 1, 0], [0, 2, 0], [2, 2, 1], [0, 3, 0]], '6畳', rise(u, .15), s.hi === 6);
      plan(1060, 300, [[0, 0, 1], [1, 0, 0], [3, 0, 1], [1, 1, 1], [2, 1, 1], [0, 2, 1], [3, 2, 1], [1, 3, 0]], '8畳', rise(u, .4), s.hi === 8);
      S2('1枚の畳が部屋の広さの単位になった（模式図）', 360, 960, rise(u, .6), 'rs');
    }

    if (s.mode === 'renew') { // three stages: turn over → new surface → the core stays
      const st = [['裏返し', '日に焼けた表を裏返す'], ['表替え', '新しい表に張り替える'], ['床はそのまま', '芯は長く使い続ける']];
      st.forEach(([a, b], i) => { const X = 250 + i * 520, Y = 640, k = rise(u, .1 + i * .22), on = s.hi == null || s.hi === i;
        alpha(k * (on ? 1 : .45), () => { slab(X, Y - 60, 300, 26, i === 0 ? AMBER : i === 1 ? GREEN : STRAW, { top: i === 2 ? 'core' : 'rush', heri: i === 2 ? null : HERI }); if (i === 2) slab(X, Y - 34, 300, 90, STRAW, { top: 'core' }); });
        T2(a, X + 60, 780, k * (on ? 1 : .5), { c: on ? C.gold : C.text, s: 44, id: 'ra' + i }); S2(b, X + 60, 828, k * (on ? 1 : .5), 'rb' + i);
        if (i < 2) alpha(k, () => arrow(X + 420, 600, X + 500, 600, 'rgba(232,194,90,.7)', 5)); });
    }
  },
