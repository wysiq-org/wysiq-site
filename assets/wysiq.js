/* WysiQ site — no tracker, no third-party code.
   1. Catalogue counters refreshed from data/catalog-stats.json (pages also carry the build-time values).
   2. Template filters, release filters, verified downloads, video list (kept from the previous site). */
(() => {
  'use strict';
  const lang = document.documentElement.lang || 'en';
  const T = {
    fr: { templates: ' modèles affichés', changes: ' changements affichés', download: 'Télécharger', noVideos: 'Les démonstrations vidéo seront publiées après leur enregistrement.', pending: 'Qualification en cours' },
    en: { templates: ' templates shown', changes: ' changes shown', download: 'Download', noVideos: 'Demonstration videos will be posted after recording.', pending: 'Qualification in progress' },
    de: { templates: ' Vorlagen angezeigt', changes: ' Änderungen angezeigt', download: 'Herunterladen', noVideos: 'Videos werden nach der Aufnahme veröffentlicht.', pending: 'Qualifizierung läuft' },
    es: { templates: ' plantillas mostradas', changes: ' cambios mostrados', download: 'Descargar', noVideos: 'Los vídeos se publicarán después de su grabación.', pending: 'Cualificación en curso' },
    it: { templates: ' modelli mostrati', changes: ' modifiche visualizzate', download: 'Scarica', noVideos: 'I video saranno pubblicati dopo la registrazione.', pending: 'Qualificazione in corso' }
  }[lang] || {};
  const fmt = n => new Intl.NumberFormat(lang).format(n);

  // 1. Counters. A null value means "not measured yet": never replaced by a guess.
  const statEls = document.querySelectorAll('[data-stat]');
  if (statEls.length) {
    fetch('data/catalog-stats.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : null).then(stats => {
      if (!stats || !stats.counters) return;
      statEls.forEach(el => {
        const c = stats.counters[el.dataset.stat];
        if (!c) return;
        const box = el.closest('[data-stat-box]');
        if (c.value === null || c.value === undefined) {
          el.textContent = '—';
          if (box) box.classList.add('pending');
          return;
        }
        const of = el.querySelector('small');
        el.textContent = fmt(c.value);
        if (of) el.append(' ', of);
        if (box) box.classList.remove('pending');
      });
      const fill = document.querySelector('[data-goal-fill]');
      const q = stats.counters.qualified_producers;
      if (fill && q && typeof q.value === 'number') {
        const target = stats.target_producers || 1000;
        fill.style.width = Math.min(100, 100 * q.value / target) + '%';
      }
    }).catch(() => { /* keep the build-time figures */ });
  }

  // Shared keyword normalisation
  const norm = s => String(s || '').toLocaleLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

  // HTML guides: client-side search, no backend or extra library needed.
  const guideSearch = document.querySelector('#guide-search');
  if (guideSearch) {
    const items = [...document.querySelectorAll('[data-guide-item]')];
    const groups = [...document.querySelectorAll('[data-guide-group]')];
    const count = document.querySelector('#guide-count');
    const empty = document.querySelector('#guide-empty');
    const suffix = {
      fr: ' rubriques disponibles', en: ' available topics', de: ' verfügbare Themen',
      es: ' temas disponibles', it: ' argomenti disponibili'
    }[lang] || ' available topics';
    const filter = () => {
      const q = norm(guideSearch.value.trim());
      let n = 0;
      for (const item of items) {
        const ok = norm(item.dataset.search).includes(q);
        item.hidden = !ok;
        if (ok) n++;
      }
      for (const group of groups) group.hidden = !group.querySelector('[data-guide-item]:not([hidden])');
      if (count) count.textContent = n + suffix;
      if (empty) empty.hidden = n !== 0;
    };
    guideSearch.addEventListener('input', filter);
    filter();
  }

  // 2a. Template filters
  const search = document.querySelector('#tpl-search');
  const region = document.querySelector('#tpl-region');
  const sector = document.querySelector('#tpl-sector');
  if (search && region && sector) {
    const cards = [...document.querySelectorAll('.tpl')];
    const out = document.querySelector('#tpl-count');
    const empty = document.querySelector('#tpl-empty');
    const update = () => {
      const q = norm(search.value.trim()); let n = 0;
      for (const c of cards) {
        const ok = (region.value === 'all' || c.dataset.region === region.value) && (sector.value === 'all' || c.dataset.sector === sector.value) && norm(c.dataset.search).includes(q);
        c.hidden = !ok; if (ok) n++;
      }
      if (out) out.textContent = n + (T.templates || '');
      if (empty) empty.hidden = n !== 0;
    };
    search.addEventListener('input', update);
    region.addEventListener('change', update);
    sector.addEventListener('change', update);
    update();
  }

  // 2b. Release filters
  const rel = document.querySelector('#change-version');
  const typ = document.querySelector('#change-type');
  if (rel && typ) {
    const sections = [...document.querySelectorAll('.release[data-version]')];
    const out = document.querySelector('#change-count');
    const update = () => {
      let n = 0;
      for (const s of sections) {
        const v = rel.value === 'all' || rel.value === s.dataset.version; let vis = 0;
        for (const it of s.querySelectorAll('[data-change-type]')) {
          const ok = v && (typ.value === 'all' || typ.value === it.dataset.changeType);
          it.hidden = !ok; if (ok) { vis++; n++; }
        }
        s.hidden = !vis;
      }
      if (out) out.textContent = n + (T.changes || '');
    };
    rel.addEventListener('change', update); typ.addEventListener('change', update); update();
  }

  // 2c. Downloads: active only with status=published, an https (or same-site downloads/) URL and a full SHA-256.
  const dls = [...document.querySelectorAll('[data-download]')];
  const safeUrl = x => typeof x === 'string' && (/^https:\/\/[^\s]+$/i.test(x) || (/^downloads\/[a-zA-Z0-9_./-]+$/.test(x) && !x.includes('..')));
  if (dls.length) {
    fetch('site-config.json', { cache: 'no-store' }).then(r => { if (!r.ok) throw Error('config'); return r.json(); }).then(cfg => {
      dls.forEach(el => {
        const e = cfg.downloads && cfg.downloads[el.dataset.download];
        if (!e || e.status !== 'published' || !safeUrl(e.url) || !/^[a-f\d]{64}$/i.test(e.sha256 || '')) return;
        el.href = e.url; el.textContent = T.download || 'Download';
        el.removeAttribute('aria-disabled'); el.removeAttribute('tabindex'); el.classList.remove('is-disabled');
        const st = document.querySelector('[data-download-status="' + el.dataset.download + '"]');
        if (st) { st.textContent = [e.version ? 'v' + e.version : '', e.published_at || '', e.size || '', 'SHA-256 ' + e.sha256].filter(Boolean).join(' | '); st.style.color = 'var(--ok)'; }
      });
    }).catch(() => { /* unpublished: no link, never a guessed URL */ });
  }

  // 2d. Videos listed from videos/index.json
  const vroot = document.querySelector('#videos');
  if (vroot) {
    const para = s => { const p = document.createElement('p'); p.className = 'empty-state'; p.textContent = s; return p; };
    fetch('videos/index.json', { cache: 'no-store' }).then(r => r.ok ? r.json() : { files: [] }).then(async j => {
      const files = Array.isArray(j) ? j : j.files || [];
      const list = files.filter(x => /^[\w. -]+\.(mp4|webm)$/i.test(x)).sort();
      if (!list.length) { vroot.append(para(T.noVideos || '')); return; }
      const grid = document.createElement('div'); grid.className = 'video-grid';
      for (const file of list) {
        const base = file.replace(/\.(mp4|webm)$/i, '');
        const meta = [base + '.' + lang + '.txt', base + '.en.txt', base + '.txt'].find(x => files.includes(x));
        const poster = ['jpg', 'jpeg', 'png', 'webp'].map(e => base + '.' + e).find(x => files.includes(x));
        let text = '';
        if (meta) { try { const r = await fetch('videos/' + encodeURIComponent(meta)); if (r.ok) text = await r.text(); } catch (_) { /* optional */ } }
        const lines = text.trim().split(/\r?\n/);
        const card = document.createElement('article');
        const v = document.createElement('video'); v.controls = true; v.preload = 'metadata'; v.playsInline = true; v.src = 'videos/' + encodeURIComponent(file);
        if (poster) v.poster = 'videos/' + encodeURIComponent(poster);
        const h = document.createElement('h3'); h.textContent = lines[0] || base.replace(/^\d+[-_. ]*/, '').replace(/[-_]/g, ' ');
        card.append(v, h);
        if (lines.length > 1) card.append(para(lines.slice(1).join('\n').trim()));
        grid.append(card);
      }
      vroot.append(grid);
    }).catch(() => vroot.append(para(T.noVideos || '')));
  }
})();
