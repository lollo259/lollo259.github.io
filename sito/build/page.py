import json
import os
B=os.path.dirname(os.path.abspath(__file__))+'/'
D=B+'../dati/'
ROOT=B+'../../'
SD=None
OUT=os.environ.get('OUT2D',B+'../tmp/cielo2d.html')
sh=json.load(open(D+'final.json')); bio=json.load(open(D+'bio2.json',encoding='utf-8')); tl=json.load(open(D+'timeline.json',encoding='utf-8'))
works={
 'lapide':['…a lapide ad astra',['per pianoforte, contrabbasso, arpa, danzatrice e scultura','for piano, double bass, harp, dancer and sculpture'],['Stefano Sciascia','Lorenzo Flori','Milica Horvat','Marta Chiusso','Andrew Quinn'],'lapide'],
 'viola':['Rapsodia in Viola',['per viola e fiori','for viola and flowers'],['Duo Morpheus','Milena Petković'],'viola'],
 'freeland':['Freeland',['installazione per violino, violoncello, pianoforte e pittura','installation for violin, cello, piano and painting'],['Tijana Drinić','Emanuele F. Ruzzier'],'freeland'],
 'modern':['Modern Times',['per due pianoforti','for two pianos'],['Duo En Blanc Et Noir','Matteo Di Bella'],'modern'],
 'asombros':['Asombros',['concerto per mago ed ensemble','concerto for magician and ensemble'],[['Diego Allegri','https://www.instagram.com/diegoallegri/'],'Nicolò Tosin','Isacco Lenhardt','Gabinete radiofónico de ilusiones','Trio Ives','Duo Morpheus'],'asombros'],
 'water':['Be Water',['cortometraggio per illustratore, pianoforte, voce barocca e narratore','short film for illustrator, piano, baroque voice and narrator'],[['Simone Pinna','https://www.instagram.com/sime1art/'],'Evita Bertolini','Isacco Lenhardt'],'water'],
 'libro':['Il Quadrante delle emozioni',['libro d’arte','art book'],[['Simone Pinna','https://www.instagram.com/sime1art/']],''],
 'papa':['Papatūānuku',['libro e partitura concettuale','book and conceptual score'],[],'papa'],
 'road':['The Road',['recital pianistico attraverso l’America','a piano recital across America'],[],'road'],
 'planets':['The Planets',['per due pianoforti e video','for two pianos and video'],['Duo En Blanc Et Noir','Lorenzo Bosich','Andrew Quinn'],'planets']}
DEF=[['Un quadrato in cui collocare le emozioni: l’arte come incontro di quattro domini, l’artista, l’opera, il pubblico e il luogo, e la bolla che si forma dove si toccano.','Lo squared circle, il ring del wrestling: il cerchio diventato quadrato, dove le emozioni diventano un luogo e le storie restano.'],['A square in which to place the emotions: art as the meeting of four domains, the artist, the work, the audience and the place, and the bubble that forms where they touch.','The squared circle, the wrestling ring: the circle turned square, where emotions become a place and the stories remain.']]
cells={w['id']:w['cell'] for w in json.load(open(D+'works.json'))}
W=[]
HIDE={'papa','road'}  # nascosti per ora, vedi esperimenti/nascosti.md
PG=json.load(open(D+'pages.json'))
exec(open(B+'pf.py',encoding='utf-8').read())
VID=json.load(open(ROOT+'shorts/videos.json',encoding='utf-8'))['videos']
for o in sh:
    if o['id'] in HIDE: continue
    t,d,p,dos=works[o['id']]; W.append({'t':t,'d':d,'p':p,'dos':dos,'cell':cells[o['id']],'pg':{l:PG[dos+'-'+l] for l in ('it','en') if dos+'-'+l in PG},**({'def':DEF} if o['id']=='libro' else {}),**o})
