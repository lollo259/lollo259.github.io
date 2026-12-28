# Prova del sito intero con il cielo 3D: prende il sito vero (cielo/index.html) e ne sostituisce
# solo il cielo con il motore 3D e la bio con la griglia 2x2 (bio, volta delle Fogne, fiume, Pascoli).
import json, re, os, shutil
B = os.path.dirname(os.path.abspath(__file__))
D = B + '/../dati'
ROOT = B + '/../..'
TMP = B + '/../tmp'
LIVE = 'https://laurencewho.com/cielo/'

s = open(TMP + '/cielo2d.html', encoding='utf-8').read()
FAMMODE = False  # albero tolto dalla home il 25/12 (salvato in Albero genealogico/home-con-albero)
t3 = open(B + '/page3d.html', encoding='utf-8').read()

def rep(src, a, b, n=1):
    assert a in src, ('manca', a[:80])
    return src.replace(a, b, n)

# ---------- motore 3D, senza la sua interfaccia ----------
W = json.load(open(TMP + '/W3.json', encoding='utf-8'))
for w in W:
    if w.get('img') and w['img'][0] == 'libro':
        w['img'][0] = 'quadrante'
js = t3[t3.index('<script>') + 8: t3.rindex('</script>')]
# posto nel cielo di ogni costellazione: i primi 8 come sempre, poi posti liberi (o quello scelto nell'editor)
POS0 = [[0,6],[-62,-28],[60,-32],[-66,40],[62,38],[-102,2],[102,-4],[4,-64],[-34,66],[36,-80],[-140,-30],[140,30],[-150,44],[152,-44],[180,0],[-36,-82],[34,64],[-178,-40]]
POS = [w.get('pos') or POS0[i % len(POS0)] for i, w in enumerate(W)]
js = rep(js, "const POS=[[0,6],[-62,-28],[60,-32],[-66,40],[62,38],[-102,2],[102,-4],[4,-64]];", "const POS=" + json.dumps(POS, separators=(",", ":")) + ";")
js = js.replace('__DATA__', json.dumps(W, ensure_ascii=False)).replace(',BIO=__BIO__', '')

