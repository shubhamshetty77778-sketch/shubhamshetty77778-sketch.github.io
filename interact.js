/* Interactive touches:
   1. Skim: move the mouse across a video card (or press and hold, then drag, on a phone) to scrub through its preview,
      with a playhead and timecode, like skimming a clip in an editing app.
   2. Headings cut in line by line as they scroll into view.
   3. Cards tilt toward the mouse and catch a soft light (desktop).
   4. Main buttons pull gently toward the mouse (desktop).
   5. Numbers count up when they appear.
   Movement (2 to 5) is skipped for visitors who ask their device to reduce motion. */
(()=>{
'use strict';
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=matchMedia('(hover: hover) and (pointer: fine)').matches;
const raf=fn=>{let id=0,arg;return a=>{arg=a;if(!id)id=requestAnimationFrame(()=>{id=0;fn(arg)})}};

// ---------- 1. skim ----------
const CARDS='.arc-card,.iv-card,.fs-screen,.lib-tile,.ad-phone,.work-object';
const videoOf=card=>card.querySelector('.is-active video,.is-on video')||card.querySelector('video[data-src],video[data-autoplay]');
const tc=t=>{const f=Math.floor((t%1)*24),s=Math.floor(t)%60,m=Math.floor(t/60);return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')+':'+String(f).padStart(2,'0')};
let skim=null;   // {card,v,host,ui,wasPlaying,added}
const startSkim=card=>{
 const v=videoOf(card);if(!v||!v.dataset.src&&!v.currentSrc)return null;
 const host=v.parentElement;
 const ui=document.createElement('span');ui.className='skim-ui';ui.setAttribute('aria-hidden','true');
 ui.innerHTML='<i class="skim-head"></i><b class="skim-tc">00:00:00</b>';host.append(ui);
 const s={card,v,host,ui,wasPlaying:!v.paused,added:!v.classList.contains('is-playing')};
 if(!v.src&&v.dataset.src)v.src=v.dataset.src;
 v.preload='auto';v.pause();v.classList.add('is-playing');host.classList.add('is-skimming');
 return s;
};
const moveSkim=raf(x=>{if(!skim)return;const r=skim.host.getBoundingClientRect();const k=Math.min(1,Math.max(0,(x-r.left)/r.width));
 skim.ui.style.setProperty('--k',k);const d=skim.v.duration;
 if(d&&isFinite(d)){const t=k*(d-.05);if(skim.v.fastSeek)skim.v.fastSeek(t);else skim.v.currentTime=t;skim.ui.lastChild.textContent=tc(t)}});
const endSkim=()=>{if(!skim)return;const s=skim;skim=null;
 s.ui.remove();s.host.classList.remove('is-skimming');
 if(s.wasPlaying){const p=s.v.play();if(p)p.catch(()=>{})}else if(s.added)s.v.classList.remove('is-playing');};

if(fine){
 document.addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;
  const card=e.target.closest&&e.target.closest(CARDS);
  if(skim&&skim.card!==card)endSkim();
  if(card&&!skim&&!e.buttons)skim=startSkim(card);
  if(skim)moveSkim(e.clientX)},{passive:true});
 document.addEventListener('pointerleave',endSkim);
 addEventListener('blur',endSkim);
}else{
 // phones: press and hold a card, then drag sideways to skim; lifting the finger ends it without opening the video
 let hold=0,startX=0,startY=0,justSkimmed=0;
 document.addEventListener('touchstart',e=>{const card=e.target.closest&&e.target.closest(CARDS);if(!card||e.touches.length>1)return;
  const t=e.touches[0];startX=t.clientX;startY=t.clientY;clearTimeout(hold);
  hold=setTimeout(()=>{skim=startSkim(card);if(skim){moveSkim(startX);try{navigator.vibrate&&navigator.vibrate(8)}catch(_){}}},380)},{passive:true});
 document.addEventListener('touchmove',e=>{const t=e.touches[0];
  if(!skim){if(Math.abs(t.clientX-startX)>10||Math.abs(t.clientY-startY)>10)clearTimeout(hold);return}
  e.preventDefault();moveSkim(t.clientX)},{passive:false});
 const finish=()=>{clearTimeout(hold);if(skim){endSkim();justSkimmed=Date.now()}};
 document.addEventListener('touchend',finish);document.addEventListener('touchcancel',finish);
 // while skimming, the carousel must not be dragged and the card must not open
 addEventListener('pointermove',e=>{if(skim)e.stopImmediatePropagation()},true);
 addEventListener('click',e=>{if(Date.now()-justSkimmed<500){e.preventDefault();e.stopImmediatePropagation()}},true);
 addEventListener('contextmenu',e=>{if(skim||e.target.closest&&e.target.closest(CARDS))e.preventDefault()},true);
}

if(reduce)return;

// ---------- 2. headings cut in ----------
const heads=[...document.querySelectorAll('main h2,.work-scene h3,.footer-line')].filter(h=>!h.closest('.cinema-hero,[aria-hidden="true"]')&&!h.querySelector('.rv-line'));
const showHead=h=>h.classList.add('rv-on');
heads.forEach(h=>{
 const parts=h.innerHTML.split(/<br\s*\/?>/i);
 h.innerHTML=parts.map((p,i)=>'<span class="rv-line"><span class="rv-in" style="--i:'+i+'">'+p+'</span></span>').join('');
 h.classList.add('rv');
});
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){showHead(e.target);io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
 heads.forEach(h=>io.observe(h));
}else heads.forEach(showHead);

