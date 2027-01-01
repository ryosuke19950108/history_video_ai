  katagami(u, s, d) { // this film: schematics of Ise katagami stencils (no figures). modes
    // 'holes' (1 cm square, 100 holes; thumb), 'dye' (katazome: step 1 cloth+stencil, 2 paste, 3 lift, 4 repeat, 5 dye, 6 wash),
    // 'layers' (3 sheets: grain vertical / horizontal / vertical; press → one; plywood), 'swell' (one sheet swells unevenly vs laminated stays),
    // 'steps' (making the stencil paper; hi index), 'cuts' (four ways of cutting; hi index), 'shima' (11 stripes in 1 cm, cut 3 times),
    // 'ito' (silk threads between the two layers; stage 1 wobble, 2 split, 3 threads, 4 back), 'tannin' (small units link into a large one),
    // 'hoshi' (star marks at the corners; the stencil moves along the cloth, the seam disappears), 'leaf' (insect-eaten leaf → holes on paper),
    // 'cycle' (protected → sell far → many craftsmen → finer work)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const PAPER = '#8A5A2B', PAPER2 = '#A8743C', PAPERL = '#C99A5E', WASHI = '#EFE6D2', CLOTH = '#F1EBDD', INDIGO = '#2C4A78', PASTE = '#D9C27A', GOLD = '#E8C25A', RED = '#C0574A', STEEL = '#9AA3AC', SILK = '#F4F0E6', GREEN = '#7E9350';
    const t = FR / 30;
    const ln = (pts, col, lw = 3, dash) => { x.save(); x.strokeStyle = col; x.lineWidth = lw; x.lineCap = 'round'; x.lineJoin = 'round'; if (dash) x.setLineDash(dash); x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.stroke(); x.restore(); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach(([a, b], i) => x[i ? 'lineTo' : 'moveTo'](a, b)); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const T2 = (tx, X, Y, a, o = {}) => txt(tx, X, Y, { s: o.s || 42, w: 700, f: F.serif, c: o.c || C.text, al: o.al || 'left', a, shadow: 10, id: o.id });
    const S2 = (tx, X, Y, a, id, al = 'left') => txt(tx, X, Y, { s: 30, c: C.dim, al, a, shadow: 8, id });
    const arrow = (x0, y0, x1, y1, col = GOLD, lw = 6) => { ln([[x0, y0], [x1, y1]], col, lw); const an = Math.atan2(y1 - y0, x1 - x0), h = lw * 3.2; x.fillStyle = col; x.beginPath(); x.moveTo(x1 + Math.cos(an) * h * .6, y1 + Math.sin(an) * h * .6); x.lineTo(x1 + Math.cos(an + 2.5) * h, y1 + Math.sin(an + 2.5) * h); x.lineTo(x1 + Math.cos(an - 2.5) * h, y1 + Math.sin(an - 2.5) * h); x.closePath(); x.fill(); };
    const dot = (X, Y, r, col) => { x.fillStyle = col; x.beginPath(); x.arc(X, Y, r, 0, Math.PI * 2); x.fill(); };
    // a small-dot (komon) pattern drawn as holes in a rectangle; holes show col (light through, or paste)
    const komon = (X, Y, w, h, step, r, col, k = 1) => { const n = Math.floor(w / step) * Math.floor(h / step); let i = 0; for (let yy = Y + step / 2; yy < Y + h; yy += step) for (let xx = X + step / 2 + ((Math.round((yy - Y) / step) % 2) * step / 2) % step; xx < X + w; xx += step) { if (i++ > n * k) return; dot(xx, yy, r, col); } };
    const L = s.labels || [];
    L.forEach((l, i) => { const ka = rise(u, l.t ?? (.5 + i * .3)); T2(l.text, l.x, l.y, ka, { s: l.s || 40, c: l.hi ? C.gold : C.text, al: l.al, id: 'lb' + i }); if (l.sub) S2(l.sub, l.x, l.y + 46, ka, 'ls' + i, l.al || 'left'); });

    if (s.mode === 'holes') { // a 1 cm square blown up: 10 × 10 holes appear one by one
      const X = 600, Y = 230, W = 540, k = eo(seg(u, .3, 3.2)); const n = Math.round(k * 100);
      alpha(rise(u, .1), () => { fill(X - 40, Y - 40, W + 80, W + 80, PAPER); x.strokeStyle = 'rgba(30,18,8,.9)'; x.lineWidth = 3; x.strokeRect(X - 40, Y - 40, W + 80, W + 80); });
      for (let i = 0; i < n; i++) { const c = i % 10, r = Math.floor(i / 10); const gx = X + 30 + c * 54, gy = Y + 27 + r * 54; x.save(); x.shadowColor = 'rgba(255,240,190,.9)'; x.shadowBlur = 14; dot(gx, gy, 15, '#FFF3C8'); x.restore(); }
      alpha(rise(u, .6), () => { ln([[X, Y + W + 80], [X + W, Y + W + 80]], GOLD, 4); ln([[X, Y + W + 66], [X, Y + W + 94]], GOLD, 4); ln([[X + W, Y + W + 66], [X + W, Y + W + 94]], GOLD, 4); });
      T2('1センチ', X + W / 2, Y + W + 136, rise(u, .6), { al: 'center', c: C.gold, s: 38, id: 'h1' });
      T2(n + '個', 1340, 480, rise(u, .3), { s: 96, c: C.gold, id: 'hn' }); S2(s.sub || '1センチ四方に およそ100個の穴', 1340, 540, rise(u, .5), 'hs');
      if (s.thumb) { const kt = rise(u, 3.3); T2('親指の爪ほどの広さ', 1340, 640, kt, { id: 'ht', s: 40 }); }
      S2('錐彫りの型紙（拡大した模式図）', 80, 1000, rise(u, .3), 'hn2');
    }

    if (s.mode === 'dye') { // katazome on a long board
      const st = s.step ?? 1, X = 260, Y = 380, W = 1400, H = 300;
      const pat = (X0, a, col) => alpha(a, () => { for (let yy = Y + 40; yy < Y + H; yy += 56) for (let xx = X0 + 30 + ((yy / 56) % 2) * 28; xx < X0 + 420; xx += 56) { dot(xx, yy, 12, col); } });
      alpha(rise(u, .05), () => { fill(X - 60, Y - 30, W + 120, H + 60, '#6B4E2E'); });
      const dyed = st >= 5 ? eo(seg(u, .2, 1.6)) : 0, washed = st >= 6 ? eo(seg(u, .3, 1.8)) : 0;
      alpha(1, () => { fill(X, Y, W, H, st >= 5 ? `rgba(${Math.round(241 - 197 * dyed)},${Math.round(235 - 161 * dyed)},${Math.round(221 - 101 * dyed)},1)` : CLOTH); });
      const reps = st >= 4 ? 3 : st >= 2 ? 1 : 0; const k4 = st >= 4 ? eo(seg(u, .2, 2.4)) : 1;
      for (let r = 0; r < reps; r++) { const a = st === 4 ? (r === 0 ? 1 : seg(k4 * 3, r - .2, r + .6)) : 1; pat(X + 20 + r * 440, st >= 6 ? 1 - washed : a, st >= 5 ? '#E3D9A2' : PASTE); if (st >= 6) pat(X + 20 + r * 440, washed, '#FBF8EE'); }
      if (st === 1 || st === 2 || st === 3) { const lift = st === 3 ? eo(seg(u, .3, 1.6)) : 0; alpha(1 - lift * .2, () => { x.save(); x.translate(0, -lift * 160); fill(X + 10, Y - 10, 440, H + 20, PAPER); pat(X + 20, 1, st === 1 ? '#C9A66A' : '#F3E7B8'); x.strokeStyle = 'rgba(30,18,8,.9)'; x.lineWidth = 2; x.strokeRect(X + 10, Y - 10, 440, H + 20); x.restore(); });
        if (st === 2) { const k = eo(seg(u, .3, 2.6)); const hx = X + 30 + k * 400; alpha(1, () => { fill(hx - 8, Y - 60, 16, H + 80, '#D8C7A0'); fill(hx - 40, Y - 90, 80, 34, '#8C6A3C'); }); alpha(.55, () => fill(X + 10, Y - 10, hx - X - 10, H + 20, 'rgba(233,223,168,.6)')); } }
      const TX = ['白い布を板に張り、型紙を置く', 'へらで糊を引く', '型紙を外すと、糊が模様の形に残る', '隣へずらして、また糊を置く', '布を染める（糊のところは染まらない）', '水で糊を洗い流すと、白く抜ける'][st - 1];
      T2(TX, 960, 300, rise(u, .2), { al: 'center', c: C.gold, id: 'dt' });
      T2(`${st} / 6`, 1660, 300, rise(u, .2), { al: 'right', s: 30, c: C.dim, id: 'dn' });
      S2('型染めの流れ（模式図）', 80, 1000, rise(u, .3), 'dn2');
    }

    if (s.mode === 'layers') { // three sheets: grain vertical / horizontal / vertical; then pressed into one (like plywood)
      const press = s.press ? eo(seg(u, 2.2, 3.4)) : 0; const cx = 760, w = 640, h = 280, DX = 180, DY = -110;
      const sheet = (Y, dir, col, a, hi) => alpha(a, () => { const P = [[cx - w / 2, Y], [cx + w / 2, Y], [cx + w / 2 + DX, Y + DY], [cx - w / 2 + DX, Y + DY]]; poly(P, col, hi ? GOLD : 'rgba(30,18,8,.8)', hi ? 4 : 2);
        x.save(); poly(P); x.clip(); if (dir === 'v') for (let i = 0; i <= 40; i++) { const f = i / 40; ln([[cx - w / 2 + w * f, Y], [cx - w / 2 + w * f + DX, Y + DY]], 'rgba(120,95,60,.5)', 2); }
        else for (let j = 0; j <= 14; j++) { const f = j / 14; ln([[cx - w / 2 + DX * f, Y + DY * f], [cx + w / 2 + DX * f, Y + DY * f]], 'rgba(120,95,60,.5)', 2); } x.restore(); });
      const g = 170 * (1 - press), base = 760; const ys = [base, base - 14 - g, base - 28 - 2 * g];
      ['v', 'h', 'v'].forEach((dr, i) => { const a = rise(u, .15 + i * .35); sheet(ys[i], dr, press > .5 ? PAPER2 : WASHI, a, s.hi === i); });
      const lx = cx + w / 2 + DX + 60; [['1枚目　繊維は縦', 0], ['2枚目　繊維は横', 1], ['3枚目　また縦', 2]].forEach(([tx, i]) => T2(tx, lx, ys[i] + DY / 2 + 10, rise(u, .3 + i * .35) * (1 - press), { s: 38, id: 'ly' + i, c: s.hi === i ? C.gold : C.text }));
      if (s.press) T2('互い違いに貼り合わせる', lx, base + DY / 2 - 40, press, { c: C.gold, id: 'lp' });
      if (s.ply) { const kp = rise(u, 3.6); S2('薄い板を重ねるベニヤ板と同じ考え方', lx, base + DY / 2 + 14, kp, 'lpl'); }
      S2('型地紙の貼り合わせ（模式図）', 80, 1000, rise(u, .3), 'ln');
    }

    if (s.mode === 'swell') { // wet: a single sheet grows more across the grain; three crossed sheets hold each other
      const wet = .5 - .5 * Math.cos(Math.min(1, seg(u, .8, 2.6)) * Math.PI) ; const k2 = rise(u, .4);
      const one = (cx, sx, sy, col, lab, sub, a, grid) => alpha(a, () => { const w = 380 * sx, h = 380 * sy; fill(cx - w / 2, 600 - h / 2, w, h, col); x.strokeStyle = 'rgba(30,18,8,.8)'; x.lineWidth = 2; x.strokeRect(cx - w / 2, 600 - h / 2, w, h);
        if (grid === 'v') for (let i = 1; i < 20; i++) ln([[cx - w / 2 + w * i / 20, 600 - h / 2], [cx - w / 2 + w * i / 20, 600 + h / 2]], 'rgba(120,95,60,.45)', 2); else { for (let i = 1; i < 12; i++) { ln([[cx - w / 2 + w * i / 12, 600 - h / 2], [cx - w / 2 + w * i / 12, 600 + h / 2]], 'rgba(90,60,30,.4)', 2); ln([[cx - w / 2, 600 - h / 2 + h * i / 12], [cx + w / 2, 600 - h / 2 + h * i / 12]], 'rgba(90,60,30,.4)', 2); } }
        x.strokeStyle = 'rgba(232,194,90,.6)'; x.setLineDash([10, 8]); x.lineWidth = 2; x.strokeRect(cx - 190, 410, 380, 380); x.setLineDash([]); T2(lab, cx, 300, a, { al: 'center', id: 'sw' + cx, s: 40 }); S2(sub, cx, 880, a, 'ss' + cx, 'center'); });
      one(560, 1 + .16 * wet, 1 + .04 * wet, WASHI, '和紙1枚', '濡れると、向きによって伸び方が違う', rise(u, .1), 'v');
      one(1360, 1 + .02 * wet, 1 + .02 * wet, PAPER2, '縦・横・縦に貼った紙', '隣の紙が伸びを押さえる', k2, 'x');
      alpha(rise(u, .8), () => { for (let i = 0; i < 6; i++) { const f = (t * .8 + i / 6) % 1; dot(300 + i * 240, 240 + f * 80, 6, 'rgba(127,182,217,.8)'); } });
    }

    if (s.mode === 'steps') { // making the stencil paper
      const st = [['和紙', '楮の紙（美濃などから）'], ['柿渋で貼る', '3枚を互い違いに'], ['天日で乾かす', '檜の板に張る'], ['むろでいぶす', 'おがくずの煙に1週間'], ['くり返す', '渋・乾燥・いぶし'], ['寝かせる', '数か月から1年']];
      st.forEach(([a, b], i) => { const c = i % 3, r = Math.floor(i / 3), X = 250 + c * 520, Y = 360 + r * 280, k = rise(u, .1 + i * .2), on = s.hi == null || (Array.isArray(s.hi) ? s.hi.includes(i) : s.hi === i);
        alpha(k * (on ? 1 : .4), () => { const col = [WASHI, PAPERL, PAPERL, PAPER2, PAPER2, PAPER][i]; fill(X, Y - 70, 130, 90, col); x.strokeStyle = on && s.hi != null ? GOLD : 'rgba(30,18,8,.8)'; x.lineWidth = on && s.hi != null ? 4 : 2; x.strokeRect(X, Y - 70, 130, 90);
          if (i === 3) for (let q = 0; q < 3; q++) { const f = (t * .5 + q / 3) % 1; alpha(1 - f, () => dot(X + 40 + q * 25, Y - 90 - f * 60, 14 + f * 10, 'rgba(200,200,200,.5)')); }
          if (i === 2) dot(X + 150, Y - 90, 22, 'rgba(255,220,120,.8)'); });
        T2(a, X + 160, Y - 30, k * (on ? 1 : .5), { s: 40, id: 'sa' + i, c: on && s.hi != null ? C.gold : C.text }); S2(b, X + 160, Y + 14, k * (on ? 1 : .5), 'sb' + i);
        if (i < 5 && c < 2) alpha(k * .6, () => arrow(X + 420, Y - 120, X + 480, Y - 120, 'rgba(232,194,90,.7)', 4)); });
      if (s.days) { const kd = rise(u, 1.6); T2('型地紙ができるまで 40日以上', 960, 900, kd, { al: 'center', c: C.gold, id: 'sd' }); }
      S2('型地紙の作り方（模式図）', 80, 1000, rise(u, .3), 'sn');
    }

    if (s.mode === 'cuts') { // four ways of cutting
      const items = [['錐彫り', '半円の刃を回して丸を抜く', 'kiri'], ['突彫り', '小刀を上下に動かして進む', 'tsuki'], ['道具彫り', '形の刃でひと突きに抜く', 'dogu'], ['縞彫り', '定規に当てて線を引く', 'shima']];
      items.forEach(([nm, sub, ty], i) => { const cx = 300 + i * 440, cy = 540, k = rise(u, .15 + i * .25), on = s.hi == null || s.hi === i; const hiOn = s.hi === i;
        alpha(k * (on ? 1 : .4), () => { fill(cx - 170, cy - 180, 340, 300, PAPER); x.strokeStyle = hiOn ? GOLD : 'rgba(232,194,90,.45)'; x.lineWidth = hiOn ? 5 : 2; x.strokeRect(cx - 170, cy - 180, 340, 300);
          const L_ = '#F6E9C2';
          if (ty === 'kiri') { for (let r = 0; r < 7; r++) for (let c = 0; c < 8; c++) dot(cx - 140 + c * 40 + (r % 2) * 20, cy - 150 + r * 40, 8, L_); if (hiOn) { const an = t * 6; ln([[cx, cy + 40], [cx + Math.cos(an) * 30, cy + 40 + Math.sin(an) * 30]], STEEL, 6); } }
          if (ty === 'tsuki') { for (let q = 0; q < 4; q++) { x.save(); x.translate(cx - 90 + q * 60, cy - 30); x.rotate(q * .6); x.fillStyle = L_; x.beginPath(); x.ellipse(0, 0, 18, 60, 0, 0, Math.PI * 2); x.fill(); x.restore(); } if (hiOn) { const yy = Math.sin(t * 10) * 14; fill(cx + 110, cy - 120 + yy, 8, 130, STEEL); } }
          if (ty === 'dogu') { for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { const fx = cx - 100 + c * 100, fy = cy - 110 + r * 95; for (let p = 0; p < 5; p++) { const an = p / 5 * Math.PI * 2; dot(fx + Math.cos(an) * 14, fy + Math.sin(an) * 14, 11, L_); } dot(fx, fy, 6, PAPER); } }
          if (ty === 'shima') { for (let q = 0; q < 11; q++) fill(cx - 150 + q * 28, cy - 160, 10, 260, L_); if (hiOn) fill(cx - 165, cy - 175 + ((t * 80) % 280), 330, 8, 'rgba(154,163,172,.9)'); } });
        T2(nm, cx, cy + 180, k * (on ? 1 : .5), { al: 'center', id: 'cn' + i, s: 42, c: hiOn ? C.gold : C.text }); S2(sub, cx, cy + 224, k * (on ? 1 : .5), 'cs' + i, 'center'); });
      if (s.stack) { const ks = rise(u, 1.0); T2('5枚から8枚を重ねて、まとめて彫る', 960, 290, ks, { al: 'center', c: C.gold, id: 'cst' }); }
      S2('4つの彫り方（模式図）', 80, 1000, rise(u, .3), 'cn');
    }

    if (s.mode === 'shima') { // 11 stripes in 1 cm; the same line is traced 3 times
      const X = 520, Y = 280, W = 880, H = 520; fill(X, Y, W, H, PAPER); x.strokeStyle = 'rgba(30,18,8,.9)'; x.lineWidth = 3; x.strokeRect(X, Y, W, H);
      const pass = s.pass ?? 0; const n = 11;
      for (let q = 0; q < n; q++) { const k = eo(seg(u, .2 + q * .12, .5 + q * .12)); fill(X + 40 + q * 76, Y + 20, 26, (H - 40) * k, '#F6E9C2'); }
      alpha(rise(u, .4), () => { ln([[X + 40, Y + H + 40], [X + 40 + 76 * 10 + 26, Y + H + 40]], GOLD, 4); }); T2('1センチに11本', X + W / 2, Y + H + 92, rise(u, .4), { al: 'center', c: C.gold, id: 'sh1' });
      if (pass) { const k = eo(seg(u, .6, 3.2)); const yy = Y + 20 + (H - 40) * k; alpha(1, () => { fill(X + 40 + 5 * 76 - 30, Y - 30, 14, H + 60, STEEL); fill(X + 40 + 5 * 76 - 6, yy - 80, 6, 80, '#DDE3E8'); });
        T2('同じ線を3度なぞる', 1430, 420, rise(u, .3), { id: 'sh2', c: C.gold }); S2('1度目と3度目がずれれば終わり', 1430, 466, rise(u, .8), 'sh3'); }
      S2('縞彫り（拡大した模式図）', 80, 1000, rise(u, .3), 'shn');
    }

    if (s.mode === 'ito') { // itoire: thin stripes wobble; split the paper in two; lay silk threads; stick it back
      const st = s.stage ?? 1, X = 460, Y = 430, W = 1000, H = 320; const sp = st >= 2 ? eo(seg(u, .2, 1.2)) * (st === 4 ? 1 - eo(seg(u, .4, 1.6)) : 1) : 0;
      const layer = (dy, a) => alpha(a, () => { x.save(); x.translate(0, dy); fill(X, Y, W, H, PAPER); for (let q = 0; q < 14; q++) { const wob = st === 1 ? Math.sin(t * 5 + q) * 10 : 0; const P = []; for (let yy = 0; yy <= 10; yy++) P.push([X + 40 + q * 68 + wob * Math.sin(yy / 10 * Math.PI), Y + 20 + (H - 40) * yy / 10]); ln(P, '#F6E9C2', 18); } x.strokeStyle = 'rgba(30,18,8,.8)'; x.lineWidth = 2; x.strokeRect(X, Y, W, H); x.restore(); });
      layer(-sp * 90, 1); if (st >= 2) layer(sp * 90, sp);
      if (st >= 3) { const kt = st === 3 ? eo(seg(u, .4, 2.2)) : 1; alpha(1, () => { for (let j = 0; j < 9; j++) { const yy = Y + 30 + j * 36 + (st === 4 ? 0 : 0); ln([[X - 40, yy], [X - 40 + (W + 80) * kt, yy]], SILK, 2.5); } }); }
      const TX = ['細い縞は、彫り上がるとふらふら動く', '貼り合わせた紙を2枚にはがす', 'その間に細い絹糸を張る', 'ぴたりと貼り戻す（糸入れ）'][st - 1];
      T2(TX, 960, 270, rise(u, .2), { al: 'center', c: C.gold, id: 'it' }); S2('糸入れ（模式図）', 80, 1000, rise(u, .3), 'itn');
    }

    if (s.mode === 'tannin') { // small units join into a large chain; the bigger, the less it dissolves
      const n = Math.round(eo(seg(u, .3, 2.6)) * 14); const cx = 960, cy = 560;
      for (let i = 0; i < 14; i++) { const an = i * .9, r = 60 + i * 16; const px = cx + Math.cos(an) * r * 1.4, py = cy + Math.sin(an) * r * .7; const on = i < n;
        if (on && i > 0) { const an0 = (i - 1) * .9, r0 = 60 + (i - 1) * 16; ln([[cx + Math.cos(an0) * r0 * 1.4, cy + Math.sin(an0) * r0 * .7], [px, py]], 'rgba(232,194,90,.8)', 6); }
        alpha(on ? 1 : .25, () => { x.fillStyle = on ? '#B0703A' : '#6C5A48'; x.beginPath(); for (let p = 0; p < 6; p++) { const a2 = p / 6 * Math.PI * 2; x[p ? 'lineTo' : 'moveTo'](px + Math.cos(a2) * 26, py + Math.sin(a2) * 26); } x.closePath(); x.fill(); x.strokeStyle = 'rgba(30,18,8,.8)'; x.lineWidth = 2; x.stroke(); }); }
      T2(s.title || '小さな成分が、いくつもつながる', 960, 280, rise(u, .2), { al: 'center', id: 'tn' });
      S2(s.sub || 'つながりが大きいほど水に溶けにくい', 960, 900, rise(u, 2.2), 'ts', 'center');
      S2('柿のタンニン（模式図）', 80, 1000, rise(u, .3), 'tn2');
    }

    if (s.mode === 'hoshi') { // the stencil is moved along the cloth, lining up small star marks at its corners
      const X = 160, Y = 420, W = 1600, H = 260, sw = 400; fill(X, Y, W, H, CLOTH); const k = eo(seg(u, .3, 3.4)) * 3; const done = Math.floor(k);
      for (let r = 0; r < 4; r++) { if (r <= done) alpha(r < done ? 1 : 1, () => { for (let yy = Y + 30; yy < Y + H; yy += 46) for (let xx = X + r * sw + 23; xx < X + (r + 1) * sw; xx += 46) dot(xx, yy, 9, r < done || r === 0 ? '#B7A574' : 'rgba(0,0,0,0)'); }); }
      const sx = X + Math.min(3, k) * sw; alpha(1, () => { fill(sx, Y - 16, sw, H + 32, 'rgba(138,90,43,.82)'); x.strokeStyle = 'rgba(30,18,8,.9)'; x.lineWidth = 2; x.strokeRect(sx, Y - 16, sw, H + 32);
        [[sx + 14, Y - 2], [sx + sw - 14, Y - 2], [sx + 14, Y + H + 2], [sx + sw - 14, Y + H + 2]].forEach(([p, q]) => { x.fillStyle = GOLD; x.beginPath(); for (let i = 0; i < 10; i++) { const a2 = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? 5 : 12; x[i ? 'lineTo' : 'moveTo'](p + Math.cos(a2) * rr, q + Math.sin(a2) * rr); } x.closePath(); x.fill(); }); });
      T2('隅の「星」を目印に型を送る', 960, 300, rise(u, .2), { al: 'center', c: C.gold, id: 'hs' }); S2('右端と左端がぴたりとつながり、継ぎ目がわからない', 960, 800, rise(u, 1.8), 'hs2', 'center');
      S2('型送り（模式図）', 80, 1000, rise(u, .3), 'hn');
    }

    if (s.mode === 'leaf') { // an insect-eaten cherry leaf; light through the holes; the holes copied to paper
      const cx = s.paper ? 620 : 960, cy = 560; const leaf = () => { x.beginPath(); x.moveTo(cx - 300, cy); x.bezierCurveTo(cx - 150, cy - 220, cx + 150, cy - 220, cx + 300, cy); x.bezierCurveTo(cx + 150, cy + 220, cx - 150, cy + 220, cx - 300, cy); x.closePath(); };
      const H_ = [[-120, -40, 18], [-60, 50, 12], [20, -70, 22], [80, 20, 14], [150, -20, 10], [-10, 60, 16], [-180, 20, 9], [120, 80, 11]];
      alpha(rise(u, .1), () => { leaf(); x.fillStyle = '#7C8A3E'; x.fill(); x.strokeStyle = '#4E5A22'; x.lineWidth = 3; x.stroke(); ln([[cx - 300, cy], [cx + 300, cy]], '#4E5A22', 4); for (let i = -3; i <= 3; i++) { if (!i) continue; ln([[cx + i * 70, cy], [cx + i * 70 + 60, cy - 90 * Math.sign(i + .1)]], 'rgba(78,90,34,.7)', 2); ln([[cx + i * 70, cy], [cx + i * 70 + 60, cy + 90]], 'rgba(78,90,34,.7)', 2); }
        H_.forEach(([a, b, r]) => { x.save(); x.shadowColor = 'rgba(255,240,190,.95)'; x.shadowBlur = 18; dot(cx + a, cy + b, r, '#FFF1C4'); x.restore(); }); });
      if (s.paper) { const kp = rise(u, 1.2); alpha(kp, () => { fill(1120, cy - 220, 520, 440, PAPER); H_.forEach(([a, b, r]) => dot(1380 + a * .9, cy + b * .9, r, '#F6E9C2')); x.strokeStyle = 'rgba(30,18,8,.9)'; x.lineWidth = 2; x.strokeRect(1120, cy - 220, 520, 440); arrow(960, cy, 1090, cy, 'rgba(232,194,90,.8)', 6); });
        T2('穴の形を紙に写して彫る', 1380, cy - 260, kp, { al: 'center', c: C.gold, id: 'lf' }); }
      else T2('虫に食われた穴', cx, cy - 250, rise(u, .5), { al: 'center', id: 'lh' });
      S2('言い伝えの模式図', 80, 1000, rise(u, .3), 'ln');
    }

    if (s.mode === 'cycle') { // protected → can sell far → many craftsmen → competition → finer work
      const items = [['藩に守られる', '札や手形'], ['遠くまで売れる', '運ぶ費用が半分ほど'], ['大勢の職人が暮らせる', ''], ['競い合い、技が細かくなる', '']]; const cx = 960, cy = 580, R = 280;
      items.forEach(([a, b], i) => { const an = -Math.PI / 2 + i * Math.PI / 2, px = cx + Math.cos(an) * R * 1.6, py = cy + Math.sin(an) * R, k = rise(u, .2 + i * .45), on = s.hi == null || s.hi === i;
        T2(a, px, py, k * (on ? 1 : .5), { al: 'center', id: 'cy' + i, s: 40, c: on && s.hi != null ? C.gold : C.text }); if (b) S2(b, px, py + 44, k * (on ? 1 : .5), 'cb' + i, 'center');
        const an2 = an + Math.PI / 2; alpha(rise(u, .45 + i * .45) * .8, () => { const a0 = an + .35, a1 = an2 - .35; const P = []; for (let q = 0; q <= 12; q++) { const aa = a0 + (a1 - a0) * q / 12; P.push([cx + Math.cos(aa) * R * 1.1, cy + Math.sin(aa) * R * .62]); } ln(P, 'rgba(232,194,90,.7)', 5); const [p1, q1] = P[11], [p2, q2] = P[12]; arrow(p1, q1, p2, q2, 'rgba(232,194,90,.9)', 5); }); });
      S2('説4の考え方（模式図）', 80, 1000, rise(u, .3), 'cn');
    }
  },