if FAMMODE:
    def cut_line(src, start):
        i = src.index(start); j = src.index('\n', i); return src[:i] + src[j + 1:]
    js = cut_line(js, "$('back').onclick=()=>{if(famSel>=0")
    js = cut_line(js, "$('all').onclick=famAll;")
    js = cut_line(js, "$('links').onclick=")
    js = rep(js, "if(i>=0&&i!==cur){famSel=-1;enter(i)}else if(i<0){", "if(i>=0&&i!==cur){famSel=-1;insSel=-1;FI.hide();L2.enter(i)}else if(i<0){")
    js = rep(js, "else if(insSel>=0){insSel=-1;document.body.classList.remove('in')}else if(famSel>=0){famSel=-1;document.body.classList.remove('in')}else if(cur!=null)leave()",
             "else if(insSel>=0){insSel=-1;FI.hide()}else if(famSel>=0){famSel=-1;FI.hide()}else if(cur!=null)L2.leave();else if(dol>0){const tn=performance.now();if(tn-lastEmpty<400){dol=0;lastEmpty=0}else lastEmpty=tn}")
    js = rep(js, "document.querySelector('#info h2').textContent=s[7]+(s[9]?' 🐾':'');document.querySelector('#info p').textContent=famTxt(i);document.body.classList.add('in');",
             "FI.show(s[7]+(s[9]?' 🐾':''),famTxt(i));")
    js = rep(js, "document.querySelector('#info h2').textContent=o.n;document.querySelector('#info p').textContent='ispirazione · '+INSD[o.k];document.body.classList.add('in')}",
             "FI.show(o.n,'ispirazione · '+INSD[o.k])}")
    js = rep(js, "function famAll(){famSel=-1;insSel=-1;cur=null;document.body.classList.remove('in');", "function famAll(){famSel=-1;insSel=-1;cur=null;FI.hide();")
    js = rep(js, "function famHome(){famSel=-1;cur=null;document.body.classList.remove('in');", "function famHome(){famSel=-1;cur=null;FI.hide();")
    # si apre dentro il cielo, come sempre
    js = rep(js, "var VIEW={x:0,y:-1500,z:-12800};", "var VIEW={x:0,y:0,z:0};")
    js = rep(js, "Object.assign(tgt,{x:0,y:-1500,z:-12800});Object.assign(cam,tgt);dyaw=0;dpit=-Math.atan2(350,10200);cam.yaw=0;cam.pitch=-dpit;\n", "")
    # l'albero cresce la prima volta che esci dal cielo
    js = rep(js, "(t-(YT0||(YT0=t)))", "(dol>0||YT0?(t-(YT0||(YT0=t))):0)")
    # zoom: arrivato al limite, la telecamera arretra ed esce dalla cupola fino a vedere tutto Yggdrasil
    js = rep(js, "zt=Math.max(.45,Math.min(80,zt*Math.exp(-e.deltaY*(e.ctrlKey?.01:.0015))));", "zoomBy(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0015)));")
    js = rep(js, "if(e.key==='+'||e.key==='=')zt=Math.min(80,zt*1.25);if(e.key==='-'||e.key==='_')zt=Math.max(.45,zt/1.25)", "if(e.key==='+'||e.key==='=')zoomBy(1.25);if(e.key==='-'||e.key==='_')zoomBy(1/1.25)")
    js = rep(js, "pinch0=Math.hypot(a[0]-b[0],a[1]-b[1]);z0=zt;", "pinch0=Math.hypot(a[0]-b[0],a[1]-b[1]);z0=1;")
    js = rep(js, "zt=Math.max(.45,Math.min(80,z0*Math.hypot(a[0]-b[0],a[1]-b[1])/pinch0))", "{const r=Math.hypot(a[0]-b[0],a[1]-b[1])/pinch0;zoomBy(r/z0);z0=r}")
    js = rep(js, "function enter(i){cur=i;", "function enter(i){dol=0;dolA=0;dol0=null;cur=i;")
    js = rep(js, "function frame(t){", """let dol=0,dolA=0,dol0=null,oTh=0,oPh=0,oD=1,oDA=1;let lastEmpty=0;const ODMIN=.06,YGT=[0,-1150,-2600];let OUT=[0,-1500,-15000];const outFit=()=>{if(matchMedia('(max-width:760px)').matches){const k=Math.min(1.2,innerWidth/700);OUT=[0,-1700*k,-23000*k]}else OUT=[0,-1500,-15000]};outFit();addEventListener('resize',outFit);if(/[?&]dol=1/.test(location.search))dol=1;{const m=location.search.match(/[?&]dolfix=([0-9.]+)/);if(m){dol=+m[1];dolA=dol-1e-4}}if(/[?&]zdbg=1/.test(location.search))window.__dbg=()=>({lastEmpty,pk:(x,y)=>[pick(x,y),insPick(x,y),famPick(x,y),pickLink(x,y)],zt,ZM,dol,dolA,cur,famSel,insSel,cam:[cam.x,cam.y,cam.z].map(Math.round)});
addEventListener('DOMContentLoaded',()=>{const t=document.getElementById('top');if(!t)return;const b=document.createElement('button');b.id='rami';b.setAttribute('aria-pressed','true');const L=()=>{const on=document.querySelector('#lang button.on');b.textContent=on&&on.dataset.l==='en'?'branches':'rami'};L();document.querySelectorAll('#lang button').forEach(x=>x.addEventListener('click',()=>setTimeout(L,0)));b.onclick=()=>{showLinks=!showLinks;b.setAttribute('aria-pressed',showLinks);lastSig=''};t.insertBefore(b,t.firstChild)});
function zoomBy(f){const free=cur==null&&famSel<0&&insSel<0;
 if(dol>0&&f>1){if(dol>=1)oD=Math.max(ODMIN,oD/f);return}
 if(dol>=1&&f<1){oD=Math.min(1.7,oD/f);return}
 if(f<1&&free&&zt<=.4502){dol=Math.min(1,dol+(1/f-1)*.9);return}
 zt=Math.max(.45,Math.min(80,zt*f))}
function frame(t){""")
    js = rep(js, " if(fly){const k=Math.min(1,(t-fly.t0)/fly.ms)", """ if((dol!==dolA||dolA>0)&&!fly&&famSel<0){dolA+=(dol-dolA)*Math.min(1,dt*3);if(Math.abs(dol-dolA)<.0005)dolA=dol;oDA+=(oD-oDA)*Math.min(1,dt*6);
  if(dol0==null)dol0={yaw:dyaw,pitch:dpit};const e=dolA*dolA*(3-2*dolA);
  const v=[OUT[0]-YGT[0],OUT[1]-YGT[1],OUT[2]-YGT[2]],r=Math.hypot(v[0],v[1],v[2])*oDA,el=Math.max(-1.2,Math.min(1.2,Math.asin(v[1]/Math.hypot(v[0],v[1],v[2]))+oPh)),az=Math.atan2(v[0],v[2])+oTh;
  const Q=tT([YGT[0]+r*Math.cos(el)*Math.sin(az),YGT[1]+r*Math.sin(el),YGT[2]+r*Math.cos(el)*Math.cos(az)]),lp=lookFrom(Q,tT(YGT));
  tgt.x=Q[0]*e;tgt.y=Q[1]*e;tgt.z=Q[2]*e;VIEW={x:tgt.x,y:tgt.y,z:tgt.z};dyaw=dol0.yaw*(1-e)+nearAng(lp.yaw)*e;dpit=dol0.pitch*(1-e)+lp.pitch*e;vx=vy=0;document.body.classList.toggle('fuori',dolA>.5);
  {const cy=Math.cos(cam.yaw),sy=Math.sin(cam.yaw),cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch),u=[Math.sin(TA),-Math.cos(TA),0],x1=u[0]*cy-u[2]*sy,z1=u[0]*sy+u[2]*cy,y1=u[1]*cp-z1*sp;ROLL=Math.atan2(-x1,-y1)*e}
  if(dolA===0){ROLL=0;dol0=null;oTh=0;oPh=0;oD=1;oDA=1}}
 if(fly){const k=Math.min(1,(t-fly.t0)/fly.ms)""")
    # dentro il cielo l'albero non si disegna (la home resta leggera); compare appena esci
    js = rep(js, "drawGas(t);glStars();", "if(dolA>0||famSel>=0)drawGas(t);glStars();")
    js = rep(js, "drawDeep();drawFam(t);drawIns(t);", "drawDeep();if(dolA>0||famSel>=0||insSel>=0){drawFam(t);drawIns(t)}")
    js = rep(js, "function famPick(x,y){", "function famPick(x,y){if(!(dolA>0||famSel>=0))return -1;")
    js = rep(js, "function insPick(x,y){", "function insPick(x,y){if(!(dolA>0||insSel>=0))return -1;")
    js = rep(js, "if(axis==='turn'){const k=1.15/Math.min(Wd,Hd)/ZM;dyaw-=dxp*k;", "if(axis==='turn'&&dol>0){const k=2.4/Math.min(Wd,Hd);oTh+=dxp*k;oPh=Math.max(-1.1,Math.min(1.1,oPh-dyp*k));vx=vy=0}else if(axis==='turn'){const k=1.15/Math.min(Wd,Hd)/ZM;dyaw-=dxp*k;")
    # le stelle dell'albero stanno in fondo alla lista: dentro il cielo non si disegnano
    js = rep(js, "FAM.s.forEach((s,i)=>{const p=FP[i],c=s[5];BG.push(", "const FBG=[];FAM.s.forEach((s,i)=>{const p=FP[i],c=s[5];FBG.push(")
    js = rep(js, "BG.sort((a,b)=>a[5]<b[5]?-1:a[5]>b[5]?1:0);", "BG.sort((a,b)=>a[5]<b[5]?-1:a[5]>b[5]?1:0);const GN0=BG.length;BG.push(...FBG);")
    js = rep(js, "GL.drawArrays(GL.POINTS,0,GN)}", "GL.drawArrays(GL.POINTS,0,(dolA>0||famSel>=0)?GN:GN0)}")
    # la chioma è la Via Lattea: l'albero viene messo con il centro della chioma su di te e l'asse perpendicolare alla striscia
    js = rep(js, "const project=(p,out)=>{const x=p[0]-cam.x", "const project=(p,out)=>{if(TTON)p=tT(p);const x=p[0]-cam.x")
    js = rep(js, "out[0]=Wd/2+x1*F/z2;out[1]=Hd/2+y1*F/z2;", "const cr=Math.cos(ROLL),sr=Math.sin(ROLL),xa=x1*cr-y1*sr,ya=x1*sr+y1*cr;out[0]=Wd/2+xa*F/z2;out[1]=Hd/2+ya*F/z2;")
    js = js.replace("gl_Position=vec4(x1*V.x/z2/(V.y*.5),-y1*V.x/z2/(V.z*.5),0.,1.);", "vec2 rr=vec2(x1*RL.x-y1*RL.y,x1*RL.y+y1*RL.x);gl_Position=vec4(rr.x*V.x/z2/(V.y*.5),-rr.y*V.x/z2/(V.z*.5),0.,1.);")
    js = js.replace("VERTEX_SHADER,`precision highp float;", "VERTEX_SHADER,`precision highp float;uniform vec2 RL;")
    js = rep(js, "GL.uniform4f(GU.V,F,Wd,Hd,dpr);", "GL.uniform4f(GU.V,F,Wd,Hd,dpr);GL.uniform2f(GL.getUniformLocation(GL.getParameter(GL.CURRENT_PROGRAM),'RL'),Math.cos(ROLL),Math.sin(ROLL));")
    js = rep(js, "G2.uniform4f(G2U.V,F,Wd,Hd,dpr);", "G2.uniform4f(G2U.V,F,Wd,Hd,dpr);G2.uniform2f(G2.getUniformLocation(G2.getParameter(G2.CURRENT_PROGRAM),'RL'),Math.cos(ROLL),Math.sin(ROLL));")
    js = rep(js, "fh(n,24)])}", "fh(n,24)])}GAS.forEach(g=>{const q=tT(g);g[0]=q[0];g[1]=q[1];g[2]=q[2]});")
    js = rep(js, "const FBG=[];FAM.s.forEach((s,i)=>{const p=FP[i],", "const FBG=[];FAM.s.forEach((s,i)=>{const p=tT(FP[i]),")
    js = rep(js, "const P=FP[i],c=[cam.x", "const P=tT(FP[i]),c=[cam.x")
    js = rep(js, "drawDeep();if(dolA>0||famSel>=0||insSel>=0){drawFam(t);drawIns(t)}", "drawDeep();if(dolA>0||famSel>=0||insSel>=0){TTON=true;drawFam(t);drawIns(t);TTON=false}")
    js = 'const TA=.42,tT=p=>{const x=p[0],y=p[1]+1400,z=p[2]+2600,c=Math.cos(TA),s=Math.sin(TA);return [x*c-y*s,x*s+y*c,z]};let TTON=false,ROLL=0;\n' + js
    js = 'const FI={show(h,p){const e=document.getElementById("finfo");e.querySelector("h2").textContent=h;e.querySelector("p").textContent=p;e.classList.add("on")},hide(){document.getElementById("finfo").classList.remove("on")}};\n' + js