// ---------- 3. tilt ----------
if(fine){
 const TILT='.iv-media,.lib-tile,.fs-screen,.channel-card,.career article,.ad-device';
 let cur=null;
 const tilt=raf(e=>{const el=e.target.closest&&e.target.closest(TILT);
  if(cur&&cur!==el){cur.style.removeProperty('--rx');cur.style.removeProperty('--ry');cur.classList.remove('is-tilting');cur=null}
  if(!el)return;cur=el;el.classList.add('tilt','is-tilting');
  const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
  const max=el.matches('.fs-screen')?3:6;
  el.style.setProperty('--rx',((.5-y)*max).toFixed(2)+'deg');el.style.setProperty('--ry',((x-.5)*max).toFixed(2)+'deg');
  el.style.setProperty('--gx',(x*100).toFixed(1)+'%');el.style.setProperty('--gy',(y*100).toFixed(1)+'%')});
 document.addEventListener('pointermove',e=>{if(e.pointerType==='mouse')tilt(e)},{passive:true});
 document.addEventListener('pointerleave',()=>{if(cur){cur.style.removeProperty('--rx');cur.style.removeProperty('--ry');cur.classList.remove('is-tilting');cur=null}});
}

// ---------- 4. magnetic buttons ----------
if(fine){
 const MAG='.hero-contact,.hero-explore,header .nav-cta,.footer-actions .button,#contact-form button[type=submit],.lib-btn';
 const near=40,pull=.22,cap=10;let held=null;
 const mag=raf(e=>{let hit=null;
  let best=near;   // the closest button within reach wins
  document.querySelectorAll(MAG).forEach(b=>{const r=b.getBoundingClientRect();if(!r.width)return;
   const dx=Math.max(r.left-e.clientX,0,e.clientX-r.right),dy=Math.max(r.top-e.clientY,0,e.clientY-r.bottom),d=Math.hypot(dx,dy);
   if(d<best){best=d;hit={b,r}}});
  if(held&&(!hit||hit.b!==held)){held.style.translate='';held.classList.remove('is-magnet');held=null}
  if(!hit)return;held=hit.b;held.classList.add('is-magnet');
  const dx=Math.max(-cap,Math.min(cap,(e.clientX-(hit.r.left+hit.r.width/2))*pull)),dy=Math.max(-cap,Math.min(cap,(e.clientY-(hit.r.top+hit.r.height/2))*pull));
  held.style.translate=dx.toFixed(1)+'px '+dy.toFixed(1)+'px'});
 document.addEventListener('pointermove',e=>{if(e.pointerType==='mouse')mag(e)},{passive:true});
}

// ---------- 5. numbers count up ----------
const counted=new WeakSet();
const countUp=el=>{if(counted.has(el))return;const end=parseInt(el.textContent.replace(/\D/g,''),10);if(!end||end>100000)return;counted.add(el);
 const pad=el.textContent.trim().length,t0=performance.now(),dur=1200;
 const step=now=>{const k=Math.min(1,(now-t0)/dur),v=Math.round(end*(1-Math.pow(1-k,3)));el.textContent=String(v).padStart(pad>String(end).length?pad:0,'0');if(k<1)requestAnimationFrame(step)};
 el.textContent='0';requestAnimationFrame(step)};
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){countUp(e.target);io.unobserve(e.target)}}),{threshold:.6});
 const watch=root=>root.querySelectorAll&&root.querySelectorAll('.lib-num').forEach(n=>{if(!counted.has(n))io.observe(n)});
 watch(document);
 new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{if(n.nodeType===1){if(n.matches('.lib-num'))io.observe(n);else watch(n)}}))).observe(document.body,{childList:true,subtree:true});
}
})();
