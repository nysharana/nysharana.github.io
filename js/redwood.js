// Redwood: research dot charts fill in, one dot at a time, when they scroll into view.
(function(){
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('rw-go'); io.unobserve(e.target); } });
  }, {threshold: .35});
  function scan(){ document.querySelectorAll('.dr, .pv-c, .ann, .jc').forEach(function(el){ if (!el.dataset.rwObs){ el.dataset.rwObs = 1; io.observe(el); } }); }
  new MutationObserver(scan).observe(document.body, {childList:true, subtree:true});
  scan();
})();
