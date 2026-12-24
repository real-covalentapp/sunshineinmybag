const root = document.documentElement;
root.classList.add('js');

const menu = document.querySelector('.menu'), nav = document.getElementById('nav');
menu.addEventListener('click', () => menu.setAttribute('aria-expanded', nav.classList.toggle('open')));

const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
let paused = false;
try { paused = localStorage.getItem('motion') === 'paused'; } catch (e) {}

// Pause / play everything that moves on its own
const toggle = document.querySelector('.motion');
function setPaused(p) {
  paused = p;
  // let entrance animations finish so nothing is frozen half-visible
  if (p) document.getAnimations().forEach(a => { if (a.effect.getTiming().iterations === 1) a.finish(); });
  root.classList.toggle('paused', p);
  toggle.setAttribute('aria-pressed', p);
  toggle.textContent = p ? 'Play motion' : 'Pause motion';
  try { localStorage.setItem('motion', p ? 'paused' : 'on'); } catch (e) {}
}
toggle.addEventListener('click', () => setPaused(!paused));
if (still) toggle.hidden = true;
if (paused) setPaused(true);

// Scroll reveals
const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { threshold: 0.08 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Home: the hero holds still while care-package items spiral into the logo
const pin = document.querySelector('.pin');
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
let things = [], hero, mark, pinTop = 0;
if (pin && !still) {
  pin.classList.add('on');
  hero = pin.querySelector('.hero');
  mark = pin.querySelector('.mark');
  things = [...pin.querySelectorAll('.things li')].map((el, i) => ({ el, label: el.querySelector('span'), a: (i % 2 ? -20 : 200) * Math.PI / 180 }));
  new ResizeObserver(measure).observe(hero);
  addEventListener('resize', measure);
}
function measure() {
  const head = document.querySelector('.top-row').offsetHeight, h = hero.offsetHeight;
  // a hero taller than the screen pins once its bottom edge is in view
  pinTop = Math.min(head, innerHeight - h);
  pin.style.setProperty('--hero-h', h + 'px');
  pin.style.setProperty('--pin-top', pinTop + 'px');
  drawSwirl();
}
function drawSwirl() {
  if (!things.length) return;
  const box = pin.getBoundingClientRect(), size = mark.offsetHeight;
  if (box.bottom < 0) return;
  const p = clamp((pinTop - box.top) / (box.height - hero.offsetHeight));
  const rx = Math.min(mark.offsetWidth * 0.46, 270), ry = size * 0.62;
  pin.style.setProperty('--thing', clamp(size * 0.5, 58, 100) + 'px');
  let squash = 0;
  things.forEach(({ el, label, a }, i) => {
    const start = i * 0.105, t = clamp((p - start) / 0.32), e = t * t * (3 - 2 * t);
    const angle = a + (i % 2 ? -1 : 1) * e * Math.PI * 2.5, d = 1 - e, drop = clamp((t - 0.78) / 0.22);
    const x = Math.cos(angle) * d * rx;
    const y = Math.sin(angle) * d * ry - size * 0.12 * (1 - drop) + drop * drop * size * 0.2;
    el.style.transform = `translate(${x}px, ${y}px) scale(${(0.4 + 0.6 * clamp(t * 8)) * (1 - 0.62 * e)})`;
    el.firstElementChild.style.transform = `rotate(${(i % 2 ? -1 : 1) * e * 360}deg)`;
    el.style.opacity = t >= 1 ? 0 : clamp(t * 12);
    label.style.opacity = 1 - clamp((t - 0.22) * 6);
    squash = Math.max(squash, Math.sin(clamp((p - start - 0.29) / 0.05) * Math.PI));
  });
  pin.style.setProperty('--sqx', 1 + squash * 0.07);
  pin.style.setProperty('--sqy', 1 - squash * 0.07);
  pin.style.setProperty('--burst', 1 + 0.18 * clamp((p - 0.93) / 0.07));
}

// Progress line and photo parallax
const frames = document.querySelectorAll('.hero .frame');
function onScroll() {
  const max = root.scrollHeight - innerHeight;
  root.style.setProperty('--scroll', max > 0 ? scrollY / max : 0);
  if (!still && !paused) frames.forEach((f, i) => f.style.setProperty('--par', Math.min(scrollY, 250) * (i ? -0.04 : 0.02) + 'px'));
  drawSwirl();
}
addEventListener('scroll', onScroll, { passive: true });
addEventListener('resize', onScroll);
onScroll();

// Drifting hearts, sparkles and suns; they shy away from the pointer
document.querySelectorAll('.petals').forEach(cv => {
  const ctx = cv.getContext('2d'), mouse = { x: -999, y: -999 };
  const colors = ['#F08CAE', '#F8BFD0', '#A8195A', '#F6C453'];
  let w, h, bits = [], visible = true;
  function size() {
    const d = Math.min(devicePixelRatio, 2);
    w = cv.clientWidth; h = cv.clientHeight;
    cv.width = w * d; cv.height = h * d; ctx.setTransform(d, 0, 0, d, 0, 0);
    bits = Array.from({ length: Math.min(60, w / 22 | 0) }, () => ({
      x: Math.random() * w, y: Math.random() * h, s: 4 + Math.random() * 8, v: 0.15 + Math.random() * 0.4,
      a: Math.random() * 6.3, k: Math.random() * 3 | 0, c: colors[Math.random() * 4 | 0]
    }));
  }
  function draw(b) {
    const s = b.s;
    ctx.save(); ctx.translate(b.x, b.y); ctx.rotate(Math.sin(b.a) * 0.5); ctx.fillStyle = b.c; ctx.globalAlpha = 0.6; ctx.beginPath();
    if (b.k === 0) { // heart
      ctx.moveTo(0, s * 0.8); ctx.bezierCurveTo(-s * 1.4, -s * 0.2, -s * 0.6, -s, 0, -s * 0.3);
      ctx.bezierCurveTo(s * 0.6, -s, s * 1.4, -s * 0.2, 0, s * 0.8);
    } else if (b.k === 1) { // sparkle
      ctx.moveTo(0, -s);
      [[s, 0], [0, s], [-s, 0], [0, -s]].forEach(([x, y]) => ctx.quadraticCurveTo(0, 0, x, y));
    } else ctx.arc(0, 0, s * 0.45, 0, 6.3);
    ctx.fill(); ctx.restore();
  }
  function frame() {
    if (visible && !paused) {
      ctx.clearRect(0, 0, w, h);
      bits.forEach(b => {
        b.y -= b.v; b.a += 0.012; b.x += Math.sin(b.a) * 0.3;
        const dx = b.x - mouse.x, dy = b.y - mouse.y, d = Math.hypot(dx, dy);
        if (d < 110 && d > 0) { b.x += dx / d * 2.5; b.y += dy / d * 2.5; }
        if (b.y < -20) { b.y = h + 20; b.x = Math.random() * w; }
        draw(b);
      });
    }
    requestAnimationFrame(frame);
  }
  new IntersectionObserver(([e]) => visible = e.isIntersecting).observe(cv);
  new ResizeObserver(() => { size(); bits.forEach(draw); }).observe(cv);
  cv.parentElement.addEventListener('pointermove', e => {
    const r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top;
  });
  if (!still) frame();
});
