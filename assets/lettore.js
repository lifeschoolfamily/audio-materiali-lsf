(function(){
  var tutti=[].slice.call(document.querySelectorAll('.traccia[data-src]'));
  var lenta=false;
  function ferma(eccetto){tutti.forEach(function(t){if(t!==eccetto&&t._a&&!t._a.paused){t._a.pause();}});}
  tutti.forEach(function(t){
    var a=new Audio(); a.preload='none'; a.src=t.dataset.src; t._a=a;
    var b=t.querySelector('.play'), s=t.querySelector('.barra span'), barra=t.querySelector('.barra');
    function agg(){b.textContent=a.paused?'▶':'❚❚';b.setAttribute('aria-label',a.paused?'Ascolta':'Pausa');t.classList.toggle('suona',!a.paused);}
    b.onclick=function(){if(a.paused){ferma(t);a.playbackRate=lenta?0.75:1;a.play();}else{a.pause();}};
    a.onplay=a.onpause=a.onended=agg;
    a.ontimeupdate=function(){if(a.duration)s.style.width=(100*a.currentTime/a.duration)+'%';};
    barra.onclick=function(e){if(a.duration){var r=barra.getBoundingClientRect();a.currentTime=a.duration*(e.clientX-r.left)/r.width;}};
    t.querySelector('.ripeti').onclick=function(){ferma(t);a.currentTime=0;a.playbackRate=lenta?0.75:1;a.play();};
    t.querySelector('.lento').onclick=function(){lenta=!lenta;document.querySelectorAll('.lento').forEach(function(x){x.setAttribute('aria-pressed',lenta);});a.playbackRate=lenta?0.75:1;tutti.forEach(function(o){o._a.playbackRate=lenta?0.75:1;});};
  });
  function scegli(){var id=location.hash.slice(1);document.querySelectorAll('.traccia').forEach(function(t){t.classList.toggle('scelta',t.id===id);});var t=id&&document.getElementById(id);if(t)t.scrollIntoView({behavior:'smooth',block:'center'});}
  window.addEventListener('hashchange',scegli);scegli();
})();
