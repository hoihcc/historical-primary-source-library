/* Historical Sources & Texts: portable article source viewer (no dependencies).
   Include this script once after citations with data-hsl-source="source-id".
   All rendered document content is inserted via textContent, never innerHTML.
*/
(() => {
  'use strict';
  if (window.__HSL_POPUP_LOADED__) return;
  window.__HSL_POPUP_LOADED__ = true;
  const script = document.currentScript;
  const defaultBase = script?.src ? new URL('../', script.src).href : '/';
  const base = new URL(script?.getAttribute('data-hsl-base') || defaultBase, location.href).href;
  const sourceIdPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
  const el = (tag, klass = '', content = '') => {
    const node = document.createElement(tag);
    if (klass) node.className = klass;
    node.textContent = content;
    return node;
  };
  const safeUrl = (raw) => {
    try { const u = new URL(raw); return ['https:', 'http:'].includes(u.protocol) ? u.href : null; }
    catch { return null; }
  };
  const appendLink = (parent, name, url, klass = 'hsl-source-link') => {
    const href = safeUrl(url);
    if (!href) return;
    const a = el('a', klass, name);
    a.href = href; a.target = '_blank'; a.rel = 'noopener noreferrer';
    parent.append(a);
  };
  const style = document.createElement('style');
  style.textContent = `
    .hsl-source-dialog{width:min(840px,calc(100vw - 22px));max-height:min(94dvh,1100px);margin:auto;padding:0;border:1px solid #000;border-radius:0;background:#fff;color:#000;box-shadow:none;overflow:hidden;font-family:'Old Standard TT',Georgia,serif;}
    .hsl-source-dialog::backdrop{background:rgba(0,0,0,.58)}
    .hsl-source-dialog *, .hsl-source-dialog *::before,.hsl-source-dialog *::after{box-sizing:border-box;color:#000}
    .hsl-source-frame{display:flex;flex-direction:column;max-height:min(94dvh,1100px);min-width:0}
    .hsl-source-head{display:flex;justify-content:space-between;align-items:center;gap:16px;border-bottom:1px solid #000;padding:13px clamp(17px,4vw,39px)}
    .hsl-source-label{font:400 12px/1.4 'Old Standard TT',Georgia,serif;letter-spacing:.09em;text-transform:uppercase}
    .hsl-source-close{font:400 26px/1 'Old Standard TT',Georgia,serif;border:0;background:#fff;color:#000;cursor:pointer;padding:2px 8px}
    .hsl-source-scroll{overflow-y:auto;overscroll-behavior:contain;min-height:0;min-width:0;padding:clamp(19px,4vw,46px)}
    .hsl-source-title{font:500 clamp(31px,6vw,47px)/1.1 'Cormorant Garamond',Georgia,serif;margin:0 0 7px}
    .hsl-source-subtitle{font:italic 18px/1.45 'Old Standard TT',Georgia,serif;margin:0 0 19px}
    .hsl-source-meta{font:400 14px/1.6 'Old Standard TT',Georgia,serif;padding:13px 0;margin:0 0 25px;border-top:1px solid #000;border-bottom:1px solid #000}
    .hsl-source-section{font:600 27px/1.2 'Cormorant Garamond',Georgia,serif;margin:30px 0 14px}
    .hsl-source-para{font:400 clamp(17px,3vw,20px)/1.65 'Old Standard TT',Georgia,serif;margin:0 0 1.1em;white-space:pre-wrap;overflow-wrap:anywhere}
    .hsl-source-note{font:400 15px/1.55 'Old Standard TT',Georgia,serif;margin:25px 0 13px}
    .hsl-source-actions{border-top:1px solid #000;padding-top:14px;display:flex;gap:14px;flex-wrap:wrap}
    .hsl-source-link{font:400 15px/1.5 'Old Standard TT',Georgia,serif;text-decoration:underline;text-underline-offset:3px;overflow-wrap:anywhere}
    .hsl-source-dialog :focus-visible{outline:2px solid #000;outline-offset:3px}
    @media(max-width:560px){.hsl-source-scroll{padding:18px}.hsl-source-head{padding:12px 17px}}
    @media(prefers-reduced-motion:reduce){.hsl-source-dialog{scroll-behavior:auto}}
    @media print{.hsl-source-dialog{display:none!important}}
  `;
  document.head.append(style);
  let dialog = null;
  let trigger = null;
  function createDialog() {
    if (dialog) return dialog;
    dialog = el('dialog', 'hsl-source-dialog');
    dialog.setAttribute('aria-label', 'Historical source reading window');
    dialog.addEventListener('click', (e) => {if (e.target === dialog) dialog.close();});
    dialog.addEventListener('close', () => {trigger?.focus({ preventScroll: true });});
    document.body.append(dialog);
    return dialog;
  }
  function newFrame() {
    const frame = el('div', 'hsl-source-frame');
    const head = el('div','hsl-source-head');
    head.append(el('span','hsl-source-label','HISTORICAL SOURCES & TEXTS'));
    const close = el('button','hsl-source-close','×');
    close.type='button';close.setAttribute('aria-label','Close source viewer');
    close.addEventListener('click',()=>dialog.close());
    head.append(close);
    const scroll = el('div','hsl-source-scroll');
    frame.append(head,scroll);
    dialog.replaceChildren(frame);
    return scroll;
  }
  function render(doc, id, node) {
    const full = doc.full_text_status === 'complete';
    const title = el('h2','hsl-source-title',doc.title || id);
    const subtitle = el('p','hsl-source-subtitle',`${doc.author||''} · ${doc.date||''}`);
    node.append(title, subtitle);
    node.append(el('p','hsl-source-meta',`${doc.passage || ''} · ${full ? 'Complete designated passage' : 'Source record awaiting full transcription'}\n${doc.citation || ''}`));
    if (full) {
      for (const sec of (doc.sections || [])) {
        if (sec.label) node.append(el('h3','hsl-source-section',sec.label));
        if (sec.language) node.append(el('p','hsl-source-label',sec.language));
        for (const para of (sec.paragraphs || [])) node.append(el('p','hsl-source-para',para));
      }
    } else {
      node.append(el('p','hsl-source-para','The full text has not yet been deposited in this archive. Use the original edition link below for the complete document.'));
    }
    for (const note of (doc.context_notes || [])) node.append(el('p','hsl-source-note',note));
    node.append(el('p','hsl-source-note',`Edition and rights: ${doc.rights || 'See source record.'}`));
    const acts=el('div','hsl-source-actions');
    appendLink(acts,'View in Historical Library ↗',new URL(`source/${id}/`,base).href);
    const witnessed = new Set();
    const editionUrl = doc.english_edition?.source_url;
    if (editionUrl && safeUrl(editionUrl)) {
      appendLink(acts,'Original source edition ↗',editionUrl);
      witnessed.add(safeUrl(editionUrl));
    }
    for (const url of (doc.original_urls || [])) {
      const safe = safeUrl(url);
      if (!safe || witnessed.has(safe)) continue;
      witnessed.add(safe);
      const host = new URL(safe).hostname.replace(/^www\./,'');
      appendLink(acts,`Source witness: ${host} ↗`,safe);
    }
    node.append(acts);
  }
  async function open(id, link) {
    if (!sourceIdPattern.test(id)) return;
    trigger = link;
    const dlg = createDialog();
    let scroll = newFrame();
    scroll.append(el('p','hsl-source-para','Loading historical text…'));
    if (!dlg.open) dlg.showModal();
    try {
      const url = new URL(`data/sources/${id}.json`,base);
      const res = await fetch(url.href, {mode:'cors'});
      if (!res.ok) throw Error(`Source record unavailable (${res.status})`);
      const doc = await res.json();
      if (!dlg.open || doc.id !== id) return;
      scroll = newFrame(); render(doc,id,scroll);
    } catch (err) {
      scroll = newFrame();
      scroll.append(el('h2','hsl-source-title','Source reader unavailable'));
      scroll.append(el('p','hsl-source-para','The external source archive is unavailable from this page. The permanent document link remains accessible.'));
      appendLink(scroll,'Open the Historical Library ↗',new URL(`source/${id}/`,base).href);
      console.warn('Historical Sources reader:', err);
    }
  }
  document.addEventListener('click', e => {
    const link = e.target.closest?.('[data-hsl-source]');
    if (!link) return;
    const id = link.getAttribute('data-hsl-source') || '';
    if (!sourceIdPattern.test(id)) return;
    e.preventDefault();
    open(id,link);
  });
  window.HistoricalSourceLibrary = {open: (id) => open(id, document.activeElement)};
})();
