(function(){
  var d=document,b=d.body,root=d.documentElement;
  root.classList.add('js');
  addEventListener('load',function(){b.classList.add('loaded')});
  setTimeout(function(){b.classList.add('loaded')},900);

  /* Menu */
  var burger=d.getElementById('burger'),menu=d.getElementById('menu'),scrim=d.getElementById('scrim');
  function setMenu(open){
    b.classList.toggle('menu-open',open);
    burger.setAttribute('aria-expanded',open);
    burger.setAttribute('aria-label',open?'Close menu':'Open menu');
    menu.setAttribute('aria-hidden',!open);
  }
  if(burger){
    burger.addEventListener('click',function(){setMenu(!b.classList.contains('menu-open'))});
    scrim.addEventListener('click',function(){setMenu(false)});
    d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
    menu.addEventListener('click',function(e){if(e.target.closest('a'))setMenu(false)});
  }

  /* Current page in menu */
  var here=location.pathname.replace(/\/$/,'')||'/';
  d.querySelectorAll('.menu a,.foot a').forEach(function(a){
    var p=(a.getAttribute('href')||'').split('#')[0];
    if(p&&p===here&&!a.getAttribute('href').includes('#'))a.setAttribute('aria-current','page');
  });

  /* Reveal on scroll */
  var els=d.querySelectorAll('.rv,.draw,.img-rv,.graph,.railed');
  if('IntersectionObserver' in window){
    d.querySelectorAll('.railed').forEach(function(e){e.classList.add('draw')});
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}});
    },{rootMargin:'0px 0px -8% 0px',threshold:.08});
    els.forEach(function(e){io.observe(e)});
  }else{els.forEach(function(e){e.classList.add('in')})}

  /* Carousel */
  d.querySelectorAll('[data-carousel]').forEach(function(c){
    var track=c.querySelector('.slides'),n=track.children.length,i=0,
        prog=c.querySelector('.prog'),count=c.querySelector('.count'),timer;
    function go(k){
      i=(k+n)%n;track.style.transform='translateX('+(-100*i)+'%)';
      [].forEach.call(track.children,function(s,j){s.setAttribute('aria-hidden',j!==i)});
      if(prog)prog.style.width=((i+1)/n*100)+'%';
      if(count)count.textContent=String(i+1).padStart(2,'0')+' / '+String(n).padStart(2,'0');
    }
    function auto(){clearInterval(timer);timer=setInterval(function(){go(i+1)},7000)}
    c.querySelector('[data-prev]').addEventListener('click',function(){go(i-1);auto()});
    c.querySelector('[data-next]').addEventListener('click',function(){go(i+1);auto()});
    var x0=null;
    track.addEventListener('touchstart',function(e){x0=e.touches[0].clientX},{passive:true});
    track.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40){go(i+(dx<0?1:-1));auto()}x0=null});
    go(0);
    if(!matchMedia('(prefers-reduced-motion: reduce)').matches)auto();
  });

  /* Horizontal rails */
  d.querySelectorAll('[data-rail]').forEach(function(w){
    var r=w.querySelector('.mrail');
    w.querySelectorAll('[data-dir]').forEach(function(btn){
      btn.addEventListener('click',function(){
        var card=r.firstElementChild;var step=card?card.getBoundingClientRect().width+16:300;
        r.scrollBy({left:step*(+btn.dataset.dir),behavior:'smooth'});
      });
    });
  });

  /* Film block */
  d.querySelectorAll('[data-video]').forEach(function(w){
    var v=w.querySelector('video'),btn=w.querySelector('.play');
    v.controls=false;
    btn.addEventListener('click',function(){w.classList.add('playing');v.controls=true;v.play();});
    v.addEventListener('ended',function(){w.classList.remove('playing');v.controls=false;});
  });

  /* Tabs (creators) */
  d.querySelectorAll('[data-tabs]').forEach(function(t){
    var btns=t.querySelectorAll('button'),grid=d.getElementById(t.dataset.tabs);
    function sel(btn){
      btns.forEach(function(x){x.setAttribute('aria-selected',x===btn)});
      var g=btn.dataset.group;
      grid.querySelectorAll('.cr').forEach(function(c){c.hidden=g!=='all'&&c.dataset.group!==g});
    }
    btns.forEach(function(x){x.addEventListener('click',function(){sel(x)})});
  });
})();