js = rep(js, "if(/rafpoly=1/.test(location.search))window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);\n", '')
js = rep(js, "cv=$('c')", "cv=$('c3')")
js = rep(js, "if(q.get('night'))document.body.classList.add('night');\n", '')
js = rep(js, "im.src='img/'+w.img[0]+'.webp'", "im.src='i3/'+w.img[0]+'.webp'")
js = js.replace("document.body.classList.contains('bio')", "!!document.querySelector('#bio.on,.ov.on')")
js = rep(js, "cur=i;zt=1;focusZ=1;document.body.classList.add('in');", "cur=i;zt=1;focusZ=1;")
js = rep(js, ",1900);\n document.querySelector('#info h2').textContent=W[i].t;document.querySelector('#info p').textContent=W[i].d[0]}", ",1900)}")
js = rep(js, "function focus(i){cur=i;focusZ=ZM;document.body.classList.add('in');document.querySelector('#info h2').textContent=W[i].t;document.querySelector('#info p').textContent=W[i].d[0]}",
         "function focus(i){cur=i;focusZ=ZM;window.L2&&L2.show(i,1)}")
js = rep(js, "function unfocus(){cur=null;document.body.classList.remove('in')}", "function unfocus(){cur=null;window.L2&&L2.leave(1)}")
js = rep(js, "function leave(){cur=null;document.body.classList.remove('in');goTo({x:0,y:0,z:0},1700)}", "function leave(){cur=null;goTo({x:0,y:0,z:0},1700)}")
js = re.sub(r"\$\('back'\)\.onclick=leave;\n", '', js)
i = js.index("$('night').onclick="); j = js.index('\n', i); js = js[:i] + js[j + 1:]
if not FAMMODE:
    js = rep(js, "if(i>=0&&i!==cur)enter(i);else if(i<0&&cur!=null)leave()", "if(i>=0&&i!==cur)L2.enter(i);else if(i<0&&cur!=null)L2.leave()")
