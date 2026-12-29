(() => {
  const $ = selector => document.querySelector(selector);
  const all = selector => document.querySelectorAll(selector);
  const ko = document.documentElement.lang==='ko';
  const nav=$('#menu'), toggle=$('.toggle');
  function menu(open){
    toggle.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('open', open);
  }
  toggle.addEventListener('click', e => {
    menu(!nav.classList.contains('open'));
    if(!e.detail && nav.classList.contains('open'))nav.querySelector('a').focus();
  });
  document.addEventListener('click', e=>{if(!toggle.contains(e.target))menu(false)});
  document.addEventListener('keydown', e=>{
    if(e.key==='Escape' && nav.classList.contains('open')){menu(false);toggle.focus()}
  });
  document.addEventListener('focusin',e=>{if(!e.target.closest('.bar'))menu(false)});
  document.documentElement.classList.add('enhanced');
  function syncLanguageLinks(){
    const target=document.getElementById(location.hash.slice(1));
    const section=target?.matches('#work,#record,#education,#experience,#contact,.project,.article section,#captioning-voca-detection');
    all('[data-lang]').forEach(a=>{a.hash=section ? location.hash : ''});
  }
  syncLanguageLinks();
  addEventListener('hashchange',syncLanguageLinks);
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  reduced.addEventListener('change',()=>{if(reduced.matches)all('video').forEach(v=>v.pause())});

  if($('#work')){
    const projects=all('.project');
    function select(button) {
      button.parentNode.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
    }
    function filter(button){
      select(button);
      const topic=button.dataset.filter;
      let total=0;
      projects.forEach(p=>{
        p.hidden=topic!=='all' && !p.dataset.areas.split(' ').includes(topic);
        if(!p.hidden)total++;
      });
      $('.project-count').textContent=ko ? `프로젝트 ${total}개` : `${total} projects`;
    }
    all('[data-filter]').forEach(b=>b.addEventListener('click',()=>filter(b)));
    all('[data-layout]').forEach(b=>b.addEventListener('click',()=>{
      select(b);
      $('.collection').classList.toggle('list',b.dataset.layout==='list');
    }));
    $('.tools').hidden=false;
    function reveal(){
      const item=document.getElementById(location.hash.slice(1));
      if(item?.matches('.project[hidden]')){
        filter($('[data-filter="all"]'));
        item.scrollIntoView();
      }
    }
    addEventListener('hashchange',reveal);
  }
  const sections=all('.article section');
  if(sections.length){
    const anchors=all('.contents a');
    const update=()=>{
      let current=0;
      sections.forEach((s,i)=>{if(s.getBoundingClientRect().top<=innerHeight*.3)current=i});
      if(scrollY+innerHeight>=document.documentElement.scrollHeight-3)current=sections.length-1;
      anchors.forEach((a,i)=>{if(i===current)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});
    };
    let pending=false;
    function schedule(){
      if(pending)return;
      pending=true;
      requestAnimationFrame(()=>{update();pending=false});
    }
    update();
    addEventListener('scroll',schedule,{passive:true});
    addEventListener('resize',schedule);
  }
  if(!window.HTMLDialogElement)return;
  const modal=document.createElement('dialog');
  modal.innerHTML='<div class="modalbar"><strong></strong><button type="button" autofocus>×</button></div><div class="stage"></div>';
  const stage=modal.querySelector('.stage');
  modal.querySelector('button').setAttribute('aria-label',ko?'닫기':'Close');
  modal.querySelector('button').onclick=()=>modal.close();
  modal.addEventListener('click',e=>{if(e.target===modal)modal.close()});
  modal.addEventListener('close',()=>{
    stage.querySelector('video')?.pause();
    stage.replaceChildren();
    stage.classList.remove('large');
  });
  function display(media,title,detail) {
    if(!modal.isConnected)document.body.append(modal);
    modal.setAttribute('aria-label',title);
    const heading=modal.querySelector('strong');
    heading.textContent=title;
    if(detail){
      const link=document.createElement('a');
      link.href=detail.href;
      link.textContent=title+' ↗';
      link.setAttribute('aria-label',(ko?'프로젝트 보기 — ':'View project — ')+title);
      heading.replaceChildren(link);
    }
    stage.replaceChildren(media);
    modal.showModal();
  }
  all('.watch').forEach(button=>{
    const slot=button.closest('.slot'), video=slot.querySelector('video');
    video.controls=false;
    video.tabIndex=-1;
    slot.classList.add('preview');
    button.hidden=false;
    button.addEventListener('click',()=>{
      const player=video.cloneNode(true);
      if(video.height>video.width)player.classList.add('vertical-player');
      player.controls=true;
      player.tabIndex=0;
      player.muted=true;
      player.playsInline=true;
      const link=button.closest('.project').querySelector('h3 a');
      display(player,link.textContent,link);
      player.play().catch(()=>{});
    });
  });
  all('.arch a').forEach(link=>link.addEventListener('click',e=>{
    if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    e.preventDefault();
    const fig=link.closest('figure'), img=fig.querySelector('img').cloneNode();
    img.loading='eager';
    img.removeAttribute('width');img.removeAttribute('height');
    img.tabIndex=0;img.setAttribute('role','button');
    img.setAttribute('aria-label',ko?'확대 또는 축소':'Zoom in or out');
    img.onclick=()=>stage.classList.toggle('large');
    img.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();img.click()}};
    display(img,fig.closest('section').querySelector('h2').textContent);
  }));
})();
