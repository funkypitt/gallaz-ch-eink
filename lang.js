// Opens the page in the visitor's language when it exists here.
// Only the home page (English) redirects, and never against a choice
// made with the language links.
(function () {
  var pages = { en: 'index.html', fr: 'fr.html', de: 'de.html', es: 'es.html', pt: 'pt.html', ru: 'ru.html' };
  var KEY = 'apps-lang';

  function stored() {
    try { return localStorage.getItem(KEY); } catch (e) { return null; }
  }

  // A click on a language link is a choice: remember it.
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a.lang');
    if (!a) return;
    try { localStorage.setItem(KEY, a.getAttribute('hreflang')); } catch (e) {}
  });

  if (document.documentElement.lang !== 'en') return;

  var want = stored();
  if (!pages[want]) {
    // Coming from another page of this site (a language link, storage
    // refused): stay where the visitor asked to be.
    try {
      if (document.referrer && new URL(document.referrer).host === location.host &&
          new URL(document.referrer).pathname.indexOf('/gallaz-ch-eink/') === 0) return;
    } catch (e) {}
    var list = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || 'en'];
    want = 'en';
    for (var i = 0; i < list.length; i++) {
      var code = String(list[i]).toLowerCase().split('-')[0];
      if (pages[code]) { want = code; break; }
    }
  }
  if (want !== 'en') location.replace(pages[want] + location.search + location.hash);
})();
