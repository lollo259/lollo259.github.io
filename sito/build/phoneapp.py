# telefono come un'app del cielo: giroscopio, scheda in basso, costellazione centrata sopra la scheda
JS = r"""
;(()=>{if(!PH)return;
let on=false,got=false,off={y:0,p:0},last=null,acc=0;
const D=Math.PI/180;
function dev(e){if(e.alpha==null||e.beta==null)return null;const a=e.alpha*D,b=e.beta*D,g=(e.gamma||0)*D,ca=Math.cos(a),sa=Math.sin(a),cb=Math.cos(b),sb=Math.sin(b),cg=Math.cos(g),sg=Math.sin(g);
 const x=-(ca*sg+sa*sb*cg),y=-(sa*sg-ca*sb*cg),z=-(cb*cg);return {az:Math.atan2(x,y),al:Math.asin(Math.max(-1,Math.min(1,z)))}}
function onOr(e){const d=dev(e);if(!d)return;got=true;
 if(last){let k=d.az-last;while(k>Math.PI)k-=2*Math.PI;while(k<-Math.PI)k+=2*Math.PI;acc+=k}else acc=d.az;last=d.az;
 if(!on)return;const busy=PT.size>0||cur!=null||!!fly||!!document.querySelector('#bio.on,.ov.on');
 if(busy){off.y=dyaw-acc;off.p=dpit-d.al;return}
 dyaw=acc+off.y;dpit=Math.max(-1.35,Math.min(1.35,d.al+off.p));vx=vy=0;lastTouch=performance.now()}
addEventListener('deviceorientation',onOr,{passive:true});
let pend=null;
function start(b){on=true;b.setAttribute('aria-pressed','true');document.body.classList.add('gyro');pend=setTimeout(()=>{if(!got){stop(b);b.classList.add('nogyro')}},1500);
 const h=()=>{if(got){off.y=dyaw-acc;removeEventListener('deviceorientation',h2)}};const h2=e=>{const d=dev(e);if(d){off.y=dyaw-acc;off.p=dpit-d.al;removeEventListener('deviceorientation',h2)}};addEventListener('deviceorientation',h2,{passive:true});h()}
function stop(b){on=false;b.setAttribute('aria-pressed','false');document.body.classList.remove('gyro');clearTimeout(pend)}
addEventListener('DOMContentLoaded',()=>{const t=document.getElementById('top');if(!t)return;const b=document.createElement('button');b.id='gyro';b.setAttribute('aria-pressed','false');
 b.setAttribute('aria-label','muovi il telefono per guardare il cielo');b.title='muovi il telefono';
 b.innerHTML='<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="7.5" y="3" width="9" height="18" rx="2"/><path d="M3 9.5c-1.3 1.6-1.3 3.4 0 5M21 9.5c1.3 1.6 1.3 3.4 0 5"/></svg>';
 t.insertBefore(b,t.firstChild);
 b.addEventListener('click',()=>{if(on){stop(b);return}const R=window.DeviceOrientationEvent&&DeviceOrientationEvent.requestPermission;
  if(R)DeviceOrientationEvent.requestPermission().then(r=>{if(r==='granted')start(b)}).catch(()=>{});else start(b)});
 // scheda del progetto: scorri a destra o a sinistra per passare alla costellazione vicina
 const I=document.getElementById('info');if(I){let x0=null,y0=0;I.addEventListener('touchstart',e=>{x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
  I.addEventListener('touchend',e=>{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.4){const k=document.getElementById(dx<0?'nx':'pv');if(k)k.click()}},{passive:true})}});
})();
"""
CSS = """
#gyro{display:none}
body.phone #gyro{display:inline-flex;align-items:center;justify-content:center;background:none;border:0;color:inherit;padding:0;cursor:pointer;opacity:.75;transition:opacity .3s,color .3s}
#gyro svg{width:22px!important;height:22px!important;position:static!important;inset:auto!important;transform:none!important;animation:none!important;display:block;flex:none}
body.phone #gyro[aria-pressed=true]{opacity:1;color:var(--ac)}
body.phone #gyro.nogyro,body.phone.in #gyro{display:none}
body.phone h1,body.phone #art,body.phone #mus{transition:opacity .5s}
body.phone.in h1,body.phone.in #art,body.phone.in #mus{opacity:0!important;pointer-events:none}
body.phone #info{left:0!important;right:0!important;bottom:0!important;max-width:none!important;box-sizing:border-box;padding:26px 7vw calc(24px + env(safe-area-inset-bottom));
 background:color-mix(in srgb,var(--bg) 84%,#000);border-radius:22px 22px 0 0;border-top:1px solid rgba(255,255,255,.14);text-align:center;
 transform:translateY(105%);transition:transform .6s cubic-bezier(.2,.7,.2,1),opacity .35s,background 1.4s}
body.phone.in #info{transform:none}
body.phone #info::before{content:"";position:absolute;left:50%;top:9px;width:40px;height:5px;margin-left:-20px;border-radius:3px;background:rgba(255,255,255,.38)}
body.phone #info h2{font-size:clamp(28px,9vw,38px)}
body.phone #dl{white-space:normal}
body.phone #info p{font-size:15px;margin-top:8px}
body.phone #nav2{position:absolute;left:4vw;right:4vw;top:24px;justify-content:space-between;margin:0;pointer-events:none}
body.phone #nav2 button{pointer-events:auto;width:40px;height:40px;border-color:rgba(255,255,255,.45)}
body.phone #info h2,body.phone #info p{padding:0 40px}
"""
# dock a pillola, staccato dai bordi come nelle app
CSS += """
html body.phone nav{left:14px!important;right:14px!important;bottom:calc(12px + env(safe-area-inset-bottom))!important;padding:0 6px!important;border-radius:999px!important;border:0!important;box-shadow:none!important}
html body.phone nav .tabs{height:62px!important}
html body.phone nav a,html body.phone #sbtn{margin:6px 1px;border-radius:999px;transition:background .25s,opacity .2s,color .2s}
html body.phone nav a.on{background:rgba(255,255,255,.17)}
html body.phone nav #qb{height:62px!important}
html body.phone nav #qb::before{top:22px!important}
"""
# nome in alto a sinistra come il titolo di un'app, icone in alto a destra
CSS += """
html body.phone h1{left:6vw!important;right:auto!important;text-align:left!important;top:calc(env(safe-area-inset-top) + 2.6vh)!important;font-size:30px!important;line-height:.92!important}
html body.phone #top{left:auto!important;right:5vw!important;justify-content:flex-end!important;top:calc(env(safe-area-inset-top) + 2.6vh)!important;gap:12px!important}
html body.phone #art,html body.phone #mus{left:6vw!important;right:auto!important;text-align:left!important;font-size:12px!important}
html body.phone #art{top:calc(env(safe-area-inset-top) + 2.6vh + 64px)!important}
html body.phone #mus{top:calc(env(safe-area-inset-top) + 2.6vh + 80px)!important}
"""
CSS += """
html body.phone #top{gap:2px!important;right:3.5vw!important}
html body.phone #top button{min-width:34px!important;margin:0!important;padding:0!important}
html body.phone #lang{margin-left:6px!important}
"""
# crediti: piccoli e centrati appena sopra il dock, non sotto il nome
CSS += """
html body.phone #art,html body.phone #mus{top:auto!important;left:0!important;right:0!important;text-align:center!important;font-size:11.5px!important;opacity:.78}
html body.phone #art{bottom:calc(env(safe-area-inset-bottom) + 12px + 62px + 30px)!important}
html body.phone #mus{bottom:calc(env(safe-area-inset-bottom) + 12px + 62px + 13px)!important}
html body.phone.srch #art,html body.phone.srch #mus{opacity:0}
"""
