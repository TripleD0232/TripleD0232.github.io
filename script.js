/**
 * Scroll-triggered fade-in animations using IntersectionObserver.
 */
document.addEventListener('DOMContentLoaded', () => {
  // Fade-in sections on scroll
  const fadeSections = document.querySelectorAll('.fade-section');

  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            observer.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.12,
        rootMargin: '0px 0px -40px 0px',
      }
    );

    fadeSections.forEach((section) => observer.observe(section));
  } else {
    // Fallback: show everything immediately
    fadeSections.forEach((section) => section.classList.add('visible'));
  }
});

/**
 * Email button: assemble the address only when the visitor uses the link,
 * so the full address never appears in the page source.
 */
document.addEventListener('DOMContentLoaded', () => {
  const reverse = (s) => s.split('').reverse().join('');
  document.querySelectorAll('.email-link').forEach((link) => {
    const address = () => reverse(link.dataset.u) + '\u0040' + reverse(link.dataset.d);
    const arm = () => { link.href = 'mailto:' + address(); };
    // Set the real href on hover/focus so "copy email address" also works.
    link.addEventListener('mouseenter', arm);
    link.addEventListener('focus', arm);
    link.addEventListener('click', arm);
  });
});

/**
 * Night mode toggle: flips between light and dark and remembers the choice.
 */
document.addEventListener('DOMContentLoaded', () => {
  const button = document.querySelector('.theme-toggle');
  if (!button) return;
  const root = document.documentElement;
  const systemDark = window.matchMedia('(prefers-color-scheme: dark)');
  const isDark = () => root.dataset.theme ? root.dataset.theme === 'dark' : systemDark.matches;
  button.addEventListener('click', () => {
    const next = isDark() ? 'light' : 'dark';
    root.dataset.theme = next;
    try { localStorage.setItem('theme', next); } catch (e) {}
  });
});

/**
 * Banner: invisible at the top of the page, frosted once scrolled. On About, the name on the left
 * shows only after the big one has scrolled away.
 */
document.addEventListener('DOMContentLoaded', () => {
  const nav = document.querySelector('.site-nav');
  const name = document.querySelector('.intro .name');
  if (!nav) return;
  const update = () => {
    nav.classList.toggle('lifted', window.scrollY > 8);
    if (name) nav.classList.toggle('scrolled', name.getBoundingClientRect().bottom < nav.offsetHeight);
  };
  window.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
});