# credito musicale: sempre e solo l'album, di giorno e di notte
s = rep(s, "$('mus').firstChild.textContent=n?t.musD:t.mus;$('musn').textContent=n?'Nothing Lasts Forever in a Dream State':'Interstellar Overdrive'", "$('mus').firstChild.textContent=L=='en'?'music from':'musica da';$('musn').textContent='DREAMeSCAPE'")
# tasto "opere": nel cielo 3D apre la costellazione che hai davanti (da lì si passa alle altre)
s = rep(s, "if(a.dataset.k=='opere')a.onclick=()=>{", "if(a.dataset.k=='opere')a.onclick=e=>{if(e)e.preventDefault();if(window.S3&&S3.near){if(!cur)enter(S3.near());return}")
import importlib.util as _iu
_sp=_iu.spec_from_file_location('phoneapp',B+'/phoneapp.py');PA=_iu.module_from_spec(_sp);_sp.loader.exec_module(PA)
# sul telefono la costellazione sta al centro dello spazio sopra la scheda
js = rep(js, "fill=PH?.36:.30", "fill=PH?.32:.30")
js = rep(js, "sy=PH?c.R*.25:0", "sy=PH?c.R*.17*Hd/(fill*Wd):0")
# dezoomando si esce dal progetto: quando la costellazione sullo schermo è meno della metà di com'era quando ci sei entrato
js = rep(js, "function enter(i){cur=i;zt=1;focusZ=1;", "function enter(i){cur=i;zt=1;focusZ=1;entered=true;")
js = rep(js, "fill=PH?.32:.30,dist=", "fill=PH?.32:.30;focusR=fill*Math.min(Wd,Hd);const dist=")
js = rep(js, "function focus(i){cur=i;focusZ=ZM;window.L2&&L2.show(i,1)}",
         "let focusR=0,entered=false;\nfunction scrR(i){const c=[0,0,0],pts=[];CS[i].forEach(st=>{if(project(st.p,c))pts.push([c[0],c[1]])});if(pts.length<2)return 0;const mx=pts.reduce((a,q)=>a+q[0],0)/pts.length,my=pts.reduce((a,q)=>a+q[1],0)/pts.length;if(mx<-Wd*.2||mx>Wd*1.2||my<-Hd*.2||my>Hd*1.2)return 0;return Math.max(...pts.map(q=>Math.hypot(q[0]-mx,q[1]-my)))}\nfunction focus(i){cur=i;focusZ=ZM;entered=false;focusR=scrR(i);window.L2&&L2.show(i,1)}")
