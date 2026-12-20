  katsuo(u, s, d) { // this film: schematics of katsuobushi (no figures). modes
    // 'fish' (a skipjack from the side: water = 7 in 10 filled with water, cut = the four loins (背・腹 × 左右), fat = belly fat 0..1),
    // 'bushi' (items in a row: {st: raw|boiled|ara|hadaka|kare|fish, sz, label, sub}; one big block when s.st; mold 0..1 (grows with moldanim), tap = two blocks knocked together),
    // 'shave' (the box plane: a block slides over the blade, shavings curl out; thick), 'pot' (boiling the loins in a vat; rolling = the wrong, violent boil),
    // 'tub' (taking out the bones in a tub of water), 'smoke' (the firebox and racks; n = rounds lit out of max, rest = fire off while water seeps out),
    // 'section' (a block cut across: water dots, crust = dry skin trapping the water, seep, mold = hyphae on the surface drawing water out, fat = fat droplets broken down),
    // 'cycle' (the mold room ⇄ the sun, n rounds of max), 'sun' (blocks on mats under the sun; evening = taken in under the roof), 'roof' (a shrine roof with katsuogi; cmp = a block laid beside),
    // 'banzuke' (a ranking sheet as a schematic: two sides, ranks, 土佐 near the top), 'bowl' (a bowl: dashi clear|cloudy, miso = tofu and wakame, steam)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = C.gold, WATER = '#7FA8C9', FIRE = '#E07A3A', MOLD = '#B9BC9E', FAT = '#E9D46A';
    const hx = c => c[0] === '#' ? c : '#' + c.match(/\d+/g).slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('');
    const sh = (c, f) => { const m = hx(c).match(/\w\w/g).map(h => parseInt(h, 16)); return `rgb(${m.map(v => Math.round(clamp(v * f, 0, 255))).join(',')})`; };
    const mixc = (a, b, k) => { const A1 = hx(a).match(/\w\w/g).map(h => parseInt(h, 16)), B1 = hx(b).match(/\w\w/g).map(h => parseInt(h, 16)); return '#' + A1.map((v, i) => Math.round(lerp(v, B1[i], clamp(k))).toString(16).padStart(2, '0')).join(''); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const pl = (pts, col, w) => { x.strokeStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.stroke(); };
    const ell = (cx, cy, rx, ry, col) => { x.fillStyle = col; x.beginPath(); x.ellipse(cx, cy, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); x.fill(); };
    const arrow = (a, b, c, e, col, w = 4) => { line(a, b, c, e, col, w); const an = Math.atan2(e - b, c - a); poly([[c, e], [c - 18 * Math.cos(an - .45), e - 18 * Math.sin(an - .45)], [c - 18 * Math.cos(an + .45), e - 18 * Math.sin(an + .45)]], col); };
    const cap = (t, X, Y, a, o = {}) => txt(t, X, Y, { s: o.s || 34, w: 700, f: F.serif, c: o.c || C.text, al: 'center', a, shadow: 10, id: o.id });
    const loop = (per, off = 0) => ((FR / 30 + off) % per) / per;

    // ── a katsuobushi block from the side: a long boat shape, flatter below ──
    const outlineB = (cx, cy, L, T) => { const top = [], bot = []; for (let i = 0; i <= 40; i++) { const t = i / 40, X = cx - L / 2 + L * t, sn = Math.sin(Math.PI * t);
        top.push([X, cy - T * Math.pow(sn, .62) + T * .12 * (t - .5)]); bot.push([X, cy + T * .52 * Math.pow(sn, .8)]); } return top.concat(bot.reverse()); };
    const BC = { raw: '#A8383A', boiled: '#C49A7E', ara: '#2E211A', hadaka: '#A36A3C', kare: '#8C6845' };
    const block = (cx, cy, L, T, st, o = {}) => { const pts = outlineB(cx, cy, L, T), base = BC[st] || BC.kare;
      x.save(); poly(pts, base); x.clip();
      const g = x.createLinearGradient(0, cy - T, 0, cy + T * .6); g.addColorStop(0, sh(base, st === 'ara' ? 1.6 : 1.25)); g.addColorStop(.45, sh(base, 1)); g.addColorStop(1, sh(base, .62)); x.fillStyle = g; x.fillRect(cx - L / 2, cy - T - 4, L, T * 1.7);
      const r = rnd(o.seed || 7);
      if (st === 'raw') for (let i = 0; i < 26; i++) { const yy = cy - T + r() * T * 1.5; pl([[cx - L / 2, yy], [cx + L / 2, yy + (r() - .5) * 30]], 'rgba(255,190,180,.12)', 2 + r() * 3); }
      if (st === 'boiled') for (let i = 0; i < 40; i++) { const yy = cy - T + r() * T * 1.5; pl([[cx - L / 2, yy], [cx + L / 2, yy + (r() - .5) * 20]], 'rgba(90,60,40,.18)', 1.5); }
      if (st === 'ara') { for (let i = 0; i < 70; i++) { const px = cx - L / 2 + r() * L, py = cy - T + r() * T * 1.5; pl([[px, py], [px + 10 + r() * 26, py + (r() - .5) * 8]], 'rgba(0,0,0,.5)', 1.5); }
        x.globalAlpha *= .5; pl([[cx - L * .3, cy - T * .72], [cx + L * .28, cy - T * .78]], 'rgba(210,170,120,.55)', 6); x.globalAlpha /= .5; }
      if (st === 'hadaka' || st === 'kare') for (let i = 0; i < 9; i++) { const yy = cy - T * .9 + i * T * .17; pl([[cx - L * .46, yy + T * .1], [cx + L * .46, yy]], 'rgba(60,36,20,.22)', 3); }
      const m = o.mold || 0; if (m > 0) { const r2 = rnd(11); for (let i = 0; i < 900 * m; i++) { const px = cx - L / 2 + r2() * L, py = cy - T + r2() * T * 1.55, rr = 1.2 + r2() * 3.2;
          ell(px, py, rr, rr, r2() < .5 ? `rgba(196,200,170,${.55 + r2() * .4})` : `rgba(140,150,112,${.5 + r2() * .4})`); }
        if (m > .4) { x.globalAlpha *= (m - .4) * .9; x.fillStyle = 'rgba(190,194,166,.35)'; x.fillRect(cx - L / 2, cy - T, L, T * 1.6); x.globalAlpha /= ((m - .4) * .9 || 1); } }
      x.restore(); poly(pts, null, 'rgba(20,14,10,.75)', 2);
      if (o.hi) alpha(o.hi, () => poly(pts, null, GOLD, 4)); };
    // ── a skipjack from the side, nose to the left ──
    const fishPts = (cx, cy, L) => { const H2 = L * .16, top = [], bot = []; for (let i = 0; i <= 50; i++) { const t = i / 50, X = cx - L / 2 + L * .84 * t, f = Math.pow(Math.sin(Math.PI * Math.min(1, t * 1.02)), .75) * (1 - .55 * t);
        top.push([X, cy - H2 * f * 1.05]); bot.push([X, cy + H2 * f * .95]); } return { top, bot, tail: cx - L / 2 + L * .84, H2 }; };
    const fish = (cx, cy, L, o = {}) => { const { top, bot, tail, H2 } = fishPts(cx, cy, L), body = top.concat(bot.slice().reverse());
      // tail fork and fins
      poly([[tail - 8, cy - H2 * .08], [tail + L * .16, cy - H2 * 1.05], [tail + L * .1, cy], [tail + L * .16, cy + H2 * 1.0], [tail - 8, cy + H2 * .08]], '#2C3A55');
      poly([[cx - L * .1, cy - H2 * .7], [cx - L * .02, cy - H2 * 1.25], [cx + L * .1, cy - H2 * .62]], '#2C3A55');
      for (let i = 0; i < 7; i++) { const j = 33 + i * 2, X = top[j][0], yt = top[j][1], yb = bot[j][1]; poly([[X, yt + 4], [X + L * .01, yt - L * .018], [X + L * .02, yt + 4]], '#E3C35A'); poly([[X, yb - 4], [X + L * .01, yb + L * .016], [X + L * .02, yb - 4]], '#E3C35A'); }
      x.save(); poly(body, '#8C98AC'); x.clip();
      const g = x.createLinearGradient(0, cy - H2, 0, cy + H2); g.addColorStop(0, '#1F2B45'); g.addColorStop(.42, '#3B4D74'); g.addColorStop(.55, '#B7C0CE'); g.addColorStop(1, '#E4E8EE'); x.fillStyle = g; x.fillRect(cx - L / 2, cy - H2 * 1.2, L, H2 * 2.4);
      for (let k = 0; k < 4; k++) { const yy = cy + H2 * (.18 + k * .17); pl([[cx - L * .25, yy - 6], [cx + L * .1, yy], [tail, cy + H2 * .05 + k * 3]], 'rgba(40,52,80,.62)', 7); }
      if (o.fat) alpha(o.fat, () => { const g2 = x.createLinearGradient(0, cy, 0, cy + H2); g2.addColorStop(0, 'rgba(233,212,106,0)'); g2.addColorStop(1, 'rgba(233,212,106,.75)'); x.fillStyle = g2; x.fillRect(cx - L / 2, cy, L, H2); });
      if (o.water) { const lev = cy + H2 - H2 * 2 * .7 * o.water; x.fillStyle = 'rgba(127,168,201,.55)'; x.fillRect(cx - L / 2, lev, L, cy + H2 - lev + 4);
        x.globalAlpha *= .8; for (let i = 0; i < 12; i++) { const px = cx - L * .4 + ((i * 97 + FR * 2) % (L * .75)), py = lev + 10 + ((i * 53) % Math.max(10, (cy + H2 - lev - 20))); ell(px, py, 5, 5, 'rgba(220,236,248,.7)'); } x.globalAlpha /= .8;
        pl([[cx - L / 2, lev], [cx + L / 2, lev]], 'rgba(200,226,245,.9)', 3); }
      x.restore();
      poly(body, null, 'rgba(10,14,22,.8)', 2); ell(cx - L * .4, cy - H2 * .2, L * .016, L * .016, '#F2EEDF'); ell(cx - L * .4, cy - H2 * .2, L * .009, L * .009, '#111');
      poly([[cx - L * .27, cy + H2 * .1], [cx - L * .16, cy + H2 * .5], [cx - L * .2, cy + H2 * .05]], '#3B4D74');
      if (o.cut) alpha(o.cut, () => { pl([[cx - L * .33, cy], [tail - 6, cy + 2]], GOLD, 4); pl([[cx - L * .33, cy - H2 * .9], [cx - L * .33, cy + H2 * .9]], GOLD, 4);
        txt('背', cx + L * .05, cy - H2 * .3, { s: 44, w: 700, f: F.serif, c: GOLD, al: 'center', a: o.cut, shadow: 10, id: 'cs' }); txt('腹', cx + L * .05, cy + H2 * .58, { s: 44, w: 700, f: F.serif, c: GOLD, al: 'center', a: o.cut, shadow: 10, id: 'cb' }); }); };

    if (s.mode === 'fish') { const kk = rise(u, .05, .6), L = s.L ?? 1300, cx = s.cx ?? 960, cy = s.cy ?? 600;
      alpha(kk, () => fish(cx, cy, L, { water: s.water ? eo(seg(u, .4, 2.2)) : 0, cut: s.cut ? rise(u, .6, .8) : 0, fat: s.fat ? s.fat * rise(u, .4, .8) : 0 }));
      if (s.water) cap('水 7割', cx - L * .1, cy + L * .16 + 90, rise(u, 1.6), { s: 52, c: '#CFE3F2', id: 'wt' });
      if (s.cut) { const kq = rise(u, 1.4, .8); [[-1, 0], [1, 0], [-1, 1], [1, 1]].forEach(([i, j], n) => alpha(kq, () => block(cx - 420 + n * 280, 850, 230, 44, 'raw', { seed: n + 3 })));
        cap('4本の節', cx, 925, kq, { s: 36, c: GOLD, id: 'n4' }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'bushi') { const kk = rise(u, .05, .6);
      if (s.st) { const L = s.L ?? 1150, T = s.T ?? 150, cx = s.cx ?? 960, cy = s.cy ?? 590, m = s.moldanim ? (s.mold ?? 1) * eo(seg(u, .3, 3)) : (s.mold ?? 0);
        if (s.tap) { const sw = Math.sin(Math.min(1, u / 1.2) * Math.PI * 4) , hit = Math.abs(sw) < .12 ? 1 : 0, ang = .22 * Math.abs(sw);
          [-1, 1].forEach(sd => alpha(kk, () => { x.save(); x.translate(cx + sd * 30, cy); x.rotate(sd * ang); x.translate(sd * 290, 0); x.rotate(sd * .5); block(0, 0, 560, 88, s.st, { mold: m, seed: sd + 9 }); x.restore(); }));
          const ph = loop(.8); for (let i = 0; i < 3; i++) { const rr = 40 + ((ph + i / 3) % 1) * 220; alpha((1 - ((ph + i / 3) % 1)) * kk * .8, () => { x.save(); x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(cx, cy - 60, rr, -2.4, -.74); x.stroke(); x.restore(); }); } }
        else alpha(kk, () => block(cx, cy, L, T, s.st, { mold: m, hi: s.hi ? rise(u, .6) : 0, seed: 5 }));
        if (s.water) { const lv = s.water; for (let i = 0; i < 26 * lv; i++) { const r = rnd(i + 40)(), r2 = rnd(i + 90)(); ell(cx - L * .38 + r * L * .76, cy - T * .45 + r2 * T * .75, 9, 9, 'rgba(127,168,201,.85)'); } }
      } else { const it = s.items, n = it.length, gap = s.gap ?? Math.min(420, (W - 300) / n), X0 = W / 2 - gap * (n - 1) / 2, Y = s.y ?? 600;
        it.forEach((p, i) => { const kq = rise(u, .2 + i * (s.dt ?? .5)), X = X0 + i * gap, sz = p.sz ?? 1, hi = s.hi === i || (Array.isArray(s.hi) && s.hi.includes(i));
          alpha(kq, () => p.st === 'fish' ? fish(X, Y, 500 * sz) : block(X, Y, 400 * sz, 80 * sz, p.st, { mold: p.mold, seed: i + 2, hi: hi ? 1 : 0 }));
          if (i < n - 1 && s.arrows !== false) alpha(kq, () => arrow(X + gap * .5 - 30, Y + 150, X + gap * .5 + 30, Y + 150, C.dim, 3));
          if (p.label) cap(p.label, X, Y + 170, kq, { s: p.ls || 36, c: hi ? GOLD : C.text, id: 'il' + i }); if (p.sub) txt(p.sub, X, Y + 226, { s: p.ss || 44, w: 700, f: F.serif, c: hi ? GOLD : C.dim, al: 'center', a: kq, shadow: 8, id: 'is' + i }); }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'shave') { const kk = rise(u, .05, .6), BX = 560, BY = 640, BW = 800, BH = 200, thick = !!s.thick;
      alpha(kk, () => { // the box: a plane laid face-up on a drawer
        poly([[BX, BY], [BX + BW, BY], [BX + BW, BY + BH], [BX, BY + BH]], '#6E4E32', 'rgba(20,14,10,.8)', 2); fill(BX + 20, BY + 30, BW - 40, 16, '#4C3422');
        poly([[BX + 30, BY + BH * .55], [BX + BW - 30, BY + BH * .55], [BX + BW - 30, BY + BH - 16], [BX + 30, BY + BH - 16]], '#7E5C3E', 'rgba(20,14,10,.6)', 1.5); ell(BX + BW / 2, BY + BH * .78, 22, 10, '#3A2818');
        poly([[BX + BW * .52, BY - 2], [BX + BW * .6, BY - 2], [BX + BW * .56, BY + 26]], '#C9CED6');   // the blade's edge
        const sl = Math.sin(FR / 30 * Math.PI * 1.6), bx = BX + BW * .5 + sl * 230; x.save(); x.translate(bx, BY - 52); x.rotate(-.04); block(0, 0, 520, 60, 'kare', { seed: 3 }); x.restore();
        // shavings: curls falling into the drawer
        const r = rnd(21); for (let i = 0; i < 18; i++) { const ph = loop(2.2, r() * 2.2), px = BX + BW * .56 + (r() - .5) * 60 + ph * (r() - .5) * 200, py = BY + 30 + ph * (BH * .5);
          alpha((1 - ph) * .95, () => { x.save(); x.translate(px, py); x.rotate(r() * 6 + ph * 3); x.fillStyle = thick ? '#9A6A40' : 'rgba(226,182,140,.8)'; x.beginPath(); x.ellipse(0, 0, thick ? 26 : 34, thick ? 9 : 14, 0, 0, Math.PI * 1.6); x.fill(); x.restore(); }); }
        const r2 = rnd(33); for (let i = 0; i < 36; i++) { const px = BX + 80 + r2() * (BW - 160), py = BY + BH * .62 + r2() * 30; x.save(); x.translate(px, py); x.rotate(r2() * 6); x.fillStyle = thick ? '#8E623A' : 'rgba(230,190,150,.75)'; x.beginPath(); x.ellipse(0, 0, thick ? 18 : 24, thick ? 6 : 10, 0, 0, Math.PI * 1.7); x.fill(); x.restore(); } });
      if (s.petal) { const kq = rise(u, .8, .8); alpha(kq, () => { const g = x.createRadialGradient(1500, 440, 10, 1500, 440, 200); g.addColorStop(0, 'rgba(255,236,210,.9)'); g.addColorStop(1, 'rgba(210,160,120,.45)');
          x.save(); x.translate(1500, 440); x.rotate(-.3); x.fillStyle = g; x.beginPath(); x.moveTo(-180, 0); x.bezierCurveTo(-120, -110, 120, -120, 180, -10); x.bezierCurveTo(120, 60, -100, 80, -180, 0); x.fill(); x.strokeStyle = 'rgba(160,110,70,.6)'; x.lineWidth = 2; x.stroke();
          for (let i = 0; i < 9; i++) pl([[-150 + i * 34, -40 + i * 2], [-140 + i * 34, 40]], 'rgba(170,120,80,.25)', 2); x.restore(); }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'pot') { const kk = rise(u, .05, .6), PX0 = 460, PW = 1000, PY = 520, PH = 330, rolling = !!s.rolling;
      alpha(kk, () => { // fire under, the vat, water, baskets of loins
        for (let i = 0; i < 9; i++) { const fx = PX0 + 80 + i * 105, fl = 40 + 24 * Math.sin(FR * .3 + i * 1.7); poly([[fx - 26, PY + PH + 70], [fx, PY + PH + 70 - fl - 30], [fx + 26, PY + PH + 70]], FIRE); poly([[fx - 12, PY + PH + 70], [fx, PY + PH + 50 - fl * .6], [fx + 12, PY + PH + 70]], '#F4C25A'); }
        fill(PX0 - 40, PY + PH + 70, PW + 80, 30, '#3A2C22');
        poly([[PX0, PY], [PX0 + PW, PY], [PX0 + PW - 30, PY + PH], [PX0 + 30, PY + PH]], '#5A5450', 'rgba(20,20,20,.9)', 3);
        x.save(); poly([[PX0 + 14, PY + 40], [PX0 + PW - 14, PY + 40], [PX0 + PW - 40, PY + PH - 12], [PX0 + 40, PY + PH - 12]], 'rgba(127,168,201,.55)'); x.clip();
        for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) { const bob = rolling ? Math.sin(FR * .5 + i * 2 + j) * 22 : Math.sin(FR * .05 + i + j) * 2, rot = rolling ? Math.sin(FR * .37 + i * 3 + j) * .35 : 0;
          x.save(); x.translate(PX0 + 170 + i * 220, PY + 110 + j * 70 + bob); x.rotate(rot); block(0, 0, 190, 34, 'boiled', { seed: i * 3 + j }); x.restore(); }
        const r = rnd(5); for (let i = 0; i < (rolling ? 60 : 14); i++) { const ph = loop(rolling ? .7 : 2.4, r() * 3), bx = PX0 + 60 + r() * (PW - 120), by = PY + PH - 20 - ph * (PH - 60); ell(bx, by, rolling ? 9 : 5, rolling ? 9 : 5, 'rgba(225,240,250,.7)'); }
        x.restore(); fill(PX0 - 10, PY - 10, PW + 20, 20, '#6A6460');
        const st = rnd(8); for (let i = 0; i < 10; i++) { const ph = loop(3.5, st() * 3.5), sx = PX0 + 100 + st() * (PW - 200) + Math.sin(ph * 6 + i) * 30; alpha((1 - ph) * .22, () => ell(sx, PY - 30 - ph * 150, 40 + ph * 60, 20 + ph * 26, 'rgba(230,226,220,1)')); } });
      if (rolling) { const kq = rise(u, .9, .5); alpha(kq, () => { line(PX0 + PW + 70, PY - 10, PX0 + PW + 230, PY + 150, '#D95B4A', 10); line(PX0 + PW + 230, PY - 10, PX0 + PW + 70, PY + 150, '#D95B4A', 10); }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'tub') { const kk = rise(u, .05, .6), TX = 420, TW = 1080, TY = 560, TH = 300;
      alpha(kk, () => { poly([[TX, TY], [TX + TW, TY], [TX + TW - 40, TY + TH], [TX + 40, TY + TH]], '#7A5A3C', 'rgba(20,14,10,.8)', 3);
        for (let i = 1; i < 12; i++) line(TX + i * TW / 12, TY, TX + 40 + i * (TW - 80) / 12, TY + TH, 'rgba(40,26,16,.45)', 2); fill(TX - 10, TY + 40, TW + 20, 14, '#3E3A36'); fill(TX + 10, TY + TH - 50, TW - 20, 14, '#3E3A36');
        x.save(); x.fillStyle = 'rgba(127,168,201,.5)'; x.fillRect(TX + 20, TY + 60, TW - 40, TH - 80); x.restore();
        const fy = TY + 150 + Math.sin(FR * .06) * 4; block(TX + TW / 2, fy, 760, 70, 'boiled', { seed: 2 });
        const n = 9, out = Math.floor(clamp((u - .6) / .45, 0, n)); for (let i = 0; i < n; i++) { const bx = TX + TW / 2 - 300 + i * 75, lift = i < out ? 1 : i === out ? eo(seg((u - .6) % .45, 0, .45)) : 0, by = fy - 40 - lift * 230;
          if (i < out) continue; alpha(1 - (i === out ? lift * .9 : 0), () => { line(bx - 26, by + 6, bx + 26, by - 6, '#EFE8D8', 5); }); }
        for (let i = 0; i < out; i++) { const bx = 1560 + (i % 3) * 40, by = 420 + Math.floor(i / 3) * 34; line(bx - 18, by + 5, bx + 18, by - 5, '#EFE8D8', 5); }
        const r = rnd(4); for (let i = 0; i < 8; i++) { const ph = loop(2, r() * 2); ell(TX + 120 + r() * (TW - 240), TY + 80 + ph * 20, 30 * ph + 4, 6 * ph + 1, `rgba(200,226,245,${.5 * (1 - ph)})`); } });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'smoke') { const kk = rise(u, .05, .6), max = s.max ?? 10, n = s.n ?? 0, rest = !!s.rest, BX = 520, BW = 880, FY = 860;
      alpha(kk, () => { // the firebox (焙乾室) in section: logs below, racks of loins above, smoke rising
        fill(BX - 30, 200, 30, FY - 160, '#3A2E26'); fill(BX + BW, 200, 30, FY - 160, '#3A2E26'); fill(BX - 30, FY + 40, BW + 60, 26, '#2A221C');
        for (let i = 0; i < 6; i++) { const lx = BX + 120 + i * 120; poly([[lx - 50, FY + 40], [lx + 50, FY + 40], [lx + 46, FY + 14], [lx - 46, FY + 14]], '#5E4630', 'rgba(20,14,10,.7)', 1.5); ell(lx + 48, FY + 27, 8, 13, '#C9A57A'); }
        if (!rest) for (let i = 0; i < 12; i++) { const fx = BX + 80 + i * 66, fl = 50 + 30 * Math.sin(FR * .33 + i * 1.3); poly([[fx - 30, FY + 18], [fx, FY + 18 - fl - 30], [fx + 30, FY + 18]], FIRE); poly([[fx - 14, FY + 18], [fx, FY - fl * .6], [fx + 14, FY + 18]], '#F4C25A'); }
        else for (let i = 0; i < 12; i++) ell(BX + 80 + i * 66, FY + 10, 18, 7, 'rgba(200,80,40,.55)');
        for (let rr = 0; rr < 4; rr++) { const ry = 300 + rr * 130; line(BX, ry + 36, BX + BW, ry + 36, '#7A6A58', 5); for (let j = 0; j < 5; j++) block(BX + 100 + j * 170, ry + 10, 150, 30, s.st || (n >= max * .5 ? 'ara' : 'boiled'), { seed: rr * 5 + j }); }
        const r = rnd(9); for (let i = 0; i < (rest ? 6 : 26); i++) { const ph = loop(4, r() * 4), sx = BX + 60 + r() * (BW - 120) + Math.sin(ph * 5 + i) * 40; alpha((1 - ph) * (rest ? .18 : .32), () => ell(sx, FY - 40 - ph * 700, 50 + ph * 70, 34 + ph * 40, 'rgba(200,196,190,1)')); }
        if (rest) { const r2 = rnd(31); for (let i = 0; i < 40; i++) { const rr = Math.floor(r2() * 4), j = Math.floor(r2() * 5), ph = loop(1.8, r2() * 1.8), ex = BX + 100 + j * 170 + (r2() - .5) * 110, ey = 300 + rr * 130 + 10;
            alpha(1 - ph, () => ell(ex, ey - 6 - ph * 30, 5, 5, WATER)); } } });
      if (max) { const kq = rise(u, .3); for (let i = 0; i < max; i++) { const X = W / 2 - (max - 1) * 34 + i * 68, on = i < n; alpha(kq, () => { if (on) { poly([[X - 16, 1010 - 66], [X, 1010 - 112], [X + 16, 1010 - 66]], FIRE); } else box(X - 14, 1010 - 108, 28, 40, C.hairline, 1.5); }); } }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'section') { const kk = rise(u, .05, .6), cx = s.cx ?? 960, cy = s.cy ?? 600, R = s.R ?? 300, wl = s.water ?? 1, crust = !!s.crust, seep = !!s.seep, mold = s.mold ? rise(u, .4, 1.2) : 0;
      const shape = (k = 1) => { const p = []; for (let i = 0; i < 64; i++) { const a = i / 64 * Math.PI * 2, rr = R * k * (1 - .18 * Math.max(0, Math.sin(a))) * (1 + .1 * Math.cos(2 * a)); p.push([cx + Math.cos(a) * rr * 1.15, cy + Math.sin(a) * rr * .92]); } return p; };
      alpha(kk, () => { poly(shape(), s.st === 'ara' ? '#4A3426' : '#B08560', 'rgba(20,14,10,.8)', 3);
        x.save(); poly(shape(.97), null); x.clip(); const g = x.createRadialGradient(cx, cy, 10, cx, cy, R * 1.1); g.addColorStop(0, 'rgba(190,110,90,.55)'); g.addColorStop(1, 'rgba(120,80,50,.2)'); x.fillStyle = g; x.fillRect(cx - R * 1.3, cy - R, R * 2.6, R * 2);
          for (let i = 0; i < 14; i++) { const a = i / 14 * Math.PI * 2; line(cx, cy, cx + Math.cos(a) * R * 1.3, cy + Math.sin(a) * R, 'rgba(90,60,40,.18)', 2); } x.restore();
        if (crust) alpha(rise(u, .5), () => { x.save(); x.strokeStyle = '#2A1C14'; x.lineWidth = 26; poly(shape(.95), null); x.stroke(); x.restore(); });
        const r = rnd(17), N = Math.round(60 * wl); for (let i = 0; i < N; i++) { const a = r() * Math.PI * 2, d0 = Math.sqrt(r()) * .8, ph = seep || mold ? loop(3, r() * 3) : 0, dd = (seep || mold) ? lerp(d0, 1.0, ph) : d0;
          const px = cx + Math.cos(a) * R * 1.15 * dd * .9, py = cy + Math.sin(a) * R * .92 * dd * .86; alpha((seep || mold) ? 1 - ph * ph : 1, () => ell(px, py, 10, 10, 'rgba(127,168,201,.92)')); }
        if (s.fat) { const r3 = rnd(51), fk = s.fat === 'break' ? 1 - eo(seg(u, .8, 3)) : 1; for (let i = 0; i < 18; i++) { const a = r3() * Math.PI * 2, dd = .3 + r3() * .55; ell(cx + Math.cos(a) * R * dd, cy + Math.sin(a) * R * .8 * dd, 14 * fk + .1, 14 * fk + .1, `rgba(233,212,106,${.9 * fk})`); } }
        if (mold) { const r4 = rnd(61); x.save(); x.globalAlpha *= mold; const P = shape(1); for (let i = 0; i < 140; i++) { const p = P[Math.floor(r4() * P.length)], a = Math.atan2(p[1] - cy, p[0] - cx), ln = 12 + r4() * 34;
            pl([[p[0], p[1]], [p[0] + Math.cos(a + (r4() - .5)) * ln, p[1] + Math.sin(a + (r4() - .5)) * ln]], 'rgba(205,208,182,.9)', 2.4); }
          for (let i = 0; i < 30; i++) { const p = P[Math.floor(r4() * P.length)]; const a = Math.atan2(p[1] - cy, p[0] - cx); pl([[p[0], p[1]], [p[0] - Math.cos(a) * 26, p[1] - Math.sin(a) * 26]], 'rgba(205,208,182,.7)', 2); } x.restore(); } });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'cycle') { const kk = rise(u, .05, .6), max = s.max ?? 4, n = s.n ?? 1, LX = 560, RX = 1360, Y = 560;
      alpha(kk, () => { // left: the warm, damp room; right: the sun
        x.save(); x.fillStyle = 'rgba(40,46,40,.8)'; x.fillRect(LX - 300, Y - 230, 600, 460); x.strokeStyle = C.hairline; x.lineWidth = 2; x.strokeRect(LX - 300, Y - 230, 600, 460); x.restore();
        const r = rnd(3); for (let i = 0; i < 30; i++) ell(LX - 270 + r() * 540, Y - 200 + ((r() * 400 + FR * 1.2) % 400), 3, 6, 'rgba(160,200,220,.4)');
        block(LX, Y + 40, 420, 80, 'kare', { mold: .5 + .1 * n, seed: 4 });
        const sr = 70 + 6 * Math.sin(FR * .1); ell(RX, Y - 140, sr, sr, '#F2C14E'); for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2 + FR * .01; line(RX + Math.cos(a) * 95, Y - 140 + Math.sin(a) * 95, RX + Math.cos(a) * 130, Y - 140 + Math.sin(a) * 130, '#F2C14E', 5); }
        fill(RX - 260, Y + 70, 520, 18, '#8C7A5A'); block(RX, Y + 40, 420, 80, 'kare', { mold: .08, seed: 6 });
        const ph = loop(3); x.save(); x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.moveTo(LX + 200, Y - 120); x.quadraticCurveTo(W / 2, Y - 270, RX - 200, Y - 120); x.stroke(); x.beginPath(); x.moveTo(RX - 200, Y + 200); x.quadraticCurveTo(W / 2, Y + 380, LX + 200, Y + 200); x.stroke(); x.restore();
        arrow(RX - 230, Y - 150, RX - 200, Y - 120, GOLD, 4); arrow(LX + 230, Y + 230, LX + 200, Y + 200, GOLD, 4);
        const t = ph < .5 ? ph * 2 : (ph - .5) * 2, top = ph < .5; const bx = top ? lerp(LX + 200, RX - 200, t) : lerp(RX - 200, LX + 200, t), by = top ? Y - 120 - Math.sin(Math.PI * t) * 75 : Y + 200 + Math.sin(Math.PI * t) * 180; ell(bx, by, 12, 12, GOLD); });
      cap(s.lroom || 'カビの部屋', LX, Y + 300, rise(u, .3), { s: 38, id: 'lr' }); cap(s.rroom || '日なた', RX, Y + 300, rise(u, .4), { s: 38, id: 'rr' });
      const kq = rise(u, .5); for (let i = 0; i < max; i++) { const X = W / 2 - (max - 1) * 60 + i * 120, on = i < n; alpha(kq, () => { x.save(); x.strokeStyle = on ? GOLD : C.hairline; x.fillStyle = on ? 'rgba(200,162,78,.3)' : 'rgba(0,0,0,0)'; x.lineWidth = 3; x.beginPath(); x.arc(X, 230, 34, 0, Math.PI * 2); x.fill(); x.stroke(); x.restore(); });
        txt(String(i + 1), X, 244, { s: 34, w: 700, f: F.serif, al: 'center', c: on ? GOLD : C.dim, a: kq, id: 'cn' + i }); }
      if (s.names) s.names.forEach((nm, i) => txt(nm, W / 2 - (max - 1) * 60 + i * 120, 310, { s: 24, c: i < n ? GOLD : C.dim, al: 'center', a: kq, id: 'nm' + i }));
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'sun') { const kk = rise(u, .05, .6), ev = !!s.evening, sp = clamp(u / Math.max(1, d)), rot = !!s.turn;
      alpha(kk, () => { const sx = ev ? 1600 : lerp(400, 1500, sp), sy = ev ? 430 : 300 - Math.sin(Math.PI * lerp(.15, .85, sp)) * 120;
        ell(sx, sy, 60, 60, ev ? '#E08A4A' : '#F2C14E'); if (!ev) for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; line(sx + Math.cos(a) * 82, sy + Math.sin(a) * 82, sx + Math.cos(a) * 112, sy + Math.sin(a) * 112, '#F2C14E', 5); }
        if (ev) { const r = rnd(2); for (let i = 0; i < 5; i++) ell(1100 + r() * 700 + ((FR * .8) % 200), 240 + r() * 160, 140, 40, 'rgba(120,124,132,.55)'); for (let i = 0; i < 30; i++) { const lx = 300 + ((i * 113 + FR * 6) % 1400); line(lx, 380 + (i % 5) * 20, lx - 40, 388 + (i % 5) * 20, 'rgba(180,200,220,.35)', 2); } }
        for (let rr = 0; rr < 3; rr++) { const my = 640 + rr * 120; poly([[300 - rr * 40, my + 40], [1620 + rr * 40, my + 40], [1640 + rr * 40, my - 30], [320 - rr * 40, my - 30]], '#8C7A5A', 'rgba(40,30,20,.5)', 1.5);
          for (let j = 0; j < 7; j++) { const bx = 420 + j * 185, mv = ev ? -eo(seg(u, .6 + j * .08, 1.6 + j * .08)) * 900 : 0; x.save(); x.translate(bx, my + mv); if (rot) x.rotate(Math.sin(sp * Math.PI) * .5); block(0, 0, 150, 30, 'kare', { mold: .15, seed: rr * 7 + j }); x.restore(); } }
        if (ev) { const kr = rise(u, .4, .6); alpha(kr, () => { poly([[200, 220], [1720, 220], [1820, 330], [100, 330]], '#4A3A2C', 'rgba(20,14,10,.8)', 3); }); } });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'roof') { const kk = rise(u, .05, .6), cx = 760, ry = 420, n = s.n ?? 7;
      alpha(kk, () => { // a shrine hall from the side: thatched roof, ridge, crossed chigi, katsuogi logs
        poly([[cx - 520, ry + 260], [cx + 520, ry + 260], [cx + 380, ry + 10], [cx - 380, ry + 10]], '#6E5A40', 'rgba(20,14,10,.8)', 3);
        for (let i = 0; i < 20; i++) line(cx - 500 + i * 52, ry + 255, cx - 370 + i * 39, ry + 14, 'rgba(40,30,20,.35)', 2);
        fill(cx - 400, ry - 10, 800, 24, '#5A4630'); fill(cx - 420, ry + 260, 840, 260, 'rgba(120,96,70,.55)'); for (let i = 0; i < 6; i++) fill(cx - 400 + i * 150, ry + 260, 26, 260, '#5A4630');
        line(cx - 400, ry, cx - 480, ry - 140, '#5A4630', 18); line(cx - 400, ry, cx - 320, ry - 140, '#5A4630', 18); line(cx + 400, ry, cx + 480, ry - 140, '#5A4630', 18); line(cx + 400, ry, cx + 320, ry - 140, '#5A4630', 18);
        for (let i = 0; i < n; i++) { const lx = cx - 330 + i * 660 / (n - 1), kq = rise(u, .4 + i * .12, .4); alpha(kq, () => { x.save(); x.translate(lx, ry - 26 - (1 - kq) * 40); const g = x.createLinearGradient(0, -24, 0, 24); g.addColorStop(0, '#C8A46A'); g.addColorStop(1, '#7A5A34'); x.fillStyle = g; x.beginPath(); x.ellipse(0, 0, 34, 26, 0, 0, Math.PI * 2); x.fill(); x.restore(); });
          if (s.hi) alpha(rise(u, 1.2), () => { x.save(); x.strokeStyle = GOLD; x.lineWidth = 3; x.beginPath(); x.ellipse(lx, ry - 26, 44, 34, 0, 0, Math.PI * 2); x.stroke(); x.restore(); }); }
        if (s.cmp) { const kq = rise(u, .9, .6); alpha(kq, () => { x.save(); x.translate(1520, ry - 20); x.rotate(Math.PI / 2 * 0); block(0, 0, 420, 90, 'kare', { seed: 3 }); x.restore();
            x.save(); x.strokeStyle = GOLD; x.lineWidth = 3; x.beginPath(); x.ellipse(1520, ry + 180, 60, 48, 0, 0, Math.PI * 2); x.stroke(); x.fillStyle = '#9A7448'; x.fill(); x.restore(); });
          cap('鰹節', 1520, ry + 110, kq, { s: 32, c: GOLD, id: 'cb' }); cap('鰹木の切り口', 1520, ry + 290, kq, { s: 28, c: C.dim, id: 'cc' }); } });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'banzuke') { const kk = rise(u, .05, .6), X0 = 760, X1 = 1640, Y0 = 150, Y1 = 860, MX = (X0 + X1) / 2;
      alpha(kk, () => { fill(X0, Y0, X1 - X0, Y1 - Y0, '#E9E0CC'); box(X0 + 14, Y0 + 14, X1 - X0 - 28, Y1 - Y0 - 28, '#3A2A1E', 3); fill(MX - 50, Y0 + 14, 100, Y1 - Y0 - 28, '#D8CDB4');
        const ranks = ['大関', '関脇', '小結', '前頭', '前頭', '前頭'], sideX = [[X1 - 70, -1], [X0 + 70, 1]];
        txt('東', X1 - 160, Y0 + 80, { s: 44, w: 700, f: F.serif, c: '#3A2A1E', al: 'center', a: kk, id: 'e' }); txt('西', X0 + 160, Y0 + 80, { s: 44, w: 700, f: F.serif, c: '#3A2A1E', al: 'center', a: kk, id: 'w' });
        sideX.forEach(([sx0, dir], si) => ranks.forEach((rk, i) => { const cxr = MX + (si ? -1 : 1) * (100 + i * 64), kq = rise(u, .3 + i * .1);
          alpha(kq, () => { for (let c = 0; c < rk.length; c++) txt(rk[c], cxr, Y0 + 160 + c * 40, { s: 32, w: 700, f: F.serif, c: '#5A3A26', al: 'center', a: kq, id: 'r' + si + i + c });
            const top = i < (s.top ?? 1); if (top) { const nm = '土佐'; for (let c = 0; c < nm.length; c++) txt(nm[c], cxr, Y0 + 300 + c * 64, { s: 54, w: 700, f: F.serif, c: s.hi ? '#B0302A' : '#2A1C14', al: 'center', a: kq, id: 'n' + si + i + c }); }
            else fill(cxr - 12, Y0 + 290, 24, 120 + (i % 2) * 40, 'rgba(60,40,30,.45)'); }); }));
        txt('行司', MX, Y0 + 160, { s: 26, f: F.serif, c: '#5A3A26', al: 'center', a: kk, id: 'gj' }); });
      if (s.hi) alpha(rise(u, .9), () => { x.save(); x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(MX + 60, Y0 + 250, 80, 180); x.strokeRect(MX - 140, Y0 + 250, 80, 180); x.restore(); });
      txt('名前の配置は模式（刷り物そのものではありません）', MX, Y1 + 40, { s: 24, c: C.dim, al: 'center', a: rise(u, .5), id: 'bn' });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'bowl') { const kk = rise(u, .05, .6), cx = 960, cy = 640, miso = !!s.miso, cloudy = !!s.cloudy;
      alpha(kk, () => { ell(cx, cy + 250, 330, 40, 'rgba(0,0,0,.35)');
        x.save(); x.beginPath(); x.moveTo(cx - 420, cy); x.bezierCurveTo(cx - 400, cy + 260, cx + 400, cy + 260, cx + 420, cy); x.closePath(); const g = x.createLinearGradient(0, cy, 0, cy + 240); g.addColorStop(0, miso ? '#4A1E18' : '#3A2C22'); g.addColorStop(1, '#1E1410'); x.fillStyle = g; x.fill(); x.restore();
        fill(cx - 120, cy + 200, 240, 50, '#2A1812');
        ell(cx, cy, 420, 90, miso ? '#B98A4E' : cloudy ? '#B8A27A' : '#D9A85A'); ell(cx, cy, 400, 80, miso ? '#C49456' : cloudy ? '#C2AD88' : 'rgba(232,186,104,.95)');
        if (!miso && !cloudy) { x.save(); x.globalAlpha *= .5; ell(cx - 120, cy - 20, 140, 20, 'rgba(255,240,200,.6)'); x.restore(); }
        if (cloudy) { const r = rnd(4); for (let i = 0; i < 40; i++) ell(cx - 360 + r() * 720, cy - 60 + r() * 120, 8 + r() * 14, 4 + r() * 5, 'rgba(240,226,190,.35)'); }
        if (miso) { const r = rnd(6); for (let i = 0; i < 7; i++) { const tx = cx - 260 + r() * 520, ty = cy - 40 + r() * 70; poly([[tx, ty], [tx + 44, ty - 6], [tx + 50, ty + 26], [tx + 6, ty + 32]], '#F2EEE2', 'rgba(150,140,120,.6)', 1); }
          for (let i = 0; i < 6; i++) { const tx = cx - 300 + r() * 600, ty = cy - 30 + r() * 60; x.save(); x.translate(tx, ty); x.rotate(r() * 3); x.fillStyle = '#2E5A34'; x.beginPath(); x.ellipse(0, 0, 50, 14, 0, 0, Math.PI * 2); x.fill(); x.restore(); } }
        if (s.flakes) { const r = rnd(8); for (let i = 0; i < 16; i++) { x.save(); x.translate(cx - 300 + r() * 600, cy - 40 + r() * 70 + Math.sin(FR * .05 + i) * 3); x.rotate(r() * 6); x.fillStyle = 'rgba(214,160,110,.9)'; x.beginPath(); x.ellipse(0, 0, 30, 12, 0, 0, Math.PI * 1.6); x.fill(); x.restore(); } }
        for (let i = 0; i < 5; i++) { const ph = loop(3.2, i * .64), bx = cx - 200 + i * 100, pts = []; for (let k = 0; k <= 16; k++) { const yy = cy - 70 - k * 14 - ph * 120; pts.push([bx + Math.sin(k * .55 + FR * .06 + i) * 22, yy]); } alpha(Math.sin(Math.PI * ph) * .55, () => pl(pts, 'rgba(245,240,232,1)', 7)); } });
      (s.labels || []).forEach(lab); return; }
  },
