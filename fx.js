(function(){
if(matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver' in window))return;
var d=document,h=d.documentElement;h.classList.add('fx');
var P=d.querySelectorAll('h1,main h2,.punch,.born span,.hd .lead');
var R=d.querySelectorAll('main > p,.hero > p,.fh p,.story p,.qa details,main .btn,.cta .btn,.stamp,.reel,.rg');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -5% 0px'});
var i=0;P.forEach(function(el){if(el.closest('.menu'))return;el.classList.add('fxp');el.style.animationDelay=(i++%3)*0.12+'s';io.observe(el)});
i=0;R.forEach(function(el){if(el.classList.contains('fxp'))return;el.classList.add('fxr');el.style.setProperty('--d',(i++%5)*0.08+'s');io.observe(el)});
})();
