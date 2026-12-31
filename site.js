(()=>{
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;

// menu
const mb=document.querySelector('.menu'),sh=document.getElementById('sheet');
if(mb&&sh)mb.addEventListener('click',()=>{const o=mb.getAttribute('aria-expanded')==='true';mb.setAttribute('aria-expanded',!o);sh.hidden=o;document.body.style.overflow=o?'':'hidden'});
// a tap on a link in the menu closes it, so a link to a place on this page shows that place
if(mb&&sh)sh.addEventListener('click',e=>{if(e.target.closest('a')){mb.setAttribute('aria-expanded','false');sh.hidden=true;document.body.style.overflow=''}});
// arriving at a place on a page (studio.html#contact): the page settles after it loads, so go there again once it has
if(location.hash.length>1){const go=()=>{const t=document.getElementById(location.hash.slice(1));if(t)t.scrollIntoView()};addEventListener('load',()=>{go();setTimeout(go,350);setTimeout(go,1200)})}

// fit the big wordmarks to the space they have
function fit(){document.querySelectorAll('.wm').forEach(w=>{
  const box=w.parentElement,t=box.querySelector('.tag'),side=t&&getComputedStyle(box).flexDirection==='row';
  const avail=box.clientWidth-(side?t.offsetWidth+parseFloat(getComputedStyle(box).columnGap||40):0);
  const s=document.createElement('span');s.textContent=w.textContent;s.style.cssText='font:inherit;letter-spacing:inherit;position:absolute;visibility:hidden;white-space:nowrap';
  w.style.fontSize='200px';w.appendChild(s);let f=200*avail/s.offsetWidth;s.remove();
  if(w.closest('.landing'))f=Math.min(f,innerHeight*.24);w.style.fontSize=f+'px'})}
(document.fonts?document.fonts.ready:Promise.resolve()).then(fit);addEventListener('resize',fit);

// patterns that move: the check ripples, the fan opens
const live=new Set();
const io=new IntersectionObserver(es=>es.forEach(e=>{e.target.classList.toggle('in',e.isIntersecting);e.isIntersecting?live.add(e.target):live.delete(e.target)}),{threshold:.15});
document.querySelectorAll('.pat,.vals .v').forEach(el=>io.observe(el));

function checker(svg){
  const vb=svg.viewBox.baseVal,w=vb.width,h=vb.height,n=+svg.dataset.n,amp=+svg.dataset.amp,seed0=+svg.dataset.seed,skew=.35,cw=w/n,rows=Math.floor(h/cw)+2;
  const cells=[];for(let i=-2;i<n+3;i++)for(let j=-1;j<rows;j++)if(!((i+j)%2))cells.push([i,j]);
  const paths=[...svg.querySelectorAll('path')];
  return t=>{const seed=seed0+t*.55,a=amp*(1+.25*Math.sin(t*.7));
    const W=(x,y)=>[x+skew*(h-y)*.5+Math.sin(y/h*Math.PI*1.6+seed)*cw*a*2-skew*h*.25,y+Math.sin(x/w*Math.PI*1.3+seed)*cw*a];
    cells.forEach(([i,j],k)=>{const p=[W(i*cw,j*cw),W((i+1)*cw,j*cw),W((i+1)*cw,(j+1)*cw),W(i*cw,(j+1)*cw)];
      paths[k]&&paths[k].setAttribute('d','M'+p.map(q=>q[0].toFixed(1)+' '+q[1].toFixed(1)).join(' L')+'Z')})}}
function fanner(svg){
  const vb=svg.viewBox.baseVal,w=vb.width,h=vb.height,n=+svg.dataset.n,R=3*Math.max(w,h),paths=[...svg.querySelectorAll('path')];
  return (t,open)=>{const a0=-Math.PI/2,sp=Math.PI/2*open*(1+.03*Math.sin(t*.9));
    paths.forEach((p,m)=>{const k=m*2,A=q=>a0+sp*Math.pow(q/n,1.15),t0=A(k),t1=t0+(A(k+1)-t0)*.62;
      p.setAttribute('d',`M0 ${h} L${(R*Math.cos(t0)).toFixed(0)} ${(h+R*Math.sin(t0)).toFixed(0)} L${(R*Math.cos(t1)).toFixed(0)} ${(h+R*Math.sin(t1)).toFixed(0)}Z`)})}}
const movers=[];
document.querySelectorAll('[data-pat=check]').forEach(s=>movers.push([s,checker(s)]));
document.querySelectorAll('[data-pat=fan]').forEach(s=>movers.push([s,fanner(s)]));
if(!still&&movers.length){
  const t0=performance.now();
  const ease=x=>1-Math.pow(1-Math.min(1,Math.max(0,x)),3);
  (function loop(now){const t=(now-t0)/1000;
    for(const [s,f] of movers){if(!live.has(s))continue;const hot=s.closest('.door:hover,.appcard:hover')?1.8:1;
      s._t=(s._t||0)+(1/60)*hot; if(s.dataset.pat==='fan')f(s._t,.04+.96*ease((t-.15)/1.2));else f(s._t)}
    requestAnimationFrame(loop)})(t0);
}

// demo videos only play while on screen, and can be paused
document.querySelectorAll('.vid').forEach(fig=>{const v=fig.querySelector('video'),b=fig.querySelector('.pp');let user=false;
  if(still){b.textContent='Play';b.setAttribute('aria-label','Play the demo')}
  new IntersectionObserver(([e])=>{if(e.isIntersecting&&!user&&!still)v.play().catch(()=>{});else v.pause()},{threshold:.4}).observe(v);
  b.addEventListener('click',()=>{if(v.paused){user=false;v.play();b.textContent='Pause';b.setAttribute('aria-label','Pause the demo')}else{user=true;v.pause();b.textContent='Play';b.setAttribute('aria-label','Play the demo')}})});
})();

