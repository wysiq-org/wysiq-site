/* WysiQ site: verified-build links, catalogue filtering and changelog filtering. */
(function () {
  'use strict';
  document.documentElement.classList.remove('no-js');
  var fr = document.documentElement.lang === 'fr';
  var siteRoot = 'site-config.json';
  var downloads = Array.from(document.querySelectorAll('[data-download]'));
  function safeUrl(value) {
    if (typeof value !== 'string') return false;
    var url = value.trim();
    // Allow explicit https/http release links or same-site relative files only.
    return /^https?:\/\/[^\s]+$/i.test(url) || /^downloads\/[a-zA-Z0-9_./-]+$/.test(url) && !url.includes('..');
  }
  if (downloads.length && typeof fetch === 'function') {
    fetch(siteRoot, { cache: 'no-store' }).then(function(r){if(!r.ok)throw Error('config');return r.json();}).then(function(c){
      downloads.forEach(function(link){
        var id = link.getAttribute('data-download');
        var entry = c && c.downloads && c.downloads[id];
        if (!entry || entry.status !== 'published' || !safeUrl(entry.url)) return;
        link.href = entry.url;
        link.classList.remove('disabled');
        link.removeAttribute('aria-disabled');
        link.removeAttribute('tabindex');
        link.textContent = fr ? 'Télécharger' : 'Download';
        var detail = document.querySelector('[data-download-status="' + id + '"]');
        if (detail) {
          var parts = ['v' + (entry.version || c.product_version || '?')];
          if(entry.published_at) parts.push(entry.published_at);
          if(entry.size) parts.push(entry.size);
          if(entry.sha256) parts.push('SHA-256: ' + entry.sha256);
          detail.textContent = parts.join(' · ');
        }
      });
    }).catch(function(){/* Without an explicit published asset, no download link is shown. */});
  }
  function normalize(text){
    var lower = String(text || '').toLocaleLowerCase();
    return typeof lower.normalize === 'function' ? lower.normalize('NFD').replace(/[\u0300-\u036f]/g,'') : lower;
  }
  var search = document.getElementById('connector-search');
  if (search) {
    var cards = Array.from(document.querySelectorAll('.connector-card'));
    var empty = document.getElementById('connector-empty');
    function filterConnectors(){
      var q = normalize(search.value.trim()), count = 0;
      cards.forEach(function(card){
        var match = normalize(card.dataset.search).includes(q);
        card.hidden = !match;
        if (match) count++;
      });
      if (empty) empty.hidden = count !== 0;
    }
    search.addEventListener('input',filterConnectors);
  }
  var version = document.getElementById('change-version');
  var type = document.getElementById('change-type');
  if (version && type) {
    var sections = Array.from(document.querySelectorAll('[data-release-section]'));
    var count = document.getElementById('change-count');
    function filterChanges(){
      var shown = 0;
      sections.forEach(function(section){
        var rows = Array.from(section.querySelectorAll('tr[data-version]'));
        var any = false;
        rows.forEach(function(row){
          var ok = (version.value === 'all' || row.dataset.version === version.value) &&
                   (type.value === 'all' || row.dataset.type === type.value);
          row.hidden = !ok;
          any = any || ok;
          if(ok) shown++;
        });
        section.hidden = !any;
      });
      if(count) count.textContent = shown + (fr ? ' changements affichés' : ' changes shown');
    }
    version.addEventListener('change', filterChanges);
    type.addEventListener('change', filterChanges);
    filterChanges();
  }
})();
