  hiwada(u, s, d) { // this film: schematics of cypress-bark roofs and bark harvesting (no figures). modes
    // 'roof' (a hiwada roof in section: strips 75 cm long laid 1.2 cm apart, bamboo nails, the thick cut eave, rain; asuka = thinner, held by poles),
    // 'trunk' (a hinoki trunk from the side: strip = peeled height, red = how fresh the red trunk is, band = the peeled bark curling away, rope = footholds of rope and stick,
    //          spat = the wooden spatula at the edge, girdle = a ring eaten by animals, dead, h10 = height marker), 'layers' (outer bark / the thin living layer / wood, magnified:
    //          spat = the spatula sliding between bark and the thin layer, bad = the thin layer torn off too, regrow = new bark grown from the thin layer, cells),
    // 'ring' (the trunk in cross-section), 'season' (a 12-month wheel: sap and the harvest season), 'cycle' (one tree stripped every 10 years: 荒皮 then 黒皮),
    // 'pairs' (80 trees in 40 pairs, one of each pair stripped), 'graph' (trunk girth after stripping vs untouched), 'tally' (1 tsubo = 150 kg = 60+ trees),
    // 'tools' (spatula, rope, stick), 'roofline' (a shrine roof's soft curve vs a tiled roof), 'sod' (a Nordic roof: birch bark under turf)
    backdrop(s.bg, u, d); const k0 = rise(u, .05); if (s.kicker) kicker(s.kicker, 200, 200, k0, C.gold, 'k');
    const lab = (l, i) => { const ka = rise(u, l.t ?? (.5 + i * .35)); txt(l.text, l.x, l.y, { s: l.s || 40, w: 700, f: F.serif, c: l.hi ? C.gold : C.text, al: l.al || 'left', a: ka, shadow: 10, id: 'lb' + i }); if (l.sub) txt(l.sub, l.x, l.y + 46, { s: 27, c: C.dim, al: l.al || 'left', a: ka, shadow: 8, id: 'ls' + i }); };
    const GOLD = C.gold, BARK = '#7C4E36', BARK2 = '#5E3A28', RED = '#C8623E', WOOD = '#E6D0A2', LAYER = '#E9D46A', SKY = '#7FA8C9', ROPE = '#CDB27A', STICK = '#8A6A48', LEAF = '#5E7F45';
    const hx = c => c[0] === '#' ? c : '#' + c.match(/\d+/g).slice(0, 3).map(v => (+v).toString(16).padStart(2, '0')).join('');
    const sh = (c, f) => { const m = hx(c).match(/\w\w/g).map(h => parseInt(h, 16)); return `rgb(${m.map(v => Math.round(clamp(v * f, 0, 255))).join(',')})`; };
    const mixc = (a, b, k) => { const A1 = hx(a).match(/\w\w/g).map(h => parseInt(h, 16)), B1 = hx(b).match(/\w\w/g).map(h => parseInt(h, 16)); return '#' + A1.map((v, i) => Math.round(lerp(v, B1[i], clamp(k))).toString(16).padStart(2, '0')).join(''); };
    const poly = (pts, col, st, lw = 2) => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); if (col) { x.fillStyle = col; x.fill(); } if (st) { x.strokeStyle = st; x.lineWidth = lw; x.stroke(); } };
    const pl = (pts, col, w) => { x.strokeStyle = col; x.lineWidth = w; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.stroke(); };
    const ell = (cx, cy, rx, ry, col) => { x.fillStyle = col; x.beginPath(); x.ellipse(cx, cy, Math.max(.1, rx), Math.max(.1, ry), 0, 0, Math.PI * 2); x.fill(); };
    const arrow = (a, b, c, e, col, w = 4) => { line(a, b, c, e, col, w); const an = Math.atan2(e - b, c - a); poly([[c, e], [c - 18 * Math.cos(an - .45), e - 18 * Math.sin(an - .45)], [c - 18 * Math.cos(an + .45), e - 18 * Math.sin(an + .45)]], col); };
    const dim = (x1, y1, x2, y2, label, a, id, side = 1) => { alpha(a, () => { line(x1, y1, x2, y2, GOLD, 3); const an = Math.atan2(y2 - y1, x2 - x1) + Math.PI / 2, ox = Math.cos(an) * 14, oy = Math.sin(an) * 14;
        line(x1 - ox, y1 - oy, x1 + ox, y1 + oy, GOLD, 3); line(x2 - ox, y2 - oy, x2 + ox, y2 + oy, GOLD, 3); });
      txt(label, (x1 + x2) / 2 + Math.cos(an0(x1, y1, x2, y2)) * 46 * side, (y1 + y2) / 2 + Math.sin(an0(x1, y1, x2, y2)) * 46 * side + 12, { s: 32, w: 700, f: F.serif, c: GOLD, al: 'center', a, shadow: 8, id }); };
    const an0 = (x1, y1, x2, y2) => Math.atan2(y2 - y1, x2 - x1) - Math.PI / 2;
    // a small tree seen from the side (for counts): trunk + cone crown; red = stripped
    const tree = (cx, by, h, o = {}) => { const tw = h * .16, cr = o.dead ? '#8C8478' : LEAF;
      poly([[cx - tw / 2, by], [cx + tw / 2, by], [cx + tw * .35, by - h * .45], [cx - tw * .35, by - h * .45]], o.red ? mixc(BARK, RED, o.red) : BARK);
      poly([[cx, by - h], [cx + h * .26, by - h * .32], [cx - h * .26, by - h * .32]], cr); };
    // bark texture: fibrous vertical strands inside a clip path
    const strands = (X0, X1, Y0, Y1, base, seed = 3, dens = 1) => { const r = rnd(seed), n = Math.round((X1 - X0) / 7 * dens);
      const g = x.createLinearGradient(X0, 0, X1, 0); g.addColorStop(0, sh(base, .62)); g.addColorStop(.38, sh(base, 1.1)); g.addColorStop(1, sh(base, .55)); x.fillStyle = g; x.fillRect(X0, Y0, X1 - X0, Y1 - Y0);
      for (let i = 0; i < n; i++) { const px = X0 + r() * (X1 - X0), f = .7 + r() * .55, ph = r() * 6; const pts = []; for (let yy = Y0; yy <= Y1 + 20; yy += 24) pts.push([px + Math.sin(yy * .021 + ph) * 3.5, yy]);
        pl(pts, sh(base, f), 1.6 + r() * 2.2); } };

    if (s.mode === 'roof') { // the roof in section, rotated so the slope runs up to the right
      const ex = s.ex ?? 250, ey = s.ey ?? 860, ang = s.ang ?? -.36, len = s.len ?? 360, step = s.step ?? 26, t = s.t ?? 7, span = s.span ?? 1160;
      const n = Math.floor(span / step), build = s.build ? eo(seg(u, .1, 2.6)) : 1, asuka = !!s.asuka, kk = rise(u, .05, .6), hiK = rise(u, .45, .5);
      const ST = asuka ? step * 2.2 : step, N = asuka ? Math.floor(span / ST) : n, L1 = asuka ? len * .55 : len;
      alpha(kk, () => { x.save(); x.translate(ex, ey); x.rotate(ang);
        // roof boards and rafters
        fill(-80, 0, span + 220, 26, '#6E6258'); for (let i = 0; i < 8; i++) fill(-40 + i * 180, 26, 40, 60, '#4F463F');
        const H = (j, p) => (j - Math.max(0, Math.ceil((p - L1) / ST))) * t;   // height of strip j's underside at position p
        const shown = Math.floor(N * build);
        for (let j = 0; j < shown; j++) { const p0 = j * ST, p1 = Math.min(p0 + L1, span + 40), top = [], bot = [];
          for (let p = p0; p <= p1; p += ST / 2) { const h = H(j, p); top.push([p, -h - t]); bot.push([p, -h]); }
          const col = j % 3 === 0 ? '#8A5A3E' : j % 3 === 1 ? '#7A4C34' : '#946446'; poly(top.concat(bot.reverse()), col, 'rgba(40,24,16,.55)', .8); }
        // the thick eave block, cut clean (its cut face looks like the edge of a thick book)
        if (!asuka) { const T = Math.round(L1 / ST) * t, eT = T * 1.35, e0 = -70;
          poly([[e0, 0], [L1 * .9, 0], [L1 * .9, -T], [e0, -eT]], '#8E5E40', 'rgba(40,24,16,.6)', 1);
          for (let i = 1; i < 30; i++) { const yy = -eT * i / 30; line(e0, yy, e0 + 36, yy * (T / eT), 'rgba(40,24,16,.55)', 1); }
          if (s.hi === 'eave') alpha(hiK, () => { x.strokeStyle = GOLD; x.lineWidth = 5; x.strokeRect(e0 - 16, -eT - 14, 60, eT + 28); }); }
        // bamboo nails: short pegs through the upper end of every few strips
        if (!asuka) for (let j = 2; j < shown; j += 3) { const p = j * ST + L1 * .82, h = H(j, p); if (p > span) continue;
          line(p, -h - t * .5, p, -h + 3 * t, s.hi === 'nails' ? mixc('#D8C48A', GOLD, hiK) : '#D8C48A', s.hi === 'nails' ? 5 : 3); }
        // Asuka: thin rods laid across, holding the bark down
        if (asuka) for (let i = 0; i < 7; i++) { const p = 80 + i * 170, h = Math.round(L1 / ST) * t; ell(p, -h - 14, 13, 13, '#6B5238'); line(p, -h - 1, p, 0, 'rgba(60,40,24,.6)', 2, [4, 6]); }
        // rain: drops run down the surface and fall off the eave
        if (s.rain) { const r = rnd(5), Ttop = Math.round(L1 / ST) * t + t; for (let i = 0; i < 26; i++) { const ph = (FR * 3.2 + r() * span * 1.2) % (span * 1.25), p = span - ph, f = p < -70;
            const yy = f ? -Ttop + (-70 - p) * 1.2 : -Ttop - 5, xx = f ? -70 - (-70 - p) * .15 : p; ell(xx, yy, 6, 4, 'rgba(150,196,230,.85)'); }
          for (let i = 0; i < 40; i++) { const xx = -200 + ((i * 97 + FR * 9) % 1700), yy = -700 + ((i * 53 + FR * 22) % 640); line(xx, yy, xx - 6, yy + 26, 'rgba(160,200,230,.45)', 2); } }
        // dimension marks (in the rotated frame)
        if (s.dim === 'step') { const j = Math.floor(N * .55), p = j * ST, h = H(j + 1, p + ST);
          alpha(hiK, () => { line(p, -h - 40, p, -h - 4, GOLD, 3); line(p + ST, -h - 40, p + ST, -h - 4, GOLD, 3); line(p - 30, -h - 34, p + ST + 30, -h - 34, GOLD, 2); }); }
        if (s.dim === 'len') { const j = Math.floor(N * .4), p = j * ST; alpha(hiK, () => { const h = H(j, p) + t + 26; line(p, -h, p + L1, -h - (H(j, p + L1) - H(j, p)), GOLD, 4); }); }
        if (s.dim === 'thick') { const p = span * .62, T = Math.round(L1 / ST) * t + t; alpha(hiK, () => { line(p, 0, p, -T, GOLD, 4); line(p - 16, 0, p + 16, 0, GOLD, 3); line(p - 16, -T, p + 16, -T, GOLD, 3); }); }
        x.restore(); });
      const lbl = { step: '約1.2cm', len: '長さ約75cm', thick: '約10cm' }[s.dim];
      if (lbl) { const P = s.dim === 'step' ? Math.floor(N * .55) * ST : s.dim === 'len' ? Math.floor(N * .4) * ST + L1 / 2 : span * .62, hh = s.dim === 'thick' ? 60 : 120;
        const X = ex + Math.cos(ang) * P + Math.sin(ang) * hh, Y = ey + Math.sin(ang) * P - Math.cos(ang) * hh; txt(lbl, X, Y - 20, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'center', a: hiK, shadow: 10, id: 'dm' }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'trunk') { const cx = s.cx ?? 700, top = s.top ?? 40, bot = s.bot ?? 900, w = s.w ?? 300, kk = rise(u, .05, .6);
      const strip = s.anim ? eo(seg(u, .2, 2.4)) * (s.strip ?? 1) : (s.strip ?? 0), yP = bot - (bot - top) * strip, red = s.red ?? 1, tw = w * .9;
      const L = y => cx - lerp(tw, w, (y - top) / (bot - top)) / 2, R = y => cx + lerp(tw, w, (y - top) / (bot - top)) / 2;
      const outline = (y0, y1) => [[L(y0), y0], [R(y0), y0], [R(y1), y1], [L(y1), y1]];
      alpha(kk, () => {
        fill(0, bot, W, 6, 'rgba(60,48,36,.9)'); const g0 = x.createLinearGradient(0, bot, 0, H); g0.addColorStop(0, 'rgba(70,56,40,.75)'); g0.addColorStop(1, 'rgba(70,56,40,0)'); x.fillStyle = g0; x.fillRect(0, bot, W, H - bot);
        const barkCol = s.dead ? '#8B8277' : BARK;
        x.save(); poly(outline(top, bot)); x.clip(); strands(cx - w / 2 - 10, cx + w / 2 + 10, top, bot, barkCol, 7); x.restore();
        if (strip > 0) { // the red trunk under the bark
          const rc = mixc('#9A6A50', RED, red); x.save(); poly(outline(yP, bot)); x.clip(); const g = x.createLinearGradient(cx - w / 2, 0, cx + w / 2, 0);
          g.addColorStop(0, sh(rc, .55)); g.addColorStop(.3, sh(rc, 1.12)); g.addColorStop(.45, sh(rc, 1.25)); g.addColorStop(1, sh(rc, .5)); x.fillStyle = g; x.fillRect(cx - w, yP, w * 2, bot - yP);
          const r = rnd(9); for (let i = 0; i < 30; i++) { const px = cx - w / 2 + r() * w; line(px, yP, px + (r() - .5) * 6, bot, `rgba(255,220,190,${.05 + r() * .08})`, 2 + r() * 3); }
          if (s.newbark) { x.globalAlpha = clamp(s.newbark); strands(cx - w / 2 - 10, cx + w / 2 + 10, yP, bot, '#8A5A40', 11, .7); }
          x.restore();
          const r2 = rnd(4); const edge = []; for (let i = 0; i <= 12; i++) { const yy = yP + (r2() - .5) * 14; edge.push([lerp(L(yP), R(yP), i / 12), yy]); } pl(edge, '#3E2618', 4);
          if (s.band && strip < 1) { const kb = rise(u, .4); alpha(kb, () => { const bx = cx + w * .05, by0 = yP, curl = 1 + .06 * Math.sin(FR * .05);
            const pts = [[bx - 70, by0], [bx + 70, by0], [bx + 160 * curl, by0 + 140], [bx + 230 * curl, by0 + 330], [bx + 150 * curl, by0 + 330], [bx + 70 * curl, by0 + 150]];
            poly(pts, '#9A6648', '#3E2618', 2); poly([[bx + 160 * curl, by0 + 140], [bx + 230 * curl, by0 + 330], [bx + 190 * curl, by0 + 330]], '#C79A70'); }); } }
        if (s.girdle) { const gy = s.gy ?? (top + bot) / 2, gh = 90, r = rnd(13); x.save(); poly(outline(gy - gh / 2, gy + gh / 2)); x.clip();
          fill(cx - w, gy - gh / 2, w * 2, gh, '#D9CBB0'); for (let i = 0; i < 18; i++) { const px = cx - w / 2 + r() * w; line(px, gy - gh / 2, px + 4, gy + gh / 2, 'rgba(120,100,80,.35)', 2); } x.restore();
          const e1 = [], e2 = []; for (let i = 0; i <= 14; i++) { e1.push([lerp(L(gy), R(gy), i / 14), gy - gh / 2 + (r() - .5) * 22]); e2.push([lerp(L(gy), R(gy), i / 14), gy + gh / 2 + (r() - .5) * 22]); } pl(e1, '#3E2618', 4); pl(e2, '#3E2618', 4);
          if (s.hi === 'girdle') ring(cx, gy, w * .75, rise(u, .5), GOLD, 4); }
        if (s.rope) { const nR = s.rope, kr = s.climb ? seg(u, .2, 2.6) : 1; for (let i = 0; i < nR; i++) { const yy = bot - 120 - i * ((bot - top - 220) / Math.max(1, nR - 1)), vis = clamp(kr * nR - i);
            if (vis <= 0) continue; alpha(vis, () => { const l = L(yy), r = R(yy), side = i % 2 ? 1 : -1;
              x.strokeStyle = ROPE; x.lineWidth = 7; x.beginPath(); x.ellipse(cx, yy, (r - l) / 2 + 6, 16, 0, 0, Math.PI); x.stroke();
              x.strokeStyle = 'rgba(80,60,30,.6)'; x.lineWidth = 2; x.setLineDash([5, 7]); x.beginPath(); x.ellipse(cx, yy, (r - l) / 2 + 6, 16, 0, 0, Math.PI); x.stroke(); x.setLineDash([]);
              const sx = side > 0 ? r + 4 : l - 4; line(sx, yy + 10, sx + side * 120, yy + 2, STICK, 14); line(sx + side * 4, yy + 4, sx + side * 116, yy - 3, '#A9875F', 4);
              line(sx, yy + 12, sx + side * 30, yy + 8, ROPE, 8); }); } }
        if (s.spat) { const kp = rise(u, .35), sx = R(yP) - 20, sy = yP + 6; alpha(kp, () => { x.save(); x.translate(sx, sy); x.rotate(-.5); poly([[0, -8], [210, -18], [230, 0], [210, 18], [0, 8]], '#D9B98A', s.hi === 'spat' ? GOLD : '#5A4028', s.hi === 'spat' ? 4 : 2); x.restore(); }); }
        if (s.h10) { const kh = rise(u, .4), hx0 = R(bot) + 120; alpha(kh, () => { line(hx0, bot, hx0, top + 30, C.dim, 2); for (let i = 0; i <= 10; i++) line(hx0 - (i % 5 ? 10 : 20), bot - i * (bot - top - 30) / 10, hx0, bot - i * (bot - top - 30) / 10, C.dim, 2); });
          txt(s.h10 === 1 ? '約10m' : s.h10, hx0 + 20, top + 60, { s: 34, w: 700, f: F.mono, c: GOLD, a: kh, id: 'h10' }); }
      });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'layers') { const X0 = s.x0 ?? 160, X1 = s.x1 ?? 1120, bY = 370, lY = 520, wY = 540, Y1 = 880, kk = rise(u, .05, .6), sp = s.spat ? eo(seg(u, .3, 2.6)) : 0;
      const gone = s.bare ? 1 : 0, bad = !!s.bad, rg = s.regrow ? eo(seg(u, .3, 2.8)) * (s.regrow) : 0, hiK = rise(u, .5, .5);
      alpha(kk, () => {
        // wood
        const g = x.createLinearGradient(0, wY, 0, Y1); g.addColorStop(0, WOOD); g.addColorStop(1, sh(WOOD, .8)); x.fillStyle = g; x.fillRect(X0, wY, X1 - X0, Y1 - wY);
        for (let i = 0; i < 9; i++) line(X0, wY + 30 + i * 38, X1, wY + 30 + i * 38 + Math.sin(i) * 6, 'rgba(150,110,60,.35)', 2);
        if (bad && sp > .02) { const r = rnd(21); x.save(); x.beginPath(); x.rect(X0, wY - 4, (X1 - X0) * sp, 40); x.clip(); fill(X0, wY - 4, X1 - X0, 40, '#B98E62'); for (let i = 0; i < 40; i++) ell(X0 + r() * (X1 - X0), wY + r() * 34, 3 + r() * 6, 2 + r() * 3, 'rgba(90,50,30,.55)'); x.restore(); }
        // the thin living layer (gold), unless torn off
        const lift = p => clamp((sp * (X1 - X0) - (p - X0)) / 260) * 90 * (gone ? 0 : 1);
        const layerOff = bad ? sp : 0;
        if (!gone || true) { const L0 = X0 + (X1 - X0) * layerOff; if (L0 < X1) { const pts = [[L0, lY], [X1, lY], [X1, wY], [L0, wY]]; poly(pts, mixc(LAYER, GOLD, s.hi === 'layer' ? hiK : 0));
            if (s.cells) { const r = rnd(31); for (let i = 0; i < 70; i++) { const px = L0 + r() * (X1 - L0), pu = (Math.sin(FR * .08 + i) + 1) / 2; ell(px, lY + 10, 5 + pu * 2, 4 + pu * 2, `rgba(255,250,200,${.4 + pu * .4})`); } } } }
        // the outer bark: lifts from the left as the spatula slides in (or is gone; or regrows from the thin layer)
        const r = rnd(2); const barkTop = p => bY + Math.sin(p * .05) * 6 + (r() - .5) * 10;
        if (!gone) { const segs = 40, pts = [], btm = []; for (let i = 0; i <= segs; i++) { const p = X0 + (X1 - X0) * i / segs, lf = bad ? lift(p) * 1.0 : lift(p); pts.push([p, barkTop(p) - lf]); btm.push([p, lY - lf]); }
          x.save(); poly(pts.concat(btm.slice().reverse())); x.clip(); strands(X0 - 20, X1 + 20, bY - 120, lY, '#7C4E36', 17, 1.2); x.restore();
          if (bad) { const L0 = X0, L1 = X0 + (X1 - X0) * sp; if (sp > .02) { const pts2 = [], b2 = []; for (let i = 0; i <= 20; i++) { const p = lerp(L0, L1, i / 20); pts2.push([p, lY - lift(p)]); b2.push([p, wY - lift(p)]); } poly(pts2.concat(b2.reverse()), mixc(LAYER, '#C0A050', .4)); } } }
        if (gone && rg > 0) { const hh = (lY - bY) * rg; x.save(); x.beginPath(); x.rect(X0, lY - hh, X1 - X0, hh); x.clip(); strands(X0 - 20, X1 + 20, lY - hh - 20, lY, '#8A5A40', 23, 1); x.restore();
          for (let i = 0; i < 6; i++) arrow(X0 + 120 + i * 160, lY - 4, X0 + 120 + i * 160, lY - Math.max(12, hh - 10), 'rgba(255,240,180,.8)', 3); }
        // the spatula
        if (s.spat) { const tip = X0 + (X1 - X0) * sp; x.save(); x.translate(tip, bad ? wY : lY); x.rotate(-.08); poly([[0, -7], [-520, -26], [-560, -8], [-560, 8], [-520, 12], [0, 3]], '#D9B98A', s.hi === 'spat' ? GOLD : '#5A4028', 3); x.restore(); }
        // brackets naming the three bands
        if (s.names !== false) { const kn = rise(u, .35); const nm = [['外の皮', bY + 70, gone ? 0 : 1], ['薄い層', lY + 10, 1], ['幹（材）', wY + 160, 1]];
          nm.forEach(([t, yy, on], i) => { if (!on) return; txt(t, X1 + 40, yy + 12, { s: 34, w: 700, f: F.serif, c: i === 1 && s.hi === 'layer' ? GOLD : C.text, a: kn, shadow: 8, id: 'nm' + i }); line(X1 + 6, yy, X1 + 30, yy, C.dim, 2); }); }
      });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'ring') { const cx = s.cx ?? 700, cy = s.cy ?? 560, R = s.R ?? 330, kk = rise(u, .05, .6), hiK = rise(u, .5, .5);
      alpha(kk, () => { ell(cx, cy, R, R, '#6E4430'); const r = rnd(41); for (let i = 0; i < 160; i++) { const a = r() * Math.PI * 2, rr = R - 4 - r() * 30; ell(cx + Math.cos(a) * rr, cy + Math.sin(a) * rr, 3 + r() * 4, 3 + r() * 4, sh('#7C4E36', .7 + r() * .6)); }
        ell(cx, cy, R - 40, R - 40, mixc(LAYER, GOLD, s.hi === 'layer' ? hiK : 0)); ell(cx, cy, R - 50, R - 50, WOOD);
        for (let i = 1; i < 14; i++) { x.strokeStyle = 'rgba(160,120,70,.45)'; x.lineWidth = 2; x.beginPath(); x.arc(cx, cy, (R - 50) * i / 14, 0, Math.PI * 2); x.stroke(); }
        ell(cx, cy, R * .45, R * .45, 'rgba(200,120,80,.22)');
        if (s.hi === 'layer') ring(cx, cy, R - 45, hiK, GOLD, 6); });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'season') { const cx = s.cx ?? 660, cy = s.cy ?? 560, R = 290, kk = rise(u, .05, .6), ka = rise(u, .4, .8);
      const SAP = [.15, .2, .55, .9, 1, .95, .75, .5, .3, .2, .15, .12], A = m => -Math.PI / 2 + (m - 1) / 12 * Math.PI * 2;
      alpha(kk, () => { ell(cx, cy, R + 4, R + 4, 'rgba(30,26,22,.55)');
        for (let m = 1; m <= 12; m++) { const a0 = A(m), a1 = A(m + 1), sp = SAP[m - 1] * (s.hi === 'sap' ? ka : 1); x.beginPath(); x.moveTo(cx, cy); x.arc(cx, cy, 60 + (R - 70) * sp, a0 + .03, a1 - .03); x.closePath(); x.fillStyle = `rgba(110,170,215,${.35 + .5 * sp})`; x.fill();
          const am = (a0 + a1) / 2; txt(m + '月', cx + Math.cos(am) * (R + 44), cy + Math.sin(am) * (R + 44) + 12, { s: 28, w: 700, f: F.mono, c: C.text, al: 'center', a: kk, id: 'm' + m }); }
        if (s.hi !== 'sap') { const a0 = A(8.6), a1 = A(15.2), cur = lerp(a0, a1, ka); x.strokeStyle = GOLD; x.lineWidth = 18; x.lineCap = 'round'; x.beginPath(); x.arc(cx, cy, R + 4, a0, cur); x.stroke(); } });
      alpha(ka, () => ell(cx, cy, 118, 118, 'rgba(24,20,16,.88)')); txt(s.hi === 'sap' ? '水を吸い上げる' : '皮をはぐ季節', cx, cy + 14, { s: 30, w: 700, f: F.serif, c: s.hi === 'sap' ? '#BFE0F5' : GOLD, al: 'center', a: ka, shadow: 10, id: 'sc' });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'cycle') { const AX = 220, AW = 1480, AY = 760, n = s.n ?? 6, kk = rise(u, .05, .5);
      alpha(kk, () => { line(AX, AY, AX + AW, AY, C.dim, 3); });
      for (let i = 0; i < n; i++) { const X = AX + 60 + i * (AW - 120) / (n - 1), ki = rise(u, .2 + i * (s.dt ?? .3)), first = i === 0, use = first ? .4 : .96, hh = 360;
        alpha(ki, () => { line(X, AY - 10, X, AY + 10, C.dim, 3); box(X - 70, AY - hh - 20, 140, hh, 'rgba(230,220,200,.6)', 2);
          fill(X - 66, AY - 22 - hh * use + 2, 132, hh * use - 4, first ? '#9C7A5E' : '#6B4330'); if (first) { const r = rnd(7); for (let j = 0; j < 10; j++) line(X - 60 + r() * 120, AY - 30 - r() * hh * .35, X - 60 + r() * 120, AY - 30 - r() * hh * .35, 'rgba(240,220,190,.6)', 2); } });
        txt(first ? '1回目' : `${i * 10}年後`, X, AY + 52, { s: 28, w: 700, f: F.mono, c: C.text, al: 'center', a: ki, id: 'cy' + i });
        txt(first ? '荒皮' : '黒皮', X, AY - hh - 40, { s: 34, w: 700, f: F.serif, c: first ? C.text : GOLD, al: 'center', a: ki, shadow: 8, id: 'cn' + i });
        txt(first ? '3〜5割' : 'ほぼ全て', X, AY - 22 - hh * use + 44, { s: 26, w: 700, c: '#F4EAD8', al: 'center', a: ki, id: 'cu' + i }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'pairs') { const cols = 10, rows = 4, X0 = 300, Y0 = 420, gx = 145, gy = 140, kk = rise(u, .05, .5), kr = s.strip ? eo(seg(u, .5, 1.8)) : 0;
      for (let i = 0; i < cols * rows; i++) { const c = i % cols, r = Math.floor(i / cols), X = X0 + c * gx, Y = Y0 + r * gy, ki = rise(u, .05 + i * .012, .3);
        alpha(ki * kk, () => { box(X - 52, Y - 92, 104, 108, 'rgba(230,220,200,.35)', 1.5); tree(X - 22, Y + 8, 88, {}); tree(X + 22, Y + 8, 88, { red: kr }); }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'graph') { const AX = 240, AY = 820, AW = 900, AH = 520, X = t => AX + t / 9 * AW, Y = v => AY - (v - .82) / (1.35 - .82) * AH, kk = rise(u, .05, .5), go = eo(seg(u, .3, 2.6));
      alpha(kk, () => { line(AX, AY, AX + AW, AY, C.dim, 3); line(AX, AY, AX, AY - AH, C.dim, 3); for (let t = 0; t <= 9; t++) { line(X(t), AY, X(t), AY + 10, C.dim, 2); }
        line(AX, Y(1), AX + AW, Y(1), 'rgba(230,220,200,.55)', 2, [10, 8]); });
      txt('年', AX + AW + 30, AY + 10, { s: 28, f: F.mono, c: C.dim, a: kk, id: 'gx' }); for (let t = 0; t <= 9; t += 3) txt(String(t), X(t), AY + 44, { s: 26, f: F.mono, c: C.dim, al: 'center', a: kk, id: 'gt' + t });
      txt('元の太さ', AX + 14, Y(1) - 14, { s: 26, w: 700, c: C.dim, a: kk, id: 'g1' });
      const ctrl = t => 1 + .035 * t; const REC = [2, 2.5, 3.5, 4, 5, 5.5, 6, 6, 8, 11];
      alpha(kk, () => { const pts = []; for (let t = 0; t <= 9 * go; t += .1) pts.push([X(t), Y(ctrl(t))]); if (pts.length > 1) pl(pts, 'rgba(126,168,110,.95)', 5);
        REC.forEach((rc, i) => { const f = t => t < rc ? lerp(.9, 1, Math.pow(t / rc, .9)) + .035 * t * (t / rc) * .2 : 1 + .03 * (t - rc) + .007 * rc; const pts2 = [];
          for (let t = 0; t <= 9 * go; t += .1) pts2.push([X(t), Y(f(t)) + i * .6]); if (pts2.length > 1) pl(pts2, (s.hi === 'fast' && rc <= 2) || (s.hi === 'slow' && rc > 9) ? GOLD : 'rgba(214,120,84,.85)', s.hi && ((s.hi === 'fast' && rc <= 2) || (s.hi === 'slow' && rc > 9)) ? 5 : 3); }); });
      if (s.hi === 'six') alpha(rise(u, 1.6), () => { line(X(6), AY, X(6), AY - AH, GOLD, 3, [8, 8]); });
      txt('皮をはいだ木', AX + AW + 30, Y(1.2) + 40, { s: 30, w: 700, c: '#E28C66', a: rise(u, 1.2), id: 'gl1' }); txt('はがなかった木', AX + AW + 30, Y(1.31), { s: 30, w: 700, c: '#9CC488', a: rise(u, 1.2), id: 'gl2' });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'tally') { const kk = rise(u, .05, .5), stage = s.stage || 'bundles';
      // 1 tsubo square
      alpha(kk, () => { box(200, 400, 300, 300, GOLD, 4); }); txt('屋根 1坪', 350, 370, { s: 34, w: 700, f: F.serif, c: GOLD, al: 'center', a: kk, id: 't1' }); txt('約3.3㎡', 350, 570, { s: 30, f: F.mono, c: C.dim, al: 'center', a: kk, id: 't2' });
      if (stage === 'bundles') { for (let i = 0; i < 5; i++) { const ki = rise(u, .3 + i * .25), X = 700 + (i % 3) * 300, Y = 420 + Math.floor(i / 3) * 250;
          alpha(ki, () => { for (let j = 0; j < 9; j++) fill(X, Y + j * 14, 240, 11, j % 2 ? '#7A4C34' : '#946446'); line(X + 60, Y - 6, X + 60, Y + 132, ROPE, 8); line(X + 180, Y - 6, X + 180, Y + 132, ROPE, 8); });
          txt('30kg', X + 120, Y + 180, { s: 30, w: 700, f: F.mono, c: C.text, al: 'center', a: ki, id: 'b' + i }); }
        txt('= 約150kg', 1300, 830, { s: 44, w: 700, f: F.serif, c: GOLD, al: 'center', a: rise(u, 1.6), shadow: 10, id: 'bt' }); }
      else { const N = 62, cnt = Math.round(N * eo(seg(u, .3, 2.6))); for (let i = 0; i < N; i++) { const c = i % 13, r = Math.floor(i / 13), on = i < cnt; alpha(on ? 1 : .18, () => tree(660 + c * 82, 440 + r * 108, 88, { red: on ? 1 : 0 })); }
        txt(cnt + '本', 1700, 830, { s: 56, w: 700, f: F.serif, c: GOLD, al: 'right', a: kk, shadow: 10, id: 'tc' }); txt('1本から 約2kg', 660, 345, { s: 32, w: 700, c: C.text, a: kk, id: 'tp' }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'tools') { const kk = rise(u, .05, .5), cy = 560, it = [['木のヘラ', 'カナメモチ'], ['縄', ''], ['短い木の棒', '']];
      it.forEach(([nm, sub], i) => { const ki = rise(u, .15 + i * .3), X = 420 + i * 540, hi = s.hi === i;
        alpha(ki, () => { if (i === 0) { x.save(); x.translate(X, cy); x.rotate(-.35); poly([[-230, -14], [150, -30], [230, -6], [230, 6], [150, 30], [-230, 14]], '#D9B98A', hi ? GOLD : '#5A4028', hi ? 5 : 2); line(-230, 0, 120, 0, 'rgba(120,90,50,.35)', 2); x.restore(); }
          if (i === 1) { x.strokeStyle = hi ? GOLD : ROPE; x.lineWidth = 12; for (let k = 0; k < 5; k++) { x.beginPath(); x.ellipse(X, cy, 150 - k * 22, 90 - k * 12, 0, 0, Math.PI * 2); x.stroke(); } line(X + 150, cy, X + 230, cy + 120, hi ? GOLD : ROPE, 12); }
          if (i === 2) { line(X - 120, cy + 20, X + 120, cy - 20, STICK, 30); line(X - 116, cy + 12, X + 116, cy - 28, '#A9875F', 8); if (hi) ring(X, cy, 170, rise(u, .6), GOLD, 4); } });
        txt(nm, X, cy + 230, { s: 40, w: 700, f: F.serif, c: hi ? GOLD : C.text, al: 'center', a: ki, shadow: 8, id: 'tn' + i }); if (sub) txt(sub, X, cy + 280, { s: 28, c: C.dim, al: 'center', a: ki, id: 'ts' + i }); });
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'roofline') { const kk = rise(u, .05, .6), go = eo(seg(u, .3, 2.2)), kind = s.kind || 'hiwada';
      const curve = (X0, X1, Y0, sag, lift) => { const pts = []; for (let i = 0; i <= 60; i++) { const t = i / 60, xx = lerp(X0, X1, t), d = Math.abs(t - .5) * 2; pts.push([xx, Y0 + sag * (1 - d * d) - lift * Math.pow(d, 4)]); } return pts; };
      const roof = (cx, w, h, hiwada, hk) => { const eave = curve(cx - w / 2, cx + w / 2, 620, 26, hiwada ? 60 : 14), ridge = [cx - w * .22, 380], ridge2 = [cx + w * .22, 380];
        const body = [[ridge[0], ridge[1]], [ridge2[0], ridge2[1]]].concat(eave.slice().reverse()); poly(body, hiwada ? '#7A4C34' : '#5D6168');
        if (hiwada) { for (let i = 1; i < 16; i++) { const t = i / 16; pl(eave.map(([px, py]) => [lerp(px, cx + (px - cx) * .44, t), lerp(py, 380, t)]), 'rgba(40,24,16,.35)', 1.5); } }
        else { for (let i = 1; i < 18; i++) { const xx = lerp(cx - w / 2, cx + w / 2, i / 18); line(lerp(xx, cx + (xx - cx) * .44, 1), 380, xx, 620 + 20 * (1 - Math.pow(Math.abs(i / 18 - .5) * 2, 2)), 'rgba(20,20,24,.5)', 3); } }
        fill(ridge[0] - 10, 366, ridge2[0] - ridge[0] + 20, 18, hiwada ? '#5A3826' : '#3E4248');
        fill(cx - w * .36, 640, w * .72, 220, '#B9A07A'); for (let i = 0; i < 6; i++) fill(cx - w * .34 + i * w * .136, 640, 16, 220, '#7A5E40');
        if (hk > 0) { const part = eave.slice(0, Math.max(2, Math.round(eave.length * hk))); pl(part, GOLD, 6); } };
      alpha(kk, () => { if (kind === 'both') { roof(560, 640, 0, true, s.hi === 'curve' ? go : 0); roof(1360, 640, 0, false, 0); } else roof(760, 900, 0, kind === 'hiwada', s.hi === 'curve' ? go : 0); });
      if (kind === 'both') { txt('檜皮', 560, 930, { s: 38, w: 700, f: F.serif, c: GOLD, al: 'center', a: kk, shadow: 8, id: 'rl1' }); txt('瓦', 1360, 930, { s: 38, w: 700, f: F.serif, c: C.text, al: 'center', a: kk, shadow: 8, id: 'rl2' }); }
      (s.labels || []).forEach(lab); return; }

    if (s.mode === 'sod') { const kk = rise(u, .05, .6), cx = 700, ky = [rise(u, .2), rise(u, .6), rise(u, 1.0)];
      const slope = (y0, th) => [[cx - 520, 760 - y0], [cx, 380 - y0], [cx + 520, 760 - y0], [cx + 520, 760 - y0 - th], [cx, 380 - y0 - th], [cx - 520, 760 - y0 - th]];
      alpha(kk, () => { fill(cx - 420, 760, 840, 160, '#8C6A4A'); for (let i = 0; i < 7; i++) fill(cx - 420, 770 + i * 22, 840, 4, '#6E5034'); poly(slope(0, 16), '#6E6258'); });
      alpha(ky[0], () => { poly(slope(16, 14), '#EDE6D6'); const r = rnd(3); for (let i = 0; i < 40; i++) { const t = r(), side = r() < .5 ? -1 : 1, px = cx + side * t * 520, py = 380 - 23 + t * 380; line(px - 8, py, px + 8, py, '#3A3430', 3); } });
      alpha(ky[1], () => poly(slope(30, 50), '#6B4A30'));
      alpha(ky[2], () => { const r = rnd(8); for (let i = 0; i < 90; i++) { const t = r(), side = r() < .5 ? -1 : 1, px = cx + side * t * 520, py = 380 - 80 + t * 380; line(px, py, px + (r() - .5) * 12, py - 22 - r() * 16, LEAF, 4); } });
      [['白樺の皮', 1, 0], ['土', 2, 1], ['草', 3, 2]].forEach(([t, j, i]) => txt(t, 1330, 360 + i * 90, { s: 40, w: 700, f: F.serif, c: i === 0 ? GOLD : C.text, a: ky[i], shadow: 8, id: 'sd' + i }));
      (s.labels || []).forEach(lab); return; }
  },
