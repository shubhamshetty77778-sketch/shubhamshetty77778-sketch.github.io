/* Premium feel:
   1. Opening slate on a visitor's first visit to the home page (about a second; tap or any key skips it).
   2. Smooth, weighted scrolling with the mouse wheel on desktop, kept in step with the scroll animations.
   The film grain and the cuts between pages are pure CSS (polish.css). */
(()=>{
'use strict';
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=matchMedia('(hover: hover) and (pointer: fine)').matches;
const root=document.documentElement;

// ---------- 1. opening slate ----------
if(root.classList.contains('ss-intro')){
 try{localStorage.setItem('ss-intro','1')}catch(e){}
 const slate=document.createElement('div');slate.className='ss-slate';slate.setAttribute('aria-hidden','true');
 slate.innerHTML='<i class="ss-bar ss-bar-top"></i><i class="ss-bar ss-bar-bottom"></i><div class="ss-slate-in"><b class="ss-mark">SS<span>.</span></b><span class="ss-tc">00:00:00:00</span><span class="ss-role">Video editor &amp; cinematographer</span></div>';
 document.body.append(slate);root.classList.remove('ss-intro');
 const tc=slate.querySelector('.ss-tc'),t0=performance.now();
 let done=false,frame=0;
 const tick=now=>{const f=Math.floor((now-t0)/1000*24);tc.textContent='00:00:'+String(Math.floor(f/24)).padStart(2,'0')+':'+String(f%24).padStart(2,'0');if(!done)frame=requestAnimationFrame(tick)};
 frame=requestAnimationFrame(tick);
 const out=()=>{if(done)return;done=true;cancelAnimationFrame(frame);slate.classList.add('is-out');
  setTimeout(()=>slate.remove(),900);['pointerdown','keydown','wheel','touchstart'].forEach(t=>removeEventListener(t,out))};
 ['pointerdown','keydown','wheel','touchstart'].forEach(t=>addEventListener(t,out,{passive:true}));
 setTimeout(out,1150);
}

// ---------- 2. smooth scrolling (desktop mouse wheel only) ----------
if(fine&&!reduce&&window.Lenis){
 const lenis=new Lenis({lerp:.11,smoothWheel:true,wheelMultiplier:.95});
 if(window.gsap&&window.ScrollTrigger){
  lenis.on('scroll',ScrollTrigger.update);
  gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0);
 }else{const loop=t=>{lenis.raf(t);requestAnimationFrame(loop)};requestAnimationFrame(loop)}
 window.ssLenis=lenis;
}
})();
