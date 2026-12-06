// Mehsoos: the two side posts start tucked behind the phone and slide out to their places as you scroll.
(function(){
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var ticking = false;
  function update(){
    ticking = false;
    var vh = innerHeight;
    document.querySelectorAll('.ig-fan').forEach(function(el){
      var r = el.getBoundingClientRect();
      // 0 when the image's top enters the bottom of the screen, 1 when its centre reaches the middle
      var start = vh * 0.92, end = vh * 0.58 - r.height / 2;
      var p = (start - r.top) / (start - end);
      p = Math.max(0, Math.min(1, p));
      p = p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2;
      el.style.setProperty('--p', p.toFixed(3));
    });
  }
  function onScroll(){ if (!ticking){ ticking = true; requestAnimationFrame(update); } }
  document.addEventListener('scroll', onScroll, {capture:true, passive:true});
  addEventListener('resize', onScroll);
  new MutationObserver(onScroll).observe(document.body, {childList:true, subtree:true});
  onScroll();
})();
