// BEERENKRIEG – Folge 1, Prolog, Einstellungen 1–5.
// Jedes Bild ist eine reine Funktion von t. Figuren- und Windschleifen laufen auf Zweiern
// (12 Zeichnungen/s, q(t)), Kamerafahrten über die gemalten Bilder gleichmäßig mit 24 fps.
(function () {
  const U = globalThis.U, G = globalThis.G, S = globalThis.SCORE, Studio = globalThis.Studio;
  const { clamp, lerp } = U;
  const W = G.W, H = G.H;
  const TAU = Math.PI * 2;
  const q = (t, fps = S.DRAW_FPS) => Math.floor(t * fps + 1e-6) / fps; // auf Zweiern
  const eio = (x) => 0.5 - 0.5 * Math.cos(Math.PI * clamp(x)); // weiche Kamerafahrt
  const INK = '#2a1d14';
  const IMG = {};
  const CACHE = {};

  // ---------- kleine Zeichenhelfer ----------
  const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
  // geschlossene, weiche Kurve durch Punkte (Catmull-Rom)
  function curve(ctx, pts, closed = true) {
    const n = pts.length;
    const P = (i) => (closed ? pts[(i + n) % n] : pts[clamp(i, 0, n - 1)]);
    ctx.moveTo(pts[0][0], pts[0][1]);
    for (let i = 0; i < (closed ? n : n - 1); i++) {
      const p0 = P(i - 1), p1 = P(i), p2 = P(i + 1), p3 = P(i + 2);
      ctx.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]);
    }
    if (closed) ctx.closePath();
  }
  function blob(ctx, pts, fill, { stroke = INK, lw = 3, smooth = true, alpha = 1 } = {}) {
    ctx.save(); ctx.globalAlpha *= alpha;
    ctx.beginPath();
    if (smooth) curve(ctx, pts); else { ctx.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) ctx.lineTo(p[0], p[1]); ctx.closePath(); }
    if (fill) { ctx.fillStyle = fill; ctx.fill(); }
    if (stroke && lw > 0) { ctx.lineJoin = 'round'; ctx.lineCap = 'round'; ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
    ctx.restore();
  }
  // Flächen-Schatten: zeichnet `fn` nur innerhalb der Form pts (eine Schattenstufe, flach)
  function inside(ctx, pts, fn, smooth = true) {
    ctx.save(); ctx.beginPath();
    if (smooth) curve(ctx, pts); else { ctx.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) ctx.lineTo(p[0], p[1]); ctx.closePath(); }
    ctx.clip(); fn(); ctx.restore();
  }
  function line(ctx, pts, color, lw, smooth = true) {
    ctx.save(); ctx.beginPath();
    if (smooth && pts.length > 2) curve(ctx, pts, false); else { ctx.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) ctx.lineTo(p[0], p[1]); }
    ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); ctx.restore();
  }
  const ell = (ctx, x, y, rx, ry, fill, rot = 0) => { ctx.beginPath(); ctx.ellipse(x, y, rx, ry, rot, 0, TAU); ctx.fillStyle = fill; ctx.fill(); };
  function glow(ctx, x, y, r, color, a) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, color.replace('A', a)); g.addColorStop(1, color.replace('A', 0));
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  // Malerischer Übergang für die selbst gebauten Hintergründe: viele kurze Pinselstriche in der Farbe
  // des Untergrunds (leicht variiert) plus große, blasse Lasurflecken – damit sie zu den gemalten
  // Referenz-Kulissen passen. Einmalig in init, deterministisch (fester Seed), also kein Flackern.
  function paintify(src, seed, { n = 70000, len = [6, 20], wid = [3, 8], alpha = 0.55, angle = 0, jitter = 0.9, vary = 10, wash = 140 } = {}) {
    const w = src.width, h = src.height;
    const d = src.getContext('2d').getImageData(0, 0, w, h).data;
    const out = mk(w, h), o = out.getContext('2d');
    o.drawImage(src, 0, 0);
    const r = U.mulberry32(seed);
    o.lineCap = 'round';
    for (let i = 0; i < n; i++) {
      const x = r() * w, y = r() * h, k = (Math.floor(y) * w + Math.floor(x)) * 4;
      const v = (r() - 0.5) * vary;
      const a = angle + (r() - 0.5) * jitter, L = len[0] + r() * (len[1] - len[0]);
      o.globalAlpha = alpha * (0.6 + 0.4 * r());
      o.strokeStyle = `rgb(${clamp(d[k] + v, 0, 255) | 0},${clamp(d[k + 1] + v, 0, 255) | 0},${clamp(d[k + 2] + v * 0.8, 0, 255) | 0})`;
      o.lineWidth = wid[0] + r() * (wid[1] - wid[0]);
      o.beginPath(); o.moveTo(x - Math.cos(a) * L / 2, y - Math.sin(a) * L / 2); o.quadraticCurveTo(x, y + (r() - 0.5) * 4, x + Math.cos(a) * L / 2, y + Math.sin(a) * L / 2); o.stroke();
    }
    for (let i = 0; i < wash; i++) { // Lasur: große, ganz blasse Flecken hell/dunkel
      o.globalAlpha = 1;
      glow(o, r() * w, r() * h, 120 + r() * 260, r() < 0.5 ? 'rgba(255,244,216,A)' : 'rgba(90,58,32,A)', 0.05 + r() * 0.05);
    }
    o.globalAlpha = 1;
    return out;
  }
  const shot = (t) => S.shots.find((s) => t >= s.t0 && t < s.t1) || S.shots[S.shots.length - 1];
  const gustAmp = (t, list) => 1 + list.reduce((a, g) => a + 0.9 * Math.exp(-(((t - g - 0.35) / 0.65) ** 2)), 0);

  // ---------- Vogelbeere (für Nah- und Hintergrundbüschel) ----------
  function berry(ctx, x, y, r, { base = '#e2531c', shade = '#b23812', hi = '#ffcf98', calyx = true, cx = 0, cy = 0.35, lw = 2.2 } = {}) {
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fillStyle = base; ctx.fill();
    ctx.save(); ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.clip();
    ctx.beginPath(); ctx.arc(x - r * 0.38, y - r * 0.42, r * 1.08, 0, TAU); ctx.rect(x + 2 * r, y - 2 * r, -4 * r, 4 * r); ctx.fillStyle = shade; ctx.fill('evenodd');
    ctx.restore();
    ell(ctx, x - r * 0.38, y - r * 0.4, r * 0.26, r * 0.17, hi, -0.6);
    if (calyx) {
      const kx = x + cx * r, ky = y + cy * r;
      ctx.save(); ctx.translate(kx, ky); ctx.fillStyle = '#4a1a0a'; ctx.beginPath();
      for (let i = 0; i < 10; i++) { const a = (i / 10) * TAU, rr = i % 2 ? r * 0.07 : r * 0.2; ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
      ctx.closePath(); ctx.fill(); ctx.restore();
    }
    ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.strokeStyle = '#561c0a'; ctx.lineWidth = lw; ctx.stroke();
  }

  // gefiedertes Ebereschenblatt entlang der lokalen x-Achse
  function pinnate(ctx, len, { pairs = 6, leaf = 0.32, fill = '#5d8b3b', shade = '#41702d', lit = '#a7c463', lw = 2.2, flex = 0 } = {}) {
    const pts = [];
    for (let i = 0; i <= 8; i++) { const s = i / 8; pts.push([s * len, flex * len * s * s]); }
    const at = (s) => [s * len, flex * len * s * s];
    const L = len * leaf;
    const one = (bx, by, ang, sz) => {
      ctx.save(); ctx.translate(bx, by); ctx.rotate(ang);
      const p = [];
      const n = 7;
      for (let i = 0; i <= n; i++) { const u = i / n; p.push([u * sz, -Math.sin(Math.PI * u) * sz * 0.2 - (i % 2 ? sz * 0.03 : 0)]); }
      for (let i = n; i >= 0; i--) { const u = i / n; p.push([u * sz, Math.sin(Math.PI * u) * sz * 0.2 + (i % 2 ? sz * 0.03 : 0)]); }
      blob(ctx, p, fill, { lw, smooth: false, stroke: '#2b4419' });
      inside(ctx, p, () => { ctx.fillStyle = shade; ctx.fillRect(0, 0, sz * 1.1, sz * 0.4); }, false);
      line(ctx, [[0, 0], [sz * 0.92, 0]], lit, lw * 0.8, false);
      ctx.restore();
    };
    for (let i = 0; i < pairs; i++) {
      const s = 0.18 + (i / pairs) * 0.78;
      const [bx, by] = at(s);
      one(bx, by, -0.95, L * (0.85 + 0.15 * Math.sin(i)));
      one(bx, by, 0.95, L * (0.85 + 0.15 * Math.cos(i)));
    }
    const [ex, ey] = at(1);
    one(ex - 2, ey, 0, L * 0.9);
    line(ctx, pts, '#4a5a22', lw * 1.2);
  }

  // =====================================================================
  // Einstellung 1 – Der Alte Baum, weite Totale, Ranfahrt 1 → 1,35
  // =====================================================================
  function sky1() {
    const c = mk(W + 400, H + 400), x = c.getContext('2d');
    x.translate(200, 200);
    const g = x.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#4f98bd'); g.addColorStop(0.45, '#8dc0cf'); g.addColorStop(0.72, '#f0dfae'); g.addColorStop(1, '#f6d396');
    x.fillStyle = g; x.fillRect(-200, -200, W + 400, H + 400);
    glow(x, 1010, 380, 760, 'rgba(255,238,185,A)', 0.85);
    glow(x, 1010, 380, 260, 'rgba(255,250,225,A)', 0.9);
    const r = U.mulberry32(4);
    // Wolkenbänder wie in der Wiesen-Referenz: tief, cremig, unten rosa
    for (const [cx, cy, n, w] of [[260, 600, 14, 420], [1650, 640, 16, 480], [880, 700, 10, 360], [1500, 300, 6, 220], [330, 330, 5, 180]]) {
      for (let i = 0; i < n; i++) {
        const px = cx + (r() - 0.5) * w, py = cy + (r() - 0.5) * 50, rx = 50 + r() * 80, ry = 18 + r() * 22;
        ell(x, px, py + ry * 0.5, rx, ry * 0.8, 'rgba(232,184,168,0.45)');
        ell(x, px, py, rx, ry, 'rgba(250,240,214,0.78)');
      }
    }
    // ferne Hügellinie
    x.beginPath(); x.moveTo(0, 812); for (let X = 0; X <= W; X += 40) x.lineTo(X, 800 + 14 * Math.sin(X / 260) + 8 * Math.sin(X / 90)); x.lineTo(W, H); x.lineTo(0, H); x.closePath();
    x.fillStyle = '#a9bd98'; x.fill();
    hill1(x);
    return paintify(c, 101, { n: 90000 });
  }
  function hill1(ctx) {
    const top = (X) => 846 + Math.pow(Math.abs(X - 960) / 960, 1.7) * 120;
    ctx.beginPath(); ctx.moveTo(-400, top(-400));
    for (let X = -400; X <= W + 400; X += 20) ctx.lineTo(X, top(X));
    ctx.lineTo(W + 400, H + 400); ctx.lineTo(-400, H + 400); ctx.closePath();
    ctx.fillStyle = '#86a448'; ctx.fill();
    // flache Schattenstufe unten, Gegenlicht-Saum oben
    ctx.save(); ctx.clip();
    ctx.fillStyle = '#6a8a3a'; ctx.beginPath(); ctx.moveTo(-400, 1010); for (let X = -400; X <= W + 400; X += 40) ctx.lineTo(X, 990 + 26 * Math.sin(X / 170)); ctx.lineTo(W + 400, H + 400); ctx.lineTo(-400, H + 400); ctx.fill();
    ctx.restore();
    ctx.beginPath(); for (let X = -400; X <= W + 400; X += 20) ctx.lineTo(X, top(X) + 1); ctx.strokeStyle = '#e8dc8a'; ctx.lineWidth = 5; ctx.stroke();
    // Grashalme, Spitzen nach rechts (Wind von links)
    const r = U.mulberry32(9);
    for (let i = 0; i < 520; i++) {
      const X = -300 + r() * (W + 600), Y = top(X) + 6 + Math.pow(r(), 1.6) * 260, h = 10 + r() * 22;
      ctx.beginPath(); ctx.moveTo(X, Y); ctx.quadraticCurveTo(X + 2, Y - h * 0.6, X + h * 0.35, Y - h);
      ctx.strokeStyle = r() < 0.5 ? '#5d7f33' : '#a9bf5c'; ctx.lineWidth = 2; ctx.stroke();
    }
    for (let i = 0; i < 46; i++) { // gefallene Beeren im Gras
      const X = 600 + (r() - 0.5) * 900, Y = top(X) + 14 + r() * 120;
      berry(ctx, X, Y, 4 + r() * 2.5, { calyx: false, lw: 1.2 });
    }
  }
  function shot1(ctx, t) {
    const u = eio(t / 6);
    const z = 1 + 0.35 * u, fx = 960, fy = lerp(540, 470, u);
    ctx.save();
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-fx, -fy);
    ctx.drawImage(CACHE.sky1, -200, -200, W + 400, H + 400);
    const tx = 550, ty = 132, ts = 820;
    ctx.drawImage(IMG.tree, tx, ty, ts, ts);
    // Gegenlicht: die Dolden glühen; beim Trommelschlag flammen sie auf
    const tq = q(t, 8);
    const flare = t >= S.ev.drum ? Math.exp(-(q(t) - S.ev.drum) / 0.55) : 0;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    ctx.globalAlpha = clamp(0.2 + 0.06 * Math.sin(tq * 2.1) + 0.32 * flare, 0, 1);
    ctx.drawImage(IMG.glow, tx, ty, ts, ts);
    ctx.restore();
    // Pollen und Lichtpunkte treiben nach rechts (auf Zweiern)
    const r = U.mulberry32(13), tt = q(t);
    for (let i = 0; i < 26; i++) {
      const x0 = r() * W, y0 = 250 + r() * 600, sp = 25 + r() * 35;
      const X = ((x0 + sp * tt) % (W + 40)) - 20, Y = y0 + 10 * Math.sin(tt * 1.3 + i);
      ctx.fillStyle = 'rgba(255,240,190,0.85)'; ctx.beginPath(); ctx.arc(X, Y, 2.2 + (i % 3), 0, TAU); ctx.fill();
    }
    ctx.restore();
  }

  // =====================================================================
  // Einstellung 2 – Nah: ein Beerenbüschel schaukelt im Wind
  // =====================================================================
  function cluster(seed, n, rx, ry, rmin, rmax) {
    const r = U.mulberry32(seed), out = [];
    let tries = 0;
    while (out.length < n && tries++ < 6000) {
      const a = r() * TAU, d = Math.sqrt(r());
      const x = Math.cos(a) * d * rx, y = Math.sin(a) * d * ry * (Math.sin(a) < 0 ? 0.75 : 1);
      const rr = rmin + r() * (rmax - rmin);
      if (out.every((b) => Math.hypot(b.x - x, b.y - y) > (b.r + rr) * 0.84)) out.push({ x, y, r: rr, z: r() + (y / ry) * 0.6, cx: (r() - 0.5) * 0.5, cy: 0.1 + r() * 0.35 });
    }
    return out.sort((a, b) => a.z - b.z);
  }
  function bg2() {
    const c = mk(W, H), x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#5fa4c6'); g.addColorStop(0.55, '#a9d0cf'); g.addColorStop(1, '#f2d9a2');
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    glow(x, 260, 120, 900, 'rgba(255,240,190,A)', 0.9);
    const r = U.mulberry32(21);
    for (let i = 0; i < 9; i++) ell(x, 1300 + r() * 700, 820 + r() * 200, 90 + r() * 90, 30 + r() * 20, 'rgba(250,240,218,0.8)');
    // nur Himmel und Wolken werden gemalt-texturiert; Zweige und Beeren bleiben scharf (keine Tiefenunschärfe)
    const painted = paintify(c, 102, { n: 50000, len: [8, 24], wid: [4, 10], alpha: 0.5 });
    x.drawImage(painted, 0, 0);
    // hintere Zweige und Blätter (heller, bläulicher: Luftperspektive, keine Unschärfe)
    x.save(); x.globalAlpha = 0.9;
    line(x, [[1980, 60], [1700, 150], [1450, 200], [1250, 190]], '#5a4a3c', 10);
    line(x, [[-40, 900], [250, 820], [520, 800]], '#5a4a3c', 9);
    const sprays = [[1500, 150, 0.4, 330], [1720, 120, -0.6, 300], [1350, 210, 2.6, 280], [240, 830, -0.5, 300], [470, 790, 0.5, 280], [120, 760, -1.2, 260], [1880, 260, 2.2, 300]];
    for (const [sx, sy, a, l] of sprays) { x.save(); x.translate(sx, sy); x.rotate(a); pinnate(x, l, { fill: '#7da462', shade: '#6a9157', lit: '#c4d98a', lw: 1.6 }); x.restore(); }
    x.restore();
    for (const [cx, cy, seed] of [[1560, 300, 5], [360, 930, 6]]) {
      const bs = cluster(seed, 26, 95, 62, 11, 14);
      for (const b of bs) berry(x, cx + b.x, cy + b.y, b.r, { base: '#e57a48', shade: '#c4603a', hi: '#ffe0bb', calyx: b.z > 0.5, cx: b.cx, cy: b.cy, lw: 1.6 });
    }
    return c;
  }
  let BERRIES = null;
  function shot2(ctx, t) {
    ctx.drawImage(CACHE.bg2, 0, 0);
    const tq = q(t) - 6;
    const gust = gustAmp(q(t), [7.2, 9.6]);
    const th = -0.05 + 0.06 * gust * Math.sin(TAU * tq / 2.4) + 0.018 * Math.sin(TAU * tq / 0.95);
    const px = 900, py = 205;
    // fester Ast von links oben
    line(ctx, [[-60, -40], [320, 60], [640, 150], [px, py]], INK, 30);
    line(ctx, [[-60, -40], [320, 60], [640, 150], [px, py]], '#6b5240', 24);
    line(ctx, [[-50, -50], [320, 48], [640, 140], [px - 10, py - 8]], '#a2826a', 6);
    // Blätter am Ast (schaukeln mit, etwas verzögert)
    for (const [ax, ay, a0, len, ph] of [[640, 150, -0.35, 470, 0.4], [700, 165, 0.55, 430, 0.9], [820, 190, 1.25, 400, 1.4], [520, 120, 1.9, 380, 0.2]]) {
      const a = a0 + 0.08 * gust * Math.sin(TAU * (tq - ph * 0.3) / 2.4);
      ctx.save(); ctx.translate(ax, ay); ctx.rotate(a); pinnate(ctx, len, { flex: 0.12, lw: 2.4 }); ctx.restore();
    }
    // das Büschel
    ctx.save(); ctx.translate(px, py); ctx.rotate(th);
    const cx = 10, cy = 330;
    BERRIES = BERRIES || cluster(3, 58, 235, 150, 26, 34);
    // Doldenstiel: ein Hauptstiel, der sich in Seitenäste und feine Stielchen zu den Beeren teilt
    const fork = [4, 120], branches = [[-150, 215], [-80, 195], [0, 190], [80, 196], [150, 214], [-20, 250], [60, 250]];
    line(ctx, [[0, 0], [3, 60], fork], '#5e2c14', 9);
    for (const [bx, by] of branches) line(ctx, [fork, [(fork[0] + bx) / 2, fork[1] + 30], [bx + cx, by]], '#7a3a1e', 6);
    for (const b of BERRIES) { const near = branches.reduce((m, p) => (Math.hypot(p[0] - b.x, p[1] - (cy + b.y)) < Math.hypot(m[0] - b.x, m[1] - (cy + b.y)) ? p : m)); line(ctx, [[near[0] + cx, near[1]], [cx + b.x, cy + b.y]], '#8a4524', 3, false); }
    for (const b of BERRIES) {
      const dark = clamp(0.5 - b.z, 0, 0.5);
      berry(ctx, cx + b.x, cy + b.y, b.r, dark > 0.25 ? { base: '#c8451a', shade: '#9a2f10', hi: '#f2b081', cx: b.cx, cy: b.cy } : { cx: b.cx, cy: b.cy });
    }
    // Glitzern: ein vierzackiger Stern auf einer Beere, je Glöckchenton
    S.ev.glints.forEach((g, k) => {
      const a = q(t) - g;
      if (a < 0 || a > 0.42) return;
      const s = Math.sin(Math.PI * a / 0.42);
      const front = BERRIES.slice(-20), b = front[(k * 7 + 3) % front.length];
      const X = cx + b.x - b.r * 0.38, Y = cy + b.y - b.r * 0.4, R = 46 * s;
      ctx.save(); ctx.translate(X, Y); ctx.rotate(-th);
      ctx.fillStyle = '#fffbe6'; ctx.beginPath();
      for (let i = 0; i < 8; i++) { const ang = (i / 8) * TAU, rr = i % 2 ? R * 0.14 : R; ctx.lineTo(Math.cos(ang) * rr, Math.sin(ang) * rr); }
      ctx.closePath(); ctx.fill(); ctx.strokeStyle = 'rgba(160,90,30,0.6)'; ctx.lineWidth = 1.5; ctx.stroke();
      ctx.restore();
    });
    ctx.restore();
  }

  // =====================================================================
  // Einstellung 3 – Niemandsland, Schwenk Steinmauer links → roter Felsen rechts
  // =====================================================================
  function pennant(ctx, x, y, len, wid, tt, amp, { fill, shade, swallow = false, rect = false }) {
    // Mittellinie weht nach rechts (Wind von links)
    const N = 12, top = [], bot = [];
    for (let i = 0; i <= N; i++) {
      const s = i / N, wave = amp * s * Math.sin(TAU * (s * 1.3 - tt * 1.6)) * len * 0.12;
      const droop = (1 - Math.min(1, amp)) * s * s * len * 0.25;
      const cxp = x + s * len * (1 - 0.06 * amp * Math.sin(tt * 3 + s)), cyp = y + wave + droop;
      const w = rect ? wid : wid * (1 - 0.82 * s);
      top.push([cxp, cyp - w / 2]); bot.push([cxp, cyp + w / 2]);
    }
    let pts = top.concat(bot.reverse());
    if (swallow) { const e = top[N], f = pts[N + 1]; pts.splice(N + 1, 0, [e[0] - len * 0.14, (e[1] + f[1]) / 2]); }
    blob(ctx, pts, fill, { stroke: '#4a1d0b', lw: 0.9, smooth: false });
    inside(ctx, pts, () => {
      ctx.fillStyle = shade;
      for (let i = 0; i < N; i += 2) { const a = top[i], b = top[i + 1]; if (!b) break; if (Math.sin(TAU * ((i / N) * 1.3 - tt * 1.6)) > 0) ctx.fillRect(a[0], a[1] - 2, b[0] - a[0] + 0.5, wid * 2); }
    }, false);
  }
  function shot3(ctx, t) {
    const u = eio((t - 11) / 6);
    const sx = lerp(0, 224, u), sy = lerp(300, 120, u), sw = 800, k = W / sw;
    ctx.save();
    ctx.scale(k, k); ctx.translate(-sx, -sy);
    ctx.drawImage(IMG.wiese, 0, 0, 1024, 1024);
    const tq = q(t), amp = 0.8 + 0.35 * (gustAmp(tq, S.ev.gusts) - 1);
    // Wimpel am Pfahl (Mitte) – neu gezeichnet und bewegt
    pennant(ctx, 487, 462, 92, 13, tq, amp, { fill: '#ea6b2a', shade: '#bb4a1b' });
    // oranges Banner der Donnersippe auf dem roten Felsen
    line(ctx, [[903, 197], [902, 126]], '#3a2414', 3.2, false);
    line(ctx, [[903, 197], [902, 126]], '#7a5636', 1.9, false);
    pennant(ctx, 903, 140, 50, 26, tq + 0.3, amp, { fill: '#f28a26', shade: '#c9641b', swallow: true, rect: true });
    ctx.restore();
  }

  // =====================================================================
  // Einstellung 4 – Hain der Wacht: Cali von hinten auf einem Stein, blickt nach rechts
  // =====================================================================
  function birch(x, xT, y0, y1, w, r, { far = false } = {}) {
    return (c) => {
      const pts = [[x - w / 2, y1], [xT - w * 0.42, y0], [xT + w * 0.42, y0], [x + w / 2, y1]];
      blob(c, pts, far ? '#dcdccb' : '#f2efe3', { stroke: far ? '#8d8f7c' : '#3b382f', lw: far ? 1.5 : 2.6, smooth: false });
      inside(c, pts, () => {
        c.fillStyle = far ? '#c2c4b0' : '#c9c3ae';
        c.beginPath(); c.moveTo(x + w * 0.12, y1); c.lineTo(xT + w * 0.1, y0); c.lineTo(xT + w, y0); c.lineTo(x + w, y1); c.fill();
        const n = Math.round((y1 - y0) / (far ? 40 : 34));
        for (let i = 0; i < n; i++) {
          const yy = y0 + r() * (y1 - y0), s = (yy - y0) / (y1 - y0), cx = lerp(xT, x, s), ww = w * (0.2 + r() * 0.45);
          c.fillStyle = far ? '#6e7062' : '#2c2a25';
          c.fillRect(cx - w / 2 + r() * (w - ww), yy, ww, far ? 2 : 2.5 + r() * 3);
          if (r() < 0.18) { c.beginPath(); c.moveTo(cx - w / 2, yy); c.lineTo(cx - w / 2 + w * 0.45, yy + 8); c.lineTo(cx - w / 2, yy + 26); c.fill(); }
        }
      }, false);
    };
  }
  function bg4() {
    const c = mk(W, H), x = c.getContext('2d'), r = U.mulberry32(41);
    const g = x.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#f1e7ae'); g.addColorStop(0.35, '#c4d68a'); g.addColorStop(0.7, '#86ad55'); g.addColorStop(1, '#5f8a3c');
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    glow(x, 1500, 120, 800, 'rgba(255,246,200,A)', 0.8);
    const greens = ['#6f9a4a', '#87ad55', '#5a8540', '#9dbb5f', '#4f7a38'];
    // Laub in drei Tiefenebenen: hinten kleine, blasse, warme Tupfen; Mitte mittlere; vorn große, kühle, dunkle Büschel.
    // Die Lichtung rechts (Blickrichtung) bleibt offen und hell.
    const open = (X, Y) => Math.exp(-(((X - 1480) / 420) ** 2 + ((Y - 220) / 300) ** 2));
    const layer = (n, rmin, rmax, cols, y0, y1, gap, ok = () => true) => {
      for (let i = 0; i < n; i++) {
        const X = r() * W, Y = y0 + Math.pow(r(), 0.9) * (y1 - y0);
        if (r() < open(X, Y) * gap || !ok(X, Y)) continue;
        const rx = rmin + r() * (rmax - rmin);
        ell(x, X, Y, rx, rx * (0.55 + r() * 0.3), cols[Math.floor(r() * cols.length)], (r() - 0.5) * 0.9);
      }
    };
    layer(1300, 8, 22, ['#c9d49c', '#bccb8c', '#d6dba8', '#b4c784'], 0, 600, 0.95);
    glow(x, 1480, 230, 520, 'rgba(255,248,210,A)', 0.75);
    layer(650, 20, 46, ['#8db25c', '#7ea752', '#9cbc68', '#a9c472'], 0, 560, 1.0);
    layer(160, 55, 115, ['#4c783a', '#58844a', '#436b35'], -40, 330, 1.0, (X) => X < 760 || X > 1760);
    // ferne Birken
    for (let i = 0; i < 16; i++) { const X = 60 + r() * 1800, w = 9 + r() * 12; birch(X, X + (r() - 0.5) * 30, 60 + r() * 120, 760, w, r, { far: true })(x); }
    // mittlere Büsche
    for (let i = 0; i < 260; i++) ell(x, r() * W, 610 + r() * 160, 30 + r() * 50, 18 + r() * 26, greens[Math.floor(r() * 3)], 0);
    // Lichtbahnen von rechts oben in die Lichtung
    x.save(); x.globalAlpha = 0.13; x.fillStyle = '#fff6cc';
    for (const [a, b] of [[1250, 1500], [1580, 1700], [1760, 1880]]) { x.beginPath(); x.moveTo(a, 0); x.lineTo(b, 0); x.lineTo(b - 420, 900); x.lineTo(a - 520, 900); x.fill(); }
    x.restore();
    // Boden
    x.fillStyle = '#7ea24a'; x.beginPath(); x.moveTo(0, 790); for (let X = 0; X <= W; X += 40) x.lineTo(X, 780 + 12 * Math.sin(X / 150)); x.lineTo(W, H); x.lineTo(0, H); x.fill();
    for (let i = 0; i < 40; i++) ell(x, r() * W, 840 + r() * 220, 80 + r() * 160, 12 + r() * 16, r() < 0.5 ? '#a9bf5a' : '#64893a', 0);
    for (let i = 0; i < 700; i++) { const X = r() * W, Y = 790 + r() * 300, h = 8 + r() * 20; line(x, [[X, Y], [X + h * 0.35, Y - h]], r() < 0.5 ? '#557a30' : '#b2c560', 2, false); }
    // nahe Birken
    for (const [X, w, top] of [[70, 84, -20], [1130, 46, -20], [1400, 34, 40], [1660, 62, -20], [1860, 40, 10]]) {
      const yb = 800 + w * 0.6;
      birch(X, X + 6, top, yb, w, r)(x);
      ell(x, X, yb, w * 0.9, 10, 'rgba(60,80,35,0.5)');
    }
    // Stein, auf dem Cali steht
    const stone = [[360, 1100], [400, 900], [470, 800], [560, 742], [660, 728], [770, 752], [850, 820], [905, 960], [920, 1100]];
    blob(x, stone, '#b8b5ac', { lw: 3.2 });
    inside(x, stone, () => {
      x.fillStyle = '#8f8c85'; x.beginPath(); x.moveTo(700, 730); x.bezierCurveTo(760, 800, 760, 900, 720, 1100); x.lineTo(1000, 1100); x.lineTo(1000, 700); x.fill();
      x.fillStyle = '#dedbd1'; x.beginPath(); x.moveTo(470, 800); x.bezierCurveTo(520, 760, 600, 740, 650, 738); x.bezierCurveTo(560, 770, 500, 830, 470, 880); x.fill();
      x.fillStyle = '#7d9a48'; ell(x, 520, 1020, 70, 22, '#7d9a48'); ell(x, 800, 790, 30, 9, '#7d9a48');
    });
    line(x, [[620, 860], [660, 930], [640, 1010]], '#6e6b65', 2.5);
    for (let i = 0; i < 60; i++) { const X = 340 + r() * 600, Y = 1040 + r() * 50, h = 14 + r() * 26; line(x, [[X, Y], [X + h * 0.3, Y - h]], r() < 0.5 ? '#557a30' : '#9fb855', 2.4, false); }
    return paintify(c, 104, { n: 80000, angle: -1.2, jitter: 1.6 });
  }
  function drawCali(ctx, x, y, s, t) {
    const tq = q(t);
    const a = gustAmp(tq, S.ev.capeGusts);
    const ph = TAU * tq * 0.95;
    const GREY = '#8e8d89', GREY_S = '#6c6b67', LINING = '#4d4c48', SKIN = '#f2c9a2', SKIN_S = '#d39b76';
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    // Hose (weit) und Stiefel mit Umschlag – wie im Model Sheet
    for (const [x0, x1, k] of [[-58, -8, -1], [8, 58, 1]]) {
      const leg = [[x0 + 4, -190], [x1 - 2, -190], [x1, -88], [x0 + 2, -88]];
      blob(ctx, leg, '#4c4737', { smooth: false, lw: 3 });
      inside(ctx, leg, () => { ctx.fillStyle = '#37332a'; ctx.fillRect((x0 + x1) / 2 + 6, -200, 50, 120); }, false);
      const boot = [[x0, -96], [x1, -96], [x1 + 3, -14], [x1, 0], [x0 - 2, 0], [x0 - 4, -14]];
      blob(ctx, boot, '#7d5434', { smooth: false, lw: 3 });
      inside(ctx, boot, () => { ctx.fillStyle = '#5b3b22'; ctx.fillRect((x0 + x1) / 2 + 6, -100, 50, 110); ctx.fillStyle = '#3d2817'; ctx.fillRect(x0 - 8, -11, 80, 14); }, false);
      blob(ctx, [[x0 - 3, -102], [x1 + 3, -102], [x1 + 4, -80], [x0 - 4, -80]], '#946640', { smooth: false, lw: 2.6 });
    }
    // langer, weiter Umhang (bis zur Wade), weht nach rechts – Wind von links; auf Zweiern
    const bulge = 16 * a + 8 * Math.sin(ph);
    const hem = [];
    const n = 9;
    for (let i = 0; i <= n; i++) {
      const u = i / n;
      const hx = lerp(-138, 168 + bulge * 1.5, u);
      const hy = -116 - u * u * (22 + 22 * a) + Math.sin(ph * 1.3 - u * 5) * (5 + 6 * a) * (0.3 + u) + (i % 2 ? 4 : 0);
      hem.push([hx, hy]);
    }
    const cloak = [[-40, -372], [-92, -350], [-116, -290], [-128, -210], ...hem, [138 + bulge, -230], [118 + bulge * 0.5, -300], [92, -350], [40, -372]];
    const lining = [[112 + bulge * 0.5, -290], [150 + bulge, -215], hem[n], hem[n - 1], hem[n - 2], [112, -180]];
    blob(ctx, lining, LINING, { lw: 3, smooth: false });
    blob(ctx, cloak, GREY, { lw: 3.6, smooth: true });
    inside(ctx, cloak, () => {
      ctx.fillStyle = GREY_S;
      ctx.beginPath(); ctx.moveTo(44, -380); ctx.bezierCurveTo(66 + bulge * 0.3, -300, 78 + bulge * 0.6, -220, 80 + bulge, -90); ctx.lineTo(300, -90); ctx.lineTo(300, -380); ctx.fill();
      for (const [fx0, sway] of [[-70, 0.4], [-8, 0.8]]) {
        const dx = Math.sin(ph * 1.3 - sway * 3) * 7 * a;
        ctx.beginPath(); ctx.moveTo(fx0, -330); ctx.quadraticCurveTo(fx0 - 6 + dx * 0.5, -240, fx0 - 12 + dx, -110); ctx.lineTo(fx0 + 14 + dx, -110); ctx.quadraticCurveTo(fx0 + 8 + dx * 0.5, -240, fx0 + 6, -330); ctx.fill();
      }
      // Schulter-/Armwölbung unter dem Umhang
      ctx.fillStyle = '#a3a29d'; ctx.beginPath(); ctx.ellipse(-84, -320, 26, 40, 0.3, 0, TAU); ctx.fill();
    });
    line(ctx, [[-96, -300], [-104 + Math.sin(ph) * 2, -220], [-112 + Math.sin(ph * 1.3) * 4 * a, -140]], '#55534f', 2.2);
    line(ctx, [[30, -340], [36 + Math.sin(ph + 1) * 3, -250], [44 + Math.sin(ph * 1.3 - 2) * 6 * a, -140]], '#55534f', 2.2);
    // große Elfenohren, schräg nach oben-außen; Kopf leicht nach rechts gedreht
    const earR = [[58, -470], [110, -488], [150, -522], [118, -470], [62, -440]];
    const earL = [[-60, -468], [-100, -486], [-128, -516], [-104, -466], [-62, -442]];
    for (const e of [earL, earR]) {
      blob(ctx, e, SKIN, { lw: 2.8, smooth: false });
      inside(ctx, e, () => { ctx.fillStyle = SKIN_S; ctx.beginPath(); ctx.moveTo(-160, -470); ctx.lineTo(160, -480); ctx.lineTo(160, -430); ctx.lineTo(-160, -430); ctx.fill(); }, false);
    }
    // Mützenschirm schaut rechts vorne aus der Kapuze
    blob(ctx, [[52, -506], [104, -516], [112, -503], [58, -490]], '#b6a587', { lw: 2.4, smooth: false });
    // Kapuze, groß, mit kleiner Spitze hinten oben
    const hood = [[-52, -370], [-72, -420], [-70, -478], [-44, -522], [-6, -540], [30, -532], [58, -500], [70, -450], [64, -405], [52, -370]];
    blob(ctx, hood, GREY, { lw: 3.6 });
    inside(ctx, hood, () => {
      ctx.fillStyle = GREY_S; ctx.beginPath(); ctx.moveTo(14, -560); ctx.bezierCurveTo(30, -480, 34, -420, 24, -360); ctx.lineTo(100, -360); ctx.lineTo(100, -560); ctx.fill();
    });
    line(ctx, [[-8, -536], [-2, -480], [-4, -410], [-10, -376]], '#55534f', 2.2);
    line(ctx, [[-56, -378], [-22, -362], [22, -362], [56, -378]], INK, 3);
    ctx.restore();
  }
  function shot4(ctx, t) {
    ctx.drawImage(CACHE.bg4, 0, 0);
    drawCali(ctx, 640, 738, 0.9, t);
    // Grasbüschel vor dem Stein, wiegen sich (auf Zweiern)
    const tq = q(t), r = U.mulberry32(44);
    for (let i = 0; i < 40; i++) {
      const X = 300 + r() * 700, Y = 1080 + r() * 10, h = 40 + r() * 60, b = 0.25 + 0.12 * Math.sin(TAU * tq * 0.8 + i);
      line(ctx, [[X, Y], [X + h * b * 0.5, Y - h * 0.55], [X + h * b, Y - h]], i % 2 ? '#4f7430' : '#8fae4c', 3);
    }
  }

  // =====================================================================
  // Einstellung 5 – Donnerfelsen: Max als Silhouette gegen die Sonne, blickt nach links
  // =====================================================================
  function bg5(ohneFels = false) {
    const c = mk(W, H), x = c.getContext('2d'), r = U.mulberry32(51);
    const g = x.createLinearGradient(0, 0, 0, H);
    g.addColorStop(0, '#6f97b8'); g.addColorStop(0.42, '#d2b98e'); g.addColorStop(0.62, '#ffd48a'); g.addColorStop(0.75, '#ffe7b3'); g.addColorStop(1, '#f0b878');
    x.fillStyle = g; x.fillRect(0, 0, W, H);
    // Gewitterwand fern rechts (nur Andeutung, kein Blitz)
    for (let i = 0; i < 26; i++) { const X = 1350 + r() * 650, Y = 380 + r() * 230, rx = 90 + r() * 120, ry = 50 + r() * 60; ell(x, X, Y, rx, ry, '#8a778a'); ell(x, X - rx * 0.2, Y - ry * 0.35, rx * 0.7, ry * 0.4, '#a58e95'); }
    for (let i = 0; i < 26; i++) { const X = 1350 + r() * 650, Y = 650 + r() * 40; ell(x, X, Y, 100 + r() * 90, 22, '#e8b583'); }
    glow(x, 620, 640, 640, 'rgba(255,226,150,A)', 0.85);
    // flache Wolkenbänder, unten von der Sonne angestrahlt
    for (const [cx, cy, n, w] of [[420, 420, 9, 600], [900, 300, 7, 500], [300, 560, 6, 380]]) {
      for (let i = 0; i < n; i++) { const X = cx + (r() - 0.5) * w, Y = cy + (r() - 0.5) * 40, rx = 70 + r() * 90, ry = 14 + r() * 12; ell(x, X, Y, rx, ry, '#c79f8c'); ell(x, X, Y + ry * 0.5, rx * 0.9, ry * 0.55, '#ffcf8f'); }
    }
    ell(x, 620, 640, 74, 74, '#fff6dc');
    // ferne Ebene
    x.fillStyle = '#d9a774'; x.beginPath(); x.moveTo(0, 742); for (let X = 0; X <= W; X += 40) x.lineTo(X, 736 + 8 * Math.sin(X / 200)); x.lineTo(W, H); x.lineTo(0, H); x.fill();
    x.fillStyle = '#b58660'; x.fillRect(0, 790, W, 300);
    // roter Felshang (im Gegenlicht: Schattenseite zu uns, oben ein heller Lichtsaum)
    const rock = [[520, 1100], [640, 990], [780, 920], [930, 846], [1040, 800], [1160, 782], [1500, 772], [1920, 760], [1980, 1100]];
    if (ohneFels) return paintify(c, 105, { n: 80000 }); // nur Himmel und Ebene (Fels kommt als Referenz-Ebene darüber)
    blob(x, rock, '#8b3b2a', { lw: 3.4, smooth: false });
    inside(x, rock, () => {
      x.fillStyle = '#6f2c20';
      for (let i = 0; i < 9; i++) { const Y = 830 + i * 30 + r() * 10; x.beginPath(); x.moveTo(600 + i * 30, Y + 140); x.lineTo(1920, Y - 10 + r() * 20); x.lineTo(1920, Y + 6); x.lineTo(600 + i * 30, Y + 152); x.fill(); }
      x.fillStyle = '#a24a33'; x.beginPath(); x.moveTo(700, 990); x.lineTo(1000, 830); x.lineTo(1180, 800); x.lineTo(1120, 860); x.lineTo(820, 1000); x.fill();
      for (let i = 0; i < 14; i++) { const X = 700 + r() * 1200, Y = 800 + r() * 260; line(x, [[X, Y], [X + 10 + r() * 30, Y + 30 + r() * 40], [X + r() * 20, Y + 80 + r() * 40]], '#4f1f16', 2.5, false); }
    });
    line(x, rock.slice(1, 8).map(([a, b]) => [a, b + 2]), '#ffad66', 6, false);
    return paintify(c, 105, { n: 80000 });
  }
  function drawMax(ctx, x, y, s, t) {
    const tq = q(t);
    const fl = (i) => Math.sin(TAU * tq * 1.6 + i * 1.7);
    const SIL = '#2b2320', RIM = '#ffc27a', DETAIL = '#4a3a30';
    const parts = [];
    const P = (pts, smooth = false) => parts.push({ pts, smooth });
    // Stiefel (klobig, mit Umschlag)
    P([[-96, -118], [-22, -118], [-18, -16], [-14, 0], [-104, 0], [-100, -16]]);
    P([[22, -118], [96, -118], [100, -16], [104, 0], [14, 0], [18, -16]]);
    // Waden
    P([[-84, -200], [-34, -200], [-28, -150], [-36, -110], [-84, -110], [-90, -150]], true);
    P([[34, -200], [84, -200], [90, -150], [84, -110], [36, -110], [28, -150]], true);
    // weite Hose bis unters Knie, ausgefranster Saum
    P([[-118, -340], [118, -340], [128, -300], [126, -260], [124, -190], [104, -180], [86, -194], [64, -178], [42, -192], [16, -236], [0, -250], [-16, -236], [-42, -192], [-64, -178], [-86, -194], [-104, -180], [-124, -190], [-126, -260]]);
    // Rumpf (breite Schultern, Kapuzenmuskel), Weste mit zottigem Saum – flattert nach rechts
    const hemV = [];
    for (let i = 0; i <= 10; i++) { const u = i / 10; hemV.push([lerp(-118, 120, u) + 4 * fl(i) + 6 * u, -326 + (i % 2 ? 18 : 0) + 3 * fl(i + 3)]); }
    P([[-40, -508], [-96, -492], [-136, -470], [-140, -420], [-128, -380], [-118, -330], ...hemV, [120, -330], [130, -380], [142, -420], [138, -470], [98, -492], [40, -508]], true);
    // Arme: Oberarm kräftig, leicht abgespreizt, Fäuste
    P([[-130, -474], [-158, -440], [-168, -380], [-162, -320], [-158, -270], [-132, -270], [-134, -330], [-126, -390], [-110, -440]], true);
    P([[130, -474], [158, -440], [168, -380], [162, -320], [158, -270], [132, -270], [134, -330], [126, -390], [110, -440]], true);
    P([[-168, -276], [-128, -276], [-124, -244], [-140, -222], [-164, -228], [-172, -250]], true);
    P([[168, -276], [128, -276], [124, -244], [140, -222], [164, -228], [172, -250]], true);
    // Nacken, Kopf (nach links gedreht, breiter Kiefer)
    P([[-44, -530], [36, -530], [44, -496], [-50, -496]]);
    P([[-70, -560], [-64, -606], [-30, -628], [16, -626], [50, -596], [54, -552], [36, -520], [-26, -514], [-64, -530]], true);
    // Haartolle: nach hinten gestrichen, Spitzen wehen nach rechts
    const hair = [[-68, -570], [-80, -612]];
    const spikes = [[-60, -650], [-30, -684], [6, -700], [40, -690], [66, -664], [82, -632], [76, -596], [58, -572]];
    spikes.forEach(([sx, sy], i) => { const d = 8 + i * 1.6; hair.push([sx + d * 0.7 * (1 + 0.5 * fl(i)), sy + d * 0.3 * fl(i + 2)]); if (i < spikes.length - 1) hair.push([sx + 16 + i * 1.5, sy + 26]); });
    hair.push([50, -560]); hair.push([-30, -600]);
    P(hair);
    // Ohren (spitz, waagerecht-schräg)
    const earL = [[-64, -586], [-112, -612], [-134, -632], [-104, -584], [-64, -560]];
    const earR = [[48, -588], [84, -608], [100, -624], [82, -582], [50, -562]];
    P(earL); P(earR);
    const swing = 0.05 * Math.sin(TAU * tq * 0.7);
    const shp = (pts) => { ctx.beginPath(); ctx.moveTo(pts[0][0], pts[0][1]); for (const p of pts.slice(1)) ctx.lineTo(p[0], p[1]); ctx.closePath(); };
    // Seilrolle links (seine linke Hand), Beutel am Seil rechts (seine rechte Hand) – wie im Model Sheet, von hinten gespiegelt
    const rope = (c, col, lw) => { c.save(); c.translate(-152, -236); c.rotate(-swing); c.beginPath(); c.ellipse(-4, 62, 42, 58, 0, 0, TAU); c.strokeStyle = col; c.lineWidth = lw; c.stroke(); c.beginPath(); c.ellipse(2, 66, 33, 50, -0.1, 0, TAU); c.stroke(); c.restore(); };
    const pouch = (c, col, lw) => { c.save(); c.translate(150, -232); c.rotate(swing); c.strokeStyle = col; c.lineWidth = lw; c.beginPath(); c.moveTo(0, 0); c.lineTo(-6, 90); c.moveTo(0, 0); c.lineTo(12, 88); c.stroke(); c.fillStyle = col; c.beginPath(); c.moveTo(-26, 92); c.quadraticCurveTo(4, 80, 34, 92); c.quadraticCurveTo(46, 140, 6, 150); c.quadraticCurveTo(-36, 146, -26, 92); c.fill(); c.restore(); };
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    // 1) Lichtsaum zur Sonne hin (links unten)
    for (const [dx, dy] of [[-7, 3], [-4, -3]]) {
      ctx.save(); ctx.translate(dx, dy); ctx.fillStyle = RIM;
      for (const p of parts) { ctx.beginPath(); if (p.smooth) curve(ctx, p.pts); else shp(p.pts); ctx.fill(); }
      rope(ctx, RIM, 12); pouch(ctx, RIM, 6);
      ctx.restore();
    }
    // 2) Silhouette
    ctx.fillStyle = SIL;
    for (const p of parts) { ctx.beginPath(); if (p.smooth) curve(ctx, p.pts); else shp(p.pts); ctx.fill(); }
    rope(ctx, SIL, 9); pouch(ctx, SIL, 3);
    // 3) wenige Innenlinien: Westenrand, Gürtel, Hosensaum, Armlöcher
    line(ctx, [[-118, -332], [118, -332]], DETAIL, 4, false);
    line(ctx, [[-128, -470], [-112, -420], [-118, -360]], DETAIL, 3);
    line(ctx, [[128, -470], [112, -420], [118, -360]], DETAIL, 3);
    line(ctx, [[-162, -300], [-132, -300]], DETAIL, 4, false); line(ctx, [[162, -300], [132, -300]], DETAIL, 4, false);
    // 4) Ohren im Gegenlicht durchscheinend
    for (const e of [earL, earR]) { ctx.beginPath(); shp(e.map(([a, b], i) => (i === 0 || i === e.length - 1 ? [a + 8, b] : [a + 3, b + 2]))); ctx.fillStyle = '#9a3a22'; ctx.fill(); }
    // 5) Beerenbüschel seitlich am Gürtel – orange durchleuchtet
    const r = U.mulberry32(55);
    for (const [bx, by] of [[-126, -320], [128, -318]]) {
      const sw = 3 * Math.sin(TAU * tq * 0.9 + bx);
      line(ctx, [[bx, by - 10], [bx + sw * 0.5, by + 8]], '#3a2414', 3, false);
      for (let i = 0; i < 12; i++) {
        const ox = (r() - 0.5) * 40 + sw, oy = 8 + Math.pow(r(), 0.8) * 52, rr = 9 + r() * 3;
        ctx.beginPath(); ctx.arc(bx + ox, by + oy, rr, 0, TAU); ctx.fillStyle = '#d8541f'; ctx.fill();
        ctx.beginPath(); ctx.arc(bx + ox - rr * 0.35, by + oy - rr * 0.1, rr * 0.55, 0, TAU); ctx.fillStyle = '#ff9a4a'; ctx.fill();
        ctx.beginPath(); ctx.arc(bx + ox, by + oy, rr, 0, TAU); ctx.strokeStyle = '#2c140a'; ctx.lineWidth = 2; ctx.stroke();
      }
    }
    ctx.restore();
  }
  function shot5(ctx, t) {
    ctx.drawImage(CACHE.bg5, 0, 0);
    drawMax(ctx, 1330, 776, 0.84, t);
  }

  // ---------- Untertitel: unten mittig, Off-Text kursiv ----------
  function subtitle(ctx, t) {
    const s = S.subtitles.find((x) => t >= x.t && t < x.end);
    if (!s) return;
    const tq = q(t); // auch Ein-/Ausblenden auf Zweiern
    const a = clamp(Math.min((tq - s.t + 1 / 12) / 0.17, (s.end - tq) / 0.17));
    ctx.save(); ctx.globalAlpha = a;
    ctx.font = 'italic 400 46px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
    ctx.lineJoin = 'round'; ctx.strokeStyle = 'rgba(18,12,8,0.88)'; ctx.lineWidth = 8;
    ctx.strokeText(s.text, W / 2, 1012); ctx.fillStyle = '#fff8e6'; ctx.fillText(s.text, W / 2, 1012);
    ctx.restore();
  }

  Studio.film({
    async init() {
      IMG.tree = await Studio.loadImage('assets/tree.png');
      IMG.glow = await Studio.loadImage('assets/tree_glow.png');
      IMG.wiese = await Studio.loadImage('assets/wiese.png');
      CACHE.sky1 = sky1(); CACHE.bg2 = bg2(); CACHE.bg4 = bg4(); CACHE.bg5 = bg5();
      globalThis.__CACHE = CACHE; globalThis.__bg5 = bg5; // für tools/export_plates.js (Kulissen-Export für die Zeichenwerkstatt)
    },
    draw(ctx, t) {
      const sh = shot(t);
      if (sh.n === 1) shot1(ctx, t);
      else if (sh.n === 2) shot2(ctx, t);
      else if (sh.n === 3) shot3(ctx, t);
      else if (sh.n === 4) shot4(ctx, t);
      else shot5(ctx, t);
      const tq = q(t), fade = Math.max(1 - tq / 0.7, (tq - (S.DURATION - 0.7)) / 0.6); // Auf-/Abblende auf Zweiern
      if (fade > 0) { ctx.fillStyle = `rgba(5,5,8,${clamp(fade)})`; ctx.fillRect(0, 0, W, H); }
      subtitle(ctx, t);
    },
    post: { paper: 0.14, vignette: 0.22, grain: 0 },
    fadeOut: 0,
  });
})();
