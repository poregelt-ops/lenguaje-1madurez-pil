// Escenas para las cápsulas audiovisuales de Comunicación y Lenguaje L1 · Primer año · Básico por Madurez (EducaGuate).
// Requiere video-motor.js. Cada escena recibe (c, p, t, U, d): p = avance 0–1 de la escena, t = segundos, d = datos de la escena.
(function(){
const EMO = '"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji",sans-serif';
const F = (w, s) => w + ' ' + s + 'px "Helvetica Neue", Arial, sans-serif';
function emo(c, e, x, y, s, a){ if(a <= 0) return; c.save(); c.globalAlpha = Math.min(1, a); c.font = s + 'px ' + EMO; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(e, x, y); c.restore(); }
function txt(c, t, x, y, font, col, align){ c.font = font; c.fillStyle = col; c.textAlign = align || 'left'; c.textBaseline = 'middle'; c.fillText(t, x, y); c.textAlign = 'left'; }
function fit(c, t, x, y, peso, size, max, col, align){ let k = size; c.font = F(peso, k); while(k > 16 && c.measureText(t).width > max){ k--; c.font = F(peso, k); } txt(c, t, x, y, F(peso, k), col, align); }
function caja(c, U, x, y, w, h, r, fill, stroke){ U.round(c, x, y, w, h, r); c.fillStyle = fill; c.fill(); if(stroke){ c.lineWidth = 3; c.strokeStyle = stroke; c.stroke(); } }
function chip(c, U, x, y, t, bg, fg, size){ c.font = F(800, size || 24); const w = c.measureText(t).width + 36, h = (size || 24) * 1.9; caja(c, U, x, y - h / 2, w, h, h / 2, bg); txt(c, t, x + 18, y + 1, F(800, size || 24), fg); return w; }
function entra(p, a, b){ const q = Math.max(0, Math.min(1, (p - a) / (b - a))); return 1 - Math.pow(1 - q, 3); }

const PSI = {
 portada(c, p, t, U, d){
  const C = U.C, a = entra(p, 0, .15);
  c.globalAlpha = a;
  chip(c, U, 70, 170, d.sub, C.OR, C.NAVY, 24);
  fit(c, d.l1, 70, 275, 800, 78, 660, C.NAVY);
  fit(c, d.l2, 70, 365, 800, 78, 660, C.BLUE);
  fit(c, d.tag, 72, 445, 600, 34, 660, C.INK);
  c.globalAlpha = 1;
  const cx = 960, cy = 360 + Math.sin(t * 2.4) * 8;
  c.save(); c.globalAlpha = .12 * a; c.fillStyle = C.BLUE; c.beginPath(); c.arc(cx, cy, 200, 0, 7); c.fill(); c.restore();
  emo(c, d.emo, cx, cy, 220, a);
  const NB = d.bolas == null ? 5 : d.bolas;
  for(let i = 0; i < NB; i++){
   const k = entra(p, .2 + i * .12, .3 + i * .12); if(k <= 0) continue;
   const ang = -Math.PI / 2 + i * 2 * Math.PI / NB + t * .25, r = 230;
   const x = cx + Math.cos(ang) * r, y = cy + Math.sin(ang) * r;
   c.save(); c.globalAlpha = k; c.fillStyle = i % 2 ? C.OR : C.NAVY; c.beginPath(); c.arc(x, y, 34 * k, 0, 7); c.fill();
   txt(c, String(i + 1), x, y + 2, F(800, 34), i % 2 ? C.NAVY : '#fff', 'center'); c.restore();
  }
 },
 mito(c, p, t, U, d){
  const C = U.C, a = entra(p, 0, .12);
  // Tarjeta del mito
  c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 30);
  caja(c, U, 60, 125, 560, 440, 26, C.NAVY);
  chip(c, U, 90, 172, (d.etiqueta || 'MITO') + (d.n ? ' ' + d.n : ''), C.OR, C.NAVY, 24);
  emo(c, d.emo, 250, 300, 120, 1);
  d.mito.forEach((l, i) => fit(c, l, 340, 430 + i * 46, 700, 34, 500, '#fff', 'center'));
  c.restore();
  // Sello FALSO
  const s = entra(p, .16, .24);
  if(s > 0){
   c.save(); c.translate(468, 300); c.rotate(-.2); const k = 1.8 - .8 * s; c.scale(k, k); c.globalAlpha = s;
   const st = d.sello || 'FALSO', fs = st.length > 6 ? 42 : 56; c.font = F(900, fs); const sw = Math.max(240, c.measureText(st).width + 50);
   c.lineWidth = 7; c.strokeStyle = d.selloColor === 'verde' ? C.GREEN : C.RED; U.round(c, -sw / 2, -42, sw, 84, 14); c.stroke();
   c.fillStyle = 'rgba(255,255,255,.92)'; c.fill();
   txt(c, st, 0, 3, F(900, fs), d.selloColor === 'verde' ? C.GREEN : C.RED, 'center'); c.restore();
  }
  // Evidencia
  const h = entra(p, .26, .34);
  c.globalAlpha = h; txt(c, d.titEvid || 'Lo que dice la evidencia', 660, 160, F(800, 32), C.BLUE); c.globalAlpha = 1;
  d.evid.forEach((e, i) => {
   const k = entra(p, .32 + i * .22, .42 + i * .22); if(k <= 0) return;
   c.save(); c.globalAlpha = k; c.translate((1 - k) * 40, 0);
   const y = 205 + i * 175;
   caja(c, U, 660, y, 580, 150, 20, '#fff', C.GR);
   c.fillStyle = C.OR; c.fillRect(660, y + 14, 8, 122);
   emo(c, e[0], 720, y + 75, 54, 1);
   fit(c, e[1], 772, y + 55, 700, 26, 448, C.NAVY);
   fit(c, e[2], 772, y + 97, 600, 26, 448, C.INK);
   c.restore();
  });
 },
 metodo(c, p, t, U, d){
  const C = U.C, n = d.pasos.length, w = 196, gap = 42, x0 = (1280 - (n * w + (n - 1) * gap)) / 2, y = 250;
  d.pasos.forEach((s, i) => {
   const k = entra(p, .08 + i * .14, .18 + i * .14), x = x0 + i * (w + gap);
   if(i > 0){ c.save(); c.globalAlpha = k; c.strokeStyle = C.OR; c.lineWidth = 6; c.beginPath(); c.moveTo(x - gap + 6, y + 90); c.lineTo(x - 10, y + 90); c.stroke();
    c.fillStyle = C.OR; c.beginPath(); c.moveTo(x - 6, y + 90); c.lineTo(x - 18, y + 80); c.lineTo(x - 18, y + 100); c.fill(); c.restore(); }
   c.save(); c.globalAlpha = .25 + .75 * k; c.translate(0, (1 - k) * 24);
   caja(c, U, x, y, w, 180, 22, k > .5 ? C.NAVY : '#fff', C.NAVY);
   emo(c, s[0], x + w / 2, y + 68, 62, 1);
   fit(c, s[1], x + w / 2, y + 140, 800, 28, w - 16, k > .5 ? '#fff' : C.NAVY, 'center');
   c.restore();
  });
  const f = entra(p, .82, .92);
  c.globalAlpha = f; fit(c, d.nota || 'Si otros lo repiten y obtienen lo mismo, la evidencia se fortalece.', 640, 520, 700, 30, 1120, C.BLUE, 'center'); c.globalAlpha = 1;
 },
 tarjetas(c, p, t, U, d){
  const C = U.C, n = d.cards.length, filas = n > 4 ? 2 : 1, cols = Math.ceil(n / filas), gap = 22;
  const w = (1160 - gap * (cols - 1)) / cols, h = filas === 2 ? 220 : 400, y0 = filas === 2 ? 118 : 140;
  d.cards.forEach((k, i) => {
   const a = entra(p, .04 + i * (.7 / n), .14 + i * (.7 / n)); if(a <= 0) return;
   const x = 60 + (i % cols) * (w + gap), y = y0 + Math.floor(i / cols) * (h + gap);
   const on = d.foco && i === Math.min(n - 1, Math.floor(Math.max(0, p - .04) / (.7 / n)));
   c.save(); c.globalAlpha = a; c.translate(0, (1 - a) * 26);
   caja(c, U, x, y, w, h, 22, on ? C.NAVY : '#fff', on ? C.OR : C.BLUE);
   const cx = x + w / 2, top = filas === 2 ? y + 62 : y + 100;
   emo(c, k[0], cx, top, filas === 2 ? 66 : 96, 1);
   fit(c, k[1], cx, top + (filas === 2 ? 66 : 100), 800, filas === 2 ? 28 : 32, w - 30, on ? '#fff' : C.NAVY, 'center');
   (k.slice(2)).forEach((l, j) => fit(c, l, cx, top + (filas === 2 ? 104 : 150) + j * 34, 600, 23, w - 30, on ? '#dbe6ff' : C.INK, 'center'));
   c.restore();
  });
 },
 comparar(c, p, t, U, d){
  const C = U.C;
  [d.izq, d.der].forEach((L, s) => {
   const a = entra(p, .03 + s * .38, .13 + s * .38); if(a <= 0) return;
   const x = s ? 670 : 60, col = s ? C.OR : C.BLUE;
   c.save(); c.globalAlpha = a;
   caja(c, U, x, 120, 550, 470, 24, '#fff', col);
   U.round(c, x, 120, 550, 90, 24); c.fillStyle = col; c.fill(); c.fillRect(x, 170, 550, 40);
   emo(c, L.emo, x + 56, 165, 54, 1);
   fit(c, L.t, x + 100, 166, 800, 34, 430, s ? C.NAVY : '#fff');
   L.items.forEach((it, i) => {
    const b = entra(p, .1 + s * .38 + i * .08, .18 + s * .38 + i * .08); if(b <= 0) return;
    c.globalAlpha = a * b; c.fillStyle = col; c.beginPath(); c.arc(x + 40, 262 + i * 78, 9, 0, 7); c.fill();
    fit(c, it, x + 62, 263 + i * 78, 600, 27, 470, C.NAVY);
   });
   c.restore();
  });
  const v = entra(p, .4, .48); if(v > 0){ c.save(); c.globalAlpha = v; c.fillStyle = C.NAVY; c.beginPath(); c.arc(640, 355, 32, 0, 7); c.fill(); txt(c, d.vs || 'vs', 640, 357, F(900, 24), '#fff', 'center'); c.restore(); }
 },
 definicion(c, p, t, U, d){
  const C = U.C, a = entra(p, 0, .12);
  c.save(); c.globalAlpha = a;
  c.fillStyle = C.GR; c.beginPath(); c.arc(250, 330, 160, 0, 7); c.fill();
  emo(c, d.emo, 250, 330 + Math.sin(t * 2) * 6, 170, 1);
  chip(c, U, 470, 170, d.termino, C.NAVY, '#fff', 30);
  c.restore();
  d.lineas.forEach((l, i) => { const b = entra(p, .12 + i * .1, .22 + i * .1); if(b <= 0) return; c.globalAlpha = b; fit(c, l, 470, 255 + i * 50, 700, 34, 740, C.NAVY); c.globalAlpha = 1; });
  if(d.ejemplo){ const b = entra(p, .5, .6); if(b > 0){ c.save(); c.globalAlpha = b; const y = 255 + d.lineas.length * 50 + 20; caja(c, U, 470, y, 750, 110, 18, '#FFF1E0'); c.fillStyle = C.OR; c.fillRect(470, y + 12, 8, 86);
   txt(c, 'Ejemplo', 498, y + 30, F(800, 22), C.OR); fit(c, d.ejemplo[0], 498, y + 62, 600, 25, 700, C.INK); if(d.ejemplo[1]) fit(c, d.ejemplo[1], 498, y + 92, 600, 25, 700, C.INK); c.restore(); } }
 },
 dato(c, p, t, U, d){
  const C = U.C, a = entra(p, 0, .15);
  emo(c, d.emo, 1010, 340 + Math.sin(t * 2.2) * 8, 200, a);
  c.globalAlpha = a; fit(c, d.cifra, 80, 250, 900, 120, 820, C.OR); c.globalAlpha = 1;
  d.lineas.forEach((l, i) => { const b = entra(p, .15 + i * .12, .25 + i * .12); if(b <= 0) return; c.globalAlpha = b; fit(c, l, 84, 360 + i * 52, i ? 600 : 800, i ? 30 : 38, 800, i ? C.INK : C.NAVY); c.globalAlpha = 1; });
 },
 cierre(c, p, t, U, d){
  const C = U.C;
  d.ruta.forEach((r, i) => {
   const k = entra(p, .05 + i * .14, .16 + i * .14); if(k <= 0) return;
   const x = 90 + i * 380;
   c.save(); c.globalAlpha = k; c.translate(0, (1 - k) * 30);
   caja(c, U, x, 140, 340, 170, 22, '#fff', C.BLUE);
   emo(c, r[0], x + 170, 200, 64, 1);
   fit(c, r[1], x + 170, 272, 800, 27, 310, C.NAVY, 'center');
   c.restore();
  });
  const k = entra(p, .55, .68);
  if(k > 0){
   c.save(); c.globalAlpha = k;
   caja(c, U, 240, 370, 800, 150, 75, C.OR);
   emo(c, d.emo, 340, 446, 84, 1);
   fit(c, d.frase, 712, 448, 900, 52, 600, C.NAVY, 'center');
   c.restore();
  }
 }
};
window.PSI = PSI;
window.psiEscenas = function(D){
 window.EAV_CFG = {semana: D.semana, curso: 'Comunicación y Lenguaje L1 · Primer año · Básico por Madurez', titulos: D.esc.map(e => e.titulo), subs: D.esc.map(e => e.sub),
  escenas: D.esc.map(e => (c, p, t, U) => PSI[e.tipo](c, p, t, U, e))};
};
})();
