/* Run in a loaded /scene-gallery/ page, e.g. browser_exec js(file text).
 * No third-party test dependency; throws on a regression and returns evidence.
 */
(() => {
  const checks = [];
  const assert = (condition, name) => {
    if (!condition) throw new Error(name);
    checks.push(name);
  };
  const search = document.querySelector('.sg-search');
  const reset = document.querySelector('.sg-btn');
  const more = document.querySelector('.sg-more');
  assert(!!search && !!reset && !!more, 'gallery initialized');
  reset.click();
  assert(document.querySelectorAll('.sg-card').length === 24, 'first batch has 24 cards');
  while (!more.hidden) {
    const before = document.querySelectorAll('.sg-card').length;
    more.focus();
    more.click();
    const titles = Array.from(document.querySelectorAll('.sg-name'));
    assert(titles.length > before && document.activeElement === titles[before], 'expansion focuses first new card after ' + before);
  }
  assert(document.activeElement !== document.body, 'last expansion retains meaningful focus');
  const input = value => {
    search.value = value;
    search.dispatchEvent(new Event('input', {bubbles: true}));
  };
  input('zzzz-no-match-zzzz');
  assert(document.querySelectorAll('.sg-card').length === 0 && !!document.querySelector('.sg-empty'), 'empty state shown');
  reset.click();
  assert(document.querySelectorAll('.sg-card').length === 24, 'reset restores first batch');
  input('Greek');
  assert(document.querySelectorAll('.sg-card').length > 0, 'search finds scenes across catalogue');
  const trigger = document.querySelector('.sg-name');
  trigger.focus();
  trigger.click();
  const modal = document.querySelector('.sg-modal');
  assert(modal.classList.contains('open') && modal.getAttribute('role') === 'dialog' && modal.getAttribute('aria-modal') === 'true', 'accessible dialog opens');
  assert(modal.contains(document.activeElement) && document.body.style.overflow === 'hidden', 'dialog owns focus and locks background scroll');
  const iframe = modal.querySelector('iframe');
  assert(!iframe || !iframe.getAttribute('src'), 'external video deferred until requested');
  document.dispatchEvent(new KeyboardEvent('keydown', {key: 'Escape', bubbles: true}));
  assert(!modal.classList.contains('open') && document.activeElement === trigger && document.body.style.overflow !== 'hidden', 'Escape closes and restores focus and scroll');
  reset.click();
  assert(document.documentElement.scrollWidth <= innerWidth, 'no document-level horizontal overflow');
  return {checks, passed: checks.length, viewport: {width: innerWidth, height: innerHeight}};
})()
