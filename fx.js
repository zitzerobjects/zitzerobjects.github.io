(function(){var s=document.querySelector('.stamp');if(!s)return;var C=['#ac9afc','#60eda8','#ff2e2d'],k=-1;function go(){var n;do{n=Math.floor(Math.random()*3)}while(n===k);k=n;s.style.setProperty('--lc',C[n])}s.addEventListener('pointerenter',go);s.addEventListener('click',go)})();
(function(){
if(matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver' in window))return;
var d=document,h=d.documentElement;h.classList.add('fx');
var P=d.querySelectorAll('h1,main h2,.punch,.born span,.hd .lead');
var R=d.querySelectorAll('main > p,.hero > p,.fh p,.story p,.qa details,main .btn,.cta .btn,.stamp');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -5% 0px'});
setTimeout(function(){d.querySelectorAll('.fxp,.fxr').forEach(function(el){el.classList.add('in')})},3500);
var i=0;P.forEach(function(el){if(el.closest('.menu'))return;el.classList.add('fxp');el.style.animationDelay=(i++%3)*0.12+'s';io.observe(el)});
i=0;R.forEach(function(el){if(el.classList.contains('fxp'))return;el.classList.add('fxr');el.style.setProperty('--d',(i++%5)*0.08+'s');io.observe(el)});
})();