data=json.dumps(W,ensure_ascii=False,separators=(',',':')); bj=json.dumps(bio,ensure_ascii=False)
html=r'''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#2440d8"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Laurence Who"><link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="img/app-180.png"><link rel="icon" href="img/app-192.png">
<title>Laurence Who · costellazioni</title>
<meta name="claude:search" content="Esperimento di homepage per un musicista: un cielo blu con una costellazione per ogni opera, ispirata alle costellazioni vere; due seguono i disegni di Simone Pinna. Cliccando si entra nella costellazione con le persone coinvolte e il dossier. Bio come voce di dizionario, ricerca, scala 1 cm = 1 ricordo, musica, italiano e inglese.">
<style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;overflow:hidden;font-family:'Helvetica Neue',Helvetica,Arial,sans-serif;user-select:none}
body{--bg:#2440d8;--ac:#f0628f;background:var(--bg);transition:background .6s}
svg{position:fixed;inset:0;width:100%;height:100%}
svg .bgr{fill:var(--bg);transition:fill .6s}
.dust{fill:#fff}
.c{cursor:pointer}
.c .hit{fill:transparent}
.c line{stroke:#fff;stroke-opacity:.35;vector-effect:non-scaling-stroke;stroke-width:1;transition:stroke-opacity .4s}
.c circle.st{fill:#fff}.c .main{fill:var(--ac)!important}
.c .name{fill:#fff;font-weight:600;transition:opacity .4s}
.c .sl{fill:#fff;opacity:0;transition:opacity .4s}
.c image{opacity:0;transition:opacity .9s;pointer-events:none}
.c image.dk{mix-blend-mode:multiply;filter:grayscale(1) contrast(1.2)}
.c image.lt{mix-blend-mode:screen;filter:grayscale(1) brightness(1.1)}
.c:hover line,.c.hov line,.c.wave line{stroke-opacity:.95}.c .name{transition:opacity .4s,fill .3s}.c.wave .name{fill:var(--ac)}.c.wave .main{animation:pulse .9s}

.c.dim{opacity:.12;transition:opacity .6s}
.c.zoom image{opacity:.85}body.night .c image:not(.wl){filter:brightness(0) invert(.88)}.c.zoom image.wl{opacity:.75}body.night .c.zoom image{opacity:.7}.c.zoom .sl{opacity:1}.c.zoom line{stroke-opacity:.8}.c.zoom .name{opacity:0}
.c .satg:hover .st{fill:var(--ac)}.c.zoom a.satg .sl{text-decoration:underline;text-underline-offset:3px}
.c.found .main{animation:pulse 1.2s infinite}@keyframes pulse{50%{opacity:.35}}
#art{position:fixed;left:6vw;top:calc(7vh + clamp(44px,7.5vw,128px)*1.8 + 18px);color:#fff;font-size:14px;opacity:.75;text-decoration:none;transition:opacity .5s}#mus{position:fixed;left:6vw;top:calc(7vh + clamp(44px,7.5vw,128px)*1.8 + 40px);color:#fff;font-size:14px;opacity:.75;transition:opacity .5s}body.in #mus,body.ov #mus{opacity:0}body.phone #mus{position:absolute;top:calc(5vh + 120px)}#art:hover{opacity:1}body.in #art,body.ov #art{opacity:0;pointer-events:none}body.phone #art{position:absolute;top:calc(5vh + 98px)}
h1{position:fixed;left:6vw;top:7vh;font-size:clamp(44px,7.5vw,128px);line-height:.9;color:var(--ac);font-weight:700;letter-spacing:-.03em;cursor:pointer;transition:opacity .5s}
h1:hover{opacity:.85}
nav{position:fixed;left:6vw;bottom:8vh;transition:opacity .5s}
nav a{display:block;color:#fff;font-size:clamp(20px,2.1vw,28px);font-weight:500;line-height:1.6;cursor:pointer;text-decoration:none}
nav a::before{content:"";display:inline-block;width:0;height:3px;background:var(--ac);vertical-align:middle;transition:all .3s}
nav a:hover::before,nav a.on::before{width:36px;margin-right:14px}
#qb{position:relative;width:min(300px,80vw);margin-bottom:20px}#q{display:block;width:100%;padding-right:34px!important;background:none;border:0;border-bottom:2px solid rgba(255,255,255,.5);color:#fff;font:16px 'Helvetica Neue',Helvetica,Arial,sans-serif;padding:8px 0;outline:0}
#q::placeholder{color:rgba(255,255,255,.8)}#q:focus{border-color:#fff}
#scale{position:fixed;right:5vw;bottom:5vh;color:#fff;font-size:13px;text-align:right;pointer-events:none}
#scale div{width:var(--w,80px);height:7px;border:2px solid #fff;border-top:0;margin:0 0 5px auto;transition:width .8s}
#trk{background:none;border:0;color:#fff;font:inherit;opacity:.7;cursor:pointer}#trk.wait{animation:trkw 1.6s ease-in-out infinite}@keyframes trkw{50%{opacity:.25}}
#mus i{font-style:normal}
#magic{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:6;display:none}
#night{background:none;border:0;color:#fff;font:inherit;font-size:16px;opacity:.75;cursor:pointer;padding:0 2px;transition:transform .6s}#night:hover{transform:rotate(-20deg)}
@property --ac{syntax:'<color>';inherits:true;initial-value:#f0628f}
body{transition:background 1.4s ease,--ac 1.8s ease}
body.night{--bg:#05060b;--ac:#62e39a}

::view-transition-old(root),::view-transition-new(root){animation:none;mix-blend-mode:normal}
::view-transition-new(root){animation:wipe 1.3s cubic-bezier(.6,0,.2,1)}
@keyframes wipe{from{clip-path:circle(0 at var(--wx,90%) var(--wy,6%))}to{clip-path:circle(150vmax at var(--wx,90%) var(--wy,6%))}}body.night #ground .sea{background:linear-gradient(#0a0d18,#020306)}
/* apertura: acqua all'orizzonte, la telecamera sale, le stelle si formano */
#intro{position:fixed;inset:0;z-index:30;pointer-events:none}
#dusk{position:absolute;inset:0;background:linear-gradient(to bottom,#2440d8 0 16%,#5a55d8 16% 31%,#9a6fd0 31% 46%,#e97fb0 46% 62%,#ffb3c4 62% 80%,#ffd9c4 80%)}
body.night #dusk{background:linear-gradient(to bottom,#05060b 0 16%,#0b1022 16% 31%,#121b3b 31% 46%,#1b2b52 46% 62%,#263c63 62% 80%,#34506f 80%)}
body.hold *,body.hold *::before,body.hold *::after{animation-play-state:paused!important}
#tap{position:absolute;left:0;right:0;bottom:calc(9vh + env(safe-area-inset-bottom));text-align:center;color:#1b1f5e;font-size:15px;font-weight:700;letter-spacing:.18em;text-transform:lowercase;opacity:0;transition:opacity .5s;pointer-events:none}
body.night #tap{color:#cfe9da}
body.hold #tap{opacity:1;animation:tapp 2.2s ease-in-out infinite!important;animation-play-state:running!important}@keyframes tapp{50%{opacity:.35}}
body.hold #intro{cursor:pointer}
#words{position:absolute;inset:0;display:grid;grid-template-rows:16fr 15fr 15fr 16fr 18fr 20fr;padding:0 6vw;pointer-events:none}
#words b{display:flex;align-items:center;font:700 clamp(30px,6.4vw,104px)/1 'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:-.04em;color:#fff;opacity:0;transform:translateY(.3em);animation:wordin .9s cubic-bezier(.2,.8,.2,1) forwards}
#words b:nth-child(2){animation-delay:.15s}#words b:nth-child(3){animation-delay:.3s;color:#fff}#words b:nth-child(4){animation-delay:.45s;color:#2440d8}#words b:nth-child(5){animation-delay:.6s;color:#2440d8}
body.night #words b{color:#d9ffe9}body.phone #words b{font-size:clamp(30px,11.5vw,60px)}body.phone #words b{justify-content:center;text-align:center}
body.phone #top{left:0;right:0;justify-content:center}
body.phone h1{left:0!important;right:0;text-align:center;top:calc(env(safe-area-inset-top) + 4.5vh + 44px)!important}
body.phone #art,body.phone #mus{left:0!important;right:0;text-align:center}
body.phone #art{top:calc(env(safe-area-inset-top) + 4.5vh + 44px + 96px)!important}body.phone #mus{top:calc(env(safe-area-inset-top) + 4.5vh + 44px + 117px)!important}
@keyframes wordin{to{opacity:1;transform:none}}
body.hold #words b{animation-play-state:running!important}
#words{transition:opacity .5s}body.intro:not(.hold) #words{opacity:0;transition-delay:.2s}
#bluetop{position:absolute;left:0;right:0;top:0;height:16%;background:var(--bg);animation:bluegrow 2.6s cubic-bezier(.65,0,.25,1) .7s forwards}
@keyframes bluegrow{to{height:100%}}
#intro{animation:introfade .5s linear 3.3s forwards}@keyframes introfade{to{opacity:0}}
#ground{position:absolute;left:0;right:0;bottom:0;height:34vh;overflow:hidden;animation:cam 6.2s cubic-bezier(.55,0,.25,1) 2.4s forwards}
@keyframes cam{to{transform:translateY(110%)}}
#ground .sea{position:absolute;inset:0;background:linear-gradient(#1b2ea8,#0d1866 70%,#081046)}
#ground .sea:before{content:'';position:absolute;inset:0;background:repeating-linear-gradient(to bottom,rgba(255,255,255,.0) 0 7px,rgba(255,255,255,.07) 7px 8px);animation:waves 3.5s linear infinite}
@keyframes waves{to{background-position:0 16px}}
#ground .sea:after{content:'';position:absolute;left:0;right:0;top:0;height:1px;background:rgba(255,220,230,.75);box-shadow:none}
#ground .glint{position:absolute;left:58%;top:0;width:120px;height:100%;margin-left:-60px;background:repeating-linear-gradient(to bottom,rgba(255,215,225,.0) 0 9px,rgba(255,215,225,.4) 9px 11px);-webkit-mask:linear-gradient(to bottom,#000,transparent);mask:linear-gradient(to bottom,#000,transparent);animation:glint2 2.2s ease-in-out infinite alternate}
@keyframes glint2{from{transform:scaleX(.6);opacity:.6}to{transform:scaleX(1.2);opacity:1}}
body.intro svg#sky{overflow:visible;animation:skyup 3.6s cubic-bezier(.3,.6,.2,1) 3s both}@keyframes skyup{from{transform:translateY(-12vh)}to{transform:none}}
body.intro #L0{animation:lay 2.4s ease 3s both}body.intro #L1{animation:lay 2.2s ease 3.6s both}body.intro #L2{animation:lay 2s ease 4.2s both}
body.intro .c{animation-delay:calc(var(--ad,0s) + 4.6s)}
body.intro h1{z-index:31;animation:sunset 3.4s cubic-bezier(.3,.6,.2,1) .3s both}
@keyframes sunset{0%{opacity:0;transform:translateY(.35em);color:#ffd9a0}35%{opacity:1;color:#ffad7a}70%{color:#ff7f8f}100%{opacity:1;transform:none;color:#f0628f}}
@keyframes sunsetN{0%{opacity:0;transform:translateY(.35em);color:#d9ffe9}50%{opacity:1;color:#9df0c0}100%{opacity:1;transform:none;color:#62e39a}}
body.night.intro h1{animation-name:sunsetN}
body.intro nav,body.intro #top,body.intro #art,body.intro #mus,body.intro #scale{animation:uiin 1.2s ease 5.6s both}@keyframes uiin{from{opacity:0}to{opacity:1}}
body.introdone #intro{display:none}#trk:hover{opacity:1}
#top{position:fixed;right:5vw;top:6vh;display:flex;gap:26px;align-items:center;color:#fff;font-size:14px;font-weight:600}
#lang button{background:none;border:0;color:#fff;font:inherit;opacity:.5;cursor:pointer;padding:4px 2px}#lang button.on{opacity:1}
#music{position:absolute;right:0;bottom:6px;background:none;border:0;cursor:pointer;color:#fff;font-size:20px;opacity:.45;transition:opacity .3s,transform .3s}#music.on{opacity:1}#music.on{animation:beat 1.6s infinite}@keyframes beat{50%{transform:translateY(-2px)}}
#music i{display:block;width:3px;height:4px;background:#fff;border-radius:2px;transition:height .3s}
#music.on i{animation:eq 1s infinite ease-in-out}#music.on i:nth-child(2){animation-delay:-.3s}#music.on i:nth-child(3){animation-delay:-.6s}#music.on i:nth-child(4){animation-delay:-.15s}
@keyframes eq{0%,100%{height:5px}50%{height:20px}}
#works{position:fixed;left:calc(6vw + 190px);bottom:calc(8vh + 4px);opacity:0;pointer-events:none;transition:opacity .4s}body.list #works{opacity:1;pointer-events:auto}#qb{transition:opacity .4s}body.list #qb{opacity:0;pointer-events:none}#works a{display:block;color:#fff;font-size:17px;line-height:1.75;cursor:pointer}#works a:hover{color:var(--ac)}body.in #works{opacity:0;pointer-events:none}
#back{position:fixed;left:6vw;top:6vh;color:#fff;font-size:17px;font-weight:600;background:none;border:0;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .5s;padding:10px 0}
#info{position:fixed;left:6vw;bottom:8vh;max-width:34ch;color:#fff;opacity:0;pointer-events:none;transition:opacity .5s}
#nav2{display:flex;gap:10px;margin-bottom:14px}body.phone #nav2{justify-content:center}#nav2 button{width:38px;height:38px;border:1.5px solid rgba(255,255,255,.7);border-radius:50%;background:none;color:#fff;font-size:22px;line-height:1;cursor:pointer;transition:background .2s,color .2s}#nav2 button:hover{background:#fff;color:var(--bg)}
#info h2{font-size:clamp(34px,4.4vw,60px);line-height:1;letter-spacing:-.02em;color:var(--ac)}
#dl{color:inherit;text-decoration:none;white-space:nowrap}#dl h2{display:inline}#dl:hover h2{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:6px}
#info p{font-size:17px;margin-top:12px;line-height:1.45}
#pf{position:fixed;inset:0;background:var(--bg);color:#fff;opacity:0;pointer-events:none;transition:opacity .6s;padding:12vh 6vw;z-index:5}#pf.on{opacity:1;pointer-events:auto}#pf h2{font-size:clamp(44px,6vw,92px);color:var(--ac);letter-spacing:-.03em}#pf p{font-size:19px;margin-top:20px;max-width:40ch;line-height:1.5}#pf .x{position:fixed;right:5vw;top:6vh;background:none;border:0;color:#fff;font-size:17px;font-weight:600;cursor:pointer}
#pf h3,#vd h3{font-size:13px;letter-spacing:.16em;text-transform:uppercase;opacity:.7;margin:44px 0 12px;font-weight:600}
#pfl{max-width:1100px}#pfl .fl{display:flex;flex-wrap:wrap;gap:4px 0;line-height:1.05}#pfl{max-width:1240px}#pfl .tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:34px 22px;margin-top:40px}
#pfl .tile{all:unset;cursor:pointer;display:block;color:#fff;opacity:0;transform:translateY(18px);transition:opacity .7s,transform .7s}#pf.on #pfl .tile{opacity:1;transform:none}
#pfl .tile:nth-child(2){transition-delay:.07s}#pfl .tile:nth-child(3){transition-delay:.14s}#pfl .tile:nth-child(4){transition-delay:.21s}#pfl .tile:nth-child(5){transition-delay:.28s}#pfl .tile:nth-child(6){transition-delay:.35s}#pfl .tile:nth-child(7){transition-delay:.42s}#pfl .tile:nth-child(8){transition-delay:.49s}
#pfl .im{display:block;aspect-ratio:4/5;overflow:hidden;border-radius:4px;background:rgba(255,255,255,.08)}#pfl .im img{width:100%;height:100%;object-fit:cover;object-position:top;display:block;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
#pfl .tile:hover .im img,#pfl .tile:focus-visible .im img{transform:scale(1.05)}#pfl .tile b{display:block;font-size:20px;font-weight:600;margin-top:12px;letter-spacing:-.01em;transition:color .3s}#pfl .tile:hover b{color:var(--ac)}#pfl .tile i{display:block;font-style:normal;font-size:14px;opacity:.7;margin-top:3px}
#pfl .pfi{display:grid;grid-template-columns:1fr 1fr;gap:10px 60px;margin-top:30px}#pfl .pfi p{font-size:16px;line-height:1.55;opacity:.9;margin:4px 0}#pfl .pfi i{font-style:normal;opacity:.55;margin-right:12px}
body.phone #pfl .tiles{grid-template-columns:1fr 1fr;gap:24px 14px}body.phone #pfl .tile b{font-size:17px}body.phone #pfl .pfi{grid-template-columns:1fr}
#pfl .fl button{all:unset;cursor:pointer;font-size:clamp(20px,2.2vw,30px);font-weight:600;letter-spacing:-.02em;color:#fff;opacity:0;transform:translateY(12px);transition:opacity .6s,transform .6s,color .3s}#pf.on #pfl .fl button{opacity:1;transform:none}#pfl .fl button:after{content:' / ';color:rgba(255,255,255,.35);font-weight:400;white-space:pre}#pfl .fl button:last-child:after{content:''}#pfl .fl button:hover,#pfl .fl button.on{color:var(--ac)}#pfl .pd{min-height:1.5em;font-size:17px;line-height:1.45;max-width:60ch;margin-top:14px;opacity:.9}#pfx#pfl .r{display:grid;grid-template-columns:minmax(150px,280px) 1fr;gap:6px 28px;padding:11px 0;border-top:1px solid rgba(255,255,255,.22);opacity:0;transform:translateY(14px);transition:opacity .6s,transform .6s}#pf.on #pfl .r{opacity:1;transform:none}#pfl .r b{font-weight:600;font-size:17px}#pfl .r span{font-size:16px;opacity:.85;line-height:1.45}
body.phone #pfl .r{grid-template-columns:1fr;gap:2px}
#pf .btn{margin-top:28px}
#cf{display:grid;gap:12px;max-width:560px;margin:26px 0 40px}#cf input,#cf textarea{font:inherit;font-size:17px;color:#fff;background:rgba(255,255,255,.08);border:0;border-bottom:2px solid rgba(255,255,255,.5);padding:12px 14px;border-radius:6px 6px 0 0;outline:0;resize:vertical;-webkit-appearance:none;appearance:none}#cf input::placeholder,#cf textarea::placeholder{color:rgba(255,255,255,.6)}#cf input:focus,#cf textarea:focus{border-bottom-color:#fff;background:rgba(255,255,255,.14)}#cf .row{display:flex;gap:18px;align-items:center;flex-wrap:wrap}#cf .btn{margin:6px 0 0;background:none;cursor:pointer;font:inherit;font-weight:600}#cf .btn:disabled{opacity:.5}#cfst{font-size:15px;opacity:.9}
#vd{position:fixed;inset:0;background:var(--bg);color:#fff;opacity:0;pointer-events:none;transition:opacity .6s;padding:12vh 6vw;z-index:5;overflow:auto}#vd.on{opacity:1;pointer-events:auto}#vd h2{font-size:clamp(44px,6vw,92px);color:var(--ac);letter-spacing:-.03em}#vd .x{position:fixed;right:5vw;top:6vh;background:none;border:0;color:#fff;font-size:17px;font-weight:600;cursor:pointer;z-index:2}
#vsoon{font-size:clamp(26px,3.4vw,46px);margin-top:26px;opacity:.9;letter-spacing:-.01em}
#vplay{max-width:1100px;margin-top:28px;aspect-ratio:16/9;display:none;background:#000;border-radius:10px;overflow:hidden}#vplay.on{display:block}#vplay iframe{width:100%;height:100%;border:0;display:block}
#vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:26px 20px;max-width:1100px;margin-top:30px}#vgrid button{all:unset;cursor:pointer;display:block;color:#fff}#vgrid img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;display:block;transition:transform .5s,filter .5s;filter:saturate(.9)}#vgrid button:hover img,#vgrid button:focus-visible img{transform:scale(1.03);filter:none}#vgrid span{display:block;margin-top:9px;font-size:15px;line-height:1.35}#vgrid i{display:block;font-style:normal;font-size:13px;opacity:.6;margin-top:2px}#vgrid button.on span{color:var(--ac)}
body.phone #vgrid{grid-template-columns:1fr 1fr;gap:16px 12px}
/* cielo vivo */
.dust.tw{animation:tw var(--d,5s) ease-in-out var(--dl,0s) infinite alternate}@keyframes tw{from{opacity:var(--o,.4)}to{opacity:.04}}
#L0 .dr{animation:drift0 260s linear infinite alternate}#L1 .dr{animation:drift1 170s linear infinite alternate}#L2 .dr{animation:drift2 110s linear infinite alternate}
@keyframes drift0{to{transform:translate(-40px,-14px)}}@keyframes drift1{to{transform:translate(-80px,-30px)}}@keyframes drift2{to{transform:translate(-140px,-50px)}}
#L0,#L1,#L2{opacity:0;animation:lay 2.2s ease forwards}#L1{animation-delay:.35s}#L2{animation-delay:.8s}@keyframes lay{to{opacity:1}}
.halo{transform-box:fill-box;transform-origin:center;animation:halo var(--hd,7s) ease-in-out var(--hl,0s) infinite alternate}@keyframes halo{from{transform:scale(.82);opacity:.75}to{transform:scale(1.12);opacity:1}}
.halo .spk{transform-box:fill-box;transform-origin:center;animation:spk calc(var(--hd,7s)*1.7) linear infinite}@keyframes spk{to{transform:rotate(12deg)}}
.lay{transition:none}
body.warp #L2 .dr{animation:warp2 1.2s cubic-bezier(.3,.6,.2,1),drift2 110s linear infinite alternate}body.warp #L1 .dr{animation:warp1 1.2s cubic-bezier(.3,.6,.2,1),drift1 170s linear infinite alternate}
#L1 .dr,#L2 .dr{transform-box:view-box;transform-origin:50% 50%}
@keyframes warp2{0%{opacity:1}40%{opacity:.55}100%{opacity:1}}@keyframes warp1{40%{opacity:.7}}
#torch{display:none!important;position:fixed;left:0;top:0;width:520px;height:520px;margin:-260px 0 0 -260px;border-radius:50%;pointer-events:none;z-index:1;background:radial-gradient(circle,rgba(255,255,255,.075),rgba(255,255,255,0) 65%);opacity:0;transition:opacity .8s;will-change:transform}
#torch{display:none}
.shoot{stroke:url(#sg);stroke-width:1.3;stroke-linecap:round;fill:none;opacity:0;vector-effect:non-scaling-stroke}.shoot.go{animation:shoot 1.4s ease-out}
#sat.go{animation:sat 0s}@keyframes rip{from{r:0;opacity:.7}to{r:var(--rr,90px);opacity:0}}
@keyframes spark{to{transform:translate(var(--dx),var(--dy));opacity:0}}
.c.redraw:not(.zoom) line{stroke-dasharray:var(--len,400);animation:redraw .9s cubic-bezier(.3,.7,.2,1)}@keyframes redraw{from{stroke-dashoffset:var(--len,400)}}
.c circle.st{transform-box:fill-box;transform-origin:center}.c .main{animation:breathe 4.5s ease-in-out infinite}@keyframes breathe{50%{opacity:.55}}
.c circle.st:not(.main){animation:glint var(--g,7s) ease-in-out var(--gd,0s) infinite}@keyframes glint{0%,86%,100%{opacity:1}92%{opacity:.35}}
.c{opacity:0;animation:appear 1.6s ease var(--ad,0s) forwards}@keyframes appear{to{opacity:1}}.c.dim{animation:none;opacity:.12}
.c.zoom .satg{opacity:0;animation:appear .8s ease var(--sd,0s) forwards}
#shoot{stroke:url(#sg);stroke-width:1.6;stroke-linecap:round;fill:none;opacity:0;vector-effect:non-scaling-stroke}#shoot.go{animation:shoot 1.1s ease-out}@keyframes shoot{0%{opacity:0;stroke-dashoffset:1}15%{opacity:1}100%{opacity:0;stroke-dashoffset:-1}}
body.phone .c.pend{opacity:0!important;translate:0 60px;animation:none!important}body.phone .c.vis{opacity:1;translate:none;animation:none!important;transition:opacity 1s ease,translate 1.1s cubic-bezier(.2,.7,.2,1)}body.phone .c.vis.dim{opacity:.12}
 /* telefono: interfaccia da app */
html{-webkit-tap-highlight-color:transparent}
body.phone{overscroll-behavior-y:none;-webkit-user-select:none;user-select:none}
body.phone input,body.phone textarea,body.phone #bio,body.phone .ov .w{-webkit-user-select:text;user-select:text}
body.phone button,body.phone a{touch-action:manipulation}
body.phone h1{top:calc(env(safe-area-inset-top) + 4.5vh + 44px)!important;font-size:46px!important}
body.phone #top{top:calc(env(safe-area-inset-top) + 4.5vh);gap:16px}
body.phone #top button{min-width:36px;min-height:36px}body.phone #trk{display:none}body.phone #music.wait{animation:trkw 1.6s ease-in-out infinite}
/* barra delle schede */
body.phone nav{left:0;right:0;bottom:0;padding:0 0 env(safe-area-inset-bottom);display:block;background:var(--bg);border-top:1px solid rgba(255,255,255,.16);transition:background 1.4s,opacity .4s,transform .45s cubic-bezier(.2,.8,.2,1)}
body.phone nav .tabs{width:100%;display:grid;grid-template-columns:repeat(5,1fr);height:62px}
body.phone nav a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font-size:11px!important;font-weight:600;line-height:1;letter-spacing:.01em;opacity:.62;transition:opacity .2s,color .2s}
body.phone nav a::before{content:"";display:block;width:24px;height:24px;margin:0!important;background:currentColor;-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat;transition:transform .25s cubic-bezier(.3,1.6,.5,1)}
body.phone nav a.on{opacity:1;color:var(--ac)}body.phone nav a.on::before{width:24px!important;transform:scale(1.12)}
body.phone nav a:active::before{transform:scale(.86)}
body.phone nav a[data-k=bio]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%274.2%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%274.2%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3C/svg%3E")}body.phone nav a[data-k=opere]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%274%27%20cy%3D%2718%27%20r%3D%272%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%279%27%20cy%3D%2710%27%20r%3D%272.3%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2715%27%20cy%3D%2713%27%20r%3D%271.8%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2720%27%20cy%3D%275%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M5.2%2016.4%208%2011.8M11%2010.9l2.4%201.3M16.1%2011.4l3-4.8%27/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%274%27%20cy%3D%2718%27%20r%3D%272%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%279%27%20cy%3D%2710%27%20r%3D%272.3%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2715%27%20cy%3D%2713%27%20r%3D%271.8%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2720%27%20cy%3D%275%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M5.2%2016.4%208%2011.8M11%2010.9l2.4%201.3M16.1%2011.4l3-4.8%27/%3E%3C/svg%3E")}body.phone nav a[data-k=portfolio]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.2%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M3.2%209.0L5.2%2010.9%27/%3E%3Cpath%20d%3D%27M5.2%2010.9L10.6%208.1%27/%3E%3Cpath%20d%3D%27M5.2%2010.9L9.0%2018.5%27/%3E%3Cpath%20d%3D%27M12.3%209.4L20.8%206.2%27/%3E%3Cpath%20d%3D%27M12.3%209.4L12.1%2015.7%27/%3E%3Cpath%20d%3D%27M12.3%209.4L10.6%208.1%27/%3E%3Cpath%20d%3D%27M20.8%206.2L18.0%202.0%27/%3E%3Cpath%20d%3D%27M17.2%2022.0L14.7%2017.7%27/%3E%3Cpath%20d%3D%27M14.7%2017.7L12.1%2015.7%27/%3E%3Cpath%20d%3D%27M12.1%2015.7L10.2%2015.8%27/%3E%3Cpath%20d%3D%27M9.0%2018.5L10.2%2015.8%27/%3E%3Ccircle%20cx%3D%2717.2%27%20cy%3D%2722.0%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2714.7%27%20cy%3D%2717.7%27%20r%3D%271.7%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2712.1%27%20cy%3D%2715.7%27%20r%3D%271.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2712.3%27%20cy%3D%279.4%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2710.2%27%20cy%3D%2715.8%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%275.2%27%20cy%3D%2710.9%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2710.6%27%20cy%3D%278.1%27%20r%3D%271.7%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2720.8%27%20cy%3D%276.2%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%279.0%27%20cy%3D%2718.5%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%273.2%27%20cy%3D%279.0%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2718.0%27%20cy%3D%272.0%27%20r%3D%272.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.2%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Cpath%20d%3D%27M3.2%209.0L5.2%2010.9%27/%3E%3Cpath%20d%3D%27M5.2%2010.9L10.6%208.1%27/%3E%3Cpath%20d%3D%27M5.2%2010.9L9.0%2018.5%27/%3E%3Cpath%20d%3D%27M12.3%209.4L20.8%206.2%27/%3E%3Cpath%20d%3D%27M12.3%209.4L12.1%2015.7%27/%3E%3Cpath%20d%3D%27M12.3%209.4L10.6%208.1%27/%3E%3Cpath%20d%3D%27M20.8%206.2L18.0%202.0%27/%3E%3Cpath%20d%3D%27M17.2%2022.0L14.7%2017.7%27/%3E%3Cpath%20d%3D%27M14.7%2017.7L12.1%2015.7%27/%3E%3Cpath%20d%3D%27M12.1%2015.7L10.2%2015.8%27/%3E%3Cpath%20d%3D%27M9.0%2018.5L10.2%2015.8%27/%3E%3Ccircle%20cx%3D%2717.2%27%20cy%3D%2722.0%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2714.7%27%20cy%3D%2717.7%27%20r%3D%271.7%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2712.1%27%20cy%3D%2715.7%27%20r%3D%271.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2712.3%27%20cy%3D%279.4%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2710.2%27%20cy%3D%2715.8%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%275.2%27%20cy%3D%2710.9%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2710.6%27%20cy%3D%278.1%27%20r%3D%271.7%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2720.8%27%20cy%3D%276.2%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%279.0%27%20cy%3D%2718.5%27%20r%3D%271.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%273.2%27%20cy%3D%279.0%27%20r%3D%272.1%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Ccircle%20cx%3D%2718.0%27%20cy%3D%272.0%27%20r%3D%272.0%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3C/svg%3E")}body.phone nav a[data-k=video]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2718%27%20cy%3D%276%27%20r%3D%272.6%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M15.8%208.2%204%2020M14.4%206.6%207%2011M19.6%208.4%2015%2015.5%27%20opacity%3D%27.9%27/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2718%27%20cy%3D%276%27%20r%3D%272.6%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M15.8%208.2%204%2020M14.4%206.6%207%2011M19.6%208.4%2015%2015.5%27%20opacity%3D%27.9%27/%3E%3C/svg%3E")}body.phone nav a[data-k=contatti]::before{-webkit-mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%272.6%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M7.8%207.8a6%206%200%200%200%200%208.4M16.2%207.8a6%206%200%200%201%200%208.4M5%205a10%2010%200%200%200%200%2014M19%205a10%2010%200%200%201%200%2014%27/%3E%3C/svg%3E");mask-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.5%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2712%27%20cy%3D%2712%27%20r%3D%272.6%27%20fill%3D%27black%27%20stroke%3D%27none%27/%3E%3Cpath%20d%3D%27M7.8%207.8a6%206%200%200%200%200%208.4M16.2%207.8a6%206%200%200%201%200%208.4M5%205a10%2010%200%200%200%200%2014M19%205a10%2010%200%200%201%200%2014%27/%3E%3C/svg%3E")}
/* ricerca: una pillola sopra la barra, a portata di pollice */
body.phone nav #qb{position:absolute;left:4vw;right:4vw;bottom:calc(100% + 12px);width:auto!important;margin:0;background:rgba(255,255,255,.14);border-radius:999px;padding:0 16px;height:46px;display:flex;align-items:center}
body.phone body.night nav #qb,body.phone.night nav #qb{background:rgba(255,255,255,.09)}
body.phone #q{border:0!important;padding:0 34px 0 26px!important;height:46px;font-size:16px}
body.phone #qb::before{content:"";position:absolute;left:16px;top:14px;width:18px;height:18px;background:rgba(255,255,255,.75);-webkit-mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.7%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2710.5%27%20cy%3D%2710.5%27%20r%3D%276.5%27/%3E%3Cpath%20d%3D%27m15.5%2015.5%205%205%27/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.7%27%20stroke-linecap%3D%27round%27%20stroke-linejoin%3D%27round%27%3E%3Ccircle%20cx%3D%2710.5%27%20cy%3D%2710.5%27%20r%3D%276.5%27/%3E%3Cpath%20d%3D%27m15.5%2015.5%205%205%27/%3E%3C/svg%3E") center/contain no-repeat}
body.phone #music{right:8px!important;width:38px;height:38px}
body.phone.in nav{transform:translateY(calc(100% + 90px));opacity:0}
/* le sezioni salgono dal basso come fogli */
body.phone .ov,body.phone #bio{top:auto;bottom:0;height:calc(100% - env(safe-area-inset-top) - 14px);border-radius:22px 22px 0 0;padding:56px 6vw calc(40px + env(safe-area-inset-bottom));opacity:1;transform:translateY(102%);transition:transform .5s cubic-bezier(.2,.85,.2,1);box-shadow:0 -1px 0 rgba(255,255,255,.18);overscroll-behavior:contain;-webkit-overflow-scrolling:touch;z-index:8!important}
body.phone .ov.on,body.phone #bio.on{transform:none}
body.phone .ov.drag,body.phone #bio.drag{transition:none}
body.phone .ov::before,body.phone #bio::before{content:"";position:sticky;display:block;top:-46px;margin:-46px auto 34px;width:40px;height:5px;border-radius:3px;background:rgba(255,255,255,.4);z-index:3}
body.phone .ov .x,body.phone #bio .x{position:absolute!important;top:10px!important;right:12px!important;width:44px;height:44px;color:#fff!important;font-size:24px!important;border-radius:50%;font-size:24px;font-weight:400;display:flex;align-items:center;justify-content:center;background:rgba(255,255,255,.12)!important}
body.phone #shade{position:fixed;inset:0;background:rgba(0,0,0,.45);opacity:0;pointer-events:none;transition:opacity .45s;z-index:7}
body.phone.sheet #shade{opacity:1;pointer-events:auto}
/* dentro una costellazione: tasto indietro rotondo e scheda in basso */
body.phone #back{top:calc(env(safe-area-inset-top) + 3.5vh);left:4vw;padding:0 16px 0 12px;height:40px;border-radius:999px;background:rgba(0,0,0,.22);font-size:15px}
body.phone #info{bottom:calc(env(safe-area-inset-bottom) + 3vh)}
body.phone #nav2 button{width:44px;height:44px}

/* dock fluttuante */
#sbtn,#sx{display:none}
body.phone nav{left:0!important;right:0!important;bottom:0!important;padding:0 0 env(safe-area-inset-bottom)!important;border-radius:0;border:0!important;background:#5a55d8!important;box-shadow:none}body.night.phone nav{background:#0b1022!important}body.phone nav{overflow:hidden;box-sizing:border-box}body.phone nav #qb{box-sizing:border-box}body.phone nav a.on{color:#ffd9c4!important}body.night.phone nav a.on{color:var(--ac)!important}body.phone #sbtn,body.phone nav a{opacity:.8!important}body.phone nav a.on{opacity:1!important}
body.phone nav .tabs{grid-template-columns:repeat(6,1fr)!important;height:64px!important}
body.phone #sbtn{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;background:none;border:0;color:#fff;font:600 11px/1 'Helvetica Neue',Helvetica,Arial,sans-serif;opacity:.62;cursor:pointer}
body.phone #sbtn::before{content:"";display:block;width:24px;height:24px;background:currentColor;-webkit-mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.7%27%20stroke-linecap%3D%27round%27%3E%3Ccircle%20cx%3D%2710.5%27%20cy%3D%2710.5%27%20r%3D%276.5%27/%3E%3Cpath%20d%3D%27m15.5%2015.5%205%205%27/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20viewBox%3D%270%200%2024%2024%27%20fill%3D%27none%27%20stroke%3D%27black%27%20stroke-width%3D%271.7%27%20stroke-linecap%3D%27round%27%3E%3Ccircle%20cx%3D%2710.5%27%20cy%3D%2710.5%27%20r%3D%276.5%27/%3E%3Cpath%20d%3D%27m15.5%2015.5%205%205%27/%3E%3C/svg%3E") center/contain no-repeat}
body.phone nav #qb{position:static!important;display:none!important;height:64px!important;margin:0!important;background:none!important;padding:0 52px 0 14px!important}
body.phone nav #qb::before{left:16px!important;top:23px!important}
body.phone.searching nav .tabs{display:none!important}
body.phone.searching nav #qb{display:flex!important}
body.phone.searching #sx{display:flex;position:absolute;left:auto!important;right:18px!important;top:10px;margin:0;padding:0;width:44px;height:44px;border-radius:50%;border:0;background:rgba(255,255,255,.12);color:#fff;font-size:24px;align-items:center;justify-content:center}
body.phone #music{display:none!important}
body.phone #trk{display:inline-block!important;font-size:0!important}body.phone #trk::before{content:'♪';font-size:22px;line-height:1}
body.phone .ov,body.phone #bio{padding-bottom:calc(110px + env(safe-area-inset-bottom))!important}

body.dA,body.dC{background-image:linear-gradient(to bottom,rgba(4,8,60,.55) 0%,rgba(4,8,60,.18) 38%,rgba(255,255,255,0) 62%,rgba(255,190,210,.10) 100%);background-attachment:fixed}
body.dA::after,body.dC::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:40;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A//www.w3.org/2000/svg%27%20width%3D%27220%27%20height%3D%27220%27%3E%3Cfilter%20id%3D%27n%27%3E%3CfeTurbulence%20type%3D%27fractalNoise%27%20baseFrequency%3D%27.9%27%20numOctaves%3D%272%27%20stitchTiles%3D%27stitch%27/%3E%3CfeColorMatrix%20values%3D%270%200%200%200%201%20%200%200%200%200%201%20%200%200%200%200%201%20%200%200%200%20.55%200%27/%3E%3C/filter%3E%3Crect%20width%3D%27220%27%20height%3D%27220%27%20filter%3D%27url%28%23n%29%27/%3E%3C/svg%3E");opacity:.09;mix-blend-mode:overlay}
body.dC::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:39;background:radial-gradient(ellipse 120% 90% at 55% 50%,transparent 45%,rgba(0,0,30,.5) 100%)}
@media (prefers-reduced-motion:reduce){body.phone .ov,body.phone #bio{transition:none}body.phone .c.pend{opacity:1!important;translate:none}#intro{display:none}#L0,#L1,#L2{opacity:1!important}.lay .dr,.halo,.halo .spk,#torch,#ripples,.shoot,#sat{animation:none!important}#torch,#ripples,#sat{display:none}.c.redraw line{animation:none!important}.dust.tw,#dust,.c .main,.c circle.st,.c,.c.zoom .satg,#shoot.go{animation:none!important;opacity:1}#shoot{display:none}}
#pfl .im{background:#f4f1ea;padding:14px;box-sizing:border-box;border-radius:2px;box-shadow:0 18px 40px rgba(0,0,30,.35);transition:transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s}#pfl .im img{object-position:center}
#pfl .tile:hover .im,#pfl .tile:focus-visible .im{transform:translateY(-6px) rotate(-.6deg);box-shadow:0 30px 60px rgba(0,0,30,.45)}#pfl .tile:hover .im img{transform:none}
body.phone #pfl .im{padding:9px}
#pf,#ct{position:fixed;inset:0;background:var(--bg);color:#fff;opacity:0;pointer-events:none;transition:opacity .6s;padding:12vh 6vw;z-index:5;overflow:auto}#pf.on,#ct.on{opacity:1;pointer-events:auto}
#doc{margin:12vh -6vw -18vh;position:relative}#doc:before{content:'';display:block;height:22px;background:#f4f1ea;box-shadow:0 10px 30px rgba(0,0,30,.3);position:relative;z-index:1}
#doc .pg{display:block;overflow:hidden;line-height:0}#doc .pg img{display:block;width:100%;height:auto;aspect-ratio:1240/1754;transform-origin:50% 0;will-change:transform}#doc .pg img{transform:scaleY(.08)}@media (prefers-reduced-motion:reduce){#doc .pg img{transform:none!important}}body.phone #doc .pg{height:auto}body.phone #doc .pg img{width:100%;height:auto}#doc .dlf{position:sticky;top:calc(100vh - 74px);top:calc(100dvh - 74px);margin:0 0 -52px auto;width:max-content;right:5vw;z-index:2;display:block;margin-right:5vw;background:rgba(20,28,120,.82);color:#fff;text-decoration:none;font-size:15px;font-weight:600;padding:14px 22px;border-radius:40px;-webkit-backdrop-filter:none;backdrop-filter:none}#proj.hasdoc{padding:0!important;border-top:0}#proj:not(.hasdoc) #doc{display:none}#proj.hasdoc .w{display:none!important}#proj.hasdoc #doc{margin:0}@media (min-width:761px){
#proj .w{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);column-gap:8vw;max-width:1200px}#proj .w h2,#proj .w .d{grid-column:1}#proj .w h3,#proj .w .ppl,#proj .w .btns{grid-column:2}#proj .w h2{grid-row:1}#proj .w .d{grid-row:2/6}#proj .w h3{grid-row:1;align-self:end}#proj .w .ppl{grid-row:2}#proj .w .btns{grid-row:3}}
#proj{display:none;position:absolute;left:0;right:0;top:100vh;min-height:100vh;background:var(--bg);color:#fff;padding:14vh 6vw 18vh;z-index:4;user-select:text;border-top:1px solid rgba(255,255,255,.25)}body.in{overflow-y:auto;position:relative}body.in #proj{display:block}
#down{display:inline-block;margin-top:18px;color:#fff;font-size:15px;font-weight:600;text-decoration:none;opacity:.85;animation:bob 2.2s infinite}#down:hover{opacity:1}@keyframes bob{50%{transform:translateY(5px)}}
#ct h2{font-size:clamp(44px,6vw,92px);color:var(--ac);letter-spacing:-.03em;margin-bottom:28px}#ct a{display:block;color:#fff;font-size:21px;line-height:1.8;text-decoration:none}#ct a.big{font-size:clamp(22px,3vw,38px);font-weight:600;margin-bottom:14px}#ct a:hover{color:var(--ac)}#ct .x{position:fixed;right:5vw;top:6vh;background:none;border:0;color:#fff;font-size:17px;font-weight:600;cursor:pointer}
#tlh{margin:60px 0 18px;font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}#tl{display:grid;grid-template-columns:4.2em 1fr;gap:10px 14px;font-size:16px;line-height:1.5}#tl dt{font-weight:700;color:var(--ac)}
#proj h2{font-size:clamp(34px,4vw,56px);color:var(--ac);letter-spacing:-.03em;line-height:1}#proj .df{list-style:none;counter-reset:n;max-width:46ch}#proj .df li{counter-increment:n;position:relative;padding-left:2em;margin-bottom:14px}#proj .df li::before{content:counter(n)'.';position:absolute;left:0;font-weight:700;color:var(--ac)}
#proj .d{font-size:21px;margin:16px 0 34px;max-width:40ch;line-height:1.45}
#proj h3{font-size:13px;letter-spacing:.14em;text-transform:uppercase;opacity:.7;margin-bottom:10px}#proj .ppl a,#proj .ppl span{display:block;color:#fff;font-size:19px;line-height:1.7;text-decoration:none}#proj .ppl a:hover{color:var(--ac)}
#proj .x{position:fixed;right:5vw;top:6vh;background:none;border:0;color:#fff;font-size:17px;font-weight:600;cursor:pointer}
.btn{display:inline-block;margin-top:34px;padding:13px 22px;border:2px solid #fff;border-radius:40px;color:#fff;font-size:16px;font-weight:600;text-decoration:none}.btn:hover{background:#fff;color:var(--bg)}.btn.off{opacity:.45;cursor:default;margin:26px 0 0}.btn.off:hover{background:none;color:#fff}
body.phone{overflow-y:auto;overflow-x:hidden;position:relative;-webkit-overflow-scrolling:touch}body.phone svg{position:absolute;top:0;left:0;width:100%}body.phone.in{overflow-y:auto}body.phone.in svg{position:fixed;height:100%}
body.phone h1{position:absolute}body.phone nav{position:fixed;left:0;right:0;bottom:0;padding:18px 6vw 16px;background:linear-gradient(transparent,var(--bg) 22%);display:flex;flex-wrap:wrap;gap:4px 18px;align-items:baseline}
body.phone nav #qb{flex-basis:100%;width:100%}body.phone nav a{font-size:18px}body.phone #scale{display:none}body.phone #info{bottom:5vh;left:6vw;right:6vw;max-width:none;text-align:center}body.phone #proj{text-align:center}body.phone #proj .df{margin:0 auto;text-align:left}
#bio{position:fixed;inset:0;background:var(--bg);color:#fff;opacity:0;pointer-events:none;transition:opacity .6s;overflow:auto;padding:12vh 6vw 10vh;z-index:5;user-select:text}
#bio.on{opacity:1;pointer-events:auto}
#bio .w{max-width:min(760px,55vw);position:relative;z-index:1}#bio .cov{position:fixed;right:-4vw;top:50%;transform:translateY(-50%) scale(1.04);height:118vh;opacity:0;transition:opacity 1.4s,transform 6s;pointer-events:none}#bio.on .cov{opacity:.9;transform:translateY(-50%) scale(1)}#bio .sig{width:140px;margin:10px 0 0 2.2em;opacity:.9}@media (max-width:760px){#bio .w{max-width:none}#bio .cov{opacity:.25!important;right:-30vw}}
#bio h2{font-size:clamp(44px,6vw,92px);color:var(--ac);letter-spacing:-.03em;line-height:.95}
#bio .k{margin:18px 0 26px;font-size:15px;opacity:.85}#bio .k em{font-style:italic;margin-right:14px}
#bio ol{list-style:none;counter-reset:n}#bio .pn{color:#fff;font-weight:700;text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px}#bio a.pn:hover{text-decoration-thickness:3px}#bio li{counter-increment:n;font-size:19px;line-height:1.55;padding-left:2.2em;position:relative;margin-bottom:18px}
#bio li::before{content:counter(n)".";position:absolute;left:0;font-weight:700;color:var(--ac)}
#bio .x{position:fixed;right:5vw;top:6vh;background:none;border:0;color:#fff;font-size:17px;font-weight:600;cursor:pointer}
body.in h1,body.in nav{opacity:0;pointer-events:none}
body.in #back,body.in #info{opacity:1;pointer-events:auto}
@media (max-width:760px){h1{font-size:46px;top:5vh}#top{top:5vh}}
</style></head><body>
<svg id="sky" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid meet"><rect class="bgr" x="-5000" y="-5000" width="11600" height="11000"/><defs><radialGradient id="sglowb"><stop offset="0" stop-color="#cfe0ff" stop-opacity=".55"/><stop offset=".35" stop-color="#9fb8ff" stop-opacity=".18"/><stop offset="1" stop-color="#9fb8ff" stop-opacity="0"/></radialGradient><linearGradient id="spk" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><radialGradient id="sglow"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset=".25" stop-color="#dfe8ff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><radialGradient id="mwg"><stop offset="0" stop-color="#fff" stop-opacity=".09"/><stop offset=".6" stop-color="#cfdcff" stop-opacity=".04"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><linearGradient id="sg" gradientUnits="objectBoundingBox"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><g id="dustp"><g id="dust"><g id="L0" class="lay"><g class="dr"></g></g><g id="L1" class="lay"><g class="dr"></g></g><g id="L2" class="lay"><g class="dr"></g></g></g></g><g id="cons"></g><g id="horizon"></g><line id="shoot" pathLength="1" stroke-dasharray=".35 1"/><line id="shoot2" class="shoot" pathLength="1" stroke-dasharray=".35 1"/><circle id="sat" r="1.1" fill="#fff" opacity="0"/><g id="ripples"></g></svg><div id="torch"></div><canvas id="magic"></canvas><div id="intro"><div id="dusk"></div><div id="bluetop"></div><div id="words"><b></b><b>multidisciplinary</b><b>creative</b><b>producer</b><b>laurence who</b><b></b></div><p id="tap" data-t="tap"></p></div>
<h1 id="name" title="bio">laurence<br>who</h1><a id="art" href="https://www.instagram.com/sime1art/" target="_blank" rel="noopener"><span data-t="art">disegni di</span> Simone Pinna</a><span id="mus"><span data-t="mus">musica:</span> <i id="musn">Interstellar Overdrive</i></span>
<nav><div id="qb"><input id="q" autocomplete="off"><button id="music" class="wait" aria-label="musica">♪</button></div>
<div class="tabs"><a data-k="bio" data-bg="#2440d8" data-n="#05060b"></a><a data-k="opere" data-bg="#1d2f9e" data-n="#060a1e"></a><a data-k="portfolio" data-bg="#2a52e8" data-n="#0a0f2c"></a><a data-k="video" data-bg="#b1305e" data-n="#1e0711"></a><a data-k="contatti" data-bg="#16191b" data-n="#000000"></a><button id="sbtn" type="button"><span data-t="cerca"></span></button></div><button id="sx" type="button" aria-label="chiudi la ricerca">×</button></nav><div id="shade"></div>
<div id="pf" class="ov"><button class="x">×</button><div class="w"><h2>portfolio</h2><a id="cvb" class="btn" href="cv/laurence-who-cv-it.pdf" target="_blank" rel="noopener"></a><div id="pfl"></div></div></div><div id="vd" class="ov"><button class="x">×</button><div class="w"><h2 id="vdh">video</h2><p id="vsoon"></p><div id="vplay"></div><div id="vgrid"></div></div></div><div id="ct" class="ov"><button class="x">×</button><div class="w"><h2 id="cth"></h2><form id="cf" novalidate><input id="cfn" name="name" autocomplete="name"><input id="cfe" name="email" type="email" autocomplete="email"><textarea id="cfm" name="message" rows="5"></textarea><div class="row"><button type="submit" id="cfs" class="btn"></button><span id="cfst" role="status"></span></div></form><a class="big" href="mailto:laurence@laurencewho.com">laurence@laurencewho.com</a><a href="https://www.instagram.com/laurencewhoooooooooooooooooooo/" target="_blank" rel="noopener">Instagram</a><a href="https://www.youtube.com/@laurencewho" target="_blank" rel="noopener">YouTube</a><a href="https://laurencewho.com/press/" target="_blank" rel="noopener" id="ctp"></a><a href="https://laurencewho.com/shorts/" target="_blank" rel="noopener">shorts</a></div></div><div id="proj"><div class="w"><h2></h2><p class="d"></p><h3 id="pplh"></h3><div class="ppl"></div><div class="btns"></div></div><div id="doc"></div></div><div id="top"><button id="trk" class="wait" title="cambia brano">♪ Interstellar Overdrive</button><button id="night" title="notte" aria-label="modalità notte">☾</button><div id="lang"><button data-l="it" class="on">IT</button> / <button data-l="en">EN</button></div></div>
<button id="back"></button>
<div id="info"><div id="nav2"><button id="pv" aria-label="costellazione precedente">‹</button><button id="nx" aria-label="costellazione successiva">›</button></div><a id="dl" href="#"><h2></h2></a><p></p><a id="down" href="#"></a></div>
<div id="scale"><div></div><span id="sc"></span></div>
<div id="bio"><button class="x">×</button><div class="w"><h2>laurence who</h2><p class="k"><em id="pos"></em>/ˈlɒrəns huː/</p><ol><li id="b1"></li><li id="b2"></li></ol><img class="sig" src="img/firma.webp" alt="firma"><h3 id="tlh"></h3><dl id="tl"></dl></div></div>
<audio id="a" preload="none" data-st="0"></audio><script>if(/rafpoly=1/.test(location.search))window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);if(new URLSearchParams(location.search).get("brano")=="waking"){document.getElementById("a").src="img/waking.mp3";document.getElementById("a").dataset.st="0"}</script>
<script>
{
const PF=__PF__,VID=__VID__,W=__DATA__, BIO=__BIO__, TL=__TL__;
const T={it:{art:'disegni di',mus:'musica:',musD:'musica:',q:'cerca nella mia testa',bio:'bio',opere:'opere',portfolio:'portfolio',video:'video',contatti:'contatti',soon:'in arrivo.',pf:'Tutto quello che ho scritto e tutto quello che suono e ho suonato.',cfN:'nome',cfE:'email',cfM:'messaggio',cfS:'invia',cfGo:'invio…',cfOk:'grazie, messaggio inviato.',cfErr:'non è partito: scrivimi a',cfNo:'scrivi un messaggio.',cfBad:'controlla l’email.',back:'il cielo',sc:'1 cm = 1 ricordo',pos:'sostantivo',dos:'scarica il dossier',cv:'scarica il CV',ppl:'con',more:'il progetto',press:'cartella stampa',life:'una vita'},
 en:{art:'drawings by',mus:'music:',musD:'music:',q:'search my mind',bio:'bio',opere:'works',portfolio:'portfolio',video:'video',contatti:'contact',soon:'coming soon.',pf:'Everything I have written and everything I play and have played.',cfN:'name',cfE:'email',cfM:'message',cfS:'send',cfGo:'sending…',cfOk:'thank you, message sent.',cfErr:'it didn’t go through: write to',cfNo:'please write a message.',cfBad:'please check the email.',back:'the sky',sc:'1 cm = 1 memory',pos:'noun',dos:'download the dossier',cv:'download CV',ppl:'with',more:'the project',press:'press kit',life:'a life'}};
let L='it';
const D=[293.66,329.63,349.23,392,440,493.88,523.25,587.33,659.25,698.46,783.99,880];  // re dorico
const $=i=>document.getElementById(i),sky=$('sky');
const esc=t=>String(t).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const rad=m=>Math.max(1,4.8-m*.8);
let seed=11;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const PHs=matchMedia('(max-width:760px)').matches;
// cielo stellato a tre strati: lontano (immagine), medio (immagine), vicino (stelle vive con aloni)
{const COL=['#ffffff','#ffffff','#ffffff','#e4ecff','#cddcff','#b9ccff','#fff4e2','#ffe6cc','#ffd9c2'],g=()=>{let u=0,v=0;while(!u)u=rnd();while(!v)v=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
 const X0=-500,W0=2600,Y0=-400,H0=PHs?2600:1800,pick=()=>COL[Math.floor(rnd()*COL.length)],f1=n=>n.toFixed(1);
 const ang=PHs?1.05:.42,ca=Math.cos(ang),sa=Math.sin(ang),mx=PHs?260:800,my=PHs?900:520,mwW=PHs?120:150;
 const onMW=()=>{const t=(rnd()-.5)*3400,d=g()*mwW*(1+.4*Math.sin(t/240));return [mx+t*ca-d*sa,my+t*sa+d*ca]};
 const L=[[],[],[]],LIVE=[],HALO=[];
 const dot=(k,x,y,r,o,c)=>L[k].push(`<circle cx="${f1(x)}" cy="${f1(y)}" r="${r.toFixed(2)}" fill="${c}" opacity="${o.toFixed(2)}"/>`);
 // strato lontano: polvere fittissima, soprattutto nella Via Lattea
 for(let i=0;i<(PHs?1800:1500);i++)dot(0,X0+rnd()*W0,Y0+rnd()*H0,.3+rnd()*.35,.12+rnd()*.38,pick());
 // Via Lattea a puntinato: grumi di stelle fitte lungo la fascia, fasce scure scavate togliendo puntini
 {const CL=[];for(let i=0;i<46;i++){const t=(rnd()-.5)*3300,d=g()*mwW*.55;CL.push([mx+t*ca-d*sa,my+t*sa+d*ca,30+rnd()*120,.4+rnd()*1.6])}
  const LN=[];for(let i=0;i<7;i++){const t=(rnd()-.5)*2800,d=g()*mwW*.25;LN.push([mx+t*ca-d*sa,my+t*sa+d*ca,120+rnd()*260,6+rnd()*16,ang+g()*.12])}
  const inLane=(x,y)=>LN.some(([lx,ly,a,b,an])=>{const dx=x-lx,dy=y-ly,u=dx*Math.cos(an)+dy*Math.sin(an),v=-dx*Math.sin(an)+dy*Math.cos(an);return (u*u)/(a*a)+(v*v)/(b*b)<1&&rnd()<.88});
  const tw=CL.reduce((s,c)=>s+c[3],0),N=PHs?17000:21000;
  for(let i=0;i<N;i++){let x,y;if(rnd()<.62){let r=rnd()*tw,c=CL[0];for(const k of CL){r-=k[3];if(r<=0){c=k;break}}x=c[0]+g()*c[2];y=c[1]+g()*c[2]*.55}else{[x,y]=onMW()}
   if(inLane(x,y))continue;const m=Math.pow(rnd(),2);dot(0,x,y,.32+m*.55,.16+m*.5,pick())}}
 // nubi chiare e fasce scure della Via Lattea
 const neb=[];for(let i=0;i<26;i++){const [x,y]=onMW(),rx=60+rnd()*200,ry=30+rnd()*90,c=rnd()<.18?'#ffc9dc':rnd()<.5?'#dfe8ff':'#ffffff';neb.push(`<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(rx)}" ry="${f1(ry)}" transform="rotate(${f1(ang*57.3+g()*14)} ${f1(x)} ${f1(y)})" fill="${c}" opacity="${(.025+rnd()*.045).toFixed(3)}" filter="url(#blur)"/>`)}
 for(let i=0;i<9;i++){const t=(rnd()-.5)*2600,d=g()*mwW*.25,x=mx+t*ca-d*sa,y=my+t*sa+d*ca;neb.push(`<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(90+rnd()*220)}" ry="${f1(8+rnd()*22)}" transform="rotate(${f1(ang*57.3+g()*6)} ${f1(x)} ${f1(y)})" fill="#0a1a7a" opacity="${(.08+rnd()*.08).toFixed(3)}" filter="url(#blur)"/>`)}
 // strato medio: stelle normali + ammassi (come le Pleiadi) + stelle doppie
 for(let i=0;i<(PHs?1100:850);i++){const m=Math.pow(rnd(),2.6);dot(1,X0+rnd()*W0,Y0+rnd()*H0,.25+m*1.05,.15+m*.6,pick())}
 for(let i=0;i<(PHs?700:550);i++){const [x,y]=onMW(),m=Math.pow(rnd(),3);dot(1,x,y,.22+m*.9,.14+m*.55,pick())}
 for(let c=0;c<(PHs?7:6);c++){const cx=X0+300+rnd()*(W0-600),cy=Y0+200+rnd()*(H0-400),n=8+Math.floor(rnd()*14),sp=14+rnd()*26;
  
  for(let i=0;i<n;i++){const m=Math.pow(rnd(),1.6);dot(1,cx+g()*sp,cy+g()*sp*.8,.35+m*1.1,.35+m*.55,rnd()<.7?'#e4ecff':'#ffffff')}}
 for(let i=0;i<40;i++){const x=X0+rnd()*W0,y=Y0+rnd()*H0,a=rnd()*6.28,d=2.5+rnd()*4;dot(1,x,y,.6,.7,pick());dot(1,x+Math.cos(a)*d,y+Math.sin(a)*d,.4,.5,pick())}
 // strato vicino: le stelle più luminose, vive, con alone, raggi e scintillio
 for(let i=0;i<(PHs?120:95);i++){const x=X0+rnd()*W0,y=Y0+rnd()*H0,m=.55+Math.pow(rnd(),2)*.45,r=.5+m*1.5,c=pick();
  LIVE.push(`<circle class="dust tw" cx="${f1(x)}" cy="${f1(y)}" r="${r.toFixed(2)}" fill="${c}" style="--o:${(.5+m*.45).toFixed(2)};--d:${(2.5+rnd()*5).toFixed(1)}s;--dl:${(-rnd()*8).toFixed(1)}s;opacity:${(.5+m*.45).toFixed(2)}"/>`);
  if(false){const H=r*(6+rnd()*6);HALO.push(`<g class="halo" style="--hd:${(5+rnd()*6).toFixed(1)}s;--hl:${(-rnd()*9).toFixed(1)}s"><circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(H*1.8)}" fill="url(#${c<'#f'?'sglowb':'sglow'})" opacity=".35"/><circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(H*.55)}" fill="url(#sglow)" opacity=".75"/>`+
   (m>.88?`<path class="spk" d="M${f1(x-H*1.6)} ${f1(y)}H${f1(x+H*1.6)}M${f1(x)} ${f1(y-H*1.6)}V${f1(y+H*1.6)}" stroke="url(#spk)" stroke-width=".45"/><path d="M${f1(x-H*.6)} ${f1(y-H*.6)}L${f1(x+H*.6)} ${f1(y+H*.6)}M${f1(x+H*.6)} ${f1(y-H*.6)}L${f1(x-H*.6)} ${f1(y+H*.6)}" stroke="#fff" stroke-width=".25" opacity=".25"/>`:'')+`</g>`)}}
 // il lontano e il medio diventano immagini: si muovono senza pesare sul telefono
 const toImg=(k,extra)=>{const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${X0} ${Y0} ${W0} ${H0}" width="${W0}" height="${H0}"><defs><filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter><radialGradient id="sglow"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset=".25" stop-color="#dfe8ff" stop-opacity=".25"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>${extra||''}${L[k].join('')}</svg>`;
  return `<image href="${URL.createObjectURL(new Blob([svg],{type:'image/svg+xml'}))}" x="${X0}" y="${Y0}" width="${W0}" height="${H0}" preserveAspectRatio="none"/>`};
 const D=document.querySelectorAll('#dust .lay .dr');
 D[0].innerHTML=toImg(0);
 D[1].innerHTML=toImg(1);
 D[2].innerHTML=HALO.join('')+LIVE.join('')}
const PH=matchMedia('(max-width:760px)').matches;if(PH)document.body.classList.add('phone');
let NIGHT=false;try{NIGHT=localStorage.getItem('lw-night')==='1'}catch(e){}if(/night=1/.test(location.search))NIGHT=true;if(NIGHT)document.body.classList.add('night');
{let seen=false;try{seen=sessionStorage.getItem('lw-intro')==='1'}catch(e){}
 const skip=(location.search.length>1&&!/intro=1/.test(location.search))||seen||matchMedia('(prefers-reduced-motion:reduce)').matches;
 if(skip)document.body.classList.add('introdone');else{document.body.classList.add('intro');try{sessionStorage.setItem('lw-intro','1')}catch(e){}
  const end=()=>{document.body.classList.remove('intro','hold');document.body.classList.add('introdone')};let T=0;
  // l'apertura aspetta il primo tocco: così parte insieme alla musica
  document.body.classList.add('hold');
  const go=()=>{if(!document.body.classList.contains('hold'))return;document.body.classList.remove('hold');T=setTimeout(end,7600);removeEventListener('pointerup',go);removeEventListener('keydown',go);setTimeout(arm,900)};
  addEventListener('pointerup',go);addEventListener('keydown',go);
  // un tocco, la rotella o un tasto saltano l'apertura
  const sk=()=>{clearTimeout(T);end();removeEventListener('wheel',sk);removeEventListener('keydown',sk);removeEventListener('pointerdown',sk2)};const sk2=e=>{setTimeout(sk,0)};
  const arm=()=>{addEventListener('wheel',sk,{passive:true});addEventListener('keydown',sk);addEventListener('pointerdown',sk2)}}}
const HOME=PH?[0,0,520,1780]:[0,0,1600,1000];
$('cons').innerHTML=W.map((w,i)=>{
 const off=PH?[14+(i%2)*250-w.cell[0],215+Math.floor(i/2)*300-w.cell[1]]:[0,0],RX=PH?330-off[0]:1300;
 const S=w.s,order=S.map((v,j)=>j).filter(j=>j!==w.main).sort((a,b)=>S[a][2]-S[b][2]);
 const items=[...w.p.map(t=>Array.isArray(t)?{t:t[0],u:t[1]}:{t}),...(w.dos?[{t:'dossier',u:'https://laurencewho.com/dossiers/'+w.dos+'-'+(w.dos=='water'||w.dos=='planets'?'en':'it')+'.pdf'}]:[])];
 const lab={},used=[w.main];let n=0;
 if(w.lab){for(const j in w.lab)lab[j]=items[w.lab[j]];n=items.length}
 order.forEach(j=>{if(n<items.length&&!used.some(u=>Math.hypot(S[u][0]-S[j][0],S[u][1]-S[j][1])<26)){lab[j]=items[n++];used.push(j)}});
 order.forEach(j=>{if(n<items.length&&!(j in lab))lab[j]=items[n++]});
 const xs=S.map(v=>v[0]),ys=S.map(v=>v[1]),bx=[Math.min(...xs)-30,Math.min(...ys)-30,Math.max(...xs)-Math.min(...xs)+60,Math.max(...ys)-Math.min(...ys)+60];
 bx[0]+=off[0];bx[1]+=off[1];w.bx=bx;
 const img=w.img?`<image class="${w.img[0]=='libro'?'wl':''}" href="img/${w.img[0]=='libro'?'quadrante':w.img[0]}.webp" x="${w.img[1]}" y="${w.img[2]}" width="${w.img[3]}" height="${w.img[4]}"/>`:'';
 const lines=w.l.map(([a,b])=>`<line x1="${S[a][0]}" y1="${S[a][1]}" x2="${S[b][0]}" y2="${S[b][1]}"/>`).join('');
 const st=S.map((v,j)=>{if(j===w.main)return `<circle class="st main" cx="${v[0]}" cy="${v[1]}" data-m="${v[2]}" data-b="1.5"/><text class="name" x="${v[0]+(v[0]>RX?0:11)}" y="${v[1]+(v[0]>RX?-14:5)}" text-anchor="${v[0]>RX?'middle':'start'}">${esc(w.t)}</text>`;
  const it=lab[j],body=`<circle class="st" cx="${v[0]}" cy="${v[1]}" data-m="${v[2]}"/>`+(it?`<text class="sl" x="${v[0]+((w.lal||[]).includes(j)?-8:8)}" y="${v[1]+4}"${(w.lal||[]).includes(j)?' text-anchor="end"':''}>${esc(it.t)}${it.u?'':''}</text>`:'');
  return it&&it.u?`<a class="satg" href="${esc(it.u)}" target="_blank" rel="noopener">${body}</a>`:`<g class="satg">${body}</g>`}).join('');
 return `<g class="c" data-i="${i}" transform="translate(${off[0]} ${off[1]})"><rect class="hit" x="${bx[0]-off[0]}" y="${bx[1]-off[1]}" width="${bx[2]}" height="${bx[3]}"/>${img}${lines}${st}</g>`}).join('');
const C=[...document.querySelectorAll('.c')];
// parallasse: mouse, inclinazione del telefono, o deriva lenta
let ac;function note(f){return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();const t=ac.currentTime,g=ac.createGain();g.connect(ac.destination);
 g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.15,t+.01);g.gain.exponentialRampToValueAtTime(.001,t+2.6);
 [[1,1],[2,.3],[3,.12],[4,.05]].forEach(([m,a])=>{const o=ac.createOscillator(),og=ac.createGain();o.frequency.value=f*m;og.gain.value=a;o.connect(og).connect(g);o.start(t);o.stop(t+2.7)})}catch(e){}}
let vb=HOME.slice(),cur=null;
function fitSky(){if(PH&&!document.body.classList.contains('in'))sky.style.height=(innerWidth*HOME[3]/HOME[2])+'px';else sky.style.height=''}
function setVB(v){vb=v;sky.setAttribute('viewBox',v.map(n=>n.toFixed(1)).join(' '));const u=Math.min(sky.clientWidth/v[2],sky.clientHeight/v[3])||.9,k=u/.9;
 C.forEach(g=>{const z=g===cur;g.querySelectorAll('[data-m]').forEach(c=>c.setAttribute('r',rad(+c.dataset.m)*(c.dataset.b?1.5:1)*(z?1.5:1)*.9/u));
  g.querySelector('.name').setAttribute('font-size',12.6/u);g.querySelectorAll('.sl').forEach(s=>s.setAttribute('font-size',13.5/u))});
 $('scale').style.setProperty('--w',Math.round(80*Math.min(k/(PH?1:1),5))+'px')}
function fly(to,ms=1200){const from=vb.slice(),t0=performance.now();const step=t=>{let p=Math.min(1,(t-t0)/ms);p=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
 setVB(from.map((f,i)=>f+(to[i]-f)*p));if(p<1)requestAnimationFrame(step)};requestAnimationFrame(step)}
const box=i=>{const a=innerHeight/innerWidth,b=W[i].bx,cx=b[0]+b[2]/2,cy=b[1]+b[3]/2+(PH?b[3]*.25:0),wid=Math.max(b[2]*(PH?1.25:1.9),b[3]*(PH?1.6:1.9)/a,PH?280:420);return [cx-wid*(PH?.5:.66),cy-wid*a/2,wid,wid*a]};
function show(i){cur=C[i];document.body.classList.add('in');fitSky();proj(i);document.body.classList.remove('atlas');C.forEach(x=>{x.classList.toggle('dim',x!==cur);x.classList.toggle('zoom',x===cur)});document.body.classList.add('in');
 $('info').querySelector('h2').textContent=W[i].t;$('info').querySelector('p').textContent=W[i].d[L=='it'?0:1]}
function enter(i){show(i);fly(box(i));note(D[i]);setTimeout(()=>note(D[i+2]),180)}
function leave(){document.body.scrollTop=0;cur=null;C.forEach(x=>x.classList.remove('dim','zoom'));document.body.classList.remove('in');fitSky();fly(HOME)}
function proj(i){const w=W[i],P=$('proj');P.scrollTop=0;P.querySelector('h2').textContent=w.t;P.querySelector('.d').innerHTML=w.def?`<ol class="df">${w.def[L=='it'?0:1].map(x=>`<li>${esc(x)}</li>`).join('')}</ol>`:esc(w.d[L=='it'?0:1]);
 P.querySelector('.ppl').innerHTML=w.p.map(t=>Array.isArray(t)?`<a href="${esc(t[1])}" target="_blank" rel="noopener">${esc(t[0])}</a>`:`<span>${esc(t)}</span>`).join('');
 const dl=w.pg[L]?L:'en',G=w.pg[dl];P.classList.toggle('hasdoc',!!G);$('doc').innerHTML=G?`<a class="dlf" href="https://laurencewho.com/dossiers/${w.dos}-${dl}.pdf" target="_blank" rel="noopener">${T[L].dos}</a>`+G.c.map((c,k)=>`<section class="pg"><img width="1240" height="1754" ${k<2?'':'loading="lazy" '}decoding="async" src="dos/${w.dos}-${dl}-${k+1}.webp" alt="dossier ${k+1}"></section>`).join(''):'';
 const u=C[i].querySelector('a.satg[href*=dossiers]');P.querySelector('.btns').innerHTML=(u?`<a class="btn" href="${L=='en'?u.getAttribute('href').replace('-it.pdf','-en.pdf'):u.getAttribute('href')}" target="_blank" rel="noopener">${T[L].dos}</a>`:'');}
const down=e=>{e.preventDefault();if(cur){const B0=document.body,y0=B0.scrollTop,y1=Math.min(innerHeight,B0.scrollHeight-B0.clientHeight),t0=performance.now();const st=t=>{const k=Math.min(1,(t-t0)/520),e=1-Math.pow(1-k,3);B0.scrollTop=y0+(y1-y0)*e;if(k<1)requestAnimationFrame(st)};requestAnimationFrame(st);note(D[(C.indexOf(cur)+4)%D.length])}};$('dl').onclick=down;$('down').onclick=down;
$('ct').querySelector('.x').onclick=()=>$('ct').classList.remove('on');
C.forEach((g,i)=>{g.addEventListener('mouseenter',()=>{if(!cur)note(D[i%D.length])});
 g.addEventListener('click',e=>{if(cur===g){if(e.target.closest('.satg'))note(D[(i+3)%D.length]);return}e.preventDefault();enter(i)})});
$('back').onclick=leave;addEventListener('keydown',e=>{if(e.key==='Escape'){['bio','pf','ct','vd'].forEach(k=>$(k).classList.remove('on'));leave()}});
const bioOpen=()=>{$('bio').classList.add('on');note(D[0]);setTimeout(()=>note(D[4]),200)};
$('name').onclick=bioOpen;$('bio').querySelector('.x').onclick=()=>$('bio').classList.remove('on');
document.querySelectorAll('nav a').forEach((a,i)=>{a.onmouseenter=()=>{document.body.style.setProperty('--bg',document.body.classList.contains('night')?a.dataset.n:a.dataset.bg);note(D[i*2])};
 if(a.dataset.k=='bio')a.onclick=bioOpen;
 if(a.dataset.k=='opere')a.onclick=()=>{C.forEach((g,i)=>setTimeout(()=>{g.classList.add('wave');note(D[i%D.length]);setTimeout(()=>g.classList.remove('wave'),900)},i*160))};
 if(a.dataset.k=='contatti')a.onclick=()=>{$('ct').classList.add('on');note(D[5])};
 if(a.dataset.k=='portfolio')a.onclick=()=>{$('pf').classList.add('on');note(D[3])};
 if(a.dataset.k=='video')a.onclick=e=>{e.preventDefault();$('vd').classList.add('on')}});
$('pf').querySelector('.x').onclick=()=>$('pf').classList.remove('on');
$('q').addEventListener('input',e=>{const t=e.target.value.trim().toLowerCase();C.forEach((g,i)=>{const w=W[i],m=!t||[w.t,...w.d,...w.p.flat()].join(' ').toLowerCase().includes(t);g.classList.toggle('dim',!m);g.classList.toggle('found',!!t&&m)})});
// costellazioni che compaiono una dopo l'altra, stelle che brillano
C.forEach((g,i)=>{g.style.setProperty('--ad',(0.15+i*0.18).toFixed(2)+'s');g.querySelectorAll('circle.st:not(.main)').forEach((c,j)=>{c.style.setProperty('--g',(5+((i*7+j*3)%9))+'s');c.style.setProperty('--gd',(-((i*5+j*11)%13))+'s')});g.querySelectorAll('.satg').forEach((a,j)=>a.style.setProperty('--sd',(0.5+j*0.12).toFixed(2)+'s'))});
// stelle cadenti
const SH=$('shoot');function shoot(){if(!document.body.classList.contains('in')&&!document.hidden&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const v=vb,x=v[0]+v[2]*(.25+Math.random()*.7),y=v[1]+v[3]*(Math.random()*.45),l=v[2]*(.12+Math.random()*.1);SH.setAttribute('x1',x);SH.setAttribute('y1',y);SH.setAttribute('x2',x-l);SH.setAttribute('y2',y+l*.45);SH.classList.remove('go');void SH.getBBox();SH.classList.add('go')}setTimeout(shoot,5000+Math.random()*7000)}setTimeout(shoot,3500);
// parallasse a tre profondità (mouse sul computer, inclinazione sul telefono)
{const RMm=matchMedia('(prefers-reduced-motion:reduce)'),Ls=['L0','L1','L2'].map(id=>$(id)),K=[.25,.9,2.1];let tx=0,ty=0,cx=0,cy=0,run=false;const T=$('torch');let mxp=-999,myp=-999;
 const step=()=>{cx+=(tx-cx)*.07;cy+=(ty-cy)*.07;Ls.forEach((l,i)=>l.setAttribute('transform',`translate(${(cx*K[i]).toFixed(2)} ${(cy*K[i]).toFixed(2)})`));if(Math.abs(tx-cx)+Math.abs(ty-cy)>.03)requestAnimationFrame(step);else run=false};
 const go=()=>{if(RMm.matches)return;if(!run){run=true;requestAnimationFrame(step)}};
 addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;document.body.classList.add('mouse');tx=(e.clientX/innerWidth-.5)*-24;ty=(e.clientY/innerHeight-.5)*-16;T.style.transform=`translate(${e.clientX}px,${e.clientY}px)`;go()},{passive:true});
 addEventListener('deviceorientation',e=>{if(e.gamma==null)return;tx=Math.max(-1,Math.min(1,e.gamma/30))*-20;ty=Math.max(-1,Math.min(1,(e.beta-40)/30))*-14;go()},{passive:true});
 // sul telefono senza inclinazione: ondeggia da solo, piano
 if(PH){const t0=performance.now();let tilt=0;addEventListener('deviceorientation',e=>{if(e.gamma!=null)tilt=performance.now()},{passive:true});setInterval(()=>{if(RMm.matches||document.hidden||performance.now()-tilt<3000)return;const k=(performance.now()-t0)/1000;tx=Math.sin(k/9)*9;ty=Math.cos(k/13)*6;go()},400)}}
// salto nella costellazione: le stelle vicine si allungano per un attimo
{const of=fly;fly=function(to,ms){document.body.classList.remove('warp');void document.body.offsetWidth;document.body.classList.add('warp');clearTimeout(window._wt);window._wt=setTimeout(()=>document.body.classList.remove('warp'),1300);return of.apply(this,arguments)}}
// di notte il cursore lascia bolle nere e scintille verdi
if(0){const cv=$('magic'),cx=cv.getContext('2d'),RMm=matchMedia('(prefers-reduced-motion:reduce)');let P=[],run=false,dpr=1,lx=-1,ly=-1;
 const size=()=>{dpr=Math.min(2,devicePixelRatio||1);cv.width=innerWidth*dpr;cv.height=innerHeight*dpr};size();addEventListener('resize',size);
 const emit=(x,y,sp)=>{const n=Math.min(4,1+sp/14|0);for(let i=0;i<n;i++){const b=Math.random()<.45;P.push(b?{k:0,x:x+(Math.random()-.5)*10,y:y+(Math.random()-.5)*10,r:3+Math.random()*9,vx:(Math.random()-.5)*.5,vy:-.25-Math.random()*.6,ph:Math.random()*6,l:0,L:70+Math.random()*60}
  :{k:Math.random()<.7?1:2,x,y,r:.8+Math.random()*1.8,vx:(Math.random()-.5)*1.6,vy:(Math.random()-.5)*1.6-.3,ph:Math.random()*6,l:0,L:40+Math.random()*40})}if(P.length>220)P.splice(0,P.length-220);if(!run){run=true;requestAnimationFrame(tick)}};
 const tick=()=>{cx.setTransform(dpr,0,0,dpr,0,0);cx.clearRect(0,0,innerWidth,innerHeight);
  P=P.filter(p=>{p.l++;const k=p.l/p.L;if(k>=1)return false;p.ph+=.08;p.x+=p.vx+Math.sin(p.ph)*(p.k?0:.35);p.y+=p.vy;const a=k<.15?k/.15:1-(k-.15)/.85;
   if(p.k===0){const r=p.r*(1+k*.6);cx.globalAlpha=a*.9;cx.fillStyle='#020403';cx.beginPath();cx.arc(p.x,p.y,r,0,7);cx.fill();cx.globalAlpha=a*.85;cx.strokeStyle='#62e39a';cx.lineWidth=1;cx.stroke();cx.globalAlpha=a*.6;cx.fillStyle='#bfffd9';cx.beginPath();cx.arc(p.x-r*.35,p.y-r*.35,r*.18,0,7);cx.fill()}
   else if(p.k===1){cx.globalAlpha=a;cx.fillStyle='#8dffbd';cx.beginPath();cx.arc(p.x,p.y,p.r,0,7);cx.fill();cx.shadowBlur=0}
   else{cx.globalAlpha=a;cx.strokeStyle='#9dffc6';cx.lineWidth=1;const r=p.r*2.4;cx.beginPath();cx.moveTo(p.x-r,p.y);cx.lineTo(p.x+r,p.y);cx.moveTo(p.x,p.y-r);cx.lineTo(p.x,p.y+r);cx.stroke();cx.shadowBlur=0}
   return true});cx.globalAlpha=1;if(P.length)requestAnimationFrame(tick);else{run=false;cx.clearRect(0,0,innerWidth,innerHeight)}};
 addEventListener('pointermove',e=>{if(!isN()||RMm.matches)return;if(lx<0){lx=e.clientX;ly=e.clientY}const sp=Math.hypot(e.clientX-lx,e.clientY-ly);lx=e.clientX;ly=e.clientY;if(sp>1.5)emit(e.clientX,e.clientY,sp)},{passive:true});
 addEventListener('pointerdown',e=>{if(!isN()||RMm.matches)return;for(let i=0;i<6;i++)emit(e.clientX,e.clientY,60)},{passive:true});
 window._magic=(x,y)=>{for(let i=0;i<30;i++)emit(x+(Math.random()-.5)*160,y+(Math.random()-.5)*60,30)}}
// seconda stella cadente e satellite che attraversa piano il cielo
{const S2=$('shoot2'),ST=$('sat'),RMm=matchMedia('(prefers-reduced-motion:reduce)');
 const sh2=()=>{if(!document.body.classList.contains('in')&&!document.hidden&&!RMm.matches){const v=vb,x=v[0]+v[2]*(.1+Math.random()*.6),y=v[1]+v[3]*(.05+Math.random()*.4),l=v[2]*(.06+Math.random()*.08),d=Math.random()<.5?1:-1;S2.setAttribute('x1',x);S2.setAttribute('y1',y);S2.setAttribute('x2',x+d*l);S2.setAttribute('y2',y+l*.6);S2.classList.remove('go');void S2.getBBox();S2.classList.add('go')}setTimeout(sh2,9000+Math.random()*14000)};setTimeout(sh2,8000);
 const sat=()=>{if(!document.hidden&&!RMm.matches&&!document.body.classList.contains('in')){const v=vb,x0=v[0]-20,y0=v[1]+v[3]*(.1+Math.random()*.5),x1=v[0]+v[2]+20,y1=y0+v[3]*(Math.random()*.3-.1),t0=performance.now(),D=38000;
  const st=t=>{const p=(t-t0)/D;if(p>1||document.body.classList.contains('in')){ST.setAttribute('opacity',0);return}ST.setAttribute('cx',x0+(x1-x0)*p);ST.setAttribute('cy',y0+(y1-y0)*p);ST.setAttribute('opacity',(Math.min(1,p*8,(1-p)*8)*.75*(.75+.25*Math.sin(t/180))).toFixed(2));requestAnimationFrame(st)};requestAnimationFrame(st)}
  setTimeout(sat,50000+Math.random()*40000)};setTimeout(sat,14000)}
// toccando il cielo vuoto nasce una stella; ogni tanto, o tenendo premuto, esplode una supernova
{const RP=$('ripples'),NS='http://www.w3.org/2000/svg',RMm=matchMedia('(prefers-reduced-motion:reduce)');let n=0,born=[],t0=0,px=0,py=0;
 const el=(tag,a)=>{const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);RP.appendChild(e);return e};
 const anim=(D,f,done)=>{const s0=performance.now();let fin=false;const end=()=>{if(fin)return;fin=true;f(1);done&&done()};const st=()=>{if(fin)return;const k=Math.min(1,(performance.now()-s0)/D);if(k>=1)return end();f(k);requestAnimationFrame(st)};requestAnimationFrame(st);setTimeout(end,D+250)};
 const eo=k=>1-Math.pow(1-k,3);
 const star=(x,y,u,big)=>{const R=(big?2.6:1.1+Math.random()*1.1)*u,col=big?getComputedStyle(document.body).getPropertyValue('--ac').trim()||'#fff':'#fff';
  const c=el('circle',{cx:x,cy:y,r:0,fill:col});
  const sp=[0,1,2,3].map(i=>el('line',{x1:x,y1:y,x2:x,y2:y,stroke:'#fff','stroke-width':.8,'vector-effect':'non-scaling-stroke','stroke-linecap':'round'}));
  anim(900,k=>{const e=eo(k),f=k<.25?k/.25:1-(k-.25)/.75*.55;c.setAttribute('r',(R*(1.9-.9*e)*Math.min(1,k*5)).toFixed(2));
   const L=(big?26:12)*u*f;sp.forEach((l,i)=>{const a=i*Math.PI/2+.785*(big?0:1);l.setAttribute('x2',x+Math.cos(a)*L);l.setAttribute('y2',y+Math.sin(a)*L);l.setAttribute('opacity',(1-k).toFixed(2))})},()=>sp.forEach(l=>l.remove()));
  c.style.animation=`glint ${3+Math.random()*3}s ease-in-out ${Math.random()*2}s infinite`;born.push(c);if(born.length>36){const o=born.shift();anim(800,k=>o.setAttribute('opacity',1-k),()=>o.remove())}};
 const ring=(x,y,R,D,w,dl)=>setTimeout(()=>{const c=el('circle',{cx:x,cy:y,r:0,fill:'none',stroke:'#fff','stroke-width':w,'vector-effect':'non-scaling-stroke'});anim(D,k=>{c.setAttribute('r',(R*eo(k)).toFixed(2));c.setAttribute('opacity',(1-k).toFixed(2))},()=>c.remove())},dl||0);
 const nova=(x,y,u)=>{try{navigator.vibrate&&navigator.vibrate([12,40,24])}catch(e){}
  const core=el('circle',{cx:x,cy:y,r:0,fill:'#fff'});anim(700,k=>core.setAttribute('r',(9*u*Math.sin(Math.PI*Math.min(1,k*1.4))).toFixed(2)),()=>core.remove());
  ring(x,y,150*u,1700,1.4,0);ring(x,y,95*u,1400,1,120);ring(x,y,220*u,2300,.7,240);
  const N=28;for(let i=0;i<N;i++){const a=i/N*6.283+Math.random()*.2,D=(60+Math.random()*120)*u,len=(6+Math.random()*16)*u,l=el('line',{stroke:'#fff','stroke-width':.9,'vector-effect':'non-scaling-stroke','stroke-linecap':'round'});
   anim(1100+Math.random()*700,k=>{const e=eo(k),r1=D*e,r0=Math.max(0,r1-len*(1-k));l.setAttribute('x1',x+Math.cos(a)*r0);l.setAttribute('y1',y+Math.sin(a)*r0);l.setAttribute('x2',x+Math.cos(a)*r1);l.setAttribute('y2',y+Math.sin(a)*r1);l.setAttribute('opacity',(1-k).toFixed(2))},()=>l.remove())}
  for(let i=0;i<14;i++){const a=Math.random()*6.283,D=(30+Math.random()*90)*u,d=el('circle',{cx:x,cy:y,r:(.5+Math.random()*.9)*u,fill:'#fff'});anim(1500+Math.random()*900,k=>{const e=eo(k);d.setAttribute('cx',x+Math.cos(a)*D*e);d.setAttribute('cy',y+Math.sin(a)*D*e);d.setAttribute('opacity',(1-k*k).toFixed(2))},()=>d.remove())}
  setTimeout(()=>star(x,y,u,true),500)};
 const at=e=>{const pt=sky.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;return pt.matrixTransform(sky.getScreenCTM().inverse())};
 sky.addEventListener('pointerdown',e=>{if(RMm.matches||document.body.classList.contains('in')||e.target.closest('.c'))return;t0=performance.now();px=e.clientX;py=e.clientY});
 sky.addEventListener('pointerup',e=>{if(!t0||RMm.matches||document.body.classList.contains('in')||e.target.closest('.c'))return;const held=performance.now()-t0;t0=0;if(Math.hypot(e.clientX-px,e.clientY-py)>12)return;
  const q=at(e),u=vb[2]/sky.clientWidth;n++;if(held>450||n%5===0)nova(q.x,q.y,u);else{star(q.x,q.y,u,false);ring(q.x,q.y,40*u,900,.8,0)}})}
// nella bio i nomi delle persone sono evidenziati: bianchi come le stelle, in grassetto e sottolineati; con il link quando c'è
function hiNames(t){const N=["moltitudine di persone","multitude of people","Isacco Lenhardt","Matteo Di Bella","Lorenzo Bosich","Tijana Drinić","Emanuele F. Ruzzier","Milica Horvat","Diego Allegri","Nicolò Tosin","Andrew Quinn","Alfonso Firmani","Calogero Condello","Luca Trabucco","Stefano Sciascia","Valentina Ercolini","Franco Maschio","Federica Repini","Fabiana Barbini","Massimiliano Ferrati","Emanuele Arciuli","Marta Chiusso","Milena Petković","Lorenzo Flori","Simone Pinna","Evita Bertolini","Duo LaRoi","Duo Morpheus","Duo En Blanc Et Noir","Trio Ives"];
 const U={};W.forEach(w=>w.p.forEach(x=>{if(Array.isArray(x))U[x[0].replace(/ ?↗$/,'')]=x[1]}));
 let h=esc(t);N.forEach(n=>{const e=esc(n);h=h.split(e).join(U[n]?`<a class="pn" href="${esc(U[n])}" target="_blank" rel="noopener">${e}</a>`:`<b class="pn">${e}</b>`)});return h}
// telefono: la ricerca si apre dentro il dock
if(PH){$('sbtn').onclick=()=>{document.body.classList.add('searching');setTimeout(()=>$('q').focus(),60)};
 $('sx').onclick=()=>{const q=$('q');q.value='';q.dispatchEvent(new Event('input'));q.blur();document.body.classList.remove('searching')}}
// telefono: comportamento da app
if(PH){const B=document.body,SH=['pf','vd','ct','bio'].map($);
 const sync=()=>{const o=SH.find(x=>x.classList.contains('on'));B.classList.toggle('sheet',!!o);document.querySelectorAll('nav a').forEach(a=>a.classList.toggle('on',!!o&&(a.dataset.k==({pf:'portfolio',vd:'video',ct:'contatti',bio:'bio'})[o.id])))};
 new MutationObserver(sync).observe(document.body,{subtree:true,attributes:true,attributeFilter:['class']});
 const closeS=x=>{const b=x.querySelector('.x');b?b.click():x.classList.remove('on')};
 $('shade').onclick=()=>SH.forEach(x=>x.classList.contains('on')&&closeS(x));
 // trascina giù il foglio per chiuderlo
 SH.forEach(x=>{let y0=null,dy=0;x.addEventListener('touchstart',e=>{if(x.scrollTop>2)return;y0=e.touches[0].clientY;dy=0},{passive:true});
  x.addEventListener('touchmove',e=>{if(y0==null)return;dy=e.touches[0].clientY-y0;if(dy>0&&x.scrollTop<=0){x.classList.add('drag');x.style.transform=`translateY(${dy}px)`;e.cancelable&&e.preventDefault()}else if(dy<0){y0=null}},{passive:false});
  x.addEventListener('touchend',()=>{if(y0==null)return;y0=null;x.classList.remove('drag');x.style.transform='';if(dy>110)closeS(x)},{passive:true})});
 // piccola vibrazione sui tocchi delle schede (solo Android)
 document.querySelectorAll('nav a,#nav2 button,#back').forEach(a=>a.addEventListener('click',()=>{try{navigator.vibrate&&navigator.vibrate(8)}catch(e){}}));
 // la barra del telefono prende il colore del sito
 const tc=document.querySelector('meta[name=theme-color]');setInterval(()=>{const c=getComputedStyle(B).backgroundColor;if(tc.content!==c)tc.content=c},700)}
// da una costellazione all'altra
{const step=d=>{if(!cur)return;const i=C.indexOf(cur),j=(i+d+C.length)%C.length;document.body.scrollTop=0;enter(j)};let lock=0;const go=d=>{if(Date.now()-lock<900)return;lock=Date.now();step(d)};
 $('pv').onclick=()=>step(-1);$('nx').onclick=()=>step(1);
 addEventListener('keydown',e=>{if(!document.body.classList.contains('in')||/INPUT|TEXTAREA/.test(document.activeElement.tagName))return;if(e.key==='ArrowRight')go(1);if(e.key==='ArrowLeft')go(-1)});
 addEventListener('wheel',e=>{if(!document.body.classList.contains('in')||document.body.scrollTop>innerHeight*.5)return;if(Math.abs(e.deltaX)>Math.abs(e.deltaY)&&Math.abs(e.deltaX)>12)go(e.deltaX>0?1:-1)},{passive:true});
 let sx=null,sy=null;addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY},{passive:true});
 addEventListener('touchend',e=>{if(sx==null||!document.body.classList.contains('in')||document.body.scrollTop>innerHeight*.5)return;const t=e.changedTouches[0],dx=t.clientX-sx,dy=t.clientY-sy;sx=null;if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.5)go(dx<0?1:-1)},{passive:true})}
// telefono: ogni costellazione entra quando arriva sullo schermo
if(PH){let q=0;const chk=()=>{const H=innerHeight;C.forEach(g=>{if(!g.classList.contains('pend'))return;const r=g.getBoundingClientRect();if(r.top<H*.82&&r.bottom>0){g.classList.remove('pend');const d=(q++)*220;setTimeout(()=>g.classList.add('vis'),d);setTimeout(()=>{q=Math.max(0,q-1)},d+50)}})};
 C.forEach(g=>g.classList.add('pend'));const go=()=>requestAnimationFrame(chk);document.body.addEventListener('scroll',go,{passive:true});addEventListener('scroll',go,{passive:true,capture:true});addEventListener('resize',go);
 setTimeout(chk,document.body.classList.contains('intro')?4600:300);setTimeout(chk,5200);
 // sicurezza: se qualcosa non scatta, dopo un po' le mostro comunque
 setTimeout(()=>C.forEach(g=>{if(g.classList.contains('pend')&&g.getBoundingClientRect().top<innerHeight){g.classList.remove('pend');g.classList.add('vis')}}),9000)}
// passando su una costellazione le sue linee si ridisegnano
C.forEach(g=>{g.querySelectorAll('line').forEach(l=>{const L=Math.hypot(l.x2.baseVal.value-l.x1.baseVal.value,l.y2.baseVal.value-l.y1.baseVal.value);l.style.setProperty('--len',(L*1.3).toFixed(1))});
 g.addEventListener('pointerenter',e=>{if(e.pointerType!=='mouse'||g.classList.contains('redraw'))return;g.classList.add('redraw');setTimeout(()=>g.classList.remove('redraw'),950)})});
// dentro un progetto: basta scorrere verso il basso per scendere alla pagina del progetto
{const B0=document.body;let busy=0,y0=null;const atTop=()=>B0.classList.contains('in')&&B0.scrollTop<innerHeight*.5;
 const goDown=()=>{if(Date.now()-busy<1200)return;busy=Date.now();down({preventDefault(){}})};
 const goUp=()=>{if(Date.now()-busy<1200)return;busy=Date.now();const y=B0.scrollTop,t0=performance.now();const st=t=>{const k=Math.min(1,(t-t0)/480),e=1-Math.pow(1-k,3);B0.scrollTop=y*(1-e);if(k<1)requestAnimationFrame(st)};requestAnimationFrame(st)};
 addEventListener('wheel',e=>{if(!B0.classList.contains('in'))return;if(atTop()&&e.deltaY>4){e.preventDefault();goDown()}else if(e.deltaY<-4&&B0.scrollTop>innerHeight*.5&&B0.scrollTop<=innerHeight*1.02&&$('proj').getBoundingClientRect().top>-5){e.preventDefault();goUp()}},{passive:false});
 addEventListener('touchstart',e=>{y0=e.touches[0].clientY},{passive:true});
 addEventListener('touchmove',e=>{if(y0==null||!B0.classList.contains('in'))return;const dy=y0-e.touches[0].clientY;if(atTop()&&dy>30){e.preventDefault();y0=null;goDown()}},{passive:false});
 addEventListener('touchend',()=>{y0=null},{passive:true});
 addEventListener('keydown',e=>{if((e.key==='ArrowDown'||e.key==='PageDown'||e.key===' ')&&atTop()&&document.activeElement.tagName!=='INPUT'&&document.activeElement.tagName!=='TEXTAREA'){e.preventDefault();goDown()}})}
// portfolio
function pfDraw(){const k=L=='it'?1:2,all=PF.flatMap(x=>x.i),get=t=>all.find(r=>r[0]==t)||['','',''],
 ORD=['Asombros','The Planets','…a lapide ad astra','Be Water','Il Quadrante delle emozioni','Rapsodia in Viola','Freeland','Modern Times'],
 tiles=ORD.map(t=>{const i=W.findIndex(w=>w.t==t);if(i<0)return'';const w=W[i],dl=w.pg&&w.pg[L]?L:'en',src=({'Rapsodia in Viola':'img/pf-viola.webp','Freeland':'img/pf-freeland.webp'})[t]||(w.dos&&w.pg&&w.pg[dl]?`dos/${w.dos}-${dl}-1.webp`:'img/libro.webp');
  return `<button class="tile" data-i="${i}"><span class="im"><img decoding="async" src="${src}" alt=""></span><b>${esc(t)}</b><i>${esc((get(t)[k]||'').split(' · ')[0])}</i></button>`}).join(''),
 REC=PF[4].i.filter(r=>r[1]).slice(0,3),PL=PF[3].i.map(r=>r[0]);
 $('pfl').innerHTML=`<div class="tiles">${tiles}</div><div class="pfi"><div><h3>${L=='it'?'riconoscimenti':'awards'}</h3>`+REC.map(r=>`<p><i>${esc(r[0])}</i>${esc(r[k])}</p>`).join('')+`</div><div><h3>${L=='it'?'ho suonato':'played'}</h3><p>${PL.map(esc).join(', ')}</p><h3>${L=='it'?'ho scritto anche':'also written'}</h3><p>Il Grande Silenzio, Figli del Silenzio, Iridaes, Somewhere In My Heart, Paradis i Ander Reus, Per strada</p></div></div>`;
 $('pfl').querySelectorAll('.tile').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;$('pf').classList.remove('on');show(i);setVB(box(i))});$('cvb').href='cv/laurence-who-cv-'+L+'.pdf'}
// video
const vclean=t=>t.replace(/\[[^\]]*\]/g,'').replace(/\s*(\|\||\/\/\/)\s*/g,' · ').replace(/\s+-\s+/g,' — ').replace(/^laurence who:\s*/i,'').replace(/\s+/g,' ').trim();
const vdur=s=>Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
$('vgrid').innerHTML=[].map(v=>`<button data-id="${esc(v[0])}"><img loading="lazy" src="thumbs/${esc(v[0])}.webp" alt=""><span>${esc(vclean(v[1]))}</span><i>${vdur(v[2])}</i></button>`).join('');
$('vgrid').querySelectorAll('button').forEach(b=>b.onclick=()=>{$('vplay').classList.add('on');$('vplay').innerHTML=`<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1&rel=0" title="Laurence Who — YouTube" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`;$('vgrid').querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));if(!A.paused){A.pause();B.classList.remove('on')}$('vd').scrollTo({top:0,behavior:'smooth'})});
const vdClose=()=>{$('vd').classList.remove('on');$('vplay').innerHTML='';$('vplay').classList.remove('on')};$('vd').querySelector('.x').onclick=vdClose;
addEventListener('keydown',e=>{if(e.key==='Escape')vdClose()});
// modulo contatti (stesso servizio del sito di adesso)
$('cf').onsubmit=e=>{e.preventDefault();const t=T[L],n=$('cfn').value.trim(),em=$('cfe').value.trim(),m=$('cfm').value.trim(),st=$('cfst');
 if(!m){st.textContent=t.cfNo;$('cfm').focus();return}if(em&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){st.textContent=t.cfBad;$('cfe').focus();return}
 $('cfs').disabled=true;st.textContent=t.cfGo;
 fetch('https://formspree.io/f/meaekrdk',{method:'POST',headers:{'Accept':'application/json','Content-Type':'application/json'},body:JSON.stringify({name:n,email:em,_replyto:em,_subject:'laurencewho.com — '+(n||'messaggio'),message:m})})
 .then(r=>{if(!r.ok)throw 0;st.textContent=t.cfOk;$('cf').reset()}).catch(()=>{st.innerHTML=esc(t.cfErr)+' <a href="mailto:laurence@laurencewho.com" style="display:inline;font-size:inherit;text-decoration:underline">laurence@laurencewho.com</a>'}).finally(()=>{$('cfs').disabled=false})};
// dossier: ogni pagina arriva schiacciata e si allunga mentre scorri
{let rq=0;const RMq=matchMedia('(prefers-reduced-motion:reduce)');const st=()=>{rq=0;const H=innerHeight;document.querySelectorAll('#doc .pg img').forEach(im=>{if(RMq.matches){im.style.transform='';return}const r=im.parentNode.getBoundingClientRect();if(r.top>H||r.bottom<0)return;let p=(H-r.top)/(H*.32);p=Math.max(0,Math.min(1,p));const e=1-Math.pow(1-p,3);im.style.transform=`scaleY(${(.08+.92*e).toFixed(4)})`})};
 const go=()=>{if(!rq)rq=requestAnimationFrame(st)};addEventListener('scroll',go,{passive:true,capture:true});addEventListener('resize',go);window._stretch=go}
function lang(l){L=l;document.documentElement.lang=l;const t=T[l];document.querySelectorAll('[data-t]').forEach(e=>{if(t[e.dataset.t])e.textContent=t[e.dataset.t]});if(window.musTxt)musTxt();$('q').placeholder=t.q;document.querySelectorAll('nav a').forEach(a=>a.textContent=t[a.dataset.k]);
 $('back').textContent=t.back;$('sc').textContent=t.sc;$('pos').textContent=t.pos;pfDraw();$('vdh').textContent=t.video;$('vsoon').textContent=t.soon;$('cfn').placeholder=t.cfN;$('cfe').placeholder=t.cfE;$('cfm').placeholder=t.cfM;$('cfs').textContent=t.cfS;$('cvb').textContent=t.cv+'';$('down').textContent=t.more+'';$('cth').textContent=t.contatti;$('ctp').textContent=t.press+'';$('tlh').textContent=t.life;$('tl').innerHTML=TL.map(r=>`<dt>${r[0]}</dt><dd>${esc(r[l=='it'?1:2])}</dd>`).join('');$('pplh').textContent=t.ppl;$('b1').innerHTML=hiNames(BIO[l][0]);$('b2').innerHTML=hiNames(BIO[l][1]);
 document.querySelectorAll('#lang button').forEach(b=>b.classList.toggle('on',b.dataset.l==l));if(cur)show(C.indexOf(cur))}
T.it.cerca='cerca';T.en.cerca='search';T.it.tap=matchMedia('(hover:hover)').matches?'clicca per entrare':'tocca per entrare';T.en.tap=matchMedia('(hover:hover)').matches?'click to enter':'tap to enter';
document.querySelectorAll('#lang button').forEach(b=>b.onclick=()=>{lang(b.dataset.l);try{localStorage.setItem('lw-lang',b.dataset.l)}catch(e){}});{let l0=new URLSearchParams(location.search).get('lang');try{l0=l0||localStorage.getItem('lw-lang')}catch(e){}if(l0!=='it'&&l0!=='en')l0=/^it/i.test(navigator.language||'')?'it':'en';lang(new URLSearchParams(location.search).get('test')?'it':l0)}
// la musica del sito, da 2:28: parte al primo tocco; le barrette la fermano
const A=$('a'),B=$('music');let started=false;
const fadeIn=()=>{A.volume=0;const t0=performance.now();const f=()=>{const k=Math.min(1,(performance.now()-t0)/4500);A.volume=k*k;if(k<1)setTimeout(f,60)};f()};
const NOD=false;const isN=()=>document.body.classList.contains('night');
const play=()=>{if(NOD&&isN()){$('trk').textContent='♪ DREAMeSCAPE · '+(L=='en'?'coming soon':'in arrivo');return Promise.resolve()}const first=A.currentTime<1&&!A.dataset.done,st=0;
 if(first&&st){const go=()=>{try{A.currentTime=st}catch(e){}};if(A.readyState>=1)go();else A.addEventListener('loadedmetadata',go,{once:true})}
 if(document.body.classList.contains('night')||first&&st)fadeIn();else A.volume=1;
 return A.play().then(()=>{B.classList.add('on')}).catch(()=>{})};
const kick=e=>{if(!started&&e.target&&e.target.closest&&e.target.closest('#music')){$('trk').classList.remove('wait');$('music').classList.remove('wait')}if(started||e.target&&e.target.closest&&e.target.closest('#music,#trk,#night'))return;started=true;play().then(()=>{if(A.paused)started=false;else{$('trk').classList.remove('wait');$('music').classList.remove('wait')}})};
['pointerup','touchend','click','keydown'].forEach(t=>addEventListener(t,kick,{passive:true}));
const TR=[['img/interstellar.mp3','Interstellar Overdrive',0],['dream/12.mp3','Nothing Lasts Forever in a Dream State',0]];let ti=isN()?1+Math.floor(Math.random()*(TR.length-1)):0;A.src=TR[ti][0];$('trk').textContent='♪ '+TR[ti][1];if(NOD&&isN())$('trk').textContent='♪ DREAMeSCAPE · in arrivo';$('trk').textContent='♪ '+TR[ti][1];
A.addEventListener('ended',()=>{if(!isN()){A.dataset.done='1';A.currentTime=0;A.volume=1;A.play();return}delete A.dataset.done;ti=isN()?ti%(TR.length-1)+1:(ti+1)%TR.length;A.src=TR[ti][0];$('trk').textContent='♪ '+TR[ti][1];play()});
window.musTxt=()=>{const n=isN(),t=T[L]||T.it;$('mus').firstChild.textContent=n?t.musD:t.mus;$('musn').textContent=n?'Nothing Lasts Forever in a Dream State':'Interstellar Overdrive'};window.musTxt();
$('night').onclick=e=>{const n=!isN(),r=$('night').getBoundingClientRect();document.documentElement.style.setProperty('--wx',(r.left+r.width/2)+'px');document.documentElement.style.setProperty('--wy',(r.top+r.height/2)+'px');
 const apply=()=>{document.body.classList.toggle('night',n);document.body.style.setProperty('--bg',n?'#05060b':'#2440d8');$('night').textContent=n?'☀':'☾';musTxt()};
 if(document.startViewTransition&&!matchMedia('(prefers-reduced-motion:reduce)').matches)document.startViewTransition(apply);else apply();
 try{localStorage.setItem('lw-night',n?'1':'0')}catch(e){}
 // la musica cambia con il cielo: dissolvenza in uscita, poi il nuovo brano
 const was=started&&!A.paused;ti=n?1+Math.floor(Math.random()*(TR.length-1)):0;const sw=()=>{A.pause();A.src=TR[ti][0];delete A.dataset.done;$('trk').textContent=NOD&&n?'♪ DREAMeSCAPE · '+(L=='en'?'coming soon':'in arrivo'):'♪ '+TR[ti][1];if(was||n&&NOD)play()};
 if(was){const v0=A.volume,t0=performance.now();const f=()=>{const k=Math.min(1,(performance.now()-t0)/900);A.volume=v0*(1-k);if(k<1)setTimeout(f,50);else sw()};f()}else sw()};
if(document.body.classList.contains('night')){$('night').textContent='☀';document.body.style.setProperty('--bg','#05060b')}
$('trk').onclick=()=>{if(!isN()||NOD){started=true;if(A.paused)play();else{A.pause();B.classList.remove('on')}return}ti=ti%(TR.length-1)+1;A.src=TR[ti][0];delete A.dataset.done;$('trk').textContent='♪ '+TR[ti][1];started=true;play()};
B.onclick=()=>{started=true;if(A.paused)play();else{A.pause();B.classList.remove('on')}};
fitSky();setVB(vb);addEventListener('resize',()=>{fitSky();setVB(vb)});
const q=new URLSearchParams(location.search);
if(q.get('proj')){show(+q.get('proj'));setVB(box(+q.get('proj')));setTimeout(()=>document.body.scrollTop=innerHeight,50)}
if(q.get('ct'))$('ct').classList.add('on');if(q.get('vd'))$('vd').classList.add('on');
if(q.get('pf'))$('pf').classList.add('on');if(q.get('peek'))setTimeout(()=>{const t=$('pfl').querySelectorAll('.tile')[+q.get('peek')];t&&t.classList.add('peek')},300);
if(q.get('bio'))$('bio').classList.add('on');
if(q.get('in')){show(+q.get('in'));setVB(box(+q.get('in')))}
if(q.get('trail'))setTimeout(()=>{for(let i=0;i<14;i++)setTimeout(()=>window._magic(500+i*40,520-i*12),i*40)},3000);
if(q.get('dbh'))setTimeout(()=>{const h=$('name'),c=getComputedStyle(h),r=h.getBoundingClientRect(),el=document.elementFromPoint(r.left+20,r.top+20);document.title='DBH '+c.opacity+' '+c.color+' z'+c.zIndex+' '+c.animationName+' top:'+(el&&(el.id||el.tagName))+' cls:'+document.body.className},+q.get('dbh'));
if(q.get('dbs'))setTimeout(()=>{const B=document.body;B.scrollTop=600;setTimeout(()=>{document.title='DBS '+B.scrollHeight+'/'+B.clientHeight+' st:'+B.scrollTop+' vis:'+C.map(g=>g.classList.contains('vis')?1:g.classList.contains('pend')?0:'-').join('')},1500)},3000);
if(q.get('dbp'))setTimeout(()=>{const P=$('proj'),w=P.querySelector('.w');document.title='DBP '+P.className+' w:'+getComputedStyle(w).display+' n:'+document.querySelectorAll('#proj').length+' ws:'+P.querySelectorAll('.w').length},5000);
if(q.get('dbn'))setTimeout(async()=>{const w=t=>new Promise(r=>setTimeout(r,t)),R=$('ripples');try{for(let i=0;i<5;i++){const o={bubbles:true,clientX:innerWidth*.5+i*7,clientY:innerHeight*.2,pointerId:1};sky.dispatchEvent(new PointerEvent('pointerdown',o));await w(60);sky.dispatchEvent(new PointerEvent('pointerup',o));await w(150)}const mid=R.children.length;await w(+q.get('dbn'));document.title='DBN mid:'+mid+' after:'+R.children.length}catch(e){document.title='DBN ERR '+e.message}},3000);
if(q.get('dbx'))setTimeout(()=>{$('sbtn').click();setTimeout(()=>{const r=$('sx').getBoundingClientRect(),n=document.querySelector('nav').getBoundingClientRect();document.title='DBX sx:'+Math.round(r.left)+'-'+Math.round(r.right)+' nav:'+Math.round(n.left)+'-'+Math.round(n.right)+' vw:'+innerWidth+' doc:'+document.documentElement.clientWidth},300)},2500);
if(q.get('srch'))setTimeout(()=>$('sbtn').click(),2500);
if(q.get('depth'))document.body.classList.add('d'+q.get('depth').toUpperCase());
if(q.get('dbt'))setTimeout(()=>{document.title='DBT '+TR.length+' '+TR.map(t=>t[1]).join(',')},2000);
if(q.get('dbi'))setTimeout(()=>{const d=getComputedStyle(document.getElementById('dusk'));document.title='DBI '+d.opacity+' '+d.transform+' '+d.animationName},+q.get('dbi'));
if(q.get('dbg'))setTimeout(async()=>{const w=ms=>new Promise(x=>setTimeout(x,ms)),B0=document.body,r=[];C[0].dispatchEvent(new MouseEvent('click',{bubbles:true}));await w(1300);r.push(B0.className,B0.scrollHeight,B0.clientHeight,getComputedStyle(B0).overflowY);const ev=new WheelEvent('wheel',{deltaY:120,cancelable:true,bubbles:true});document.dispatchEvent(ev);r.push('dp'+ev.defaultPrevented);await w(1300);r.push(B0.scrollTop);B0.scrollTop=300;r.push('set'+B0.scrollTop);document.title='DBG '+r.join(' ')},1500);
if(q.get('dbg'))setTimeout(()=>{const c=document.querySelector('.c');document.title='DBG '+sky.getAttribute('viewBox')+' h'+sky.clientHeight+' w'+sky.clientWidth+' op'+getComputedStyle(c).opacity+' L2:'+getComputedStyle($('L2')).opacity+' tr:'+$('L2').getAttribute('transform')+' cls:'+document.body.className},6000);
if(q.get('dd'))setTimeout(()=>{const L2=[...$('doc').querySelectorAll('img')].slice(0,3).map(i=>i.naturalWidth+':'+i.style.transform+':'+Math.round(i.parentNode.getBoundingClientRect().top));document.title='DD '+document.body.scrollTop+' '+L2.join(' ')},5000);
if(q.get('imgs'))setTimeout(()=>{const L2=[...$('pfl').querySelectorAll('img')].map(i=>i.getAttribute('src').split('/').pop()+':'+i.naturalWidth);document.title='IMGS '+L2.join(' ')},6000);
if(q.get('test'))setTimeout(async()=>{window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),16);const r=[],w=ms=>new Promise(x=>setTimeout(x,ms)),B0=document.body;
 try{for(let i=0;i<C.length;i++){C[i].dispatchEvent(new MouseEvent('click',{bubbles:true}));await w(1300);if(!B0.classList.contains('in'))r.push('noIn'+i);
  dispatchEvent(new WheelEvent('wheel',{deltaY:120,cancelable:true}));await w(1300);const y=B0.scrollTop;if(y<innerHeight*.9)r.push('noAuto'+i+':'+y);
  const im=$('doc').querySelectorAll('img');if(W[i].dos&&!im.length)r.push('noDoc'+i);$('back').click();await w(1400)}
  C[2].dispatchEvent(new MouseEvent('click',{bubbles:true}));await w(1300);const T0=new Touch({identifier:1,target:B0,clientX:200,clientY:600}),T1=new Touch({identifier:1,target:B0,clientX:200,clientY:450});dispatchEvent(new TouchEvent('touchstart',{touches:[T0],bubbles:true}));const tm=new TouchEvent('touchmove',{touches:[T1],bubbles:true,cancelable:true});dispatchEvent(tm);await w(1300);r.push('touch:'+(B0.scrollTop>innerHeight*.9));$('back').click();await w(1400);
  document.querySelector('[data-k=portfolio]').click();await w(300);$('pfl').querySelector('.tile').click();await w(1300);r.push('tileIn:'+B0.classList.contains('in')+':'+!$('pf').classList.contains('on'));$('back').click();await w(1300);document.querySelector('[data-k=portfolio]').click();await w(300);r.push('pf:'+$('pfl').querySelectorAll('.r').length+':'+$('cvb').getAttribute('href'));$('pf').querySelector('.x').click();
  document.querySelector('[data-k=video]').click();await w(300);r.push('vd:'+$('vd').classList.contains('on')+':'+$('vgrid').children.length);r.push('tiles:'+$('pfl').querySelectorAll('.tile').length);$('vd').querySelector('.x').click();
  document.querySelector('[data-k=contatti]').click();$('cf').requestSubmit();r.push('cf:'+$('cfst').textContent);$('ct').querySelector('.x').click();
  lang('en');r.push('en:'+$('cfs').textContent+':'+$('cvb').getAttribute('href')+':'+$('pfl').querySelector('h3').textContent);lang('it');
  r.push('trk:'+$('trk').textContent+':'+A.getAttribute('src'));$('trk').click();r.push('next:'+A.getAttribute('src'));r.push('mus:'+$('mus').textContent);
 }catch(e){r.push('ERR '+e.message)}document.title='TEST '+r.join(' | ')},1500);
if(q.get('y'))setTimeout(()=>{document.body.scrollTop=+q.get('y')*innerHeight},2500);
}
</script></body></html>'''
open(OUT,'w',encoding='utf-8').write(html.replace('__PF__',json.dumps(PF,ensure_ascii=False)).replace('__VID__',json.dumps([[v['id'],v['title'],v.get('duration',0)] for v in VID],ensure_ascii=False)).replace('__DATA__',data).replace('__BIO__',bj).replace('__TL__',json.dumps(tl,ensure_ascii=False)))
print('ok',len(html))
