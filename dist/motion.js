const btn=document.querySelector('button'),menu=document.querySelector('nav');
function toggle(open){btn.setAttribute('aria-expanded',String(open));menu.classList.toggle('open',open);btn.textContent=open?'Close':'Menu';if(open)menu.firstElementChild.focus()}
btn.onclick=()=>toggle(!menu.classList.contains('open'));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&menu.classList.contains('open')){toggle(false);btn.focus()}});
document.addEventListener('click',e=>{if(!e.target.closest('header'))toggle(false)});
for(const el of document.querySelectorAll('.portrait')){
function move(x,y){for(const [k,v] of Object.entries({x:x*9+'px',y:y*6+'px',rx:-y*2+'deg',ry:x*3+'deg'}))el.style.setProperty('--'+k,v)}
el.onpointermove=e=>{if(!matchMedia('(pointer:fine) and (prefers-reduced-motion:no-preference)').matches)return;const r=el.getBoundingClientRect();move(2*(e.clientX-r.left)/r.width-1,2*(e.clientY-r.top)/r.height-1)};
el.onpointerleave=()=>move(0,0)}
const hero=document.querySelector('.home');
if(hero){
 const allowed=matchMedia('(pointer:fine) and (prefers-reduced-motion:no-preference)');
 function pan(x,y){hero.style.setProperty('--pan',x+'px');hero.style.setProperty('--rise',y+'px')}
 hero.addEventListener('pointermove',e=>{
  if(!allowed.matches)return;
  const r=hero.getBoundingClientRect();
  pan((.5-(e.clientX-r.left)/r.width)*16,(.5-(e.clientY-r.top)/r.height)*10)
 });
 hero.addEventListener('pointerleave',()=>pan(0,0));
}
