/* Leafy Estates — design prototype interactions */
(function(){
  const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];

  // Sticky header: transparent over hero, solid after scroll
  const header=$('.header');
  if(header && header.classList.contains('transparent')){
    const onScroll=()=>header.classList.toggle('stuck',window.scrollY>140);
    onScroll(); window.addEventListener('scroll',onScroll,{passive:true});
  }

  // Mobile menu
  const mnav=$('.mnav');
  $$('.burger').forEach(b=>b.addEventListener('click',()=>{mnav.classList.add('open');document.body.style.overflow='hidden'}));
  $$('.mnav-close').forEach(b=>b.addEventListener('click',()=>{mnav.classList.remove('open');document.body.style.overflow=''}));

  // Reveal on scroll
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  $$('.reveal').forEach(el=>io.observe(el));

  // Tabs (hero search, listing filters)
  $$('[data-tabs]').forEach(g=>{
    $$('.tab,button',g).forEach(t=>t.addEventListener('click',e=>{
      e.preventDefault();
      $$('.tab,button',g).forEach(x=>x.classList.remove('active'));
      t.classList.add('active');
      const target=g.dataset.tabs && $(g.dataset.tabs);
      if(target && t.dataset.label) target.textContent=t.dataset.label;
      const price=$('[data-price-label]'); if(price && t.dataset.mode) price.textContent=t.dataset.mode==='rent'?'Max rent (pcm)':'Max price';
    }));
  });

  // Favourite toggle
  $$('.prop-fav').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();b.classList.toggle('on')}));

  // Reviews carousel
  $$('[data-carousel]').forEach(w=>{
    const track=$('.reviews',w); if(!track) return;
    const step=()=>track.firstElementChild.getBoundingClientRect().width+24;
    $('[data-prev]',w)?.addEventListener('click',()=>track.scrollBy({left:-step(),behavior:'smooth'}));
    $('[data-next]',w)?.addEventListener('click',()=>track.scrollBy({left:step(),behavior:'smooth'}));
  });

  // Service list: swap image on hover
  $$('[data-swap]').forEach(list=>{
    const img=$(list.dataset.swap);
    $$('a[data-img]',list).forEach(a=>a.addEventListener('mouseenter',()=>{
      if(img.dataset.cur===a.dataset.img) return;
      img.style.opacity=0;img.loading='eager';
      setTimeout(()=>{img.onload=()=>{img.style.opacity=1};delete img.dataset.f;img.dataset.cdn=a.dataset.cdn;img.src=a.dataset.img;img.dataset.cur=a.dataset.img},250);
    }));
  });

  // Demo forms
  $$('form[data-demo]').forEach(f=>f.addEventListener('submit',e=>{
    e.preventDefault();
    const btn=$('button[type=submit]',f); if(!btn) return;
    const t=btn.innerHTML; btn.innerHTML='Thank you, we\'ll be in touch'; btn.disabled=true;
    setTimeout(()=>{btn.innerHTML=t;btn.disabled=false;f.reset()},3200);
  }));

  // Gallery tabs on property page
  $$('.tabs-line a').forEach(a=>a.addEventListener('click',()=>{$$('.tabs-line a').forEach(x=>x.classList.remove('on'));a.classList.add('on')}));

  // Back to top with scroll progress ring
  const tt=$('.to-top');
  if(tt){const prog=$('.tt-prog',tt),C=163.4;
    const upd=()=>{const h=document.documentElement.scrollHeight-innerHeight,y=scrollY;tt.classList.toggle('show',y>500);if(prog)prog.style.strokeDashoffset=C-(h>0?y/h:0)*C};
    upd();addEventListener('scroll',upd,{passive:true});tt.addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}))}

  // Preview build: unpublished pages do nothing when clicked
  $$('a[data-soon]').forEach(a=>a.addEventListener('click',e=>e.preventDefault()));

  // Chat buttons: Nesti handles [data-nesti-open]; fall back to the contact page if the widget hasn't loaded
  $$('[data-nesti-open]').forEach(b=>b.addEventListener('click',()=>{if(!(window.Nesti&&typeof window.Nesti.open==='function')){location.href='contact-us.html'}else{window.Nesti.open()}}));

  // Year
  $$('[data-year]').forEach(y=>y.textContent=new Date().getFullYear());
})();
