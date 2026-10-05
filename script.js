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