js = rep(js, "function unfocus(){cur=null;", "function unfocus(){cur=null;entered=false;")
js = rep(js, "function leave(){cur=null;", "function leave(){cur=null;entered=false;")
js = rep(js, "if(cur!=null&&ZM<focusZ*.55)unfocus()}", "if(cur!=null&&(ZM<focusZ*.55||(focusR>0&&scrR(cur)<focusR*.6)))unfocus()}")
# un clic su qualunque stella di una costellazione apre il progetto (anche se è solo messa a fuoco con lo zoom); bersaglio più largo
js = rep(js, "if(i>=0&&i!==cur)L2.enter(i)", "if(i>=0&&(i!==cur||!entered))L2.enter(i)")
js = rep(js, "return bd<(PH?46:38)?best:-1}", "return bd<(PH?54:44)?best:-1}")
# rotella: fuori da un progetto zooma; dentro un progetto scorre la pagina (lo zoom resta col pizzico, ctrl+rotella e +/-)
js = rep(js, "addEventListener('wheel',e=>{if(!!document.querySelector('#bio.on,.ov.on'))return;e.preventDefault();",
         "addEventListener('wheel',e=>{if(!!document.querySelector('#bio.on,.ov.on'))return;if(document.body.classList.contains('in')&&!e.ctrlKey)return;e.preventDefault();")
