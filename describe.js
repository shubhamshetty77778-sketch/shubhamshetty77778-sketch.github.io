/* Gives every video thumbnail and logo a text description, for search engines and screen readers.
   Most thumbnails are built by other scripts after the page loads, so this keeps watching for new ones. */
(()=>{
'use strict';
const clean=t=>(t||'').replace(/\s+/g,' ').replace(/^(Play|Watch film:|Watch)\s+/i,'').replace(/\s*\(\d+ of \d+\)$/,'').replace(/^Feed ad \d+:\s*/i,'').trim();
const sectionName=el=>{const s=el.closest('section,.work-category,.portfolio-chapter');const h=s&&s.querySelector('h2,h3');return h?clean(h.textContent):''};
const describe=img=>{
 if(img.alt||img.closest('[aria-hidden="true"]'))return;
 const card=img.closest('a,button');
 if(!card)return;
 if(card.classList.contains('holo-tool')){img.alt=(card.getAttribute('aria-label')||'')+' logo';return}
 if(card.classList.contains('channel-card')){const b=card.querySelector('b');img.alt=(b?clean(b.textContent):'YouTube channel')+' logo';return}
 let name=clean(card.getAttribute('aria-label'));
 if(!name){const b=card.querySelector('b,strong');if(b)name=clean(b.textContent)}
 const len=card.querySelector('small');const meta=len?clean(len.textContent).replace(/\s*·\s*/g,', '):'';
 if(!name){const sec=sectionName(card);name=[sec,meta].filter(Boolean).join(', ')}
 else if(meta&&!name.includes(meta.split(', ').pop()))name+=', '+meta;
 if(name)img.alt='Still from '+name;
};
const run=root=>{(root.querySelectorAll?root:document).querySelectorAll('img[alt=""]').forEach(describe)};
const start=()=>{run(document);
 new MutationObserver(ms=>{for(const m of ms){for(const n of m.addedNodes){if(n.nodeType===1){if(n.tagName==='IMG')describe(n);else run(n)}}
  if(m.type==='attributes'&&m.target.getAttribute('aria-hidden')!=='true')run(m.target)}})
 .observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['aria-hidden']});
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
