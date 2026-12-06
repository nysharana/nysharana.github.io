// Redwood: research dot charts fill in, one dot at a time, when they scroll into view.
(function(){
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('rw-go'); io.unobserve(e.target); } });
  }, {threshold: .35});
  function scan(){ document.querySelectorAll('.dr, .pv-c, .ann, .jc').forEach(function(el){ if (!el.dataset.rwObs){ el.dataset.rwObs = 1; io.observe(el); } }); }
  new MutationObserver(scan).observe(document.body, {childList:true, subtree:true});
  scan();
})();
// Website section: as you scroll, the page moves inside the browser and the markers change at each stop.
(function(){
  var ticking = false;
  function ease(t){ return t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2; }
  function update(){
    ticking = false;
    document.querySelectorAll('.wsc').forEach(function(w){
      var stops = w.dataset.stops.split(',').map(Number), H = +w.dataset.h, n = stops.length;
      var stick = w.querySelector('.wsc-stick'), img = w.querySelector('.wsc-scr img'), scr = w.querySelector('.wsc-scr');
      var r = w.getBoundingClientRect(), s = stick.getBoundingClientRect();
      var travel = r.height - s.height; if (travel <= 0) return;
      var p = Math.max(0, Math.min(1, (s.top - r.top) / travel));
      var f = p * (n - 1), i = Math.min(n - 2, Math.floor(f)), t = f - i;
      // hold on each stop, then glide to the next
      var g = t < .35 ? 0 : t > .85 ? 1 : ease((t - .35) / .5);
      var y = stops[i] + (stops[i + 1] - stops[i]) * g;
      var scale = scr.clientWidth / 1440;
      img.style.transform = 'translateY(' + (-y * scale).toFixed(1) + 'px)';
      var k = Math.round(i + g);
      w.querySelectorAll('.rwg').forEach(function(el){ el.classList.toggle('on', +el.dataset.s === k); });
      w.querySelectorAll('.wsc-dots li').forEach(function(el, j){ el.classList.toggle('on', j === k); });
    });
  }
  function on(){ if (!ticking){ ticking = true; requestAnimationFrame(update); } }
  document.addEventListener('scroll', on, {capture:true, passive:true});
  addEventListener('resize', on);
  new MutationObserver(on).observe(document.body, {childList:true, subtree:true});
  on();
})();
// Cards: stacked in the middle, then dealt out to left and right as you scroll.
(function(){
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var ticking = false;
  function update(){
    ticking = false;
    var vh = innerHeight;
    document.querySelectorAll('.rw-c3').forEach(function(el){
      var r = el.getBoundingClientRect();
      var start = vh * .95, end = vh * .6 - r.height / 2;
      var p = Math.max(0, Math.min(1, (start - r.top) / (start - end)));
      p = p < .5 ? 2*p*p : 1 - Math.pow(-2*p + 2, 2) / 2;
      el.style.setProperty('--p', p.toFixed(3));
    });
  }
  function on(){ if (!ticking){ ticking = true; requestAnimationFrame(update); } }
  document.addEventListener('scroll', on, {capture:true, passive:true});
  addEventListener('resize', on);
  new MutationObserver(on).observe(document.body, {childList:true, subtree:true});
  on();
})();