i = js.index("addEventListener('keydown',e=>{if(e.key==='Escape')"); j = js.index('\n', i); js = js[:i] + js[j + 1:]
js = js[:js.index('// bio: le due definizioni')]
js += "// ogni apertura guarda un punto diverso del cielo: a volte una costellazione, a volte due vicine\n{let r=q.get('rs')!=null?(()=>{let x=+q.get('rs')*9301+49297;return()=>((x=(x*9301+49297)%233280)/233280)})():Math.random;\n let PR=0;const n=DIRS.length,i=Math.floor(r()*n)%n,A=DIRS[i].f,lim=PH?.95:1.0;let f=A;\n if(q.get('pair')?q.get('pair')=='1':r()<.5){const nb=[];DIRS.forEach((B,j)=>{if(j===i)return;const d=Math.acos(Math.max(-1,Math.min(1,A[0]*B.f[0]+A[1]*B.f[1]+A[2]*B.f[2])));let da=Math.abs(B.az-DIRS[i].az);if(da>Math.PI)da=2*Math.PI-da;if(d<lim&&(!PH||da*Math.cos((B.al+DIRS[i].al)/2)<.45))nb.push(j)});\n  if(nb.length){const B=DIRS[nb[Math.floor(r()*nb.length)%nb.length]].f,m=[A[0]+B[0],A[1]+B[1],A[2]+B[2]],l=Math.hypot(...m);f=m.map(v=>v/l);zt=ZM=PH?.5:.62;PR=1}}\n dyaw=Math.atan2(f[0],f[2])-(PR&&!PH?.34:0);dpit=Math.max(-1.35,Math.min(1.35,Math.asin(-f[1])));cam.yaw=dyaw;cam.pitch=-dpit}\n"
js = '(()=>{\nconst drawHemis=()=>{},fitBio=()=>{};\n' + js + "\nwindow.S3={enter:i=>enter(i),leave:()=>leave(),near:()=>{const f=[Math.sin(dyaw)*Math.cos(dpit),-Math.sin(dpit),Math.cos(dyaw)*Math.cos(dpit)];let b=0,bd=-2;DIRS.forEach((B,i)=>{const d=B.f[0]*f[0]+B.f[1]*f[1]+B.f[2]*f[2];if(d>bd){bd=d;b=i}});return b}};\n})();\n"

css3 = ("#rami{background:none;border:0;color:inherit;font:inherit;cursor:pointer;padding:0;transition:opacity .4s}body:not(.fuori) #rami{display:none}#rami[aria-pressed=false]{opacity:.45;text-decoration:line-through}#finfo{position:fixed;left:6vw;bottom:14vh;max-width:40ch;opacity:0;transition:opacity .6s;pointer-events:none;z-index:2}#finfo.on{opacity:1}#finfo h2{font-size:clamp(30px,4vw,54px);line-height:1;letter-spacing:-.02em;color:var(--ac);margin:0}#finfo p{font-size:16px;margin-top:10px;line-height:1.45;color:#fff}body.phone #finfo{left:6vw;right:6vw;max-width:none;text-align:center;bottom:calc(env(safe-area-inset-bottom) + 16vh)}"
        "#c3{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none;cursor:grab;z-index:0}"
        "body.in #c3{touch-action:none}#c3.hand{cursor:pointer}#c3.grabbing{cursor:grabbing}"
        "#sky,#scale{opacity:0!important;pointer-events:none!important}")

