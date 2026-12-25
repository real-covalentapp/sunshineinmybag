document.documentElement.classList.add('js');

const menu = document.querySelector('.menu'), nav = document.getElementById('nav');
function setMenu(open) {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', open);
  menu.textContent = open ? 'Close' : 'Menu';
}
menu.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
nav.addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); menu.focus(); } });

// Partner logo bar: a pause control, as well as pausing on hover and keyboard focus
const pause = document.querySelector('.pause');
if (pause) pause.addEventListener('click', () => {
  pause.textContent = document.querySelector('.bar').classList.toggle('paused') ? 'Play' : 'Pause';
});

// Ease sections in as they are reached. Only what starts below the screen is ever hidden.
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const seen = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.remove('wait'); seen.unobserve(e.target); }
  }), { rootMargin: '0px 0px -7% 0px' });
  const groups = '.impact h2, .impact li, .work h2, .steps li, .photo, .inside h2, .inside dl div, .words p, .words footer, .club p, .feature > *, .seen, .give .wrap > *';
  document.querySelectorAll(groups + ', main .line').forEach(el => {
    if (el.closest('.page-head') || el.getBoundingClientRect().top < innerHeight) return;
    if (!el.matches('.line')) {
      el.classList.add('rise');
      if (el.matches('li, dl div')) el.style.setProperty('--d', [...el.parentElement.children].indexOf(el) * 0.09 + 's');
    }
    el.classList.add('wait');
    seen.observe(el);
  });
}
