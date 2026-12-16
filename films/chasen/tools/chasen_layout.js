  chasen(u, s, d) { // this film: schematics of a bamboo tea whisk (no figures). modes 'whisk' (side view: n outer tines, col white|black|smoked; hi outer|inner|node|thread|tips; broken; ruler),
    // 'types' (several whisks side by side), 'top' (seen from above; count = tines light up), 'whisking' (in a bowl of tea; foam, lumps, koicha), 'make' (stage 0 tube, 1 split in 16,
    // 2 opened and the soft inner flesh removed, 3 one piece split thick/thin, 4 aji-kezuri (the tine shaved thinner toward the tip; bad thin|thick), 5 the tip curled with heat, 6 thread, 7 corners off),
    // 'fiber' (the culm in section: fibre bundles denser toward the skin; keep = the outer band kept), 'grow' (tree rings vs a bamboo shoot), 'bend' (one thick rod vs many thin strips),
    // 'node' (a split runs down and stops at the node), 'dry' (bamboo stood in cones on a winter field, turning white; frost)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const COL = { white: '#E4D8B6', black: '#5A4A3C', smoked: '#A06C40', green: '#7E9A4E' }, GOLD = C.gold, TEA = '#6F8C3A', FOAM = '#C9D98C', SKIN = '#B9A46E';
    const hx = c => c[0] === '#' ? c : '#' + c.match(/\d+/g).slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('');
    const sh = (c, f) => { const m = hx(c).match(/\w\w/g).map(h => parseInt(h, 16)); return `rgb(${m.map(v => Math.round(clamp(v * f, 0, 255))).join(',')})`; };
    const mixc = (a, b, k) => { const A1 = hx(a).match(/\w\w/g).map(h => parseInt(h, 16)), B1 = hx(b).match(/\w\w/g).map(h => parseInt(h, 16)); return '#' + A1.map((v, i) => Math.round(lerp(v, B1[i], clamp(k))).toString(16).padStart(2, '0')).join(''); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const pl = (pts, col, w) => { x.strokeStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.stroke(); };
    const ell = (cx, cy, rx, ry, col) => { x.fillStyle = col; x.beginPath(); x.ellipse(cx, cy, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); x.fill(); };
    const arrow = (a, b, c, e, col, w = 4) => { line(a, b, c, e, col, w); const an = Math.atan2(e - b, c - a); poly([[c, e], [c - 18 * Math.cos(an - .45), e - 18 * Math.sin(an - .45)], [c - 18 * Math.cos(an + .45), e - 18 * Math.sin(an + .45)]], col); };
    // the whisk, side view. Units: 1 = 1 mm; handle bottom at (cx, by); dir = -1 turns it tines-down (in the bowl)
    const whisk = (cx, by, sc, o = {}) => { const n = o.n || 80, base = COL[o.col || 'white'], dir = o.dir || 1, curl = o.curl ?? 1, open = o.open ?? 1, Y = v => by - dir * v * sc, X = v => cx + v * sc;
      const lw = sc * clamp(30 / n, .32, 2.2), hiO = o.hi === 'outer' ? o.hk ?? 1 : 0, hiI = o.hi === 'inner' ? o.hk ?? 1 : 0;
      const outer = (th, t) => { const tt = Math.min(t, .86), r = 9 + open * 15 * Math.sin(Math.PI * tt * .78), c = Math.max(0, t - .86) / .14; return [(r - c * 7 * curl) * Math.cos(th), 52 + 62 * tt + c * (8 - 12 * curl) * .6, Math.sin(th)]; };
      const inner = (th, t) => { const r = 6.5 + open * 3 * t; return [r * Math.cos(th), 52 + 56 * t, Math.sin(th)]; };
      const tine = (f, th, col, w, cut = 1) => { const pts = []; for (let i = 0; i <= 16 * cut; i++) { const p = f(th, i / 16); pts.push([X(p[0]), Y(p[1])]); } pl(pts, col, w); };
      const back = [], front = []; for (let i = 0; i < n; i++) { const th = (i + .5) / n * Math.PI * 2; (Math.sin(th) < 0 ? back : front).push(th); }
      // handle and node
      const g = x.createLinearGradient(X(-9), 0, X(9), 0); g.addColorStop(0, sh(base, .62)); g.addColorStop(.42, sh(base, 1.08)); g.addColorStop(1, sh(base, .55)); x.fillStyle = g;
      x.fillRect(X(-9), Math.min(Y(0), Y(50)), 18 * sc, 50 * sc); ell(cx, Y(0), 9 * sc, 2.4 * sc, sh(base, .5));
      const nodeY = 47; x.fillStyle = sh(base, .72); x.fillRect(X(-9.8), Math.min(Y(nodeY - 2), Y(nodeY + 2)), 19.6 * sc, 4 * sc);
      if (o.hi === 'node') alpha(o.hk ?? 1, () => { x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(X(-14), Math.min(Y(nodeY - 6), Y(nodeY + 6)), 28 * sc, 12 * sc); });
      back.forEach(th => tine(outer, th, mixc(sh(base, .6 + .25 * (1 + Math.sin(th))), GOLD, hiO * .8), lw));
      for (let i = 0; i < Math.round(n * .5); i++) { const th = (i + .25) / Math.round(n * .5) * Math.PI * 2; tine(inner, th, mixc(sh(base, .72 + .2 * Math.sin(th)), GOLD, hiI * .85), lw * .8); }
      // thread between outer and inner tines, just above the node
      const tc = o.hi === 'thread' ? mixc('#2B2420', GOLD, o.hk ?? 1) : '#2B2420'; x.strokeStyle = tc; x.lineWidth = Math.max(2, sc * 1.2); x.beginPath();
      for (let i = 0; i <= 40; i++) { const th = Math.PI * i / 40, p = outer(th, .08); const yy = Y(p[1] + (i % 2 ? 1.2 : -1.2)); i ? x.lineTo(X(-p[0] * 1.02), yy) : x.moveTo(X(-p[0] * 1.02), yy); } x.stroke();
      front.forEach((th, i) => { const br = o.broken && i === Math.floor(front.length * .55); tine(outer, th, br ? GOLD : mixc(sh(base, .75 + .3 * Math.sin(th)), GOLD, hiO), br ? lw * 1.6 : lw, br ? .55 : 1);
        if (br) { const p = outer(th, .55); ring(X(p[0]), Y(p[1]), 26, rise(u, .5), GOLD, 4); } });
      if (o.hi === 'tips') { const k = o.hk ?? 1; alpha(k, () => { x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.ellipse(cx, Y(112), 26 * sc, 9 * sc, 0, 0, Math.PI * 2); x.stroke(); }); } };
    if (s.mode === 'whisk') { const sc = s.sc || 5.6, cx = s.cx || 760, by = s.by || 900, kw = rise(u, .05, .6);
      alpha(kw, () => whisk(cx, by, sc, { n: s.n, col: s.col, hi: s.hi, hk: rise(u, .5, .6), broken: s.broken, open: s.open, curl: s.curl }));
      if (s.ruler) { const kr = rise(u, .4), rx = cx - 36 * sc; alpha(kr, () => { line(rx, by, rx, by - 120 * sc, C.dim, 2); for (let i = 0; i <= 12; i++) line(rx - (i % 5 ? 8 : 16), by - i * 10 * sc, rx, by - i * 10 * sc, C.dim, 2); }); txt('12cm', rx - 26, by - 60 * sc, { s: 30, f: F.mono, c: C.dim, al: 'right', a: kr, id: 'ru' }); }
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'types') { const it = s.items || [], gap = 1500 / it.length, X0 = 960 - gap * (it.length - 1) / 2, sc = s.sc || 3.9, by = s.by || 820;
      it.forEach((o, i) => { const kk = rise(u, .1 + i * (s.dt ?? .35)); alpha(kk, () => whisk(X0 + i * gap, by, sc, { n: o.n, col: o.col, hi: o.hi, hk: kk }));
        txt(o.label, X0 + i * gap, by + 58, { s: 34, w: 700, f: F.serif, c: o.hi || s.hi === i ? GOLD : C.text, al: 'center', a: kk, shadow: 8, id: 'tl' + i });
        if (o.sub) txt(o.sub, X0 + i * gap, by + 100, { s: 24, c: C.dim, al: 'center', a: kk, id: 'ts' + i }); });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'top') { const cx = s.cx || 720, cy = s.cy || 580, n = s.n || 80, R1 = 300, R0 = 110, kt = rise(u, .1, .6), cnt = s.count ? eo(seg(u, .3, 2.6)) : 1, nin = Math.round(n * .5);
      alpha(kt, () => { ell(cx, cy, R0 + 8, R0 + 8, '#2E2722'); const base = COL[s.col || 'white'];
        for (let i = 0; i < nin; i++) { const th = (i + .5) / nin * Math.PI * 2; line(cx + Math.cos(th) * 30, cy + Math.sin(th) * 30, cx + Math.cos(th) * (R0 - 8), cy + Math.sin(th) * (R0 - 8), mixc(sh(base, .8), GOLD, s.hi === 'inner' ? rise(u, .5) : 0), clamp(600 / n, 3, 12)); }
        x.strokeStyle = s.hi === 'thread' ? GOLD : '#2B2420'; x.lineWidth = 5; x.beginPath(); for (let i = 0; i <= n; i++) { const th = i / n * Math.PI * 2, r = R0 + (i % 2 ? 10 : -6); i ? x.lineTo(cx + Math.cos(th) * r, cy + Math.sin(th) * r) : x.moveTo(cx + Math.cos(th) * r, cy + Math.sin(th) * r); } x.stroke();
        for (let i = 0; i < n; i++) { const th = (i + .5) / n * Math.PI * 2 - Math.PI / 2, lit = s.count && i < cnt * n; const col = lit || s.hi === 'outer' ? mixc(sh(base, .9), GOLD, lit ? .75 : rise(u, .5) * .8) : sh(base, .9);
          line(cx + Math.cos(th) * R0, cy + Math.sin(th) * R0, cx + Math.cos(th) * R1, cy + Math.sin(th) * R1, col, clamp(900 / n, 2.5, 22)); } });
      if (s.count) txt(String(Math.round(cnt * n)), cx, cy + 22, { s: 64, w: 700, f: F.serif, c: GOLD, al: 'center', a: kt, id: 'cn' });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'whisking') { const cx = s.cx || 760, top = 470, rx = 420, ry = 380, surf = 560, kb = rise(u, .05, .6), go = seg(u, .2, 3.2), thick = !!s.koicha;
      const wl = rx * Math.sqrt(1 - Math.pow((surf - top) / ry, 2)), amp = thick ? 70 : 170, sp = thick ? .16 : .42, mx = Math.sin(FR * sp) * amp * clamp(go * 3), my = thick ? 0 : Math.abs(Math.cos(FR * sp)) * 14;
      alpha(kb, () => { x.save(); x.beginPath(); x.ellipse(cx, top, rx, ry, 0, 0, Math.PI); x.closePath(); x.clip();
          const tg = x.createLinearGradient(0, surf, 0, top + ry); tg.addColorStop(0, thick ? '#3F5A1E' : TEA); tg.addColorStop(1, thick ? '#2C4214' : '#4E6A28'); x.fillStyle = tg; x.fillRect(cx - rx, surf, rx * 2, ry);
          if (s.lumps) { const r = rnd(7), kl = clamp(1 - go * 1.4); for (let i = 0; i < 26; i++) ell(cx - wl * .8 + r() * wl * 1.6, surf + 40 + r() * 200, 9 + r() * 8, 7 + r() * 6, `rgba(40,58,18,${kl})`); }
          x.restore();
          const nf = thick ? 0 : Math.round(220 * eo(go)), r = rnd(11); for (let i = 0; i < nf; i++) { const px = cx - wl + 10 + r() * (wl * 2 - 20), rr = 4 + r() * 8 * (1 - go * .6); ell(px, surf - 3 - r() * 16 * go, rr, rr * .8, i % 3 ? FOAM : '#E2EBB8'); }
          x.save(); x.beginPath(); x.rect(0, 0, W, surf); x.clip(); whisk(cx + mx, surf - 250 - my, 3.4, { n: thick ? 48 : 100, col: s.col, dir: -1, hi: s.hi, hk: rise(u, .6), open: thick ? .7 : 1 }); x.restore();
          x.save(); x.beginPath(); x.rect(0, surf, W, H); x.clip(); x.globalAlpha *= .45; whisk(cx + mx, surf - 250 - my, 3.4, { n: thick ? 48 : 100, col: s.col, dir: -1, hi: s.hi, hk: rise(u, .6), open: thick ? .7 : 1 }); x.restore();
          x.strokeStyle = '#3A2E26'; x.lineWidth = 26; x.beginPath(); x.ellipse(cx, top, rx + 13, ry + 13, 0, 0, Math.PI); x.stroke(); fill(cx - 120, top + ry + 10, 240, 24, '#3A2E26'); line(cx - rx - 40, top, cx - rx, top, '#3A2E26', 10); line(cx + rx, top, cx + rx + 40, top, '#3A2E26', 10); });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'make') { const st = s.stage ?? 0, sc = s.sc || 5.4, cx = s.cx || 620, by = 900, km = rise(u, .1, .6), base = COL[s.col || 'white'];
      const tube = (pe, cuts, cutk) => { const g = x.createLinearGradient(cx - 9 * sc, 0, cx + 9 * sc, 0); const top = mixc(COL.green, base, pe); g.addColorStop(0, sh(top, .6)); g.addColorStop(.45, sh(top, 1.1)); g.addColorStop(1, sh(top, .55)); x.fillStyle = g; x.fillRect(cx - 9 * sc, by - 115 * sc, 18 * sc, 68 * sc);
        const g2 = x.createLinearGradient(cx - 9 * sc, 0, cx + 9 * sc, 0); g2.addColorStop(0, sh(COL.green, .55)); g2.addColorStop(.45, sh(COL.green, 1)); g2.addColorStop(1, sh(COL.green, .5)); x.fillStyle = g2; x.fillRect(cx - 9 * sc, by - 47 * sc, 18 * sc, 47 * sc);
        fill(cx - 9.8 * sc, by - 49 * sc, 19.6 * sc, 4 * sc, sh(COL.green, .6)); ell(cx, by - 115 * sc, 9 * sc, 2.4 * sc, '#D9CCA6'); ell(cx, by - 115 * sc, 7 * sc, 1.8 * sc, '#3A3026');
        for (let i = 0; i < cuts; i++) { const f = Math.cos((i + .5) / cuts * Math.PI * 2); if (Math.sin((i + .5) / cuts * Math.PI * 2) < 0) continue; const xx = cx + f * 9 * sc; line(xx, by - 115 * sc, xx, by - 115 * sc + 66 * sc * cutk, '#2A221C', 2.5); } };
      alpha(km, () => {
        if (st === 0) tube(s.peel ? eo(seg(u, .3, 1.6)) : 0, 0, 0);
        if (st === 1) { const kc = eo(seg(u, .3, 1.8)), n = s.n || 16; tube(1, n, kc); const tx = 1000, ty = 540, R = 170;
          ell(tx, ty, R, R, sh(base, .95)); ell(tx, ty, R * .78, R * .78, '#3A3026'); for (let i = 0; i < n; i++) { const th = i / n * Math.PI * 2, kk = clamp(kc * n - i); if (kk > 0) line(tx + Math.cos(th) * R * .74, ty + Math.sin(th) * R * .74, tx + Math.cos(th) * R * (.74 + .3 * kk), ty + Math.sin(th) * R * (.74 + .3 * kk), '#2A221C', 4); }
          txt('上から見る', tx, ty + R + 60, { s: 28, c: C.dim, al: 'center', a: km, id: 'tv' }); }
        if (st === 2) { const ko = eo(seg(u, .3, 1.6)), kf = s.flesh ? eo(seg(u, 1, 2.4)) : 0, n = 16; // segments bent outward; ring section: soft inner flesh removed
          fill(cx - 9 * sc, by - 47 * sc, 18 * sc, 47 * sc, sh(COL.green, .85)); fill(cx - 9.8 * sc, by - 49 * sc, 19.6 * sc, 4 * sc, sh(COL.green, .6));
          for (let i = 0; i < n; i++) { const th = (i + .5) / n * Math.PI * 2, f = Math.cos(th), z = Math.sin(th), ang = f * ko * .7; const L = 66 * sc, x0 = cx + f * 8 * sc, y0 = by - 49 * sc;
            x.strokeStyle = sh(base, .7 + .3 * z); x.lineWidth = 11 * sc * .55 * (1 - kf * .55); x.lineCap = 'butt'; x.beginPath(); x.moveTo(x0, y0); x.quadraticCurveTo(x0 + Math.sin(ang) * L * .3, y0 - L * .55, x0 + Math.sin(ang) * L, y0 - Math.cos(ang) * L); x.stroke(); }
          const tx = 1010, ty = 560, R = 165, wall = 58; ell(tx, ty, R, R, sh(COL.green, .6)); ell(tx, ty, R - 8, R - 8, sh(base, 1)); ell(tx, ty, R - wall, R - wall, mixc('#EFE6CF', '#1E1915', kf)); ell(tx, ty, R - 30 - (wall - 30) * (1 - kf), R - 30 - (wall - 30) * (1 - kf), mixc('#EFE6CF', '#1E1915', kf));
          if (s.flesh) { alpha(kf, () => { x.strokeStyle = GOLD; x.lineWidth = 4; x.beginPath(); x.arc(tx, ty, R + 12, 0, 7); x.stroke(); }); txt('断面', tx, ty + R + 60, { s: 28, c: C.dim, al: 'center', a: km, id: 'tv' }); } }
        if (st === 3) { const kc = eo(seg(u, .3, 2.2)), X0 = s.x0 || 300, X1 = s.x1 || 1180, Yt = 300, Yb = 860, n = s.n || 10, w = (X1 - X0) / n;
          fill(X0, Yt, X1 - X0, Yb - Yt, sh(base, .95)); fill(X0, Yb - 40, X1 - X0, 40, sh(COL.green, .7));
          let xx = X0; for (let i = 0; i < n; i++) { const wi = w * (i % 2 ? .7 : 1.3); const kk = clamp(kc * n - i); if (s.thick) fill(xx + 4, Yt + 4, wi - 8, Yb - Yt - 48, i % 2 ? `rgba(236,226,200,${.9 * kk})` : mixc(sh(base, .95), GOLD, .55 * kk)); if (i && kk > 0) line(xx, Yt, xx, Yt + (Yb - Yt - 40) * kk, '#2A221C', 3); xx += wi; } }
        if (st === 4) { const X0 = 260, X1 = 1500, Y = 600, ks = eo(seg(u, .4, 2.6)), bad = s.bad, th0 = 54, tipT = bad === 'thick' ? 40 : bad === 'thin' ? 3 : 8, mid = bad === 'thin' ? 9 : 26;
          const thk = q => { const after = lerp(th0, tipT, Math.pow(q, bad === 'thin' ? .45 : 1.1)) * (q < .08 ? 1 : 1); return q * (X1 - X0) < ks * (X1 - X0) ? after : th0; }, droop = bad === 'thin' ? 120 * ks : 0;
          x.beginPath(); for (let i = 0; i <= 60; i++) { const q = i / 60; x.lineTo(X0 + q * (X1 - X0), Y - thk(q) / 2 + droop * q * q); } for (let i = 60; i >= 0; i--) { const q = i / 60; x.lineTo(X0 + q * (X1 - X0), Y + thk(q) / 2 + droop * q * q); } x.closePath();
          const g = x.createLinearGradient(0, Y - 30, 0, Y + 30); g.addColorStop(0, sh(base, 1.1)); g.addColorStop(1, sh(base, .7)); x.fillStyle = g; x.fill(); fill(X0 - 60, Y - 34, 60, 68, sh(COL.green, .7));
          if (!bad && ks < 1) { const kx = X0 + ks * (X1 - X0); poly([[kx - 40, Y - thk(ks) / 2 - 4], [kx + 120, Y - thk(ks) / 2 - 4], [kx + 160, Y - thk(ks) / 2 - 70], [kx - 20, Y - thk(ks) / 2 - 70]], '#9DA3A8', '#5C6166', 2); fill(kx + 30, Y - thk(ks) / 2 - 150, 120, 80, '#5A4636');
            const r = rnd(FR % 40); for (let i = 0; i < 5; i++) { const px = kx - 40 - r() * 260, py = Y - 70 - r() * 120; x.strokeStyle = sh(base, 1.05); x.lineWidth = 3; x.beginPath(); x.arc(px, py, 8 + r() * 10, 0, 4.5); x.stroke(); } }
          if (bad === 'thick') { const kb = rise(u, 1.2); alpha(kb, () => { x.strokeStyle = 'rgba(200,190,170,.9)'; x.lineWidth = 6; x.beginPath(); x.ellipse(X1 + 10, Y + 160, 260, 60, 0, Math.PI * .1, Math.PI * .9); x.stroke(); for (let i = 0; i < 5; i++) line(X1 - 120 + i * 50, Y + 205, X1 - 100 + i * 50, Y + 222, '#C07040', 4); }); } }
        if (st === 5) { const X0 = 760, Yb = 860, L = 520, kc = eo(seg(u, .4, 2.2)), cool = s.cool ? eo(seg(u, .3, 1.4)) : 0, cv = s.cool ? 1 : kc;
          const pts = []; for (let i = 0; i <= 40; i++) { const q = i / 40; const bend = Math.max(0, q - .55) / .45; pts.push([X0 + 60 * Math.sin(q * 1.2) - 180 * bend * bend * cv, Yb - q * L + 60 * bend * bend * cv]); } pl(pts, mixc(sh(base, .95), '#A9C9E0', cool * .5), 24);
          if (!s.cool) { const r = rnd(FR % 30); for (let i = 0; i < 6; i++) { const px = X0 - 80 + r() * 260, py = Yb - L * .7 - (FR * 3 + i * 40) % 200; alpha(.5, () => { x.strokeStyle = 'rgba(235,235,235,.6)'; x.lineWidth = 4; x.beginPath(); x.moveTo(px, py); x.quadraticCurveTo(px + 20, py - 30, px, py - 60); x.stroke(); }); } } }
        if (st === 6 || st === 7) { const n = 40, cxx = s.cx || 720, cy = 580, R1 = 300, R0 = 110;
          if (st === 6) { const kt = eo(seg(u, .3, 2.4)); ell(cxx, cy, R0 - 6, R0 - 6, '#2E2722'); for (let i = 0; i < n; i++) { const th = (i + .5) / n * Math.PI * 2 - Math.PI / 2, inr = i % 2, r0 = inr ? 40 : R0, r1 = inr ? R0 - 14 : R1;
              line(cxx + Math.cos(th) * r0, cy + Math.sin(th) * r0, cxx + Math.cos(th) * r1, cy + Math.sin(th) * r1, inr ? sh(base, .8) : sh(base, 1), inr ? 8 : 18); }
            x.strokeStyle = GOLD; x.lineWidth = 6; x.beginPath(); for (let i = 0; i <= n * kt; i++) { const th = i / n * Math.PI * 2 - Math.PI / 2, r = R0 + (i % 2 ? 14 : -10); i ? x.lineTo(cxx + Math.cos(th) * r, cy + Math.sin(th) * r) : x.moveTo(cxx + Math.cos(th) * r, cy + Math.sin(th) * r); } x.stroke(); }
          else { const kc = eo(seg(u, .4, 1.8)), bw = 360, bh = 160, c = 46 * kc; poly([[cxx - bw / 2 + c, cy - bh / 2], [cxx + bw / 2 - c, cy - bh / 2], [cxx + bw / 2, cy - bh / 2 + c], [cxx + bw / 2, cy + bh / 2 - c], [cxx + bw / 2 - c, cy + bh / 2], [cxx - bw / 2 + c, cy + bh / 2], [cxx - bw / 2, cy + bh / 2 - c], [cxx - bw / 2, cy - bh / 2 + c]], sh(base, 1), '#3A3026', 3);
            alpha(kc, () => [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([a, b]) => ring(cxx + a * (bw / 2 - 10), cy + b * (bh / 2 - 10), 34, 1, GOLD, 4))); txt('外の穂の断面', cxx, cy + bh / 2 + 70, { s: 28, c: C.dim, al: 'center', a: km, id: 'tv' }); } } });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'fiber') { const cx = s.cx || 680, cy = 590, R = 300, Ri = 205, kf = rise(u, .1, .6), keep = s.keep ? eo(seg(u, .4, 1.8)) : 0, zin = s.zoom ? eo(seg(u, .3, 1.6)) : 0;
      alpha(kf, () => { x.save(); x.beginPath(); x.arc(cx, cy, R, 0, Math.PI * 2); x.moveTo(cx + Ri, cy); x.arc(cx, cy, Ri, 0, Math.PI * 2, true); x.clip('evenodd'); fill(cx - R, cy - R, R * 2, R * 2, '#DCCB9F');
        const r = rnd(3); for (let i = 0; i < 1100; i++) { const q = Math.pow(r(), .42), rr = Ri + q * (R - Ri - 6), th = r() * Math.PI * 2, sz = lerp(7, 3.2, q); ell(cx + Math.cos(th) * rr, cy + Math.sin(th) * rr, sz, sz * .8, '#7A5A2C'); }
        if (keep) { x.fillStyle = `rgba(20,17,15,${.85 * keep})`; x.beginPath(); x.arc(cx, cy, Ri + (R - Ri) * .5, 0, 7); x.fill(); } x.restore();
        x.strokeStyle = '#5F7A32'; x.lineWidth = 7; x.beginPath(); x.arc(cx, cy, R, 0, 7); x.stroke(); if (keep) alpha(keep, () => { x.strokeStyle = GOLD; x.lineWidth = 5; x.beginPath(); x.arc(cx, cy, R + 14, 0, 7); x.stroke(); });
        if (zin) { const zx = 1180, zy = 300, zw = 520, zh = 560; alpha(zin, () => { fill(zx, zy, zw, zh, '#DCCB9F'); const r2 = rnd(9); for (let i = 0; i < 260; i++) { const q = Math.pow(r2(), .45), py = zy + zh - q * zh, px = zx + 10 + r2() * (zw - 20), sz = lerp(18, 7, q); ell(px, py, sz, sz * .8, '#7A5A2C'); }
          fill(zx, zy, zw, 10, '#5F7A32'); box(zx, zy, zw, zh, C.hairline, 2); line(cx + R * .7, cy - R * .7, zx, zy, 'rgba(230,220,200,.35)', 2, [8, 8]); line(cx + R, cy, zx, zy + zh, 'rgba(230,220,200,.35)', 2, [8, 8]);
          txt('皮の側', zx + zw + 20, zy + 30, { s: 28, c: GOLD, a: zin, id: 'z1' }); txt('内側', zx + zw + 20, zy + zh - 10, { s: 28, c: C.dim, a: zin, id: 'z2' }); }); } });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'grow') { const kg = rise(u, .1, .6), gt = eo(seg(u, .3, 3)), tx = 520, ty = 560, R = 250, bx = 1340, gy = 880;
      alpha(kg, () => { const nr = Math.max(1, Math.round(gt * 9)); ell(tx, ty, R * nr / 9 + 14, R * nr / 9 + 14, '#4A3424'); ell(tx, ty, R * nr / 9, R * nr / 9, '#C8A276'); for (let i = 1; i <= nr; i++) { x.strokeStyle = 'rgba(110,76,44,.8)'; x.lineWidth = 3; x.beginPath(); x.arc(tx, ty, R * i / 9, 0, 7); x.stroke(); }
        fill(bx - 300, gy, 600, 16, '#5B4632'); const hh = 540 * gt, bw = 70; const g = x.createLinearGradient(bx - bw / 2, 0, bx + bw / 2, 0); g.addColorStop(0, '#4E6A2C'); g.addColorStop(.45, '#8FAE58'); g.addColorStop(1, '#45602A'); x.fillStyle = g; x.fillRect(bx - bw / 2, gy - hh, bw, hh);
        for (let yy = gy - 90; yy > gy - hh; yy -= 90) fill(bx - bw / 2 - 4, yy, bw + 8, 7, '#3E5622'); poly([[bx - bw / 2, gy - hh], [bx, gy - hh - 60], [bx + bw / 2, gy - hh]], '#7E9A4E'); });
      txt(s.l1 || '木：年ごとに太る', tx, 900, { s: 34, w: 700, f: F.serif, al: 'center', a: rise(u, .3), id: 'g1' }); txt(s.l2 || '竹：太さは生えたときのまま', bx, 930, { s: 34, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .6), id: 'g2' });
      txt(`${Math.max(1, Math.round(gt * 9))}年`, tx, ty + 14, { s: 40, f: F.mono, c: '#3A2A1C', al: 'center', a: kg, id: 'gy' }); txt(`${Math.max(1, Math.round(gt * 3))}か月`, bx + 70, gy - 540 * gt - 10, { s: 32, f: F.mono, c: C.text, a: kg, id: 'gm' });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'bend') { const kb = rise(u, .1, .6), k = eo(seg(u, .4, 2.2)) * (s.amt || 1), by = 880, L = 520;
      const strip = (x0, w, kappa, col, crack) => { const N = 30, pts = []; let px = x0, py = by, a = -Math.PI / 2; for (let i = 0; i <= N; i++) { pts.push([px, py, a]); a += kappa * L / N; px += Math.cos(a) * L / N; py += Math.sin(a) * L / N; }
        x.beginPath(); pts.forEach((p, i) => { const nx = -Math.sin(p[2]) * w / 2, ny = Math.cos(p[2]) * w / 2; i ? x.lineTo(p[0] + nx, p[1] + ny) : x.moveTo(p[0] + nx, p[1] + ny); }); for (let i = N; i >= 0; i--) { const p = pts[i], nx = -Math.sin(p[2]) * w / 2, ny = Math.cos(p[2]) * w / 2; x.lineTo(p[0] - nx, p[1] - ny); } x.closePath(); x.fillStyle = col; x.fill();
        if (crack) { const p = pts[6]; const nx = -Math.sin(p[2]) * w / 2, ny = Math.cos(p[2]) * w / 2; x.strokeStyle = '#E04A2A'; x.lineWidth = 5; x.beginPath(); x.moveTo(p[0] - nx, p[1] - ny); x.lineTo(p[0] - nx * .2 + 14, p[1] - ny * .2 + 10); x.lineTo(p[0] + nx * .3 - 6, p[1] + ny * .3); x.stroke(); } };
      alpha(kb, () => { fill(200, by, 1520, 18, '#5B4632'); strip(520, 110, k * .0021, mixc(COL.white, '#E7A07A', k * .6), k > .8);
        for (let i = 0; i < 10; i++) strip(1180 + i * 22, 11, k * .0021, sh(COL.white, .8 + .2 * (i % 2)), false); });
      txt(s.l1 || '太い1本', 560, 330, { s: 36, w: 700, f: F.serif, al: 'center', a: rise(u, .3), id: 'b1' }); txt(s.l2 || '細く分かれた穂', 1300, 330, { s: 36, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, .5), id: 'b2' });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'node') { const cx = s.cx || 720, sc = 5.4, by = 900, kn = rise(u, .1, .6), kc = eo(seg(u, .4, 2)), base = COL[s.col || 'white'];
      alpha(kn, () => { const g = x.createLinearGradient(cx - 9 * sc, 0, cx + 9 * sc, 0); g.addColorStop(0, sh(base, .6)); g.addColorStop(.45, sh(base, 1.08)); g.addColorStop(1, sh(base, .55)); x.fillStyle = g; x.fillRect(cx - 9 * sc, by - 115 * sc, 18 * sc, 115 * sc);
        fill(cx - 9.8 * sc, by - 49 * sc, 19.6 * sc, 4 * sc, sh(base, .7)); ell(cx, by - 115 * sc, 9 * sc, 2.4 * sc, '#D9CCA6'); ell(cx, by - 115 * sc, 7 * sc, 1.8 * sc, '#3A3026');
        const ytop = by - 115 * sc, ynode = by - 49 * sc, yc = lerp(ytop, ynode, kc); x.strokeStyle = '#2A221C'; x.lineWidth = 4; x.beginPath(); x.moveTo(cx - 10, ytop); const r = rnd(4); for (let yy = ytop; yy < yc; yy += 18) x.lineTo(cx - 10 + (r() - .5) * 10, yy); x.stroke();
        if (kc > .98) { const kk = rise(u, 2.1); alpha(kk, () => { x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(cx - 14 * sc, ynode - 6 * sc, 28 * sc, 14 * sc); }); } });
      (s.labels || []).forEach(lab); return; }
    if (s.mode === 'dry') { const kd = rise(u, .05, .6), bl = s.bleach ? eo(seg(u, .2, 3.2)) : (s.white ?? .3), fr = s.frost ? 1 - eo(seg(u, .8, 3)) : 0, sun = s.sun ? eo(seg(u, .2, 3)) : .6, HZ = 560;
      alpha(kd, () => { const sky = x.createLinearGradient(0, 0, 0, HZ); sky.addColorStop(0, mixc('#2E3A4A', '#8FB3D0', sun)); sky.addColorStop(1, mixc('#6E6058', '#E8D8B8', sun)); x.fillStyle = sky; x.fillRect(0, 0, W, HZ);
        ell(1500, lerp(HZ + 40, 300, sun), 60, 60, `rgba(255,236,190,${.85 * sun})`); for (let i = 0; i < 4; i++) poly([[i * 560 - 200, HZ], [i * 560 + 120, HZ - 90 - i * 20], [i * 560 + 520, HZ]], mixc('#3C4A3A', '#6A7A62', sun));
        const gg = x.createLinearGradient(0, HZ, 0, 1080); gg.addColorStop(0, '#7A6446'); gg.addColorStop(1, '#4E3C28'); x.fillStyle = gg; x.fillRect(0, HZ, W, 1080 - HZ);
        const r = rnd(5); for (let i = 0; i < 160; i++) { const px = r() * W, py = HZ + 20 + r() * 500; line(px, py, px + 2, py - 10 - r() * 8, 'rgba(200,170,110,.5)', 2); }
        const stacks = s.stacks || [[420, 820, 1.25], [980, 760, 1], [1460, 800, 1.15], [180, 700, .7], [1760, 690, .75]];
        stacks.sort((a, b) => a[1] - b[1]).forEach(([sx, sy, sz], j) => { const hh = 330 * sz, ww = 170 * sz, rr = rnd(j * 7 + 2); for (let i = 0; i < 26; i++) { const f = (i / 25 - .5) * 2, wob = (rr() - .5) * 14;
            const col = mixc(mixc(COL.green, '#E9E2CC', clamp(bl + (rr() - .5) * .25)), '#F4F8FB', fr * .6); line(sx + f * ww + wob, sy, sx - f * 26 * sz, sy - hh, sh(col, .75 + .35 * Math.abs(f)), 7 * sz); }
          line(sx - 30 * sz, sy - hh * .82, sx + 30 * sz, sy - hh * .82, '#3A2E22', 4); });
        if (fr > 0) { const r2 = rnd(9); for (let i = 0; i < 260; i++) ell(r2() * W, HZ + r2() * 520, 2.5, 2.5, `rgba(240,248,255,${.7 * fr})`); }
        if (s.drops) { const r3 = rnd(13); for (let i = 0; i < 18; i++) { const px = 300 + r3() * 1300, py = 500 + ((r3() * 300 + FR * 6) % 320); ell(px, py, 4, 7, 'rgba(200,225,240,.8)'); } } });
      (s.labels || []).forEach(lab); return; }
  },
