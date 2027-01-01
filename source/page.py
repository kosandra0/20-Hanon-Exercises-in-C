"""Builds "../Hanon-Exercises in C.html" from hanon.json, practice.css and practice.js. usage: page.py"""
import json,os
HERE=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(HERE+'/hanon.json',encoding='utf-8'))
DATA=json.dumps(D,ensure_ascii=False,separators=(',',':'))
HTML=r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hanon 1 to 20 in C</title>
<style>
:root{color-scheme:dark;--mist:#111c1f;--sheet:#17262a;--ink:#d9e5e3;--soft:#9fb5b4;--line:#2c4044;--right:#f0a9b7;--right-pale:#46292f;--left:#9dcaec;--left-pale:#1e394c;--reed:#86bfae;--hover:#1f3236;--on:#27443f;--chip:#17262a;--trace:#3f625c;--node:#d9e5e3;--nodetext:#17262a;--off1:#2a3a3d;--off2:#213033;--raise:#21353a;--raise2:#2c464b;--edge:#3a5459;
--head:Candara,"Gill Sans","Trebuchet MS",sans-serif;--body:"Segoe UI",system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--mist);color:var(--ink);font:16px/1.55 var(--body);display:grid;grid-template-columns:272px minmax(0,1fr);min-height:100vh}
h1,h2,h3,p{margin:0}h1,h2{font-family:var(--head);line-height:1.15;font-weight:700}button,select{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--reed);outline-offset:2px}
nav{position:sticky;top:0;height:100vh;overflow-y:auto;padding:26px 14px 26px 22px}
nav .book{font:700 27px/1.1 var(--head)}nav .sub{color:var(--soft);font-size:14.5px;margin:6px 0 18px}
nav ol{list-style:none;margin:0;padding:0}nav a{display:grid;grid-template-columns:30px 1fr 20px;align-items:center;gap:8px;padding:5px 10px;border-radius:8px;color:inherit;text-decoration:none}
nav a:hover{background:var(--hover)}nav a[aria-current]{background:var(--ink);color:var(--sheet)}nav a b{font-family:var(--head);font-size:19px;font-variant-numeric:lining-nums}
nav svg{width:100%;height:30px;display:block}nav path{fill:none;stroke:var(--reed);stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}nav a[aria-current] path{stroke:#2f6658}
.tick{font-size:15px;color:var(--reed)}nav a[aria-current] .tick{color:#2f6658}
main{background:var(--sheet);padding:38px clamp(18px,4vw,60px) 70px;border-left:1px solid var(--line)}.wrap{max-width:1180px;margin:0 auto}
.title{display:flex;flex-wrap:wrap;gap:10px 26px;align-items:end;justify-content:space-between}h1{font-size:clamp(34px,4vw,50px);font-variant-numeric:lining-nums}
.focus{font-size:19px;margin-top:4px}.tip{color:var(--soft);max-width:62ch}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;background:var(--raise);border:1px solid var(--edge);border-radius:10px;padding:8px 16px;cursor:pointer;min-height:44px;font-weight:600;transition:background .15s,border-color .15s,color .15s}.btn:hover{background:var(--raise2);border-color:var(--reed)}.btn:active{transform:translateY(1px)}
.btn[aria-pressed=true]{background:var(--reed);border-color:var(--reed);color:var(--mist)}.btn svg,.ic svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
.seg{display:inline-flex;background:var(--mist);border:1px solid var(--edge);border-radius:12px;padding:3px;gap:2px}.seg .btn{background:transparent;border-color:transparent;border-radius:9px;min-height:38px;padding:5px 14px;color:var(--soft)}.seg .btn:hover{background:var(--hover);color:var(--ink)}.seg .btn[aria-pressed=true]{background:var(--reed);color:var(--mist)}
.deck{background:var(--mist);border:1px solid var(--edge);border-top:0;border-radius:0 0 14px 14px;padding:16px 20px 16px;user-select:none}
.seek{position:relative;height:26px;cursor:pointer;touch-action:none;border-radius:8px}.rail{position:absolute;inset:8px 0;border-radius:6px;background:var(--raise2);overflow:hidden}.fill{position:absolute;inset:0 auto 0 0;background:var(--reed);width:0}.rep{position:absolute;top:0;bottom:0;background:#f0c987;opacity:.55}.rail i{position:absolute;top:0;bottom:0;width:2px;margin-left:-1px;background:var(--mist)}
.knob{position:absolute;top:50%;width:18px;height:18px;margin:-9px 0 0 -9px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 4px var(--mist);transition:transform .12s}.seek:hover .knob,.seek:focus-visible .knob{transform:scale(1.2)}
.tipm{position:absolute;bottom:30px;transform:translateX(-50%);background:var(--ink);color:var(--mist);font-size:14px;font-weight:600;padding:3px 10px;border-radius:7px;white-space:nowrap;pointer-events:none;opacity:0}.seek:hover .tipm,.seek.drag .tipm{opacity:1}
.parts{position:relative;height:22px;color:var(--soft);font-size:14px}.parts span{position:absolute;white-space:nowrap}
.ctl{display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px;margin-top:10px}.grp{display:flex;align-items:center;gap:4px}.ctl .push{margin-left:auto}
.ic{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;border:0;background:transparent;cursor:pointer;color:var(--ink);transition:background .15s}.ic:hover{background:var(--raise2)}#play{width:56px;height:56px;background:var(--reed);color:var(--mist)}#play:hover{background:#9fd3c3}#play svg{width:26px;height:26px;fill:currentColor;stroke-width:1.5}
.where{min-width:132px;line-height:1.3}.where b{display:block;font-size:17px}.where small{font-size:14px;color:var(--soft);font-variant-numeric:tabular-nums}
.speed{border-top:1px solid var(--raise2);margin-top:14px;padding-top:14px}.speed b{font-size:16px}#bpm{color:var(--soft);font-variant-numeric:tabular-nums}.seg{flex-wrap:wrap}
#vol{appearance:none;-webkit-appearance:none;width:72px;height:22px;background:transparent;cursor:pointer;margin:0}#vol::-webkit-slider-runnable-track{height:6px;border-radius:3px;background:linear-gradient(90deg,var(--reed) var(--p,100%),var(--raise2) var(--p,100%))}#vol::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;border-radius:50%;background:var(--ink);margin-top:-5px}#vol::-moz-range-track{height:6px;border-radius:3px;background:var(--raise2)}#vol::-moz-range-progress{height:6px;border-radius:3px;background:var(--reed)}#vol::-moz-range-thumb{width:16px;height:16px;border:0;border-radius:50%;background:var(--ink)}
.stage:fullscreen{max-width:none;margin:0;background:var(--mist);display:flex;flex-direction:column}.stage:fullscreen video{flex:1;min-height:0;width:100%;aspect-ratio:auto;object-fit:contain;border:0;border-radius:0}.stage:fullscreen .deck{border-width:1px 0 0;border-radius:0}
.note{border-left:5px solid var(--left);background:var(--left-pale);padding:11px 16px;margin-top:18px;max-width:80ch}
h2{font-size:27px;margin:40px 0 4px}.shape{display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:12px}.shape h3{font:600 16px var(--body);color:var(--soft)}.shape svg{width:100%;height:auto;display:block}
.stage{margin-top:14px;max-width:960px}video{filter:brightness(.68);width:100%;aspect-ratio:16/9;background:var(--mist);border-radius:14px 14px 0 0;display:block;border:1px solid var(--edge);border-bottom:0;cursor:pointer}
.bar{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center}
.keyline{display:flex;flex-wrap:wrap;gap:6px 24px;color:var(--soft);margin-bottom:4px}.sw{display:inline-block;width:15px;height:15px;border-radius:4px;vertical-align:-2px;margin-right:7px}
.measures{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,430px),1fr));gap:16px 30px;margin-top:16px}
.m{display:grid;grid-template-columns:34px minmax(0,1fr);gap:0 8px;text-align:left;background:none;border:0;border-radius:10px;padding:8px 8px 9px 4px;cursor:pointer;scroll-margin:90px}.m:hover{background:var(--hover)}.m.on{background:var(--on)}
.m>i{font:700 20px var(--head);font-variant-numeric:lining-nums;text-align:right;padding-top:12px;color:var(--soft)}.m.on>i{color:var(--ink)}
.row{display:grid;grid-template-columns:repeat(4,1fr) 7px repeat(4,1fr);gap:4px}.row+.row{margin-top:5px}
.n{display:flex;align-items:center;justify-content:center;gap:5px;border-radius:7px;height:44px;font-weight:700;font-size:19px;min-width:0}.n em{font-style:normal;font-size:14px;background:var(--chip);border-radius:50%;width:22px;height:22px;line-height:22px;text-align:center;flex:none}
.rh .n{background:var(--right-pale);color:var(--right)}.lh .n{background:var(--left-pale);color:var(--left)}.n.now{color:var(--sheet)!important}.rh .n.now{background:var(--right)}.lh .n.now{background:var(--left)}.rh .n.now em{color:var(--right)}.lh .n.now em{color:var(--left)}
.n.off{background:repeating-linear-gradient(135deg,var(--off1) 0 5px,var(--off2) 5px 10px)!important;color:var(--soft)}
.only-rh .lh,.only-lh .rh{display:none}.end{display:flex;gap:14px;flex-wrap:wrap;margin-top:12px}.end p{border-radius:8px;padding:10px 18px;font-weight:600}
.foot{display:flex;justify-content:space-between;gap:12px;margin-top:46px}.credit{color:var(--soft);font-size:14px;margin-top:26px;max-width:80ch}
#pick{display:none}
::-webkit-scrollbar{width:14px;height:14px}::-webkit-scrollbar-track{background:var(--mist)}::-webkit-scrollbar-thumb{background:#45656a;border:3px solid var(--mist);border-radius:8px;min-height:56px}::-webkit-scrollbar-thumb:hover{background:var(--reed)}::-webkit-scrollbar-thumb:active{background:#9fd3c3}::-webkit-scrollbar-button{display:none}::-webkit-scrollbar-corner{background:var(--mist)}nav::-webkit-scrollbar{width:10px}nav::-webkit-scrollbar-thumb{border-width:3px}
@supports not selector(::-webkit-scrollbar){html,nav{scrollbar-width:thin;scrollbar-color:#45656a var(--mist)}}
@media(max-width:900px){body{display:block}nav{position:static;height:auto;padding:16px 18px}nav ol{display:none}nav .sub{margin:2px 0 10px}#pick{display:block;width:100%;padding:10px;border:1.5px solid var(--ink);border-radius:8px;background:var(--sheet)}main{border:0;padding-top:24px}.shape{grid-template-columns:1fr;gap:10px}}
@media(max-width:600px){.deck{padding:14px 12px}.ctl{gap:12px 10px}.where{min-width:104px}.where b{font-size:16px}.ctl .push{margin-left:0}#vol{display:none}.seg .btn{padding:5px 10px}}
@media(max-width:480px){.n{font-size:16px;gap:2px;height:50px;flex-direction:column}.n em{width:19px;height:19px;line-height:19px;font-size:12.5px}.m{grid-template-columns:26px minmax(0,1fr)}.row{gap:3px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media print{h2,.tip{break-after:avoid}:root{color-scheme:light;--mist:#e8f1f0;--sheet:#f8fbfa;--ink:#1c363c;--soft:#4f6c71;--line:#c9dad8;--right:#a8455b;--right-pale:#f6dfe4;--left:#26658f;--left-pale:#d7e8f3;--reed:#3f7466;--chip:#fff;--trace:#a9c6c0;--node:#1c363c;--nodetext:#fff;--off1:#dde6e6;--off2:#f1f5f5}@page{size:A4;margin:11mm}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{display:block;background:#fff;font-size:12px}nav,.stage,.foot,.title .btn,.hands,#watch,.credit,.scr{display:none}main{padding:0;border:0;background:#fff}h1{font-size:28px}h2{font-size:18px;margin-top:12px}.measures{grid-template-columns:1fr 1fr;gap:4px 16px;margin-top:6px}.m{break-inside:avoid;padding:2px 0}.m.on{background:none}.n{height:25px;font-size:13px}.n em{width:16px;height:16px;line-height:16px;font-size:11px}.m>i{font-size:14px;padding-top:4px}.shape{grid-template-columns:1fr 1fr!important}.shape svg{max-height:150px}}
__PCSS__</style></head><body>
<nav aria-label="Exercises"><p class="book">Hanon in C</p><p class="sub" id="count"></p><select id="pick" aria-label="Choose an exercise"></select><ol id="list"></ol></nav>
<main><div class="wrap" id="page"></div></main>
<script src="sound/piano.js"></script>
<script>
const D=__DATA__,L=['C','C♯','D','E♭','E','F','F♯','G','G♯','A','B♭','B'],nm=p=>L[p%12],oct=p=>Math.floor(p/12)-1,st=p=>Math.floor(p/12)*7+[0,0,1,1,2,3,3,4,4,5,5,6][p%12];
const LEAD=4.8,BAR=2.4,$=s=>document.querySelector(s);let K=1,hands='both',speed=1,loop=null,raf=0,lastM=-1,lastS=-1;
const svg=p=>`<svg viewBox="0 0 24 24" aria-hidden="true">${p}</svg>`,I={play:svg('<path d="M8 5l11 7-11 7z"/>'),pause:svg('<path d="M7 5h3v14H7zM14 5h3v14h-3z"/>'),prev:svg('<path d="M18 6l-8 6 8 6zM6 6v12"/>'),next:svg('<path d="M6 6l8 6-8 6zM18 6v12"/>'),loop:svg('<path d="M17 2l4 4-4 4M3 11V9a3 3 0 013-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 01-3 3H3"/>'),vol:svg('<path d="M4 9v6h4l5 4V5L8 9zM16.5 8.5a5 5 0 010 7M19 6a8.5 8.5 0 010 12"/>'),off:svg('<path d="M4 9v6h4l5 4V5L8 9zM17 9.5l5 5M22 9.5l-5 5"/>'),full:svg('<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>'),small:svg('<path d="M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5"/>'),tick:svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'),print:svg('<path d="M7 9V3h10v6M7 17H4v-8h16v8h-3M7 14h10v7H7z"/>'),left:svg('<path d="M15 5l-7 7 7 7"/>'),right:svg('<path d="M9 5l7 7-7 7"/>')};
let volume=1,muted=false;const len=d=>LEAD+d.n*BAR+3.6,pc=(d,t)=>(t/len(d)*100).toFixed(3),clock=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');
let store={};try{store=JSON.parse(localStorage.getItem('hanon-learned')||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem('hanon-learned',JSON.stringify(store))}catch(e){}};
function spark(a){const s=a.map(st),lo=Math.min(...s),hi=Math.max(...s);return `<svg viewBox="0 0 150 30" aria-hidden="true"><path d="${s.map((v,i)=>(i?'L':'M')+(6+i*19.7).toFixed(1)+' '+(25-(v-lo)/(hi-lo)*20).toFixed(1)).join('')}"/></svg>`}
function nav(){$('#list').innerHTML=Object.keys(D).map(k=>`<li><a href="#${k}" ${+k===K?'aria-current="page"':''} aria-label="Exercise ${k}${store[k]?', learned':''}"><b>${k}</b>${spark(D[k].rh.slice(0,8))}<span class="tick">${store[k]?'✓':''}</span></a></li>`).join('');
 $('#pick').innerHTML=Object.keys(D).map(k=>`<option value="${k}" ${+k===K?'selected':''}>Exercise ${k}${store[k]?' ✓':''}</option>`).join('');const n=Object.keys(store).filter(k=>store[k]).length;$('#count').textContent=n?`${n} of 20 learned`:'20 exercises from The Virtuoso Pianist'}
function shape(d,m){const a=d.rh.slice(m*8,m*8+8),s=a.map(st),lo=Math.min(...s),hi=Math.max(...s),H=130,X=i=>42+i*66+(i>3?14:0),Y=v=>62+(1-(v-lo)/(hi-lo))*H;
 return `<svg viewBox="0 0 560 262" role="img" aria-label="${a.map((p,i)=>`${nm(p)}, right finger ${d.rf[m*8+i]}, left finger ${d.lf[m*8+i]}`).join('; ')}"><polyline points="${s.map((v,i)=>X(i)+','+Y(v)).join(' ')}" fill="none" style="stroke:var(--trace)" stroke-width="5" stroke-linejoin="round"/>`+a.map((p,i)=>`<circle cx="${X(i)}" cy="${Y(s[i])}" r="21" style="fill:var(--node)"/><text x="${X(i)}" y="${Y(s[i])+7}" text-anchor="middle" font-size="20" font-weight="700" style="fill:var(--nodetext)" font-family="Segoe UI,sans-serif">${nm(p)}</text><text x="${X(i)}" y="${Y(s[i])-29}" text-anchor="middle" font-size="20" font-weight="700" style="fill:var(--right)" font-family="Segoe UI,sans-serif">${d.rf[m*8+i]}</text><text x="${X(i)}" y="${Y(s[i])+44}" text-anchor="middle" font-size="20" font-weight="700" style="fill:var(--left)" font-family="Segoe UI,sans-serif">${d.lf[m*8+i]}</text>`).join('')+'</svg>'}
function row(d,m,h){const f=d[h[0]+'f'];let s='';for(let j=0;j<8;j++){const q=m*8+j,p=d[h][q];s+=(j===4?'<span></span>':'')+`<span class="n${p<36?' off':''}"${p<36?' title="Below a 61-key keyboard: leave it out"':''}>${nm(p)}<em>${f[q]}</em></span>`}return `<span class="row ${h}">${s}</span>`}
const word=(d,m,h)=>d[h].slice(m*8,m*8+8).map(nm).join(' ')+', fingers '+d[h[0]+'f'].slice(m*8,m*8+8).join(' ');
function card(d,m){return `<button class="m" data-m="${m}" aria-label="Measure ${m+1}. Right hand ${word(d,m,'rh')}. Left hand ${word(d,m,'lh')}. Play this measure in the video."><i>${m+1}</i><span>${row(d,m,'rh')}${row(d,m,'lh')}</span></button>`}
function range(d,a,b,h){const x=d[h].slice(a*8,b*8);return nm(x[0])+oct(x[0])}
function render(){const d=D[K],up=[...Array(d.turn).keys()],dn=[...Array(d.n-d.turn).keys()].map(i=>i+d.turn);loop=null;lastM=lastS=-1;
 $('#page').innerHTML=`<header class="title"><div><h1>Exercise ${K}</h1><p class="focus">${d.focus}</p><p class="tip">${d.tip}</p></div><div class="bar"><button class="btn" id="learned" aria-pressed="${!!store[K]}">${I.tick}<span>${store[K]?'Learned':'Mark as learned'}</span></button><button class="btn" id="print">${I.print}<span>Print letter notes</span></button></div></header>
 ${d.note?`<p class="note">${d.note}</p>`:''}
 <section><h2>The pattern</h2><p class="keyline"><span>Both hands play the same letters, one octave apart.</span><span><i class="sw" style="background:var(--right)"></i>Right-hand fingers, above</span><span><i class="sw" style="background:var(--left)"></i>Left-hand fingers, below</span></p>
 <div class="shape"><div><h3>Going up, measure 1. The shape then climbs the keyboard.</h3>${shape(d,0)}</div><div><h3>Coming down, measure ${d.turn+1}. The shape then steps back down.</h3>${shape(d,d.turn)}</div></div></section>
 <section id="watch"><h2>Play along</h2><div class="stage"><video id="v" playsinline preload="metadata" src="videos/Hanon%20${String(K).padStart(2,'0')}.mp4"></video><div class="deck"><p id="verr" class="note" hidden style="margin:0 0 14px">The video did not load. Keep the “videos” folder next to this page.</p>
 <div class="seek" id="seek" role="slider" tabindex="0" aria-label="Position in the exercise" aria-valuemin="0" aria-valuemax="${d.n+1}" aria-valuenow="0"><div class="rail"><div class="fill"></div><div class="rep" hidden></div>${[...Array(d.n+1).keys()].map(m=>`<i style="left:${pc(d,LEAD+m*BAR)}%"></i>`).join('')}</div><div class="knob"></div><div class="tipm"></div></div>
 <div class="parts"><span style="left:${pc(d,LEAD)}%">Going up</span><span style="left:${pc(d,LEAD+d.turn*BAR)}%">Coming down</span></div>
 <div class="ctl"><div class="grp"><button class="ic" id="prevm" aria-label="Previous measure" title="Previous measure">${I.prev}</button><button class="ic" id="play" aria-label="Play" title="Play or pause (space bar)">${I.play}</button><button class="ic" id="nextm" aria-label="Next measure" title="Next measure">${I.next}</button></div>
 <p class="where"><b id="wm">Measure 1 of ${d.n}</b><small id="wt"></small></p>
 <button class="btn" id="loop" aria-pressed="false">${I.loop}<span>Repeat measure</span></button>
 <div class="grp push"><button class="ic" id="mute" aria-label="Mute" title="Sound on or off (M)">${I.vol}</button><input id="vol" type="range" min="0" max="1" step="0.05" aria-label="Volume"><button class="ic" id="full" aria-label="Full screen" title="Full screen (F)">${I.full}</button></div></div>
 <div class="ctl speed"><b id="spl">Speed</b><div class="seg" role="group" aria-labelledby="spl">${[.5,.75,1,1.25,1.5,2,3,4].map(x=>`<button class="btn sp" data-s="${x}" aria-pressed="${x===speed}">${x}x</button>`).join('')}</div><span id="bpm">${speed*50} bpm</span></div></div></div></section>
 ${coach(d)}
 <section id="notes" class="${hands==='both'?'':'only-'+hands}"><h2>Letter notes</h2><p class="keyline"><span>Letter, then finger number. Thumb is 1, little finger is 5. <span class="scr">Select a measure to hear it.</span></span></p>
 <div class="bar hands"><div class="seg" role="group" aria-label="Hands shown">${[['both','Both hands'],['rh','Right hand'],['lh','Left hand']].map(([h,t])=>`<button class="btn hd" data-h="${h}" aria-pressed="${h===hands}">${t}</button>`).join('')}</div></div>
 <h2>Going up</h2><p class="tip">Start with the right hand on ${range(d,0,1,'rh')} and the left hand on ${range(d,0,1,'lh')}.</p><div class="measures">${up.map(m=>card(d,m)).join('')}</div>
 <h2>Coming down</h2><p class="tip">Start with the right hand on ${range(d,d.turn,d.n,'rh')} and the left hand on ${range(d,d.turn,d.n,'lh')}.</p><div class="measures">${dn.map(m=>card(d,m)).join('')}</div>
 <h2>Last note</h2><p class="tip">Your sheet repeats the whole exercise once before this note. Hold it for two beats.</p><div class="end"><p class="rh" style="background:var(--right-pale);color:var(--right)">Right hand ${d.end.rh.map(p=>nm(p)+oct(p)).join(' + ')}</p><p class="lh" style="background:var(--left-pale);color:var(--left)">Left hand ${d.end.lh.map(p=>nm(p)+oct(p)).join(' + ')}</p></div></section>
 <div class="foot">${K>1?`<button class="btn" data-go="${K-1}">${I.left}<span>Exercise ${K-1}</span></button>`:'<span></span>'}${K<20?`<button class="btn" data-go="${K+1}"><span>Exercise ${K+1}</span>${I.right}</button>`:''}</div>
 <p class="credit">C. L. Hanon, The Virtuoso Pianist, Part 1 (1873). Notes and fingers checked against your 20 PDF sheets. Digital draft from the Mutopia Project edition by Steve Taylor and Javier Ruiz-Alma, CC BY-SA 4.0. Piano sound: Salamander Grand Piano by Alexander Holm, CC BY 3.0.</p>`;
 const v=$('#v');v.playbackRate=speed;v.defaultPlaybackRate=speed;v.onerror=()=>$('#verr').hidden=false;v.volume=volume;v.muted=muted;v.onplay=()=>{cancelAnimationFrame(raf);ui();follow()};v.onpause=v.onended=ui;v.onseeked=v.ontimeupdate=v.onloadedmetadata=()=>mark();v.onvolumechange=sound;v.onclick=toggle;seekbar();sound();mark();coachInit();document.title=`Hanon ${K} in C`;nav()}
const now=()=>Math.floor(($('#v').currentTime-LEAD+.01)/BAR),fit=m=>Math.min(D[K].n-1,Math.max(0,m));
function toggle(){const v=$('#v');v.paused?v.play().catch(()=>{}):v.pause()}
function jump(m){m=fit(m);if(loop!==null)loop=m;$('#v').currentTime=LEAD+m*BAR;ui();mark()}
function ui(){const v=$('#v'),p=$('#play'),on=!v.paused&&!v.ended;if(p.dataset.on!==String(on)){p.dataset.on=on;p.innerHTML=on?I.pause:I.play;p.setAttribute('aria-label',on?'Pause':'Play')}
 const b=$('#loop'),q=$('.rep');b.setAttribute('aria-pressed',loop!==null);b.lastElementChild.textContent=loop!==null?`Repeating ${loop+1}`:'Repeat measure';q.hidden=loop===null;if(loop!==null){q.style.left=pc(D[K],LEAD+loop*BAR)+'%';q.style.width=pc(D[K],BAR)+'%'}}
function sound(){const v=$('#v'),x=$('#vol'),q=v.muted||v.volume===0;volume=v.volume;muted=v.muted;x.value=q?0:v.volume;x.style.setProperty('--p',x.value*100+'%');$('#mute').innerHTML=q?I.off:I.vol;$('#mute').setAttribute('aria-label',q?'Turn sound on':'Mute')}
function full(){document.fullscreenElement?document.exitFullscreen():$('.stage').requestFullscreen().catch(()=>{})}
document.addEventListener('fullscreenchange',()=>{const b=$('#full'),f=!!document.fullscreenElement;b.innerHTML=f?I.small:I.full;b.setAttribute('aria-label',f?'Leave full screen':'Full screen')});
const place=(d,t)=>t<LEAD?'Count-in':t>=LEAD+d.n*BAR?'Last note':'Measure '+(Math.floor((t-LEAD+.01)/BAR)+1);
function seekbar(){const k=$('#seek'),d=D[K],at=e=>{const b=k.getBoundingClientRect();return Math.min(1,Math.max(0,(e.clientX-b.left)/b.width))*len(d)},tip=e=>{const t=at(e),x=$('.tipm');x.textContent=place(d,t);x.style.left=pc(d,t)+'%'};
 const go=e=>{const t=Math.min(at(e),len(d)-.05);if(loop!==null){loop=fit(Math.floor((t-LEAD)/BAR));$('#v').currentTime=LEAD+loop*BAR;ui()}else $('#v').currentTime=t;mark();tip(e)};
 k.onpointerdown=e=>{if(e.button)return;k.setPointerCapture(e.pointerId);k.classList.add('drag');go(e)};k.onpointermove=e=>k.classList.contains('drag')?go(e):tip(e);k.onpointerup=k.onpointercancel=()=>k.classList.remove('drag')}
function mark(){const v=$('#v'),d=D[K];if(!v)return;const c0=v.currentTime,p0=pc(d,c0)+'%';$('.fill').style.width=p0;$('.knob').style.left=p0;const w=place(d,c0);$('#wm').textContent=w.startsWith('M')?w+' of '+d.n:w;$('#wt').textContent=clock(c0)+' / '+clock(len(d));$('#seek').setAttribute('aria-valuenow',Math.max(0,Math.min(d.n+1,now()+1)));$('#seek').setAttribute('aria-valuetext',w);const t=v.currentTime-LEAD+.01,m=Math.floor(t/BAR),s=Math.floor(t/.3);
 if(m!==lastM){document.querySelectorAll('.m.on').forEach(e=>e.classList.remove('on'));const c=t>=0&&document.querySelector(`.m[data-m="${m}"]`);if(c)c.classList.add('on');lastM=m}
 if(s!==lastS){document.querySelectorAll('.n.now').forEach(e=>e.classList.remove('now'));const c=t>=0&&document.querySelector(`.m[data-m="${m}"]`);if(c)c.querySelectorAll('.row').forEach(r=>r.querySelectorAll('.n')[s-m*8].classList.add('now'));lastS=s}}
function follow(){const v=$('#v');if(!v||v.paused)return;if(loop!==null&&(v.currentTime>=LEAD+(loop+1)*BAR-.03||v.currentTime<LEAD+loop*BAR-.3))v.currentTime=LEAD+loop*BAR;mark();raf=requestAnimationFrame(follow)}
function go(){const k=+location.hash.slice(1);K=k>=1&&k<=20?k:1;render();scrollTo(0,0)}
addEventListener('hashchange',go);$('#pick').onchange=e=>location.hash=e.target.value;
$('#page').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const v=$('#v');
 if(e.detail)b.blur();if(b.classList.contains('k')||coachClick(b))return;if(PR&&b.dataset.m!==undefined){begin(+b.dataset.m);$('#psay').scrollIntoView({block:'center'});return}
 if(b.dataset.m!==undefined){jump(+b.dataset.m);v.play().catch(()=>{})}
 else if(b.dataset.s){speed=+b.dataset.s;v.playbackRate=v.defaultPlaybackRate=speed;$('#bpm').textContent=speed*50+' bpm';document.querySelectorAll('.sp').forEach(x=>x.setAttribute('aria-pressed',x===b))}
 else if(b.dataset.h){hands=b.dataset.h;$('#notes').className=hands==='both'?'':'only-'+hands;document.querySelectorAll('.hd').forEach(x=>x.setAttribute('aria-pressed',x===b))}
 else if(b.dataset.go)location.hash=b.dataset.go;
 else if(b.id==='learned'){store[K]=!store[K];save();b.setAttribute('aria-pressed',store[K]);b.lastElementChild.textContent=store[K]?'Learned':'Mark as learned';nav()}
 else if(b.id==='print')print();
 else if(b.id==='play')toggle();else if(b.id==='prevm')jump(now()-1);else if(b.id==='nextm')jump(now()+1);else if(b.id==='mute')v.muted=!v.muted;else if(b.id==='full')full();
 else if(b.id==='loop'){loop=loop===null?fit(now()):null;ui()}});
$('#page').addEventListener('input',e=>{if(e.target.id==='vol'){const v=$('#v');v.volume=+e.target.value;v.muted=false}});
addEventListener('keydown',e=>{if(e.ctrlKey||e.altKey||e.metaKey||e.target.closest('select,input'))return;const k=e.key.toLowerCase();
 if(PR&&['escape','arrowleft','arrowright',' '].includes(k)){if(k===' '&&e.target.closest('button,a'))return;e.preventDefault();if(k==='escape')halt('Practice stopped.');else if(k!==' ')pmove(k==='arrowleft'?-1:1);return}
 if(k===' '&&!e.target.closest('button,a')){e.preventDefault();toggle()}else if(k==='arrowleft'||k==='arrowright'){e.preventDefault();jump(now()+(k==='arrowleft'?-1:1))}else if(k==='m')$('#v').muted=!$('#v').muted;else if(k==='f')full()});
__PJS__go();
</script></body></html>'''
R=lambda f:open(HERE+'/'+f,encoding='utf-8').read()
OUT=HTML.replace('__PCSS__',R('practice.css')).replace('__PJS__',R('practice.js')).replace('__DATA__',DATA)
open(os.path.join(os.path.dirname(HERE),'Hanon-Exercises in C.html'),'w',encoding='utf-8',newline='\n').write(OUT); print('page written',len(OUT))      # published as index.html
