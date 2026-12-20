{
const root=document.documentElement,$=(q,e=document)=>e.querySelector(q),$$=(q,e=document)=>[...e.querySelectorAll(q)];
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const mark=$('.mark'),blocks=$$('.mark>*'),clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const out='cubic-bezier(.16,1,.3,1)',spring='cubic-bezier(.3,1.35,.45,1)',inOut='cubic-bezier(.7,0,.2,1)';

/* ---- opening: the logo builds on black, then its blocks fly out to become the hero ---- */
const {w:UNIT,top:TOP,h:HIGH,sx:SX,slots:SLOT}=JSON.parse($('#word').content.firstElementChild.dataset.l),FROM=[[0,-260],[-260,0],[200,200]];
let playing=null;
/* the second word rides a small wave */
function swim(svg,all,d0){$$('.two',svg).forEach((p,i)=>all.push(p.animate([{transform:'translateY(0)'},{transform:'translateY(-75px)'},{transform:'translateY(45px)'},{transform:'translateY(-18px)'},{transform:'translateY(0)'}],{duration:1250,delay:d0+i*110,easing:'ease-in-out',composite:'add'})))}
function opening(){
  if(still||playing)return;
  mark.classList.remove('idle');
  blocks.forEach((b,i)=>b.className=b.className.replace(/s\d/,'s'+i));
  root.classList.add('opening');
  const cover=document.createElement('div');cover.id='open';
  cover.append($('#word').content.cloneNode(true));document.body.append(cover);root.classList.remove('pre');
  const vw=innerWidth,vh=innerHeight,w=Math.min(vw*.72,vh*.62,480),k=w/UNIT,x0=(vw-w)/2,y0=(vh-(TOP+HIGH)*k)/2+TOP*k;
  const svg=$('svg',cover);svg.style.cssText=`left:${x0}px;top:${y0}px;width:${w}px`;
  const LEAD=1250,T=2150,hold=1200/T,all=[];  /* LEAD: the two words close up into the name before the blocks arrive */
  const go=(el,kf,o)=>{const a=el.animate(kf,{fill:'both',...o});all.push(a);return a};
  svg.style.overflow='visible';
  const sx=SX,up=-330,down=330,tot=LEAD+1620,f=t=>t/tot,soft='cubic-bezier(.75,0,.15,1)',drop='cubic-bezier(.6,0,.9,.4)';
  const line=(sel,x,y,d0)=>$$(sel,svg).forEach((p,i)=>{const s=f(60+d0+i*38);
    go(p,[{transform:`translate(${x}px,${y+190}px)`,opacity:0},{transform:`translate(${x}px,${y+190}px)`,opacity:0,offset:s,easing:out},{transform:`translate(${x}px,${y}px)`,opacity:1,offset:s+f(430)},
      {transform:`translate(${x}px,${y}px)`,opacity:1,offset:f(1060),easing:soft},{transform:'translate(0px,0px)',opacity:1,offset:f(1640)},
      {transform:'translate(0px,0px)',opacity:1,offset:f(LEAD+1150+i*25),easing:drop},{transform:'translate(0px,420px)',opacity:0}],{duration:tot})});
  line('.one',0,up,0);line('.two',-sx,down,220);swim(svg,all,640);
  blocks.forEach((b,i)=>{
    const r=b.getBoundingClientRect(),[bx,by,bs]=SLOT[i],s=bs*k/r.width;
    const at=(dx,dy,z=1)=>`translate(${x0+(bx+dx+bs*(1-z)/2)*k-r.left}px,${y0+(by+dy+bs*(1-z)/2)*k-r.top}px) scale(${s*z})`;
    const d=i*80/T;
    go(b,[{transform:at(FROM[i][0]*2,FROM[i][1]*2,.4),opacity:0,easing:'linear'},
      {transform:at(FROM[i][0]*2,FROM[i][1]*2,.4),opacity:0,offset:d+.001,easing:spring},
      {transform:at(0,0),opacity:1,offset:d+.26},
      {transform:at(0,0),opacity:1,offset:hold+i*.025,easing:inOut},
      {transform:'translate(0,0) scale(1)',opacity:1}],{duration:T,delay:LEAD});
    go(b,[{backgroundColor:'#fff'},{backgroundColor:'#fff',offset:.8},{backgroundColor:i==2?'#C9B8A6':'#fff'}],{duration:T,delay:LEAD});
    if(i<2){
      const fill=b.animate([{opacity:0},{opacity:0,offset:.72},{opacity:1,offset:.94},{opacity:1}],{duration:T,delay:LEAD,fill:'both',pseudoElement:'::before'});all.push(fill);
      go($('svg',b),[{opacity:0,transform:'scale(.6)'},{opacity:0,transform:'scale(.6)',offset:.8,easing:spring},{opacity:1,transform:'none'}],{duration:T+150,delay:LEAD});
    }
  });
  go(cover,[{clipPath:'inset(0 0 0% 0)'},{clipPath:'inset(0 0 100% 0)'}],{duration:850,delay:LEAD+1230,easing:inOut});
  $$('.hero h1 span,.hero p').forEach((t,i)=>go(t,[{transform:'translateY(90px)'},{transform:'none'}],{duration:1000,delay:LEAD+1430+i*80,easing:out}));
  const end=()=>{if(!playing)return;clearTimeout(playing);playing=null;all.forEach(a=>a.cancel());cover.remove();root.classList.remove('opening');mark.classList.add('idle')};
  playing=setTimeout(end,LEAD+T+450);cover.onclick=end;
}
const ready=Promise.race([document.fonts?document.fonts.ready:0,new Promise(r=>setTimeout(r,700))]);
if(root.classList.contains('pre')&&scrollY<40)ready.then(opening);else{root.classList.remove('pre');if(!still)mark.classList.add('idle')}
$('.top a').addEventListener('click',e=>{e.preventDefault();scrollTo({top:0,behavior:'instant'});opening()});

/* ---- tap the small block and the three trade places ---- */
$('#shuffle').addEventListener('click',()=>{mark.classList.remove('idle');
  blocks.forEach(b=>b.className=b.className.replace(/s(\d)/,(m,n)=>'s'+(+n+1)%3))});

/* ---- scrolling: each section arrives as a block and opens to full width; screens rise behind its edge ---- */
const grow=$$('.grow'),shots=$$('.shots').map(s=>$$('figure>div',s)),sums=$$('.sum'),lines=$$('.lead h2');
function scroll(){
  const vh=innerHeight,vw=innerWidth;
  for(const g of grow){const t=g.parentNode.getBoundingClientRect().top;if(t>vh*1.1||t<-vh*.2){g.style.clipPath=t<0?'none':g.style.clipPath;continue}
    const p=clamp((vh-t)/(vh*(vw<700?.34:.55))),e=1-(1-p)**2,x=(1-e)*vw*(vw<700?.05:.2),r=(1-e)*vw*.16+(p<1?1:0);
    g.style.clipPath=p>=1?'none':`inset(0 ${x}px 0 ${x}px round ${r}px ${r}px 0 0)`}
  for(const row of shots){const box=row[0].closest('.shots').getBoundingClientRect();
    row.forEach((im,i)=>{const p=clamp((vh*1.02-box.top-i*vh*.07)/(vh*.6)),e=1-(1-p)**3;im.style.transform=p>=1?'none':`translateY(${(1-e)*62}%)`})}
  for(const h of lines){const t=h.parentNode.getBoundingClientRect().top,p=clamp((vh-t)/(vh*.65)),e=1-(1-p)**3;h.style.transform=p>=1?'none':`translateX(${(e-1)*(vw<700?5:18)}vw)`}
}
const rnd=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5;return (v-Math.floor(v))*2-1};
/* what goes in starts as a mess and sorts itself out */
function sort(){const vh=innerHeight,w=Math.min(innerWidth,900);
  for(const s of sums){const t=s.getBoundingClientRect().top,p=clamp((vh*.98-t)/(vh*.52)),e=p<.5?4*p**3:1-(-2*p+2)**3/2,o=$('.out',s);
    $$('li',s).forEach((l,i)=>l.style.transform=p>=1?'none':`translate(${rnd(i,1)*w*.16*(1-e)}px,${rnd(i,2)*95*(1-e)}px) rotate(${rnd(i,3)*38*(1-e)}deg)`);
    const z=clamp((p-.45)/.55),g=1-(1-z)**3;o.style.transform=p>=1?'none':`scale(${.55+.45*g})`}}
