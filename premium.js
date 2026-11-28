/* Premium feel: smooth, weighted scrolling with the mouse wheel on desktop, kept in step with the scroll animations.
   The film grain and the cuts between pages are pure CSS (polish.css). */
(()=>{
'use strict';
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const fine=matchMedia('(hover: hover) and (pointer: fine)').matches;

// ---------- smooth scrolling (desktop mouse wheel only) ----------
if(fine&&!reduce&&window.Lenis){
 const lenis=new Lenis({lerp:.11,smoothWheel:true,wheelMultiplier:.95});
 if(window.gsap&&window.ScrollTrigger){
  lenis.on('scroll',ScrollTrigger.update);
  gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0);
 }else{const loop=t=>{lenis.raf(t);requestAnimationFrame(loop)};requestAnimationFrame(loop)}
 window.ssLenis=lenis;
}
})();
