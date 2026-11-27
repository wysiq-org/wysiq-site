/* WysiQ World — zero-tracker interactions: catalogue filters, release filters, verified downloads and video listing. */
(()=>{
  'use strict';
  const lang=document.documentElement.lang||'en';
  const label={
    fr:{templates:' modèles affichés',changes:' changements affichés',download:'Télécharger',noVideos:'Les démonstrations vidéo seront publiées après leur enregistrement.'},
    en:{templates:' templates shown',changes:' changes shown',download:'Download',noVideos:'Demonstration videos will be posted after recording.'},
    de:{templates:' Vorlagen angezeigt',changes:' Änderungen angezeigt',download:'Herunterladen',noVideos:'Videos werden nach der Aufnahme veröffentlicht.'},
    es:{templates:' plantillas mostradas',changes:' cambios mostrados',download:'Descargar',noVideos:'Los vídeos se publicarán después de su grabación.'},
    it:{templates:' modelli mostrati',changes:' modifiche visualizzate',download:'Scarica',noVideos:'I video saranno pubblicati dopo la registrazione.'}
  }[lang]||{templates:' templates shown',changes:' changes shown',download:'Download',noVideos:'Videos are coming.'};
  const normalize=s=>String(s||'').toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const search=document.querySelector('#store-search');
  const region=document.querySelector('#store-region');
  const sector=document.querySelector('#store-sector');
  if(search&&region&&sector){
    const cards=[...document.querySelectorAll('.store-card')];const out=document.querySelector('#store-count');const empty=document.querySelector('#store-empty');
    const update=()=>{
      const q=normalize(search.value.trim());let count=0;
      for(const card of cards){
        const ok=(region.value==='all'||card.dataset.region===region.value)&&(sector.value==='all'||card.dataset.sector===sector.value)&&normalize(card.dataset.search).includes(q);
        card.hidden=!ok;if(ok)count++;
      }
      if(out)out.textContent=count+label.templates;
      if(empty)empty.hidden=count!==0;
    };
    [search,region,sector].forEach(el=>el.addEventListener(el===search?'input':'change',update));
    const q=new URLSearchParams(location.search); // pre-filterable, stable links for future country pages
    if(q.has('country')&&[...region.options].some(x=>x.value===q.get('country')))region.value=q.get('country');
    if(q.has('sector')&&[...sector.options].some(x=>x.value===q.get('sector')))sector.value=q.get('sector');
    update();
  }
  const releaseSelect=document.querySelector('#change-version');const typeSelect=document.querySelector('#change-type');
  if(releaseSelect&&typeSelect){
    const sections=[...document.querySelectorAll('.release[data-version]')];const out=document.querySelector('#change-count');
    const update=()=>{
      let count=0;
      for(const section of sections){
        const showVersion=releaseSelect.value==='all'||releaseSelect.value===section.dataset.version;
        let visible=0;
        for(const item of section.querySelectorAll('[data-change-type]')){
          const ok=showVersion&&(typeSelect.value==='all'||typeSelect.value===item.dataset.changeType);
          item.hidden=!ok;
          if(ok){visible++;count++}
        }
        section.hidden=!visible;
      }
      if(out)out.textContent=count+label.changes;
    };
    [releaseSelect,typeSelect].forEach(el=>el.addEventListener('change',update));update();
  }
  const downloads=[...document.querySelectorAll('[data-download]')];
  // A release is actionable only after a maintainer sets published, an explicit HTTPS/same-site URL,
  // and a valid full SHA-256. This avoids broken or unverified placeholders masquerading as releases.
  const safeUrl=x=>typeof x==='string'&&(/^https:\/\/[^\s]+$/i.test(x)||/^downloads\/[a-zA-Z0-9_./-]+$/.test(x)&&!x.includes('..'));
  if(downloads.length){
    fetch('site-config.json',{cache:'no-store'}).then(r=>{if(!r.ok)throw Error('config missing');return r.json()}).then(cfg=>{
      downloads.forEach(el=>{
        const entry=cfg.downloads&&cfg.downloads[el.dataset.download];
        if(!entry||entry.status!=='published'||!safeUrl(entry.url)||!/^[a-f\d]{64}$/i.test(entry.sha256||''))return;
        el.href=entry.url;el.textContent=label.download;el.classList.remove('disabled');
        el.removeAttribute('aria-disabled');el.removeAttribute('tabindex');
        const out=document.querySelector('[data-download-status="'+el.dataset.download+'"]');
        if(out){out.textContent=[entry.version?'v'+entry.version:'',entry.published_at||'',entry.size||'','SHA-256 '+entry.sha256].filter(Boolean).join(' · ');out.style.color='#8ce8d8'}
      })
    }).catch(()=>{/* Unpublished means no link; never guess a download URL. */});
  }
  const videoRoot=document.querySelector('#videos');
  if(videoRoot){
    const para=s=>{const p=document.createElement('p');p.textContent=s;return p};
    fetch('videos/index.json',{cache:'no-store'}).then(r=>r.ok?r.json():{files:[]}).then(async j=>{
      const files=Array.isArray(j)?j:j.files||[];
      const list=files.filter(x=>/^[\w. -]+\.(mp4|webm)$/i.test(x)).sort();
      if(!list.length){videoRoot.classList.add('empty');videoRoot.append(para(label.noVideos));return}
      const grid=document.createElement('div');grid.className='store-grid';
      const entries=await Promise.all(list.map(async file=>{
        const base=file.replace(/\.(mp4|webm)$/i,'');
        const metadata=[base+'.'+lang+'.txt',base+'.en.txt',base+'.txt'].find(x=>files.includes(x));
        const poster=['jpg','jpeg','png','webp'].map(ext=>base+'.'+ext).find(x=>files.includes(x));
        const fallback=base.replace(/^\d+[-_. ]*/,'').replace(/[-_]/g,' ');
        let text='';
        if(metadata){try{const r=await fetch('videos/'+encodeURIComponent(metadata));if(r.ok)text=await r.text()}catch(_){/* optional metadata */}}
        const lines=text.trim().split(/\r?\n/);
        return {file,poster,title:lines[0]||fallback,description:lines.slice(1).join('\n').trim()};
      }));
      for(const x of entries){
        const card=document.createElement('article');card.className='store-card';
        const h=document.createElement('h3');h.textContent=x.title;
        const v=document.createElement('video');v.controls=true;v.preload='metadata';v.playsInline=true;v.src='videos/'+encodeURIComponent(x.file);
        if(x.poster)v.poster='videos/'+encodeURIComponent(x.poster);
        if(x.description){const desc=para(x.description);card.append(v,h,desc)}else card.append(v,h);
        grid.append(card);
      }
      videoRoot.append(grid);
    }).catch(()=>{videoRoot.classList.add('empty');videoRoot.append(para(label.noVideos))});
  }
})();