# ---------- bio 2x2 ----------
css_bio = """
#bio .cov,#bio #tl,#bio #tlh,#bio .sig{display:none!important}
#bio{overflow-x:hidden}#bio .w ol{list-style:none;padding:0!important;margin:0!important}#bio .w ol li{margin:0!important;padding:0!important}#bio .w ol li::before{content:none!important;display:none!important}
#bio .g{--cs:min(44vw,86vh);display:grid;grid-template-columns:var(--cs) var(--cs);grid-template-rows:var(--cs) var(--cs);row-gap:calc(var(--cs)*.12);justify-content:center}
#bio .w{max-width:none!important;width:var(--cs);grid-column:1;grid-row:1/3;padding:0 3vw 0 0;font-size:17px;align-self:start}
#bio .w h2{font-size:61px!important}#bio .w .k{font-size:14px!important;margin:.9em 0 1.4em!important}
#bio .w li{font-size:1em!important;line-height:1.5!important}#bio .w li+li{margin-top:.9em!important}#bio .w .pb{display:block;margin:1.3em 0 .5em;font-size:1.35em;font-weight:700;color:var(--ac);letter-spacing:-.01em;line-height:1.1}
#bio .w .sig{width:7em!important;margin:.4em 0 0 2.2em!important}
#bio .w .cvl{display:inline-block;margin:1.4em 1.4em 0 0;font-size:15px;color:#fff;font-weight:700;border-bottom:2px solid var(--ac);text-decoration:none;padding-bottom:2px}
#bio .cell{width:var(--cs);height:var(--cs);position:relative}#bio .cell img{display:block}
#bio .sky{grid-column:2;grid-row:1}#bio .sky img,#bio .pascoli img{width:100%;height:100%}
#bio .river{display:contents}#bio .fiume{grid-column:1;grid-row:2}#bio .pascoli{grid-column:2;grid-row:2}
#bio .fiume img{position:absolute;left:0;top:57.76%;width:100%;transform:translateX(-10.46%) scale(1.2751);transform-origin:100% 40.34%}
#bio .pascoli img{transform:translateX(-10.46%) scale(1.2751);transform-origin:0 74.96%}
body.phone #bio .g{--cs:88vw;grid-template-columns:1fr;grid-template-rows:none;justify-items:center}
body.phone #bio .w{grid-row:auto;padding:0 7vw 4vh;width:auto;box-sizing:border-box}body.phone #bio .w h2{font-size:12vw!important}body.phone #bio .sky{grid-column:1;grid-row:auto}
body.phone #bio .river{display:flex;width:100vw;overflow-x:auto;overflow-y:hidden;scrollbar-width:none;padding:0 6vw}body.phone #bio .g{row-gap:0}body.phone #bio .river .cell{flex:none}
"""
a = s.index('<div id="bio">'); b = s.index('<audio id="a"', a)
old = s[a:b]
m = re.search(r'<div class="w">(.*)</div></div>\s*$', old, re.S)
inner = m.group(1)
inner = re.sub(r'<h3 id="tlh"></h3><dl id="tl"></dl>', '<h3 id="tlh" hidden></h3><dl id="tl" hidden></dl>', inner)
inner = inner.replace('<img class="sig"', '<a class="cvl" id="bcv" target="_blank" rel="noopener" href="cv/laurence-who-cv-it.pdf">scarica il CV</a>' + (' <a class="cvl" id="bfam" href="../famiglia/">albero di famiglia</a>' if FAMMODE else '') + '<br><img class="sig"')
new = ('<div id="bio"><button class="x">×</button><div class="g"><div class="w">' + inner + '</div>'
       '<div class="cell sky"><img src="i3/fogne.webp" alt="Pascoli nel cielo visti dalle Fogne" loading="lazy"></div>'
       '<div class="river"><div class="cell fiume"><img src="i3/fiume.webp" alt="Il fiume che esce dalla diga" loading="lazy"></div>'
       '<div class="cell pascoli"><img src="i3/pascoli.webp" alt="I Pascoli nel cielo visti dall\'alto" loading="lazy"></div></div></div></div>\n')
