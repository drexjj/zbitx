// zBitx website: the hero background, an oscilloscope screen with a
// graticule, a sweeping SSB voice envelope and a CW trace keying "CQ".
(function () {
  const c = document.getElementById('scope');
  if (!c || !c.getContext) return;
  const ctx = c.getContext('2d');
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // CQ in Morse: -.-. --.-  (1 = key down, 0 = key up, one unit each)
  const cq = '1110101110100000111011101011100000000000'.split('').map(Number);
  let w, h, dpr;

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = c.width = Math.floor(c.clientWidth * dpr);
    h = c.height = Math.floor(c.clientHeight * dpr);
  }

  function grid() {
    const step = 48 * dpr;
    ctx.lineWidth = 1;
    ctx.strokeStyle = 'rgba(210,230,176,.07)';
    ctx.beginPath();
    for (let x = (w / 2) % step; x < w; x += step) { ctx.moveTo(x, 0); ctx.lineTo(x, h); }
    for (let y = (h / 2) % step; y < h; y += step) { ctx.moveTo(0, y); ctx.lineTo(w, y); }
    ctx.stroke();
    ctx.strokeStyle = 'rgba(210,230,176,.14)';
    ctx.beginPath(); ctx.moveTo(0, h * .38); ctx.lineTo(w, h * .38); ctx.moveTo(0, h * .78); ctx.lineTo(w, h * .78); ctx.stroke();
  }

  // a voice-like envelope: a few slow syllables
  function env(x, t) {
    const s = Math.sin(x * .004 - t * .9) * .5 + .5;
    const syl = Math.max(0, Math.sin(x * .011 - t * 1.7)) ** 2;
    return .15 + .85 * s * syl;
  }

  function trace(fn, glow, color, width) {
    ctx.save();
    ctx.shadowColor = glow; ctx.shadowBlur = 14 * dpr;
    ctx.strokeStyle = color; ctx.lineWidth = width * dpr;
    ctx.beginPath();
    for (let x = 0; x <= w; x += 2) {
      const y = fn(x);
      x ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
    ctx.restore();
  }

  function frame(t) {
    t /= 1000;
    ctx.clearRect(0, 0, w, h);
    grid();
    const mid = h * .38, amp = h * .2;
    // SSB: a fast carrier inside the moving voice envelope
    trace(x => mid + Math.sin(x * .18 * (1 / dpr) * 2 + t * 9) * amp * env(x / dpr, t),
      'rgba(210,230,176,.45)', 'rgba(210,230,176,.4)', 1);
    // CW: keyed square-edged tone scrolling left
    const unit = 22 * dpr, base = h * .78, a = h * .07;
    trace(x => {
      const i = Math.floor((x + t * 60 * dpr) / unit) % cq.length;
      return base - (cq[i] ? a * Math.sin(x * .9 / dpr) : 0);
    }, 'rgba(255,91,31,.8)', 'rgba(255,122,64,.75)', 1.2);
    if (!still) requestAnimationFrame(frame);
  }

  window.addEventListener('resize', () => { clearTimeout(window._rs); window._rs = setTimeout(resize, 150); });
  resize();
  requestAnimationFrame(frame);
})();
