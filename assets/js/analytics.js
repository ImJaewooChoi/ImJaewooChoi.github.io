// Count a visible production page once. Use the published path only, without
// the incoming URL's query, fragment, referrer or any browser storage IDs.
(() => {
  if (location.origin !== 'https://imjaewoochoi.github.io' ||
      window.top !== window.self || navigator.webdriver ||
      navigator.doNotTrack === '1' || navigator.globalPrivacyControl) return;
  try {
    if (localStorage.getItem('skipgc') === 't') return;
  } catch { /* Storage can be disabled by the browser. */ }

  const canonical = document.querySelector('link[rel="canonical"]');
  if (!canonical) return;
  const page = new URL(canonical.href);
  if (page.origin !== location.origin) return;

  const count = () => {
    if (document.visibilityState !== 'visible') return;
    document.removeEventListener('visibilitychange', count);
    const pixel = new URL('https://imjaewoochoi.goatcounter.com/count');
    pixel.searchParams.set('p', page.pathname);
    fetch(pixel, {
      method: 'GET', mode: 'no-cors', credentials: 'omit',
      referrerPolicy: 'no-referrer', cache: 'no-store', keepalive: true
    }).catch(() => {});
  };
  document.addEventListener('visibilitychange', count);
  count();
})();