let q=0;const ask=()=>{q=q||requestAnimationFrame(()=>{q=0;scroll();sort()})};
if(!still){addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);scroll();sort()}

/* ---- the demos play only while they are on screen; the button stops them for good ---- */
for(const box of $$('.live')){const v=$('video',box),b=$('button',box);let held=still,on=false;
  const go=()=>{if(on&&!held)v.play().catch(()=>{});else v.pause()};
  const show=()=>{b.classList.toggle('off',v.paused);b.setAttribute('aria-label',v.paused?'Play the demo':'Pause the demo')};
  v.addEventListener('play',show);v.addEventListener('pause',show);show();
  b.addEventListener('click',()=>{held=!v.paused;on=true;go()});
  const io=new IntersectionObserver(es=>{on=es.at(-1).isIntersecting;go()},{threshold:.25});io.observe(v)}

/* ---- footer logo builds itself when you reach it, and again when tapped ---- */
const foot=$('#again');
function build(){if(still)return;
  $$('rect',foot).forEach((r,i)=>r.animate([{transform:`translate(${FROM[i][0]*2}px,${FROM[i][1]*2}px) scale(.4)`,opacity:0},{transform:'none',opacity:1}],{duration:750,delay:i*110,easing:spring,fill:'backwards'}));
  $$('path',foot).forEach((p,i)=>p.animate([{transform:'translateY(600px)'},{transform:'none'}],{duration:700,delay:320+i*50,easing:out,fill:'backwards'}));swim(foot,[],1150)}
foot.addEventListener('click',build);
const seen=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){build();seen.disconnect()}},{threshold:.5});seen.observe(foot);
}
