(() => {
  const mission = document.querySelector('.home .mission');
  if (!mission) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const measureHeader = () => document.documentElement.style.setProperty('--home-header', `${document.querySelector('.top').getBoundingClientRect().bottom}px`);
  measureHeader();
  new ResizeObserver(measureHeader).observe(document.querySelector('.top'));
  const factory = document.querySelector('#how-it-works');
  if (!reduced.matches && 'IntersectionObserver' in window) {
    factory.classList.add('scroll-reveal');
    const observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) {
        factory.classList.add('is-visible');
        observer.disconnect();
      }
    }, {threshold: 0.08});
    observer.observe(factory);
  }
  if (reduced.matches) {
    mission.classList.add('typing-ready');
    return;
  }
  const accessible = document.createElement('span');
  accessible.className = 'sr-only';
  accessible.textContent = mission.textContent;
  const visual = document.createElement('span');
  visual.setAttribute('aria-hidden', 'true');
  while (mission.firstChild) visual.append(mission.firstChild);
  mission.append(accessible, visual);
  const walker = document.createTreeWalker(visual, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) nodes.push(walker.currentNode);
  const chars = [];
  for (const node of nodes) {
    const fragment = document.createDocumentFragment();
    for (const char of Array.from(node.textContent)) {
      const span = document.createElement('span');
      span.className = 'type-char';
      span.textContent = char;
      fragment.append(span);
      chars.push(span);
    }
    node.replaceWith(fragment);
  }
  mission.classList.add('typing-ready');
  let index = 0, due = 0, frame;
  const revealAll = () => {
    cancelAnimationFrame(frame);
    chars.forEach(char => { char.classList.add('typed'); char.classList.remove('cursor'); });
    factory.classList.add('is-visible');
  };
  const type = now => {
    if (!due) due = now + 450;
    if (now >= due && index < chars.length) {
      if (index) chars[index - 1].classList.remove('cursor');
      const char = chars[index++];
      char.classList.add('typed', 'cursor');
      due = now + (/[.!?。！？]/.test(char.textContent) ? 300 : /[,，;]/.test(char.textContent) ? 120 : 32);
    }
    if (index < chars.length) frame = requestAnimationFrame(type);
    else chars.at(-1)?.classList.remove('cursor');
  };
  frame = requestAnimationFrame(type);
  reduced.addEventListener('change', event => { if (event.matches) revealAll(); });
  // Scrolling is always available; do not leave an unfinished intro behind.
  window.addEventListener('scroll', () => { if (scrollY > innerHeight * .25) revealAll(); }, {passive:true});
})();