// the heads glance towards the pointer or the last place touched
(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;const eyes=[...document.querySelectorAll('.look')];if(!eyes.length)return;
let x=0,y=0,q=false;const go=()=>{q=false;for(const e of eyes){const r=e.getBoundingClientRect();if(r.bottom<-200||r.top>innerHeight+200)continue;
const dx=x-(r.left+r.width/2),dy=y-(r.top+r.height/2),d=Math.hypot(dx,dy)||1,k=Math.min(1,d/160)*11;e.style.transform=`translate(${(dx/d*k).toFixed(1)}px,${(dy/d*k*.7).toFixed(1)}px)`}};
const at=ev=>{x=ev.clientX;y=ev.clientY;if(!q){q=true;requestAnimationFrame(go)}};addEventListener('pointermove',at,{passive:true});addEventListener('pointerdown',at,{passive:true})})();

// the footer's heads come up from behind the name as it scrolls into view
(()=>{const r=document.querySelector('.foot .rise');if(!r||matchMedia('(prefers-reduced-motion:reduce)').matches||!('IntersectionObserver' in window))return;
if(r.getBoundingClientRect().top<innerHeight)return;r.classList.add('arm');
new IntersectionObserver((es,o)=>{if(es.some(e=>e.isIntersecting)){r.classList.add('up');o.disconnect()}},{rootMargin:'0px 0px -18% 0px'}).observe(r)})();

// until "Enforce HTTPS" is ticked for the site, send anyone who arrives on plain http to the secure address
if(location.protocol==='http:'&&/(^|\.)thinkswim\.com\.au$/.test(location.hostname))location.replace('https://thinkswim.com.au'+location.pathname+location.search+location.hash);

/* the tiles and the orange dot (24 Dec 2026): still under Reduce Motion and while the tab is hidden */
(()=>{const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
document.querySelectorAll('[data-pat=tiles]').forEach(s=>{const o=[...s.querySelectorAll('.rot')];if(!o.length||still)return;
  setInterval(()=>{if(document.hidden)return;const e=o[Math.floor(Math.random()*o.length)],d=(+e.dataset.deg)+90;e.dataset.deg=d;e.style.transform='rotate('+d+'deg)'},900)});
document.querySelectorAll('[data-pat=onedot]').forEach(s=>{const h=[...s.querySelectorAll('circle')],c=+s.dataset.cols,rows=h.length/c;let i=+s.dataset.at;if(!h[i])return;h[i].classList.add('on');if(still)return;
  setInterval(()=>{if(document.hidden)return;const r=Math.floor(i/c),k=i%c,opts=[[r,k+1],[r,k-1],[r+1,k],[r-1,k]].filter(p=>p[0]>=0&&p[0]<rows&&p[1]>=0&&p[1]<c),p=opts[Math.floor(Math.random()*opts.length)];
    h[i].classList.remove('on');i=p[0]*c+p[1];h[i].classList.add('on')},1100)});
})();

// lets buttons show their pressed state on iPhone
document.addEventListener('touchstart',function(){},{passive:true});
