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

/* Apply page (/apply): cohort summary first, then the form.
   Submissions go to a Google Apps Script web app that appends a row to the
   "Creator Studio – Cohort 1 Applications" Google Sheet (src/apps-script.gs). */
(function(){
  var d=document,ap=d.getElementById('ap');
  if(!ap)return;
  var ENDPOINT='https://script.google.com/macros/s/AKfycbzZjOdkQdTD9fxEd81MuGsFhwvSMtHjyPwL3QYanrL8RfmkwOzz866Wn9rh1d4kb-BbFQ/exec';
  var form=ap.querySelector('form'),err=ap.querySelector('.am-err'),send=ap.querySelector('.am-send'),
      other=ap.querySelector('.am-other'),done=ap.querySelector('.am-done'),fill=ap.querySelector('.ap-fill');
  var from='';
  try{var ref=new URL(d.referrer);if(ref.origin===location.origin&&ref.pathname!==location.pathname)from=' (from '+ref.pathname+')'}catch(x){}

  /* #form shows the form, anything else shows the summary, so Back works. */
  function show(moved){
    var on=location.hash==='#form';
    ap.classList.toggle('filling',on);
    if(on||moved)scrollTo({top:0,behavior:'instant'});
    if(on)(done.hidden?d.getElementById('am-h'):done.querySelector('h2')).focus({preventScroll:true});
  }
  addEventListener('hashchange',function(){show(true)});
  d.addEventListener('click',function(e){
    var a=e.target.closest('a[href="/apply"]');
    if(a){e.preventDefault();location.hash==='#form'?show(true):location.hash='form'}
  });
  show(false);

  form.type.addEventListener('change',function(){other.hidden=form.type.value!=='Other';form.other.required=!other.hidden});

  function fail(msg){err.textContent=msg;err.hidden=false}
  form.addEventListener('submit',function(e){
    e.preventDefault();err.hidden=true;
    var f=form,email=f.email.value.trim(),link=f.link.value.trim();
    if(!f.name.value.trim())return fail('Please enter your name.'),f.name.focus();
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email))return fail('Please enter a valid email.'),f.email.focus();
    if(!f.type.value)return fail('Please choose the kind of creator you want to become.'),f.type.focus();
    if(f.type.value==='Other'&&!f.other.value.trim())return fail('Please tell us your niche.'),f.other.focus();
    if(link&&!/^https?:\/\//i.test(link))link='https://'+link;
    if(!f.challenges.value.trim())return fail('Please tell us about your challenges.'),f.challenges.focus();
    var data=new URLSearchParams({
      name:f.name.value.trim(),email:email,
      type:f.type.value==='Other'?'Other: '+f.other.value.trim():f.type.value,
      link:link,challenges:f.challenges.value.trim(),website:f.website.value,page:'/apply'+from
    });
    send.disabled=true;send.textContent='Sending…';
    function ok(){fill.hidden=true;done.hidden=false;form.reset();other.hidden=true;show(true)}
    function bad(){fail('Something went wrong. Please try again, or email info@creatorstudiobyrfs.com.')}
    function reset(){send.disabled=false;send.textContent='Submit application'}
    fetch(ENDPOINT,{method:'POST',body:data})
      .then(function(r){return r.json()})
      .then(function(j){j&&j.ok?ok():bad()})
      .catch(function(){
        // Some browsers block reading Google's reply; send again without reading it.
        return fetch(ENDPOINT,{method:'POST',mode:'no-cors',body:data}).then(ok,bad);
      })
      .then(reset,reset);
  });
})();