s = s[:a] + new + s[b:]
fit = """<script>(()=>{const B=document.getElementById('bio'),PH=document.body.classList.contains('phone');
function fit(){const w=B.querySelector('.w'),cv=document.getElementById('cvb'),bc=document.getElementById('bcv');if(cv&&bc){bc.textContent=cv.textContent||'scarica il CV';bc.href=cv.href}const bf=document.getElementById('bfam');if(bf)bf.textContent=/download/i.test(bc.textContent)?'family tree':'albero di famiglia';
 if(PH){const b2p=document.getElementById('b2');if(b2p&&!b2p.querySelector('.pb'))b2p.innerHTML=b2p.innerHTML.replace(/\. (Lorenzo Ritacco )/,(m,x)=>'.<span class="pb">'+(/Ritacco began/.test(b2p.textContent)?'history':'storia')+'</span>'+x);w.querySelector('ol').style.fontSize='';const rv=B.querySelector('.river'),pc=B.querySelector('.pascoli');rv.scrollLeft=0;rv.scrollLeft=pc.getBoundingClientRect().left-rv.getBoundingClientRect().left-innerWidth*.06;return}
 const b2=document.getElementById('b2');if(b2&&!b2.querySelector('.pb'))b2.innerHTML=b2.innerHTML.replace(/\. (Lorenzo Ritacco )/,(m,x)=>'.<span class="pb">'+(/Ritacco began/.test(b2.textContent)?'history':'storia')+'</span>'+x);
 const cs=B.querySelector('.sky').getBoundingClientRect().height,lim=cs*(1+.12+.530-.04);const t=w.querySelector('ol');let lo=10,hi=60;for(let k=0;k<16;k++){const m=(lo+hi)/2;t.style.fontSize=m+'px';if(w.scrollHeight>lim)hi=m;else lo=m}t.style.fontSize=lo+'px'}
new MutationObserver(()=>{if(B.classList.contains('on'))requestAnimationFrame(fit)}).observe(B,{attributes:true,attributeFilter:['class']});
addEventListener('resize',()=>{if(B.classList.contains('on'))fit()});document.querySelectorAll('#lang button').forEach(b=>b.addEventListener('click',()=>setTimeout(()=>{if(B.classList.contains('on'))fit()},50)))})()</script>"""

# ---------- agganci tra il sito e il cielo 3D ----------
s = rep(s, 'function show(i){', 'function show(i,q3){if(!q3&&window.S3)S3.enter(i);')
s = rep(s, 'function leave(){', 'function leave(q3){if(!q3&&window.S3)S3.leave();')
s = rep(s, "$('back').onclick=leave;", "$('back').onclick=()=>leave();window.L2={enter,leave,show};")

# dentro un progetto il dossier sale solo se il dito parte dal fondo dello schermo (ultimo 22%);
# altrove la pagina resta ferma e il gesto va al cielo (giro, zoom), senza scatti
s = rep(s, "if(atTop()&&dy>30){e.preventDefault();y0=null;goDown()}",
        "if(atTop()&&y0<innerHeight*.78){if(e.cancelable)e.preventDefault();return}if(atTop()&&dy>30){e.preventDefault();y0=null;goDown()}")
js = rep(js, "cv.addEventListener('pointerdown',e=>{if(PT.size>=1&&e.isPrimary===false)return;",
         "cv.addEventListener('pointerdown',e=>{if(PT.size>=1&&e.isPrimary===false)return;if(e.pointerType==='touch'&&document.body.classList.contains('in')&&e.clientY>innerHeight*.78&&PT.size<2)return;")
# bio: "moltitudine di persone" porta all'albero di famiglia (stessa scheda)
if FAMMODE: s = rep(s, "let h=esc(t);N.forEach(n=>{const e=esc(n);h=h.split(e).join(U[n]?`<a class=\"pn\" href=\"${esc(U[n])}\" target=\"_blank\" rel=\"noopener\">${e}</a>`",
        "U['moltitudine di persone']=U['multitude of people']='../famiglia/';let h=esc(t);N.forEach(n=>{const e=esc(n);h=h.split(e).join(U[n]?`<a class=\"pn\" href=\"${esc(U[n])}\"${U[n][0]=='.'?'':' target=\"_blank\" rel=\"noopener\"'}>${e}</a>`")
# risorse: quelle del sito restano sul sito vero
# il visore delle prove accetta solo file propri: le risorse si caricano insieme alla pagina

s = rep(s, '</style>', css3 + css_bio + PA.CSS + '</style>')
_k = js.rindex('})();'); js = js[:_k] + PA.JS + js[_k:]
s = rep(s, '<svg id="sky"', '<canvas id="c3"></canvas>' + ('<div id="finfo"><h2></h2><p></p></div><script src="../famiglia/stelle.js?v=5"></script>' if FAMMODE else '') + '<script>' + js + '</script><svg id="sky"')
s = rep(s, '</body>', fit + '</body>')
s = s.replace('<title>', '<title>prova 3D · ', 1)

open(TMP + '/sito3d.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
