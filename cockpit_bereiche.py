# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/sc-cockpit
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       26.11.2026
# Geändert:       29.12.2026 (Karte: Monde, Planetenansicht, Rohstoff-Links)
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Die Bereiche des Cockpits. Jeder Eintrag wird beim Bauen eine eigene Datei
#   bereiche/<schlüssel>.js, die die Hülle erst beim ersten Öffnen lädt.
#
#   Die Übersicht ist seit 0.23.0 eine Bordanzeige (Konzept „Bordanzeige“,
#   01.12.2026): Leiste mit Kontostand, drei Spalten (Zu erledigen,
#   Kontobewegungen, Rechtsgebiet & Ruf | genutztes Schiff, Sitzung & Fahrt |
#   Fracht, Guide) und darunter einklappbar Flotte, Gegenstände, Karte und
#   Werkstatt. Die Sitzung kommt aus sc_bord_v1, das der Reiter Sitzungen
#   schreibt. Seit 0.24.0 liest sie zusätzlich live zustand.json des
#   Kontostand-Rekorders (gemerkter Datei-Handle, alle 2,5 s): genutztes Schiff
#   mit Treibstoff, Waffen, Täuschkörpern, Vitalwerte, Kontostand. Sie liest nur den Browser-Speicher
#   der Bereiche und lädt deren große Dateien nicht. Namen von Waren und der
#   Lagerwert stehen deshalb nur im Logbuch selbst.
#   Seit 0.49.0 startet und beendet die Kachel Kontobewegungen die Messung des
#   Reiters Sitzungen (scha_messung_v1, dazu Kontostand bei Start/Ende ab/bb).
#
#   Kann der Bau eine Quelle nicht erreichen, zeigt der Bereich, was das
#   Cockpit schon weiß, und führt in das bisherige Tool. So ist kein Bereich
#   eine Sackgasse.
#
#   Seit 0.2.0 ist die Flotte eingezogen: FLOTTE_JS hängt den Komponenten-
#   Planer ein. Dessen Quelle bleibt im Repo StarCitizen-Schiffskauf-Planer
#   (eine Stelle für neue Schiffe), der Bau holt sie von dort. Seit 0.3.0
#   hängt FRACHT_JS genauso das Fracht-Logbuch aus dem Repo
#   StarCitizen-Handels-Planer ein, seit 0.5.0 PILOT_JS dessen Reiter Ruf
#   und Sitzungen. Ist eine Quelle beim Bau nicht erreichbar, bleibt für den
#   Bereich der Wegweiser aus BEREICHE.
#
#   Seit 0.6.0 hängt WERKSTATT_JS den Bauplan- und den Wikelo-Planer ein.
#   Die beiden sind ganze Seiten aus einer Vorlage, mit globalen Stilen und
#   einfachen ids, keine Bausteine. Statt sie umzuschreiben, kommt jede
#   fertige Seite in einen eigenen Shadow Root: Stile und ids bleiben dort,
#   das Seitenskript läuft mit einem Ersatz-``document``. An den beiden Tools
#   ändert sich dafür nichts; der Bau nimmt ihre veröffentlichte Seite.
#
#   Seit 0.7.0 zeigt GUIDES_JS die Übersicht der Guide-Seite (sc-guides) auf
#   dieselbe Weise und öffnet einen gewählten Guide in einem Leserahmen. Die
#   Guides sind Dokumente, keine Werkzeuge; ein Rahmen auf die veröffentlichte
#   Seite ist für sie die passende Form. Damit sind alle Bereiche eingezogen.
#
#   Seit 0.9.0 sind Routen und Waren des Handels-Planers, der Screenshot-
#   Auswerter (Unterreiter von Fracht) und der Schiffskauf (Unterreiter von
#   Flotte) eingezogen: jeweils als ganzes Werkzeug in einer eigenen Datei
#   bereiche/tool_<key>.js, die die Hülle beim ersten Öffnen lädt
#   (Cockpit.tool). tool_script() schreibt diese Dateien.
# =============================================================================
"""Area scripts of the cockpit; each becomes its own lazily loaded file under bereiche/."""
from __future__ import annotations

import json

#: Addresses of the tools themselves, for "open in the existing tool". The plain address of each of the
#: five planners forwards to the cockpit; the tool's own page is ``app.html`` next to it.
URL = {
    "schiffskauf": "https://jaegerfeld.github.io/StarCitizen-Schiffskauf-Planer/app.html",
    "handel": "https://jaegerfeld.github.io/StarCitizen-Handels-Planer/app.html",
    "auswerter": "https://jaegerfeld.github.io/StarCitizen-Screenshot-Auswerter/app.html",
    "bauplan": "https://jaegerfeld.github.io/StarCitizen-Bauplan-Planer/app.html",
    "tracker": "https://jaegerfeld.github.io/StarCitizen-Bauplan-Planer/tracker.html",
    "wikelo": "https://jaegerfeld.github.io/StarCitizen-Wikelo-Planer/app.html",
    "guides": "https://jaegerfeld.github.io/sc-guides/",
}

#: Map area (schematic system map); its data is filled in by cockpit_bauen.karte_data.
KARTE_JS = r"""
/* ---------- map: schematic system map from data (planets on rings, moons, stations) and the place list ---------- */
(function(){
const C=Cockpit, T=C.T, esc=C.esc, nf=C.nf;
// From the build (cockpit_bauen.karte_data): places of the cargo ledger with planet/moon/orbit, planet order and moons from the wiki.
const KD=/*KARTE*/null;
const read=k=>{try{return JSON.parse(localStorage.getItem(k)||'null');}catch(e){return null;}};
const norm=s=>String(s||'').toLowerCase().replace(/[^a-z0-9]/g,'');
let node=null, sys=null, sel=null, zoom=null, mon=null;  // zoom: planet shown in the planet view; mon: moon picked there
// Resource links (guide "Rohstoffe je Ort" opened at the place, or a real resource map such as Nyx I), online in a new tab.
const GB='https://jaegerfeld.github.io/sc-guides/', lg=()=>document.documentElement.lang==='en'?'en':'de';
const roh=(s,n)=>(KD&&KD.roh||{})[s+'|'+norm(n)]||null;
const rohUrl=r=>r[0]==='karte'?`${GB}${r[1]}?lang=${lg()}`:`${GB}SC_Rohstoffe_je_Ort_Guide.html?ort=${encodeURIComponent(r[1])}&lang=${lg()}`;
const rohLbl=r=>r[0]==='karte'?T('Rohstoffkarte','Resource map'):T('Rohstofftabelle','Resource table');
// Belts, transit points, Lagrange points, moon rings of a system (game data); description in the page language.
const XD=s=>(KD&&KD.extra||{})[s]||{guertel:[],transit:[],lagrange:[],qv_breaker:0,ringe:{}};
const dsc=d=>d?(T(d.de||d.en||'',d.en||'')):'';
// Transit points: the game has no German text for them, so the German page uses an own sentence (not marked as game text).
const tpDsc=d=>T('Transitpunkt zum Umfliegen des Rings.',d&&d.en||'');
// Where a Lagrange point lies relative to its planet, in one sentence.
const LPOS={1:['zwischen Stern und Planet, nahe am Planeten','between the star and the planet, close to the planet'],2:['außen hinter dem Planeten, nahe am Planeten','outside beyond the planet, close to the planet'],
  3:['auf der Bahn gegenüber, auf der anderen Seite des Sterns','on the orbit opposite, on the other side of the star'],4:['auf der Bahn 60° vor dem Planeten','on the orbit 60° ahead of the planet'],5:['auf der Bahn 60° hinter dem Planeten','on the orbit 60° behind the planet']};

// Which system a gateway leads to: "Pyro Gateway (Stanton)" in Stanton leads to Pyro.
const exitTo=p=>/gateway/i.test(p.n)?(p.n.match(/^(\S+)\s+Gateway/i)||[])[1]||null:null;
// Body a place belongs to on the map: its planet; else its orbit (Delamar, a service station); else "in space".
const bodyOf=p=>p.pl?(KD.alias[p.sys+'|'+norm(p.pl)]||p.pl):(p.orb&&!/gateway|lagrange/i.test(p.orb)?p.orb:'');
// What lies where, from the shared browser data (cargo ledger, items, parked ships, reminders, last session).
function state(){const led=read('scha_ledger_v1')||{}, by={}, add=(loc,k,v)=>{if(!loc) return; const e=by[loc]||(by[loc]={scu:0,it:0,sh:0,mk:0}); e[k]+=v;};
  // Places the ledger learned from the Game.log (Handels-Planer 1.88.0): bases of Starchitect planets such as Nyx I.
  for(const p of Array.isArray(led.lp)?led.lp:[]) if(p&&p.n&&p.sys){const id=p.sys+'|'+p.n;
    if(!KD.places.some(q=>q.id===id)) KD.places.push({id,n:p.n,sys:p.sys,body:p.body||'',...(p.body?{pl:p.body}:{}),lg:1});}
  for(const p of led.stock||[]) if(p&&p.l&&p.n>0) add(p.l,'scu',(+p.z||0)*(+p.n||0));
  for(const x of led.items||[]) if(x&&x.l&&!x.o) add(x.l,'it',1);  // o: crafted part out of the storage (fitted or carried)
  for(const k in led.at||{}) if(led.at[k]&&led.at[k].l) add(led.at[k].l,'sh',1);
  // A reminder belongs to its ledger place, or to the place whose name ends its shop text ("… - Area 18 (Stanton)").
  const byName={}; for(const p of KD.places) byName[norm(p.n)]='p:'+p.id;
  let loose=0; for(const m of (window.SCData?SCData.open():[])){const l=m.loc||(m.shop?byName[norm(String(m.shop).split(' - ').pop().replace(/\s*\([^()]*\)$/,''))]:null); if(l) add(l,'mk',1); else if(m.shop) loose++;}
  const last=read('sc_cockpit_sitzung');
  return {by,home:led.home||null,fav:new Set(led.fav||[]),last:last&&last.loc||null,loose};}
const sum=(a,b)=>({scu:a.scu+b.scu,it:a.it+b.it,sh:a.sh+b.sh,mk:a.mk+b.mk});
const Z={scu:0,it:0,sh:0,mk:0};
const has=e=>e.scu||e.it||e.sh||e.mk;
// Badges as symbol, number and word, so nothing depends on colour.
function badges(e,flags){const b=[];
  if(flags.home) b.push('🏠 '+T('Homebase','home base')); if(flags.fav) b.push('★ '+T(flags.fav>1?`${flags.fav} Favoriten`:'Favorit',flags.fav>1?`${flags.fav} favourites`:'favourite'));
  if(flags.last) b.push('⏱ '+T('zuletzt hier','last here'));
  if(e.scu) b.push(`📦 ${nf(e.scu)} SCU`); if(e.it) b.push(`🎖 ${nf(e.it)} ${T(e.it===1?'Gegenstand':'Gegenstände',e.it===1?'item':'items')}`);
  if(e.sh) b.push(`🚀 ${nf(e.sh)} ${T(e.sh===1?'Schiff':'Schiffe',e.sh===1?'ship':'ships')}`); if(e.mk) b.push(`☑ ${nf(e.mk)} ${T('Merker',e.mk===1?'reminder':'reminders')}`);
  return b;}
// The bodies of a system in map order: planets as the wiki numbers them, then other bodies, then "in space".
// What lies at a group of places: cargo sums and the flags home, favourite, last session.
function agg(ps,st){let e=Z; const fl={home:false,fav:0,last:false};
  for(const p of ps){const l='p:'+p.id; e=sum(e,st.by[l]||Z); if(st.home===l) fl.home=true; if(st.fav.has(l)) fl.fav++; if(st.last===l) fl.last=true;}
  return {e,fl};}
function bodies(s,st){const P=KD.places.filter(p=>p.sys===s&&!exitTo(p)&&!p.lp), order=(KD.order[s]||[]).slice(), out=[];
  const names=[...new Set(P.map(bodyOf))];
  for(const n of names) if(n&&!order.includes(n)) order.push(n);
  if(names.includes('')) order.push('');
  for(const n of order){const ps=P.filter(p=>bodyOf(p)===n); let e=Z, fl={home:false,fav:0,last:false};
    for(const p of ps){const l='p:'+p.id; e=sum(e,st.by[l]||Z); if(st.home===l) fl.home=true; if(st.fav.has(l)) fl.fav++; if(st.last===l) fl.last=true;}
    const me={}; for(const p of ps) if(p.mo) me[p.mo]=sum(me[p.mo]||Z,st.by['p:'+p.id]||Z);  // what lies on each moon
    out.push({n,planet:(KD.order[s]||[]).includes(n),moons:[...new Set([...(KD.moons[s+'|'+n]||[]),...ps.map(p=>p.mo).filter(Boolean)])],me,places:ps,e,fl});}
  return out;}
const label=n=>n||T('Im All','In space');
// Schematic map: star in the middle, planets on rings in their order, other bodies on the outer ring, gateways at the edge.
// Angles as on the in-game starmap where the build knows them (KD.lage, 0° = right, counter-clockwise); distances compressed.
function svg(s,B,exits,st){const W=640, c=320, pl=B.filter(b=>b.planet), other=B.filter(b=>!b.planet), N=pl.length, R=i=>70+(i+1)*(Math.min(230,40*N+40)/(N+1));
  const L=(KD.lage||{})[s]||{}, ang=n=>L.a&&L.a[n]!=null?-L.a[n]*Math.PI/180:null;
  let h=`<svg viewBox="0 0 ${W} ${W}" class="ck-map" role="img" aria-label="${esc(T(`Karte ${s}: Lage wie auf der Sternkarte, Abstände gestaucht`,`Map of ${s}: positions as on the starmap, distances compressed`))}">`;
  h+=`<circle cx="${c}" cy="${c}" r="16" class="sun"/><text x="${c}" y="${c+34}" class="lbl m" text-anchor="middle">${esc(s)}</text>`;
  const BL=L.belts||{}, X=XD(s), RB=n=>{const d=BL[n]; if(!d) return null; const ix=v=>pl.findIndex(b=>b.n===v);
    return d.outer?292:d.on&&ix(d.on)>=0?R(ix(d.on)):d.between&&ix(d.between[0])>=0&&ix(d.between[1])>=0?(R(ix(d.between[0]))+R(ix(d.between[1])))/2:null;};
  const belts=X.guertel.filter(g=>RB(g.n)!=null), onBelt=new Set(belts.map(g=>RB(g.n)));
  pl.forEach((b,i)=>{if(!onBelt.has(R(i))) h+=`<circle cx="${c}" cy="${c}" r="${R(i)}" class="ring"/>`;});
  if(other.length&&!onBelt.has(292)) h+=`<circle cx="${c}" cy="${c}" r="292" class="ring"/>`;
  // Asteroid belts: wide dotted grey rings, kept quiet; the name on the ring is the click target (44 px high).
  belts.forEach(g=>{const r=RB(g.n), id=s+'|belt:'+g.n; h+=`<circle cx="${c}" cy="${c}" r="${r}" class="ring belt"/>`; if(sel===id) h+=`<circle cx="${c}" cy="${c}" r="${r}" class="beltsel"/>`;});
  const node=(b,x,y)=>{x=Math.round(+x); y=Math.round(+y); const act=has(b.e)||b.fl.home||b.fl.fav||b.fl.last, bs=badges(b.e,b.fl), id=s+'|'+b.n;
    const nm0=b.moons.length, mt=nm0?T(nm0===1?'1 Mond':`${nm0} Monde`,nm0===1?'1 moon':`${nm0} moons`):'';
    let g=`<g class="body${act?' act':''}${sel===id?' sel':''}" data-body="${esc(id)}"${b.planet?' data-planet="1"':''} role="button" tabindex="0" aria-label="${esc(label(b.n)+(mt?' ('+mt+')':'')+(bs.length?': '+bs.join(', '):': '+T('leer','empty'))+(b.planet?' – '+T('öffnet die Planetenansicht','opens the planet view'):''))}">`;
    g+=`<circle cx="${x}" cy="${y}" r="30" class="hit"/>`;
    // Moons: all of them on a thin orbit around the planet, in the order of the game data; clickable in the planet view.
    if(nm0) g+=`<circle cx="${x}" cy="${y}" r="24" class="morbit"/>`;
    b.moons.forEach((m,k)=>{const a=-Math.PI/2+k*Math.PI*2/nm0; g+=`<circle cx="${(x+24*Math.cos(a)).toFixed(1)}" cy="${(y+24*Math.sin(a)).toFixed(1)}" r="5.5" class="moon${has(b.me[m]||Z)?' act':''}"/>`;});
    g+=`<circle cx="${x}" cy="${y}" r="${b.planet?11:7}" class="dot"/>`;
    if(sel===id) g+=`<circle cx="${x}" cy="${y}" r="${nm0?34:19}" class="selring"/>`;
    const ty=y>c+180?y-(nm0?40:30):y+(nm0?46:34), short=bs.filter(t=>!/^⏱/.test(t)).map(t=>t.split(' ')[0]+(/\d/.test(t)?' '+t.split(' ')[1]:'')).join(' · ')||mt;
    // Long names shortened on the map only ("People's Service Station Delta" -> "PSS Delta"); near the edge the label grows inwards.
    const nm=label(b.n), w=nm.split(' '), ln=nm.length>18&&w.length>2?w.slice(0,-1).map(v=>v[0].toUpperCase()).join('')+' '+w[w.length-1]:nm;
    const tx=x>W-110?x+12:x<110?x-12:x, ta=x>W-110?'end':x<110?'start':'middle';
    g+=`<text x="${tx}" y="${ty}" class="lbl" text-anchor="${ta}">${esc(ln)}${b.fl.last?' ⏱':''}</text>`;
    if(short) g+=`<text x="${tx}" y="${ty+15}" class="lbl small${short===mt?' m':' a'}" text-anchor="${ta}">${esc(short)}</text>`;
    return g+'</g>';};
  pl.forEach((b,i)=>{const a=ang(b.n)??(-Math.PI/2+i*(Math.PI*2/Math.max(N,1))+0.35); h+=node(b,(c+R(i)*Math.cos(a)).toFixed(1),(c+R(i)*Math.sin(a)).toFixed(1));});
  const NR=L.near||{};  // bodies drawn beside a planet (offset in px), e.g. PSS Delta at Nyx I since 5.0
  other.filter(b=>NR[b.n]).forEach(b=>{const [pn,dx,dy]=NR[b.n], i=pl.findIndex(p=>p.n===pn); if(i<0) return;
    const a=ang(pn)??(-Math.PI/2+i*(Math.PI*2/Math.max(N,1))+0.35); h+=node(b,(c+R(i)*Math.cos(a)+dx).toFixed(1),(c+R(i)*Math.sin(a)+dy).toFixed(1));});
  const ring=other.filter(b=>!NR[b.n]||pl.findIndex(p=>p.n===NR[b.n][0])<0);
  ring.forEach((b,i)=>{const a=ang(b.n)??(Math.PI/2-0.6+i*(1.2/Math.max(ring.length-1,1))*(ring.length>1?1:0)); h+=node(b,(c+292*Math.cos(a)).toFixed(1),(c+292*Math.sin(a)).toFixed(1));});
  const P=(r,deg)=>{const a=-deg*Math.PI/180; return [c+r*Math.cos(a),c+r*Math.sin(a)];};
  belts.forEach(g=>{const d=BL[g.n], id=s+'|belt:'+g.n, [x,y]=P(RB(g.n)-14,d.lbl||90), w=g.n.length*7+20;  // name just inside the ring, readable
    h+=`<g class="beltl${sel===id?' sel':''}" data-body="${esc(id)}" role="button" tabindex="0" aria-label="${esc(g.n+' – '+T('Asteroidengürtel','asteroid belt'))}"><rect x="${(x-w/2).toFixed(0)}" y="${(y-22).toFixed(0)}" width="${w}" height="44" rx="8" class="hit"/><text x="${x.toFixed(0)}" y="${(y+4).toFixed(0)}" class="lbl small${sel===id?' a':' m'}" text-anchor="middle">${esc(g.n)}</text></g>`;});
  // Transit points: small diamonds in the accent colour on the belt their name contains; a click opens that belt.
  X.transit.forEach(t=>{const d=(L.tp||{})[t.n], g=belts.find(b=>t.n.includes(b.n.split(' ')[0])); if(d==null||!g) return;
    const [x,y]=P(RB(g.n),d), id=s+'|belt:'+g.n, sh=t.n.split(' ').pop();
    h+=`<g class="tp" data-body="${esc(id)}" role="button" tabindex="0" aria-label="${esc(t.n+' – '+T('gehört zum ','belongs to the ')+g.n)}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="22" class="hit"/>`
      +`<polygon points="${x.toFixed(1)},${(y-8).toFixed(1)} ${(x+8).toFixed(1)},${y.toFixed(1)} ${x.toFixed(1)},${(y+8).toFixed(1)} ${(x-8).toFixed(1)},${y.toFixed(1)}" class="tpd"/><text x="${x.toFixed(0)}" y="${(y-13).toFixed(0)}" class="lbl small a" text-anchor="middle">${esc(sh)}</text></g>`;});
  // Lagrange points: small grey diamonds computed from their planet (L3 opposite, L4 +60°, L5 −60°, L1 inside, L2 outside);
  // names only for the picked planet or point, or where something of yours lies.
  const S=Math.min(230,40*N+40)/(N+1);
  X.lagrange.forEach(lp=>{const i=pl.findIndex(b=>b.n===lp.pl), b=pl[i]; if(!b||!L.a||L.a[lp.pl]==null) return; const a0=L.a[lp.pl];
    const up=Math.cos(a0*Math.PI/180)>=0?12:-12;  // L1/L2 beside the planet, shifted upwards: the planet's name is below it
    const [r,d]=lp.l===1?[R(i)-S*0.5,a0+up]:lp.l===2?[R(i)+S*0.5,a0+up]:lp.l===3?[R(i),a0+180]:lp.l===4?[R(i),a0+60]:[R(i),a0-60];
    const [x,y]=P(r,d), id=s+'|L:'+lp.n, q=agg(KD.places.filter(p=>p.sys===s&&p.lp===lp.n),st), act=has(q.e)||q.fl.home||q.fl.fav||q.fl.last, bs=badges(q.e,q.fl);
    const sib=sel&&sel.startsWith(s+'|L:')&&X.lagrange.some(o=>o.pl===lp.pl&&sel===s+'|L:'+o.n);  // a point of the same planet is picked
    const show=act||sib||sel===s+'|'+lp.pl||sel===s+'|LG:'+lp.pl;
    h+=`<g class="lp${act?' act':''}${sel===id?' sel':''}" data-body="${esc(id)}" role="button" tabindex="0" aria-label="${esc(lp.n+' – '+T('Lagrange-Punkt von ','Lagrange point of ')+lp.pl+(bs.length?': '+bs.join(', '):''))}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="18" class="hit"/>`
      +`<rect x="${(x-4.5).toFixed(1)}" y="${(y-4.5).toFixed(1)}" width="9" height="9" transform="rotate(45 ${x.toFixed(1)} ${y.toFixed(1)})" class="lpd"/>${sel===id?`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="12" class="selring"/>`:''}`
      +(show?`<text x="${x.toFixed(0)}" y="${(y-11).toFixed(0)}" class="lbl small${act?' a':' m'}" text-anchor="middle">${esc(lp.n)}${q.fl.last?' ⏱':''}</text>`:'')+'</g>';});
  // Gateways: hexagons at their starmap angle on the edge, clickable like places (their stations); unknown angle: listed top right.
  let k=0; exits.forEach(to=>{const d=L.x&&L.x[to], id=s+'|gw:'+to; if(d==null){h+=`<text x="${W-14}" y="${40+k++*26}" class="lbl m" text-anchor="end">→ ${esc(to)}</text>`; return;}
    const a=-d*Math.PI/180, cx=Math.cos(a), x=c+296*cx, y=c+296*Math.sin(a), q=agg(KD.places.filter(p=>p.sys===s&&exitTo(p)===to),st), act=has(q.e)||q.fl.home||q.fl.fav||q.fl.last, bs=badges(q.e,q.fl);
    const pts=[0,1,2,3,4,5].map(j=>`${(x+11*Math.cos(Math.PI/6+j*Math.PI/3)).toFixed(1)},${(y+11*Math.sin(Math.PI/6+j*Math.PI/3)).toFixed(1)}`).join(' ');
    const lx=c+262*cx, ly=c+262*Math.sin(a)+4;
    h+=`<g class="gw${act?' act':''}${sel===id?' sel':''}" data-body="${esc(id)}" role="button" tabindex="0" aria-label="${esc(to+' Gateway – '+T('Ausgang nach ','exit to ')+to+(bs.length?': '+bs.join(', '):''))}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="30" class="hit"/>`
      +`<polygon points="${pts}" class="gwd"/>${sel===id?`<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="19" class="selring"/>`:''}<text x="${lx.toFixed(0)}" y="${ly.toFixed(0)}" class="lbl small a" text-anchor="${cx>0.5?'end':cx<-0.5?'start':'middle'}">→ ${esc(to)}${has(q.e)?' 📦':''}${q.fl.last?' ⏱':''}</text></g>`;});
  return h+'</svg>';}
// Planet view: the picked planet large in the middle, its moons named and clickable on a ring, angles schematic.
function psvg(s,b){const W=640, c=320, RO=200, n=b.moons.length, r=roh(s,b.n), bs=badges(b.e,b.fl), bw=Math.max(130,48+s.length*10);
  let h=`<svg viewBox="0 0 ${W} ${W}" class="ck-map" role="group" aria-label="${esc(T(`Planetenansicht ${b.n}: Monde im Kreis, Winkel schematisch`,`Planet view ${b.n}: moons in a circle, angles schematic`))}">`;
  h+=`<g class="kbtn" data-back role="button" tabindex="0" aria-label="${esc(T('Zurück zum System ','Back to the system ')+s)}"><rect x="12" y="12" width="${bw}" height="44" rx="8"/><text x="${12+bw/2}" y="40" class="lbl a" text-anchor="middle">← ${esc(s)}</text></g>`;
  if(n) h+=`<circle cx="${c}" cy="${c}" r="${RO}" class="ring"/>`;
  h+=`<circle cx="${c}" cy="${c}" r="44" class="pdot${has(b.e)?' act':''}"/><text x="${c}" y="${c+6}" class="lbl big" text-anchor="middle">${esc(b.n)}</text>`;
  h+=r?`<a href="${esc(rohUrl(r))}" target="_blank" rel="noopener" class="kbtn"><rect x="${c-100}" y="${c+54}" width="200" height="44" rx="8"/><text x="${c}" y="${c+81}" class="lbl a" text-anchor="middle">⛏ ${esc(rohLbl(r))} ↗</text></a>`
      :`<text x="${c}" y="${c+78}" class="lbl m small" text-anchor="middle">${T('keine eigenen Rohstoffdaten','no resource data of its own')}</text>`;
  if(bs.length) h+=`<text x="${c}" y="${c+120}" class="lbl small a" text-anchor="middle">${esc(bs.join(' · '))}</text>`;
  if(!n) h+=`<text x="${c}" y="${c-70}" class="lbl m small" text-anchor="middle">${T('keine Monde','no moons')}</text>`;
  b.moons.forEach((m,k)=>{const a=-Math.PI/2+k*Math.PI*2/n, x=Math.round(c+RO*Math.cos(a)), y=Math.round(c+RO*Math.sin(a)), e=b.me[m]||Z, rm=roh(s,m), ty=y>=c-10?y+42:y-28, mine=has(e);
    h+=`<g class="body moonb${mine?' act':''}${mon===m?' sel':''}" data-moon="${esc(m)}" role="button" tabindex="0" aria-label="${esc(m+(XD(s).ringe[m]?' ('+T('mit Asteroidenring ','with asteroid ring ')+XD(s).ringe[m]+')':'')+(mine?': '+badges(e,{}).join(', '):'')+(rm?'':' – '+T('keine Rohstoffdaten','no resource data')))}">`
      +`<circle cx="${x}" cy="${y}" r="26" class="hit"/>${XD(s).ringe[m]?`<circle cx="${x}" cy="${y}" r="21" class="ring mring"/>`:''}<circle cx="${x}" cy="${y}" r="14" class="dot"/>${mon===m?`<circle cx="${x}" cy="${y}" r="21" class="selring"/>`:''}`
      +`<text x="${x}" y="${ty}" class="lbl" text-anchor="middle">${esc(m)}${mine?' 📦':''}</text>${rm?'':`<text x="${x}" y="${ty+15}" class="lbl m small" text-anchor="middle">${T('keine Daten','no data')}</text>`}`
      +(XD(s).ringe[m]?`<text x="${x}" y="${ty+(rm?15:30)}" class="lbl m small" text-anchor="middle">◌ ${esc(XD(s).ringe[m])}</text>`:'')+'</g>';});
  return h+'</svg>';}
// Resource links of a planet and its moons: a button per body with data, an honest "no data" otherwise.
function rohRow(s,b){if(!b.planet) return '';
  const it=[b.n,...b.moons].map(n=>{const r=roh(s,n); return r?`<a class="btn ck-roh" href="${esc(rohUrl(r))}" target="_blank" rel="noopener" title="${esc(rohLbl(r))}">⛏ ${esc(n)} ↗</a>`:`<span class="ck-roh off">${esc(n)} · ${T('keine Daten','no data')}</span>`;}).join('');
  return `<div class="ck-rohrow"><small>${T('Rohstoffe – öffnet die Rohstofftabelle bzw. -karte in einem neuen Tab:','Resources – opens the resource table or map in a new tab:')}</small><div>${it}</div></div>`;}
// Place list: one entry per body, the selected one open; each place with its badges and a jump into the ledger.
function list(s,B,st){return B.map(b=>{const id=s+'|'+b.n, bs=badges(b.e,b.fl);
  const rows=b.places.slice().sort((x,y)=>(x.mo||'').localeCompare(y.mo||'')||x.n.localeCompare(y.n)).map(p=>{const l='p:'+p.id, e=st.by[l]||Z, pb=badges(e,{home:st.home===l,fav:st.fav.has(l)?1:0,last:st.last===l});
    return `<li class="${has(e)||st.home===l||st.fav.has(l)?'act':''}${mon&&p.mo===mon?' sel':''}" data-mo="${esc(p.mo||'')}"><span>${C.jump('loc',l,p.n)}${p.mo?` <small>· ${esc(p.mo)}</small>`:p.orb&&p.orb!==p.pl&&p.orb!==b.n?` <small>· ${esc(p.orb)}</small>`:''}</span>${pb.length?`<small class="bd">${esc(pb.join(' · '))}</small>`:''}</li>`;}).join('');
  return `<details class="ck-body${has(b.e)||b.fl.home||b.fl.fav?' act':''}" data-body="${esc(id)}"${sel===id?' open':''}><summary><b>${esc(label(b.n))}</b>${bs.length?`<small>${esc(bs.join(' · '))}</small>`:`<small>${T('leer','empty')}</small>`}</summary>
    ${rohRow(s,b)}${rows?`<ul>${rows}</ul>`:`<p class="ck-pempty">${T('Hier kennt das Logbuch noch keinen Ort mit Frachtaufzug.','The ledger knows no place with a freight elevator here yet.')}${b.planet?' '+T('Neue Basen, die die Spieldaten noch nicht kennen, lernt es aus dem Game.log, sobald du dort einen Frachtaufzug öffnest und Pilot → Sitzungen das Log liest.','It learns new bases the game data does not know yet from the Game.log once you open a freight elevator there and Pilot → Sessions reads the log.'):''}</p>`}</details>`;}).join('');}
// One place row of the list (jump into the ledger, badges).
function prow(p,st){const l='p:'+p.id, e=st.by[l]||Z, pb=badges(e,{home:st.home===l,fav:st.fav.has(l)?1:0,last:st.last===l});
  return `<li class="${has(e)||st.home===l||st.fav.has(l)?'act':''}"><span>${C.jump('loc',l,p.n)}</span>${pb.length?`<small class="bd">${esc(pb.join(' · '))}</small>`:''}</li>`;}
function entry(id,head,sub,q,inner){const bs=badges(q.e,q.fl), act=has(q.e)||q.fl.home||q.fl.fav;
  return `<details class="ck-body${act?' act':''}" data-body="${esc(id)}"${sel===id?' open':''}><summary><b>${head}</b><small>${esc(bs.length?bs.join(' · '):sub)}</small></summary>${inner}</details>`;}
// List entries beyond the bodies: belts (description, transit points, places in them), Lagrange points per planet, gateways.
function listExtra(s,B,exits,st,systems){const X=XD(s), L=(KD.lage||{})[s]||{}, BL=L.belts||{}, out=[];
  for(const g of X.guertel){const d=BL[g.n]; if(!d) continue; const id=s+'|belt:'+g.n, inB=d.on?B.filter(b=>b.n===d.on):d.outer?B.filter(b=>!b.planet&&b.n):[], ps=inB.flatMap(b=>b.places);
    const tps=X.transit.filter(t=>t.n.includes(g.n.split(' ')[0])), r=roh(s,g.n);
    let h=dsc(g.d)?`<p class="ck-kdesc">${esc(dsc(g.d))} <small>(${T('Spieltext','game text')})</small></p>`:'';
    if(tps.length) h+=`<p class="ck-kdesc"><b>${T('Transitpunkte','Transit points')}:</b> ${esc(tps.map(t=>t.n.split(' ').pop()).join(' · '))} <small>– ${esc(tpDsc(tps[0].d))}</small></p>`;
    if(d.qv&&X.qv_breaker) h+=`<p class="ck-kdesc">${T(`${X.qv_breaker} QV Breaker Stations laut Spieldaten – einzeln nicht auf der Karte.`,`${X.qv_breaker} QV Breaker Stations according to the game data – not drawn one by one.`)}</p>`;
    h+=`<div class="ck-rohrow"><div>${r?`<a class="btn ck-roh" href="${esc(rohUrl(r))}" target="_blank" rel="noopener">⛏ ${esc(g.n)} ↗</a>`:`<span class="ck-roh off">${T('Rohstoffe','Resources')} · ${T('noch keine Daten','no data yet')}</span>`}</div></div>`;
    if(ps.length) h+=`<ul>${ps.map(p=>prow(p,st)).join('')}</ul>`;
    out.push(entry(id,esc(g.n),T('Asteroidengürtel','asteroid belt'),agg(ps,st),h));}
  const byPl={}; for(const lp of X.lagrange) (byPl[lp.pl]=byPl[lp.pl]||[]).push(lp);
  const pls=Object.keys(byPl).sort((a,b)=>(KD.order[s]||[]).indexOf(a)-(KD.order[s]||[]).indexOf(b));
  if(pls.length) out.push(`<h3 class="ck-kgrp">${T('Lagrange-Punkte','Lagrange points')}</h3>`);
  for(const pn of pls){const all=KD.places.filter(p=>p.sys===s&&p.lp&&byPl[pn].some(l=>l.n===p.lp));
    const h=`<ul>${byPl[pn].map(lp=>{const ps=all.filter(p=>p.lp===lp.n);
      return `<li class="ck-lp${sel===s+'|L:'+lp.n?' sel':''}" data-lp="${esc(lp.n)}"><span><b>${esc(lp.n)}</b> <small>· ${esc(T(...LPOS[lp.l]))}</small></span></li>`+(ps.length?ps.map(p=>prow(p,st)).join(''):`<li class="ck-lp0"><small>${T('keine Station','no station')}</small></li>`);}).join('')}</ul>`;
    out.push(entry(s+'|LG:'+pn,esc(T('Lagrange-Punkte von ','Lagrange points of ')+pn),T(`${byPl[pn].length} Punkte · ${all.length} ${all.length===1?'Station':'Stationen'}`,`${byPl[pn].length} points · ${all.length} ${all.length===1?'station':'stations'}`),agg(all,st),h));}
  if(exits.length) out.push(`<h3 class="ck-kgrp">${T('Gateways','Gateways')}</h3>`);
  for(const to of exits){const ps=KD.places.filter(p=>p.sys===s&&exitTo(p)===to);
    const h=`<ul>${ps.map(p=>prow(p,st)).join('')}</ul>`+(systems.includes(to)?`<p><button type="button" class="btn" data-sys="${esc(to)}">${esc(T(`Karte ${to} öffnen →`,`Open map of ${to} →`))}</button></p>`:'');
    out.push(entry(s+'|gw:'+to,'⬡ '+esc(to+' Gateway'),T('Ausgang nach ','exit to ')+to,agg(ps,st),h));}
  return out.join('');}
function draw(){if(!KD){node.querySelector('.ck-karte').innerHTML=`<p class="ck-pempty">${T('Die Kartendaten waren beim Bau nicht verfügbar.','The map data was not available at build time.')}</p>`; return;}
  const st=state(), systems=[...new Set(KD.places.map(p=>p.sys))];
  if(!sys) sys=st.home&&KD.places.find(p=>'p:'+p.id===st.home)?.sys||systems[0];
  const B=bodies(sys,st), exits=[...new Set(KD.places.filter(p=>p.sys===sys).map(exitTo).filter(Boolean))], any=KD.places.some(p=>p.sys===sys&&has(st.by['p:'+p.id]||Z));
  node.querySelector('.ck-ksys').innerHTML=systems.map(s=>`<button type="button" class="btn" data-sys="${esc(s)}" aria-pressed="${s===sys}">${esc(s)}</button>`).join('');
  const zb=zoom?B.find(b=>b.n===zoom&&b.planet):null; if(!zb){zoom=null; mon=null;}
  node.querySelector('.ck-karte').innerHTML=`<div class="ck-kmap">${zb?psvg(sys,zb):svg(sys,B,exits,st)}${any?'':`<p class="ck-pempty">${T(`In ${sys} liegt noch nichts von dir. Fracht, Gegenstände und Schiffe trägst du im Logbuch unter „Fracht“ ein.`,`Nothing of yours is in ${sys} yet. You enter cargo, items and ships in the ledger under “Cargo”.`)}</p>`}</div>
    <div class="ck-klist" aria-label="${esc(T('Orte','Places'))}">${list(sys,B,st)}${listExtra(sys,B,exits,st,systems)}${st.loose?`<p class="ck-pmore">${T(`${st.loose} Merker mit Händler ließen sich keinem Ort zuordnen.`,`${st.loose} reminders with a shop could not be matched to a place.`)}</p>`:''}</div>`;}
// Planet click: open the planet view and the planet's list entry. Moon click: mark it and show its places in the list.
function openList(id){const d=node.querySelector(`.ck-klist details[data-body="${CSS.escape(id)}"]`); if(d){d.open=true; d.scrollIntoView({block:'nearest',behavior:'smooth'});} return d;}
function planet(id){sel=id; zoom=id.split('|').slice(1).join('|'); mon=null; draw(); openList(id); const f=node.querySelector('svg [data-back]'); if(f) f.focus({preventScroll:true});}
function moon(m){mon=mon===m?null:m; draw(); const d=openList(sel); const li=d&&mon&&d.querySelector(`li[data-mo="${CSS.escape(mon)}"]`); if(li) li.scrollIntoView({block:'nearest',behavior:'smooth'});
  const g=node.querySelector(`svg [data-moon="${CSS.escape(m)}"]`); if(g) g.focus({preventScroll:true});}
function back(){const id=sel; zoom=null; mon=null; draw(); const g=id&&node.querySelector(`svg [data-body="${CSS.escape(id)}"]`); if(g) g.focus({preventScroll:true});}
// List entry of a map item: a Lagrange point opens the entry of its planet's Lagrange points.
function target(id){const m=id.match(/^(.*?)\|L:(.*)$/); if(!m) return id; const lp=XD(m[1]).lagrange.find(l=>l.n===m[2]); return lp?m[1]+'|LG:'+lp.pl:id;}
function pick(id,keep){sel=keep||sel!==id?id:null; draw(); const d=node.querySelector(`.ck-klist details[data-body="${CSS.escape(target(id))}"]`); if(d&&sel){d.open=true;
  const li=id!==target(id)&&d.querySelector('li.ck-lp.sel'); (li||d).scrollIntoView({block:'nearest',behavior:'smooth'}); d.querySelector('summary').focus({preventScroll:true});}}
function start(el){node=document.createElement('div'); node.className='ck-kwrap';
  node.innerHTML=`${Cockpit.head(['Karte','Map'],['Wo liegt was: je System die Planeten und Orte, mit deiner Fracht laut Logbuch.','What is where: planets and places per system, with your cargo from the ledger.'],['Karte','Map'])}
    <div class="ck-ksys" role="group" aria-label="${esc(T('System','System'))}"></div><div class="ck-karte"></div>`;
  el.replaceChildren(node);
  const act=g=>{if(g.dataset.back!==undefined) back(); else if(g.dataset.moon) moon(g.dataset.moon); else if(g.dataset.planet) planet(g.dataset.body); else pick(g.dataset.body,g.classList.contains('tp'));};  // a transit point always opens its belt
  node.addEventListener('click',e=>{const s=e.target.closest('[data-sys]'); if(s){sys=s.dataset.sys; sel=null; zoom=null; mon=null; draw(); return;}
    const g=e.target.closest('svg [data-body],svg [data-moon],svg [data-back]'); if(g) act(g);});
  node.addEventListener('keydown',e=>{if(e.key==='Escape'&&zoom){e.preventDefault(); back(); return;}
    const g=e.target.closest&&e.target.closest('svg [data-body],svg [data-moon],svg [data-back]'); if(g&&(e.key==='Enter'||e.key===' ')){e.preventDefault(); act(g);}});
  node.addEventListener('toggle',e=>{const d=e.target; if(d.matches&&d.matches('details[data-body]')&&d.open&&sel!==d.dataset.body&&(!sel||target(sel)!==d.dataset.body)){sel=d.dataset.body; if(zoom){zoom=null; mon=null; draw();} else node.querySelectorAll('svg [data-body]').forEach(x=>x.classList.toggle('sel',x.dataset.body===sel));}},true);
  new ResizeObserver(()=>{const w=node.clientWidth; if(w) node.classList.toggle('narrow',w<760);}).observe(node);}
Cockpit.register('karte',{render(el){if(!node) start(el); else if(node.parentNode!==el) el.replaceChildren(node); node.querySelector('h1').textContent=T('Karte','Map'); draw();}});
})();
"""

#: Area key -> script. Every script registers itself with Cockpit.register(key, {render}).
BEREICHE: dict[str, str] = {
    "karte": KARTE_JS,
    "uebersicht": r"""
/* ---------- overview: status board from the shared data ---------- */
(function(){
const C=Cockpit, T=C.T, esc=C.esc, nf=C.nf;
const read=k=>{try{return JSON.parse(localStorage.getItem(k)||'null');}catch(e){return null;}};
// Data from the build (cockpit_bauen.overview_data): prices, best route, blueprint costs, Wikelo trades, guides.
const UE=/*UE_DATA*/null||{};
const na=what=>`<p class="ck-pempty">${what}: ${T('beim Bau nicht verfügbar.','not available at build time.')}</p>`;
const short=n=>n>=1e6?`${(n/1e6).toLocaleString(C.lang()==='en'?'en-US':'de-DE',{maximumFractionDigits:1})} ${T('Mio.','M')}`:nf(n);
// Place of a reminder as text: the ledger place, else the place part of the shop text ("… - Port Tressler (Stanton)").
const placeTxt=m=>m.loc?String(m.loc).replace(/^p:/,'').split('|').pop():m.shop?String(m.shop).split(' - ').pop().replace(/\s*\([^()]*\)$/,''):'';
const pretty=raw=>String(raw||'').replace(/^RR_/,'').replace(/_/g,' ').replace(/([a-z])([A-Z])/g,'$1 $2').trim();
const when=s=>{const d=new Date(String(s||'').replace(/^<|>$/g,'')); return isNaN(d)?'':d.toLocaleString(C.lang()==='en'?'en-GB':'de-DE',{dateStyle:'short',timeStyle:'short'});};

// "To do": open reminders grouped by place, so one stop shows everything to get there.
function todo(){const open=SCData.open(), fleet=window.SCFleet?SCFleet.read().ships:[];
  if(!open.length) return `<p class="ck-pempty">${SCData.items().length?T('Alles erledigt.','All done.'):T('Nichts offen. Merker entstehen aus der Einkaufsliste eines Schiffs (Flotte), an einem Ort im Logbuch (Fracht) oder rechts in der Leiste.','Nothing open. Reminders come from the shopping list of a ship (Fleet), from a place in the ledger (Cargo) or from the rail on the right.')}</p>`;
  const groups=new Map(); for(const m of open){const k=placeTxt(m); if(!groups.has(k)) groups.set(k,[]); groups.get(k).push(m);}
  const keys=[...groups.keys()].sort((a,b)=>(a==='')-(b==='')||a.localeCompare(b));
  return keys.map(k=>{const list=groups.get(k), sum=list.reduce((a,m)=>a+(m.price?m.price*(m.n||1):0),0), first=list.find(m=>m.loc||m.shop);
    return `<div class="ck-grp"><div class="ck-grph"><b>${k?'📍 '+(first?(first.loc?C.jump('loc',first.loc,k):C.jump('shop',first.shop,k)):esc(k)):T('Ohne Ort','No place')}</b>${sum?`<span>${nf(sum)} aUEC</span>`:''}</div>
      <ul class="ck-ml">${list.map(m=>{const f=m.ship!=null?fleet.find(s=>s.id===m.ship):null;
        const meta=[f?'🚀 '+C.jump('ship',f.id,f.name||f.model):'',m.shop?esc(String(m.shop).split(' - ')[0]):'',m.price?`${nf(m.price*(m.n||1))} aUEC`:''].filter(Boolean).join(' · ');
        return `<li><label><input type="checkbox" data-id="${esc(m.id)}"> <span>${m.n>1?esc(m.n)+' × ':''}${esc(m.text)}</span></label>${meta?`<small>${meta}</small>`:''}</li>`;}).join('')}</ul></div>`;}).join('');}

// Swapped parts of a loadout the player does not have yet: [to buy, to craft]. "uuid.900" is a part crafted with quality 900, "uuid.664.616.616" one with a quality per material slot.
const missing=(ff,hv)=>{const t=Object.keys(ff).filter(k=>hv[k]!==ff[k]), c=t.filter(k=>String(ff[k]).includes('.')).length; return [t.length-c,c];};
// Fleet: every ship with what is known about it across the areas.
function flotte(){const fleet=window.SCFleet?SCFleet.read().ships:[], led=read('scha_ledger_v1'), kp=read('scsk_kp'), open=SCData.open();
  if(!fleet.length) return `<p class="ck-pempty">${T('Noch kein Schiff. Unter „Flotte“ wählst du deine Schiffe.','No ship yet. Pick your ships under “Fleet”.')}</p>`;
  const rows=fleet.slice(0,6).map(f=>{const scu=(led&&Array.isArray(led.stock)?led.stock:[]).filter(p=>p&&p.l==='s:'+f.id).reduce((a,p)=>a+(+p.z||0)*(+p.n||0),0);
    const ff=kp&&kp.fit&&kp.fit[f.id]||{}, hv=kp&&kp.have&&kp.have[f.id]||{}, fit=Object.keys(ff).length, [buy,craft]=missing(ff,hv), mk=open.filter(m=>m.ship===f.id).length;
    // Where the ship stands, as the cargo ledger knows it (scha_ledger_v1.at).
    const at=led&&led.at&&led.at[f.id]&&typeof led.at[f.id].l==='string'?led.at[f.id].l:null, pl=at?at.slice(2).split('|').pop():'';
    const bits=[at?'📍 '+C.jump('loc',at,pl):'',fit?(buy||craft?[buy?T(`🛒 ${buy} ${buy===1?'Teil':'Teile'} zu kaufen`,`🛒 ${buy} ${buy===1?'part':'parts'} to buy`):'',craft?T(`🛠 ${craft} zu craften`,`🛠 ${craft} to craft`):''].filter(Boolean).join(' · '):T(`${fit} ${fit===1?'Teil':'Teile'} getauscht, alles vorhanden`,`${fit} ${fit===1?'part':'parts'} swapped, all owned`)):'',scu?`${nf(scu)} SCU ${T('an Bord','aboard')}`:'',mk?`☑ ${mk} ${T('Merker',mk===1?'reminder':'reminders')}`:''].filter(Boolean);
    const ref={kind:'Schiff',id:f.id,model:f.model,name:f.name}, own=SCBilder.url(ref);
    return `<li class="ck-fli"><button type="button" class="ck-fpic" ${SCBilder.attr(ref)} aria-label="${esc(T('Bild zuordnen:','Assign picture:')+' '+(f.name||f.model))}">${own?`<img src="${own}" alt="">`:'🖼'}</button><b>${C.jump('ship',f.id,f.name||f.model)}</b>${f.name?`<small>${esc(f.model)}</small>`:''}<span>${bits.length?bits.join(' · '):T('Standard, leer','stock, empty')}</span></li>`;}).join('');
  return `<ul class="ck-plist">${rows}</ul>${fleet.length>6?`<p class="ck-pmore">${T(`und ${fleet.length-6} weitere`,`and ${fleet.length-6} more`)}</p>`:''}`;}

// Cargo: totals and the places holding the most.
function fracht(){const led=read('scha_ledger_v1'), stock=(led&&Array.isArray(led.stock)?led.stock:[]).filter(p=>p&&p.n>0);
  const notes=led&&led.notes?Object.keys(led.notes).filter(k=>String(led.notes[k]||'').trim()).length:0;
  if(!stock.length) return `<p class="ck-pempty">${T('Keine Fracht im Logbuch.','No cargo in the ledger.')}${notes?` ${nf(notes)} ${T(notes===1?'Notiz':'Notizen',notes===1?'note':'notes')}.`:''}</p>${typeof led?.home==='string'?`<ul class="ck-plist"><li><b>🏠 ${C.jump('loc',led.home,led.home.slice(2).split('|').pop())}</b><span>${T('Homebase','Home base')}</span></li></ul>`:''}`;
  const by={}; for(const p of stock) by[p.l]=(by[p.l]||0)+p.z*p.n;
  // The home base of the ledger leads the list, then the places holding the most.
  const home=typeof led.home==='string'?led.home:null;
  const total=Object.values(by).reduce((a,b)=>a+b,0), top=Object.entries(by).sort((a,b)=>(b[0]===home)-(a[0]===home)||b[1]-a[1]).slice(0,5);
  const name=l=>{if(l[0]==='s'){const s=(led.ships||[]).find(x=>'s:'+x.id===l); return '🚀 '+C.jump('loc',l,s?s.n:'?');} return (l===home?'🏠 ':'📍 ')+C.jump('loc',l,l.slice(2).split('|').pop());};
  // Value with the same UEX sell price the ledger uses; posts without a price are left out and counted.
  let val=0, miss=0; if(UE.prices) for(const p of stock){const pr=UE.prices[String(p.w)]; if(pr) val+=pr*p.z*p.n; else miss++;}
  return `<p class="ck-big">${nf(total)} SCU${UE.prices&&val?` <span class="ck-pval">≈ ${short(Math.round(val))} aUEC</span>`:''} <small>${T('an','at')} ${nf(Object.keys(by).length)} ${T(Object.keys(by).length===1?'Ort':'Orten',Object.keys(by).length===1?'place':'places')}${notes?` · ${nf(notes)} ${T(notes===1?'Notiz':'Notizen',notes===1?'note':'notes')}`:''}</small></p>
    ${UE.prices&&val&&miss?`<p class="ck-pmore">${T(`${miss} ${miss===1?'Posten':'Posten'} ohne Verkaufspreis nicht im Wert.`,`${miss} ${miss===1?'post':'posts'} without a sell price not in the value.`)}</p>`:''}
    <ul class="ck-plist">${home&&!by[home]?`<li><b>${name(home)}</b><span>${T('Homebase','Home base')}</span></li>`:''}${top.map(([l,s])=>`<li><b>${name(l)}</b><span>${nf(s)} SCU</span></li>`).join('')}</ul>`;}

// Ship of the fleet that an internal ship name of the game log ("ANVL_Hornet_F7C_Mk2") means: the maker code
// is dropped, the rest must all occur in the model name ("Anvil F7C Hornet Mk II"); of several models that
// fit, the one with the fewest further words wins. No or no clear match gives null (the name stays text).
const shipWords=s=>{const w=String(s||'').replace(/([a-z])([A-Z])/g,'$1 $2').toLowerCase().split(/[^a-z0-9]+/).filter(Boolean), out=[], ROM={i:'1',ii:'2',iii:'3',iv:'4',v:'5'};
  for(let i=0;i<w.length;i++){if(w[i]==='mk'&&w[i+1]!=null&&(ROM[w[i+1]]||/^\d+$/.test(w[i+1]))){out.push('mk'+(ROM[w[i+1]]||w[i+1])); i++;} else out.push(w[i]);}
  return out;};
function fleetShip(raw){const fleet=window.SCFleet?SCFleet.read().ships:[], want=shipWords(String(raw||'').split('_').slice(1).join(' '));
  if(!want.length||!fleet.length) return null; let best=null, extra=1e9, tie=false;
  for(const f of fleet){const have=new Set(shipWords(f.model)); if(!want.every(x=>have.has(x))) continue;
    const e=have.size-want.length; if(e<extra){best=f; extra=e; tie=false;} else if(e===extra&&f.uex!==best.uex) tie=true;}
  return tie?null:best;}

/* ---------- board: summary of the newest session (sc_bord_v1, written by the sessions tab) ---------- */
// {s:{start,end,ended,shard,sname,reg:[de,en],loc:{n,id,t},ship:{raw,n,t},jur:{n,t},lost:[]}, k:{bal,t,today,sess,rows}|null, tr:[]}
const bord=()=>{const b=read('sc_bord_v1'); return b&&b.s?b:null;};
const tOnly=s=>{const d=new Date(s); return isNaN(d)?'':d.toLocaleTimeString(C.lang()==='en'?'en-GB':'de-DE',{hour:'2-digit',minute:'2-digit'});};
// Signed amount: the sign is always written, colour only adds to it.
const sgn=d=>`<span class="${d>0?'ck-pos':d<0?'ck-neg':''}">${d>0?'+':d<0?'−':'±'}${nf(Math.abs(d))}</span>`;
const dur=(a,b)=>{const m=Math.max(0,Math.round((new Date(b)-new Date(a))/60000)); return isNaN(m)?'–':m>=60?`${Math.floor(m/60)} h ${m%60} min`:`${m} min`;};
const comName=n=>String(n||'').replace(/([a-z])([A-Z])/g,'$1 $2');
const toSessions=()=>`<a class="ck-plink ck-tosess" href="#/pilot">${T('Zu den Sitzungen','To the sessions')} <span aria-hidden="true">→</span></a>`;
const noSession=()=>`<p class="ck-pempty">${T('Noch keine Sitzung gelesen. Unter „Pilot → Sitzungen“ liest das Cockpit deine Spiel-Logs, nur auf deinem Rechner.','No session read yet. Under “Pilot → Sessions” the cockpit reads your game logs, only on your computer.')}</p>${toSessions()}`;

// Strip at the top: balance, today, this session, shard.
/* ---------- live: zustand.json of the balance recorder (Handels-Planer 1.46.0+) ---------- */
// The recorder replaces zustand.json about every 2 s with the last telemetry snapshot as a tree by field number.
// The meaning of the numbers lives here (field map of the 29.11.2026 probe, worked out, not documented):
// a patch that moves a field only needs a change in LM. 01.12.2026: pulse is 6.1.7 and gravity 6.1.8 (checked against the
// game's mobiGlas: 60 bpm / 1.00 G); 6.1.6 is missing while 0 (the game leaves out zero fields), its meaning is open.
const LM={ship:[3,2,2],fuel:[3,2,8,3,2],weap:[4,4],decoy:[4,5],health:[6,1,1],o2:[6,1,2],hunger:[6,1,3],thirst:[6,1,4],
  body:[6,1,5],pulse:[6,1,7],grav:[6,1,8],pose:[6,2,1],bal:[6,2,4],out:[6,3,1],air:[6,3,3]};
const LIVE={h:null,perm:false,fh:null,d:null,err:'',timer:null,started:false,shipShown:null};
// The session reader of the pilot area (Handels-Planer's sessions tab), loaded in the background: it holds the
// remembered Star Citizen folder and the balance file, and finds zustand.json in SC-Cockpit\ of that folder.
let SZ=null, SRCOPEN=null;
async function szGet(){if(SZ) return SZ; try{SZ=C.sources?await C.sources():null;}catch(e){SZ=null;} return SZ;}
const szs=()=>SZ&&SZ.sources?SZ.sources():null;
const LOK=typeof window.showOpenFilePicker==='function';
const STALE=10000;
const lg=(path)=>{let x=LIVE.d&&LIVE.d.d; for(const k of path){if(x==null) return null; if(Array.isArray(x)) x=x[0]; x=x[String(k)];} return x==null?null:x;};
const lgList=(path)=>{const x=lg(path); return x==null?[]:Array.isArray(x)?x:[x];};
const liveAge=()=>LIVE.d&&LIVE.d.t?Date.now()-Date.parse(LIVE.d.t):Infinity;
const liveFresh=()=>!!(LIVE.d&&LIVE.d.verbunden!==false&&liveAge()<STALE);
const tSec=s=>{const d=new Date(s); return isNaN(d)?'':d.toLocaleTimeString(C.lang()==='en'?'en-GB':'de-DE');};
// A gauge as fraction: {1: value, 2: max} gives value/max, a bare number in 0..1 stays, 1..100 is read as percent.
const frac=v=>{if(v==null) return null; if(typeof v==='object'){const a=+v['1'], m=+v['2']; return m>0&&isFinite(a)?a/m:null;} const n=+v; return !isFinite(n)?null:n<=1?n:n/100;};
const val=v=>v==null?null:typeof v==='object'?(isFinite(+v['1'])?+v['1']:null):isFinite(+v)?+v:null;
const pct=f=>f==null?'–':`${Math.round(f*100)} %`;
function liveDb(){return new Promise((res,rej)=>{const r=indexedDB.open('sc_cockpit_live',1); r.onupgradeneeded=()=>r.result.createObjectStore('h'); r.onsuccess=()=>res(r.result); r.onerror=()=>rej(r.error);});}
async function liveGet(){try{const db=await liveDb(); return await new Promise(res=>{const q=db.transaction('h').objectStore('h').get('f'); q.onsuccess=()=>res(q.result||null); q.onerror=()=>res(null);});}catch(e){return null;}}
async function liveSet(h){try{const db=await liveDb(); db.transaction('h','readwrite').objectStore('h').put(h,'f');}catch(e){}}
async function liveInit(){LIVE.started=true; if(!LOK) return liveDraw(); const h=await liveGet();
  if(h){LIVE.h=h; try{LIVE.perm=(await h.queryPermission({mode:'read'}))==='granted';}catch(e){LIVE.perm=false;}}
  await szGet(); livePoll();}
// Own file first (chosen on its own), else zustand.json in the Star Citizen folder.
async function liveRead(){let h=LIVE.h&&LIVE.perm?LIVE.h:null;
  if(!h&&!LIVE.h){LIVE.fh=SZ&&SZ.folderFile?await SZ.folderFile('zustand.json'):null; h=LIVE.fh;
    // No zustand.json: the date of the balance file tells whether a recorder from before 1.46.0 is in use (recOld).
    if(!h&&!LIVE.kt&&SZ&&SZ.folderFile){const k=await SZ.folderFile('kontostand.jsonl'); if(k) try{LIVE.kt=(await k.getFile()).lastModified;}catch(e){}}}
  if(!h){liveDraw(); return;}
  try{const j=JSON.parse(await (await h.getFile()).text()); if(j&&typeof j==='object'){LIVE.d=j; LIVE.err='';}}
  catch(e){LIVE.err=e&&e.name==='NotFoundError'?T('Datei nicht gefunden (verschoben?). „Andere Datei …“ wählt sie neu.','File not found (moved?). “Other file …” picks it again.')
    :e&&e.name==='NotAllowedError'?T('Kein Zugriff mehr. Bitte erlauben.','No access any more. Please allow.'):T('Gerade nicht lesbar, nächster Versuch gleich.','Not readable right now, next try shortly.');
    if(e&&e.name==='NotAllowedError') LIVE.perm=false;}
  // Another ship than the one drawn: draw the whole board, else only the live parts.
  const ship=liveFresh()?lg(LM.ship):null;
  if(ship!==LIVE.shipShown&&EL&&EL.isConnected&&EL.querySelector('.ck-bord')) render(EL); else liveDraw();}
// Back on the page: read at once instead of waiting for the next tick.
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&EL&&EL.isConnected&&EL.querySelector('.ck-bord')) liveRead();});
function livePoll(){clearInterval(LIVE.timer); liveRead();
  LIVE.timer=setInterval(()=>{if(document.hidden||!(EL&&EL.isConnected&&EL.querySelector('.ck-bord'))) return; liveRead();},2500);}
async function livePick(other){const say=t=>{const s=document.getElementById('ck-live-say'); if(s) s.textContent=t;};
  if(LIVE.h&&!LIVE.perm&&!other){say(T(`🔓 Frage den Browser um Erlaubnis für „${LIVE.h.name}“ … Die Abfrage erscheint oben im Browserfenster.`,`🔓 Asking the browser for access to “${LIVE.h.name}” … The prompt appears at the top of the browser window.`));
    let r='', err=''; try{r=await LIVE.h.requestPermission({mode:'read'});}catch(e){err=(e&&e.name)||'Error';}
    if(r==='granted'){LIVE.perm=true; return livePoll();}
    return say(err?T(`⚠ Der Browser lässt die Abfrage nicht zu (${err}). „Andere Datei …“ und die Datei neu wählen, dann gilt die Erlaubnis gleich mit.`,`⚠ The browser does not allow the request (${err}). “Other file …” and pick the file again; that grants access as well.`)
      :T('⚠ Der Browser hat die Erlaubnis nicht erteilt (abgelehnt oder Abfrage geschlossen).','⚠ The browser did not grant access (refused or prompt closed).'));}
  try{const [h]=await window.showOpenFilePicker({id:'sc-zustand',types:[{description:T('Live-Zustand (zustand.json)','Live state (zustand.json)'),accept:{'application/json':['.json']}}]});
    LIVE.h=h; LIVE.perm=true; LIVE.d=null; await liveSet(h); livePoll();}
  catch(e){if(e&&e.name!=='AbortError') say(T('⚠ Datei nicht geöffnet.','⚠ File not opened.'));}}
// Strip: balance (live while fresh) and the live control.
function balCell(){const b=bord(), k=b&&b.k, cell=(v,l)=>`<div class="ck-bcell"><b>${v}</b><small>${l}</small></div>`, lb=liveFresh()?val(lg(LM.bal)):null;
  if(lb!=null) return cell(`${nf(lb)} <small>aUEC</small>`,`<span class="ck-livedot" aria-hidden="true"></span>${T('Kontostand · live','Balance · live')}`);
  if(!k) return cell('–',T('Kontostand','Balance'));
  const asof=new Date(k.t).toDateString()===new Date().toDateString()?tOnly(k.t):when(k.t);
  return cell(`${nf(k.bal)} <small>aUEC</small>`,T(`Kontostand · Stand ${asof}`,`Balance · as of ${asof}`));}
// The three data sources and their state: 'ok', 'perm' (remembered, access needed), 'none' (not set),
// 'missing' (folder set, file not found there).
function srcState(){const s=szs(), dirOk=!!(s&&s.dir&&s.dir.perm);
  const dir=!s||!s.dir?'none':s.dir.perm?'ok':'perm';
  const k=s&&s.k?(s.k.perm?'ok':'perm'):dirOk?'missing':'none';
  const live=LIVE.h?(LIVE.perm?'ok':'perm'):LIVE.fh?'ok':dirOk?'missing':'none';
  // The backup folder of the automatic backup (cockpit 0.51.0) waiting for permission also asks for "allow all".
  const bk=!!(window.CKBackup&&CKBackup.needsPerm());
  return {s,dir,k,live,n:[dir,k,live].filter(x=>x==='ok').length,perm:[dir,k,live].includes('perm')||bk};}
// Why the recorder gets no data (zustand.json "grund", recorder 3.0.0+): passphrase missing or refused, or the game
// runs without telemetry turned on (Star Citizen 5.0). Without a reason: game closed or stream lost.
const liveWhy=()=>{const g=LIVE.d&&LIVE.d.grund;
  return g==='passphrase'?T('Passphrase fehlt oder falsch – im Fenster des Rekorders einfügen','passphrase missing or wrong – paste it into the recorder window')
    :g==='spiel_ohne_passphrase'?T('Telemetrie im Spiel aus – Options → Comms, FOIP, VR & Head Tracking → Game Telemetry: Yes','telemetry off in the game – Options → Comms, FOIP, VR & Head Tracking → Game Telemetry: Yes')
    :'';};
const liveTxt=()=>!LIVE.d?T('noch keine Daten','no data yet')
  :LIVE.d.verbunden===false?(liveWhy()?`⚠ ${liveWhy()} · ${tSec(LIVE.d.t)}`:T(`Spiel getrennt · Stand ${tSec(LIVE.d.t)}`,`game disconnected · as of ${tSec(LIVE.d.t)}`))
  :liveFresh()?`<span class="ck-livedot" aria-hidden="true"></span>live · ${tSec(LIVE.d.t)}`
  :T(`Stand ${tSec(LIVE.d.t)} – läuft der Rekorder?`,`as of ${tSec(LIVE.d.t)} – is the recorder running?`);
// ---------- new version of the recorder ----------
// UE.rek: newest version at the time of the build. The recorder writes its own into zustand.json since 2.0.0;
// without it (or without zustand.json next to the balance file, before 1.46.0) it is an older one. Only players
// whose recorder wrote within the last 30 days are told. "Later" hides the note until the next version, except
// when the installed one is older than UE.rek.ab (it no longer works properly).
const RLATER='sc_rekorder_spaeter', RDAYS=30*864e5;
const vcmp=(a,b)=>{const x=String(a).split('.'), y=String(b).split('.'); for(let i=0;i<3;i++){const d=(+x[i]||0)-(+y[i]||0); if(d) return d;} return 0;};
// {have: installed version or '' when older than 2.0.0, must} if there is a newer one, else null.
function recOld(){const R=UE.rek; if(!R) return null;
  let have='', t=LIVE.kt; if(LIVE.d){have=LIVE.d.rekorder||''; t=Date.parse(LIVE.d.t);} else if(LIVE.h||LIVE.fh) return null;
  if(!(Date.now()-t<RDAYS)||vcmp(have||0,R.v)>=0) return null;
  return {have,must:vcmp(have||0,R.ab)<0};}
let RHOW=false;
function recNote(){const o=recOld(), R=UE.rek; if(!o) return '';
  if(!o.must){try{if(localStorage.getItem(RLATER)===R.v) return '';}catch(e){}}
  const bat=T('Aktualisieren.bat','Update.bat');
  return `<section class="ck-recnew${o.must?' must':''}" aria-labelledby="ck-recnewh">
    <h2 id="ck-recnewh">⬆ ${o.must?T(`Dein Kontostand-Rekorder braucht ein Update auf ${esc(R.v)}`,`Your balance recorder needs an update to ${esc(R.v)}`):T(`Neue Fassung deines Kontostand-Rekorders: ${esc(R.v)}`,`New version of your balance recorder: ${esc(R.v)}`)}</h2>
    <p>${esc(T(R.de,R.en))} <small>${o.have?T(`Du hast ${esc(o.have)}.`,`You have ${esc(o.have)}.`):T('Du hast eine ältere Fassung.','You have an older version.')}</small></p>
    <div class="ck-recacts"><a class="btn pri ck-livebtn" href="${recZip()}" download data-src="recget">⬇ ${T('Herunterladen (ZIP)','Download (ZIP)')}</a>
      <button type="button" class="btn ck-livebtn" data-src="rechow" aria-expanded="${RHOW}" aria-controls="ck-rechow">${T('So geht’s','How it works')} <span aria-hidden="true">${RHOW?'▴':'▾'}</span></button>
      ${o.must?'':`<button type="button" class="ck-quiet" data-src="reclater">${T('Später','Later')}</button>`}</div>
    <ol id="ck-rechow"${RHOW?'':' hidden'}>
      <li>${T('Entpack das ZIP, egal wohin.','Unzip the file, anywhere you like.')}</li>
      <li>${T(`Doppelklick darin auf <code>${bat}</code>. Es findet deinen bisherigen Rekorder und fragt, bevor es ihn schließt.`,`Double-click <code>${bat}</code> in it. It finds your installed recorder and asks before closing it.`)}</li>
      <li>${T('Fertig. Kontostand, Einstellungen und Autostart bleiben. Den entpackten Ordner kannst du löschen. Dieser Hinweis verschwindet, sobald der neue Rekorder läuft.','Done. Balance history, settings and autostart stay. You can delete the unzipped folder. This note disappears once the new recorder runs.')}</li></ol></section>`;}
// Strip: one line with the state; the details fold out (by themselves while something needs doing).
function liveCtl(){
  if(!LOK) return `<small class="ck-livest">${T('Spieldaten verbinden geht nur in Chrome oder Edge.','Connecting game data only works in Chrome or Edge.')}</small>`;
  const st=srcState(), open=SRCOPEN==null?(st.dir!=='ok'||st.perm):SRCOPEN;
  const live=(LIVE.h&&LIVE.perm)||LIVE.fh?`<small class="ck-livest">📡 ${liveTxt()}</small>`:'';
  const I=C.install||{}, app=I.standalone&&I.standalone()?`<small class="ck-livest">✓ ${T('als App','as an app')}</small>`
    :location.protocol!=='file:'?`<button type="button" class="ck-quiet" data-src="app">📲 ${T('Als App installieren …','Install as an app …')}</button>`:'';
  const rec=st.k==='ok'||st.live==='ok'?'':`<button type="button" class="ck-quiet ck-recq" data-src="rec">⬇ ${T('Rekorder einrichten …','Set up the recorder …')}</button>`;
  return `<button type="button" class="ck-srcsum${st.perm||st.dir==='none'?' todo':''}" data-src="toggle" aria-expanded="${open}" aria-controls="ck-srcbody">📡 ${T('Datenquellen','Data sources')} · ${T(`${st.n} von 3 verbunden`,`${st.n} of 3 connected`)} <span aria-hidden="true">${open?'▴':'▾'}</span></button>${live}${rec}${app}`;}
// Step 1 of the panel: the balance recorder (download, set-up steps, links). Shrinks to one line once it delivers data.
const recZip=()=>'https://jaegerfeld.github.io/StarCitizen-Handels-Planer/'+T('SC_Kontostand_Rekorder','SC_Balance_Recorder')+'.zip';
function recBox(ok){
  const guide=`<a href="https://jaegerfeld.github.io/sc-guides/SC_Telemetrie_Fracht_Logbuch_Guide.html${C.lang()==='en'?'?lang=en':''}#s03" target="_blank" rel="noopener">${T('Kurzanleitung','Quick guide')}</a> · <a href="https://github.com/Jaegerfeld/StarCitizen-Handels-Planer/blob/main/${T('TELEMETRIE.md','TELEMETRY.md')}" target="_blank" rel="noopener">${T('ausführliche Anleitung','full guide')}</a>`;
  if(ok){const o=recOld(), v=LIVE.d&&LIVE.d.rekorder;
    return `<p id="ck-rec">✓ ${T('Der Rekorder liefert Daten.','The recorder delivers data.')} <small class="ck-livest">${v?T(`Fassung ${esc(v)}`,`Version ${esc(v)}`)+(o?'':' · '+T('aktuell','up to date'))+' · ':''}${o?T(`neue Fassung ${esc(UE.rek.v)}:`,`new version ${esc(UE.rek.v)}:`)+' ':''}<a href="${recZip()}" download>⬇ ZIP</a> · ${guide}</small></p>`;}
  const steps=[T('<b>Herunterladen</b> und den Ordner <code>SC-Kontostand-Rekorder</code> an einen festen Platz entpacken, zum Beispiel unter Dokumente.','<b>Download</b> and unzip the folder <code>SC-Balance-Recorder</code> to a fixed place, for example under Documents.'),
    T('<b>Einmal einrichten:</b> <code>Telemetrie_einrichten.bat</code> doppelklicken. Dafür braucht der Rekorder <b>Python 3.10 oder neuer</b>. Fehlt es, sagt das Fenster Bescheid: Python von <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a> installieren, dabei „Add python.exe to PATH“ anhaken, dann die Datei noch einmal starten.','<b>Set up once:</b> double-click <code>Set_up_telemetry.bat</code>. For this the recorder needs <b>Python 3.10 or newer</b>. If it is missing, the window tells you: install Python from <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a>, tick “Add python.exe to PATH”, then start the file again.'),
    T('<b>RSI Launcher neu starten</b> über das Symbol im Infobereich der Taskleiste (Rechtsklick → Quit), dann neu öffnen. Nur das Spiel neu zu starten reicht nicht.','<b>Restart the RSI Launcher</b> from its icon in the taskbar notification area (right-click → Quit), then open it again. Restarting only the game is not enough.'),
    T('<b>Im Spiel einschalten</b> (ab Star Citizen 5.0): Options → Comms, FOIP, VR &amp; Head Tracking → <b>Game Telemetry</b> auf Yes, dann die <b>Game Telemetry Passphrase</b> kopieren. Der Rekorder fragt beim ersten Start danach.','<b>Turn it on in the game</b> (from Star Citizen 5.0): Options → Comms, FOIP, VR &amp; Head Tracking → set <b>Game Telemetry</b> to Yes, then copy the <b>Game Telemetry Passphrase</b>. The recorder asks for it at its first start.'),
    T('<b>Aufzeichnen:</b> <code>Kontostand_aufzeichnen.bat</code> starten. Beim ersten Start mit <kbd>j</kbd> den Autostart einschalten, dann läuft er künftig mit Windows. Er schreibt nach <code>StarCitizen\\SC-Cockpit</code>, das deckt Schritt ② ab.','<b>Record:</b> start <code>Record_balance.bat</code>. At the first start answer <kbd>y</kbd> to turn on the autostart; from then on it runs with Windows. It writes to <code>StarCitizen\\SC-Cockpit</code>, which step ② covers.')];
  return `<div id="ck-rec"><p>${T('Er liest Kontostand, Schiff und Vitalwerte aus dem Spiel und legt sie neben den LIVE-Ordner. Ohne ihn zeigt die Übersicht nur, was in den Logs steht. Nur der Rekorder braucht Python, das Cockpit selbst nicht.','It reads balance, ship and vitals from the game and puts them next to the LIVE folder. Without it the overview only shows what is in the logs. Only the recorder needs Python, the cockpit itself does not.')}</p>
    <p><a class="btn pri ck-livebtn" href="${recZip()}" download>⬇ ${T('Rekorder herunterladen (ZIP, Windows)','Download the recorder (ZIP, Windows)')}</a></p>
    <ol>${steps.map(s=>`<li>${s}</li>`).join('')}</ol>
    <p class="ck-pmore">${guide} · ${T('Liegt Star Citizen unter C:\\Programme, schreibt er nach %LOCALAPPDATA%\\SC-Cockpit. Dann Kontostand und Live-Zustand unten einzeln wählen.','If Star Citizen is under C:\\Program Files, it writes to %LOCALAPPDATA%\\SC-Cockpit; then pick balance and live state below on their own.')}</p></div>`;}
// Install as an app: why, and how. One button where the browser offers its prompt to the page (Chrome/Edge with
// the service worker online), else the steps for this browser. Installed apps keep their file permissions.
function appBox(){const I=C.install||{}, edge=/Edg\//.test(navigator.userAgent);
  const h=`<h3 class="ck-apph" tabindex="-1">③ 📲 ${T('Als App installieren (optional)','Install as an app (optional)')}</h3>`;
  if(I.standalone&&I.standalone()) return `<div class="ck-app" id="ck-app">${h}<p>✓ ${T('Das Cockpit läuft als App. Installierte Apps behalten laut Chrome die Erlaubnis für den Ordner, das Cockpit liest also nach jedem Start von selbst.','The cockpit runs as an app. According to Chrome, installed apps keep the permission for the folder, so the cockpit reads by itself after every start.')}</p></div>`;
  if(location.protocol==='file:') return `<div class="ck-app" id="ck-app">${h}<p>${T('Die Offline-Kopie lässt sich nicht installieren. Dafür die Online-Fassung öffnen:','The offline copy cannot be installed. Open the online version for that:')} <a href="https://jaegerfeld.github.io/sc-cockpit/" target="_blank" rel="noopener">jaegerfeld.github.io/sc-cockpit</a></p></div>`;
  const why=`<p>${T('<b>Warum?</b> Eine installierte App behält die Erlaubnis für den Star-Citizen-Ordner. Das Cockpit liest dann nach jedem Start sofort, ohne „Alles erlauben“. Es öffnet in einem eigenen Fenster mit eigenem Symbol im Startmenü und in der Taskleiste. Deine Daten bleiben dieselben.','<b>Why?</b> An installed app keeps the permission for the Star Citizen folder. The cockpit then reads at once after every start, without “Allow all”. It opens in a window of its own with its own icon in the Start menu and the taskbar. Your data stay the same.')}</p>`;
  if(I.can&&I.can()) return `<div class="ck-app" id="ck-app">${h}${why}<p><button type="button" class="btn pri ck-livebtn" data-src="install">📲 ${T('Jetzt installieren','Install now')}</button> <small class="ck-livest">${T('Der Browser fragt einmal nach: „Installieren“ bestätigen.','The browser asks once: confirm “Install”.')}</small></p></div>`;
  const steps=edge?[T('Oben rechts auf <b>…</b> (Einstellungen und mehr) klicken, dann <b>Apps</b> → <b>Diese Website als App installieren</b>.','Click <b>…</b> (Settings and more) at the top right, then <b>Apps</b> → <b>Install this site as an app</b>.')]
    :[T('Rechts in der Adressleiste auf das Symbol <b>Installieren</b> klicken (Bildschirm mit Pfeil nach unten). Fehlt es: oben rechts Menü <b>⋮</b> → <b>Streamen, speichern und teilen</b> → <b>Seite als App installieren …</b>','Click the <b>Install</b> icon at the right end of the address bar (a screen with an arrow pointing down). If it is missing: menu <b>⋮</b> at the top right → <b>Cast, save, and share</b> → <b>Install page as app …</b>')];
  steps.push(T('In der Abfrage <b>Installieren</b> bestätigen. Das Cockpit öffnet sich im eigenen Fenster.','Confirm <b>Install</b> in the prompt. The cockpit opens in a window of its own.'),
    T('Dort einmal <b>📡 Datenquellen</b> → <b>🔓 Alles erlauben</b>. Danach startet es ohne Rückfrage.','There, once <b>📡 Data sources</b> → <b>🔓 Allow all</b>. After that it starts without asking.'));
  return `<div class="ck-app" id="ck-app">${h}${why}<ol>${steps.map(s=>`<li>${s}</li>`).join('')}</ol>
    <p class="ck-pmore">${T(`Je nach ${edge?'Edge':'Chrome'}-Version heißen die Menüpunkte etwas anders. Entfernen: <code>${edge?'edge':'chrome'}://apps</code> öffnen, Rechtsklick auf SC Cockpit.`,`Depending on the ${edge?'Edge':'Chrome'} version the menu items are named slightly differently. To remove it: open <code>${edge?'edge':'chrome'}://apps</code>, right-click SC Cockpit.`)}</p></div>`;}
function srcBody(){if(!LOK) return '';
  const st=srcState(), open=SRCOPEN==null?(st.dir!=='ok'||st.perm):SRCOPEN; if(!open) return '';
  const say=`<p class="ck-livest" id="ck-live-say" role="status">${LIVE.err?'⚠ '+esc(LIVE.err):''}</p>`;
  const mark={ok:'✓',perm:'🔓',none:'–',missing:'⚠'};
  const row=(state,name,what,acts)=>`<li class="ck-srcrow ${state}"><div><b>${mark[state]} ${name}</b><small>${what}</small></div><div class="ck-srcacts">${acts}</div></li>`;
  const s=st.s||{};
  // The language file lies in the same folder; it only exists with a translation installed (translated mission
  // texts in Pilot → Reputation; the English originals are built in). Chrome does not hand out .ini files from a connected folder: then the player picks it once
  // there, and the tab keeps its texts (state in scha_rep_texts_meta). Older trade planner sources: say nothing.
  let tm=null; try{tm=JSON.parse(localStorage.getItem('scha_rep_texts_meta')||'null');}catch(e){}
  const lang=s.lang===undefined?'':' · '+(s.lang?T(`Sprachdatei ${esc(s.lang)}`,`language file ${esc(s.lang)}`)
    :tm&&tm.n?T(`Missionstexte gespeichert (${nf(tm.n)}, Stand ${when(new Date(tm.t).toISOString())})`,`mission texts saved (${nf(tm.n)}, as of ${when(new Date(tm.t).toISOString())})`)
    :s.iniBlocked?T('Sprachdatei: Chrome gibt .ini-Dateien nicht heraus – unter Pilot → Ruf einmal „Sprachdatei wählen …“','language file: Chrome does not hand out .ini files – under Pilot → Reputation “Pick language file …” once')
    :T('keine Sprachdatei (Missionstexte im englischen Original)','no language file needed (mission texts are built in)'));
  const dirWhat={ok:T(`„${esc(s.dir&&s.dir.name||'')}“ · zuletzt gelesen ${s.read?tSec(s.read):'–'}${lang}`,`“${esc(s.dir&&s.dir.name||'')}” · last read ${s.read?tSec(s.read):'–'}${lang}`),
    perm:T(`„${esc(s.dir&&s.dir.name||'')}“ ist gemerkt, der Browser braucht deine Erlaubnis.`,`“${esc(s.dir&&s.dir.name||'')}” is remembered; the browser needs your permission.`),
    none:T('Wähl den Ordner <code>StarCitizen</code> (darin LIVE und SC-Cockpit). Dann findet das Cockpit Logs, Kontostand und Live-Zustand von selbst.','Pick the <code>StarCitizen</code> folder (it holds LIVE and SC-Cockpit). The cockpit then finds logs, balance and live state by itself.')}[st.dir];
  const kWhat={ok:s.k&&s.k.own?T(`eigene Datei „${esc(s.k.name)}“`,`own file “${esc(s.k.name)}”`):T(`aus dem Ordner: ${esc(s.k&&s.k.name||'')}`,`from the folder: ${esc(s.k&&s.k.name||'')}`),
    perm:T(`„${esc(s.k&&s.k.name||'')}“ ist gemerkt, der Browser braucht deine Erlaubnis.`,`“${esc(s.k&&s.k.name||'')}” is remembered; the browser needs your permission.`),
    missing:T('Im Ordner liegt kein <code>SC-Cockpit\\kontostand.jsonl</code>. Läuft der Rekorder? Schreibt er woanders hin, wähl die Datei einzeln.','No <code>SC-Cockpit\\kontostand.jsonl</code> in the folder. Is the recorder running? If it writes elsewhere, pick the file on its own.'),
    none:T('Kommt mit dem Ordner, oder einzeln wählen.','Comes with the folder, or pick it on its own.')}[st.k];
  const lWhat={ok:(LIVE.h?T(`eigene Datei „${esc(LIVE.h.name)}“`,`own file “${esc(LIVE.h.name)}”`):T('aus dem Ordner: SC-Cockpit\\zustand.json','from the folder: SC-Cockpit\\zustand.json'))+' · '+liveTxt(),
    perm:T(`„${esc(LIVE.h&&LIVE.h.name||'')}“ ist gemerkt, der Browser braucht deine Erlaubnis.`,`“${esc(LIVE.h&&LIVE.h.name||'')}” is remembered; the browser needs your permission.`),
    missing:T('Im Ordner liegt kein <code>SC-Cockpit\\zustand.json</code>. Der Rekorder schreibt sie ab Handels-Planer 1.46.0, solange das Spiel läuft.','No <code>SC-Cockpit\\zustand.json</code> in the folder. The recorder writes it from trade planner 1.46.0 on, while the game runs.'),
    none:T('Kommt mit dem Ordner, oder einzeln wählen.','Comes with the folder, or pick it on its own.')}[st.live];
  const q=(k,t)=>`<button type="button" class="ck-quiet" data-src="${k}">${t}</button>`;
  return `<div class="ck-srcbody" id="ck-srcbody">
    <h3 class="ck-apph" tabindex="-1" id="ck-rech">① ${T('Kontostand-Rekorder (Windows)','Balance recorder (Windows)')}</h3>
    ${recBox(st.k==='ok'||st.live==='ok')}
    <h3 class="ck-apph">② ${T('Star-Citizen-Ordner verbinden','Connect the Star Citizen folder')}</h3>
    ${st.perm?`<p><button type="button" class="btn pri ck-livebtn" data-src="allow">🔓 ${T('Alles erlauben','Allow all')}</button> <small class="ck-livest">${T('Wähl in der Abfrage „Bei jedem Besuch zulassen“, dann bleibt es nach dem nächsten Browserstart.','Choose “Allow on every visit” in the prompt; then it stays after the next browser start.')}</small></p>`:''}
    <ul class="ck-srclist">
      ${row(st.dir,T('Star-Citizen-Ordner (Logs)','Star Citizen folder (logs)'),dirWhat,st.dir==='none'?`<button type="button" class="btn ck-livebtn${st.perm?'':' pri'}" data-src="dir">📁 ${T('Ordner wählen …','Choose folder …')}</button>`:q('dir',T('Anderer Ordner …','Other folder …')))}
      ${row(st.k,T('Kontostand','Balance'),kWhat,(s.k&&s.k.own?q('kfolder',T('Aus dem Ordner nehmen','Use the folder')):'')+q('kown',T(s.k&&s.k.own?'Andere Datei …':'Datei einzeln wählen …',s.k&&s.k.own?'Other file …':'Pick file on its own …')))}
      ${row(st.live,T('Live-Zustand','Live state'),lWhat,(LIVE.h?q('lfolder',T('Aus dem Ordner nehmen','Use the folder')):'')+q('lown',T(LIVE.h?'Andere Datei …':'Datei einzeln wählen …',LIVE.h?'Other file …':'Pick file on its own …')))}
    </ul>${say}
    <p class="ck-pmore">${T('Logs alle 30 s, Kontostand alle 15 s, Live-Zustand alle 2,5 s, jeweils nur bei geänderter Datei. Ohne Rückfrage nach jedem Browserstart: in der Abfrage „Bei jedem Besuch zulassen“ wählen oder das Cockpit als App installieren (siehe unten).','Logs every 30 s, balance every 15 s, live state every 2.5 s, each only when the file changed. No question after every browser start: choose “Allow on every visit” in the prompt or install the cockpit as an app (see below).')}</p>
    ${appBox()}</div>`;}
// Actions of the panel; each starts from a click (pickers and permission prompts need one).
async function srcAct(k){const say=t=>{const s=document.getElementById('ck-live-say'); if(s) s.textContent=t;};
  // Note on a new recorder: the download also opens the steps; "Later" hides it until the next version.
  if(k==='recget'){RHOW=true; setTimeout(liveDraw,0); return;}
  if(k==='rechow'){RHOW=!RHOW; liveDraw(); return;}
  if(k==='reclater'){try{localStorage.setItem(RLATER,UE.rek.v);}catch(e){} RHOW=false; liveDraw(); document.querySelector('#ck-main h1')?.focus?.({preventScroll:true});
    C.toast(T('Ausgeblendet bis zur nächsten Fassung. Den Download findest du weiter unter „📡 Datenquellen“.','Hidden until the next version. The download stays under “📡 Data sources”.')); return;}
  if(k==='toggle'){const st=srcState(); SRCOPEN=!(SRCOPEN==null?(st.dir!=='ok'||st.perm):SRCOPEN); liveDraw(); return;}
  // "Set up the recorder …" in the strip: open the panel at step 1.
  if(k==='rec'){SRCOPEN=true; liveDraw(); const h=document.getElementById('ck-rech'); if(h){h.scrollIntoView({block:'start',behavior:'smooth'}); h.focus({preventScroll:true});} return;}
  // "Install as an app …" in the strip: open the panel at its install part.
  if(k==='app'){SRCOPEN=true; liveDraw(); const a=document.getElementById('ck-app'); if(a){a.scrollIntoView({block:'nearest',behavior:'smooth'}); (a.querySelector('button')||a.querySelector('h3'))?.focus?.();} return;}
  if(k==='install'){const r=C.install?await C.install.prompt():'na';
    if(r==='dismissed') say(T('Nicht installiert. „📲 Jetzt installieren“ fragt noch einmal, oder der Weg über das Browser-Menü.','Not installed. “📲 Install now” asks again, or use the browser menu.'));
    liveDraw(); return;}
  try{
    if(k==='dir'){const d=await window.showDirectoryPicker({id:'sc-logs',mode:'read'}); say(T('Lese den Ordner …','Reading the folder …')); const z=await szGet(); if(z) await z.useDir(d);}
    else if(k==='allow'){say(T('🔓 Frage den Browser um Erlaubnis … Die Abfrage erscheint oben im Browserfenster.','🔓 Asking the browser for access … The prompt appears at the top of the browser window.'));
      const z=await szGet(); let ok=true; if(z) ok=await z.allow();
      if(LIVE.h&&!LIVE.perm){try{LIVE.perm=(await LIVE.h.requestPermission({mode:'read'}))==='granted';}catch(e){} ok=ok&&LIVE.perm;}
      // The backup folder (cockpit 0.51.0) belongs to "allow all" as well.
      if(window.CKBackup){try{ok=(await CKBackup.allow())&&ok;}catch(e){}}
      if(!ok) say(T('⚠ Nicht alles erlaubt (abgelehnt oder Abfrage geschlossen). „🔓 Alles erlauben“ fragt noch einmal.','⚠ Not everything allowed (refused or prompt closed). “🔓 Allow all” asks again.'));}
    else if(k==='kown'){const z=await szGet(); if(z) await z.kOwn();}
    else if(k==='kfolder'){const z=await szGet(); if(z) await z.kFolder();}
    else if(k==='lown') return livePick(true);
    else if(k==='lfolder'){LIVE.h=null; LIVE.perm=false; LIVE.d=null; await liveSet(null);}
  }catch(e){if(e&&e.name!=='AbortError') say(T('⚠ Das hat nicht geklappt. Liegt der Ordner unter C:\\Programme, sperrt Chrome ihn; dann die Dateien einzeln wählen.','⚠ That did not work. If the folder is under C:\\Program Files, Chrome blocks it; then pick the files on their own.'));}
  liveRead();}
// Shard of a session; streamer mode hides it, because viewers could join the same server by it.
const shardTxt=s=>s.shard&&document.documentElement.hasAttribute('data-streamer')?'🎥 '+T('verborgen','hidden'):esc(s.sname||s.shard||'–');
function strip(){const b=bord(), k=b&&b.k;
  const cell=(v,l)=>`<div class="ck-bcell"><b>${v}</b><small>${l}</small></div>`;
  const bal=`<div id="ck-live-bal">${balCell()}</div>`, ctl=`<div class="ck-livectl" id="ck-live-ctl">${liveCtl()}</div>`, body=`<div id="ck-src">${srcBody()}</div>`;
  if(!k) return `<div class="ck-bstrip">${bal}<p class="ck-pempty">${T('Gewinn heute und je Sitzung zeigt die Kontostand-Aufzeichnung: den Kontostand-Rekorder einrichten und unter „📡 Datenquellen“ verbinden.','Profit today and per session comes from the balance recording: set up the balance recorder and connect it under “📡 Data sources”.')}</p>${ctl}${body}</div>`;
  return `<div class="ck-bstrip">${bal}
    ${cell(sgn(k.today),T('heute','today'))}${k.sess?cell(sgn(k.sess.d),T('diese Sitzung','this session')):''}
    ${b.s.shard?cell(shardTxt(b.s),'Shard'+(b.s.reg?' · '+esc(T(b.s.reg[0],b.s.reg[1])):'')):''}${ctl}${body}</div>`;}

// Live rows of the ship panel: fuel, weapons, decoys. Older than STALE: grey with the time.
const prettyItem=s=>String(s||'').replace(/_[A-Z]$/,'').replace(/_/g,' ').replace(/([a-z])([A-Z])/g,'$1 $2').trim();
function liveShip(){if(!LIVE.d) return '';
  const fresh=liveFresh(), fu=frac(lg(LM.fuel)), w=lgList(LM.weap), dc=lgList(LM.decoy), rows=[];
  if(fu!=null){const low=fu<0.15; rows.push(`<li><b>${T('Wasserstoff','Hydrogen')}</b><span class="${low?'ck-neg':''}">${pct(fu)}${low?' · '+T('niedrig','low'):''}</span></li><li class="ck-lbar"><div class="ck-bar${low?' low':''}"><i style="width:${Math.max(0,Math.min(100,fu*100)).toFixed(0)}%"></i></div></li>`);}
  if(w.length){const by={}; for(const x of w){const n=prettyItem(x&&x['1']); if(n) by[n]=(by[n]||0)+1;}
    rows.push(`<li><b>${T('Waffen','Weapons')}</b><span>${Object.entries(by).map(([n,c])=>`${c} × ${esc(n)}`).join('<br>')||nf(w.length)}</span></li>`);}
  if(dc.length){const n=dc.map(x=>val(x&&x['2'])).filter(x=>x!=null);
    if(n.length) rows.push(`<li><b>${T('Täuschkörper','Decoys')}</b><span title="${esc(dc.map(x=>`${T('Typ','type')} ${val(x&&x['1'])}: ${val(x&&x['2'])}`).join(', '))}">${n.map(x=>nf(x)).join(' · ')}</span></li>`);}
  if(!rows.length) return '';
  return `<div class="ck-live${fresh?'':' stale'}"><p class="ck-livehd">📡 ${fresh?T('Live aus der Telemetrie','Live from the telemetry'):T(`Telemetrie, Stand ${tSec(LIVE.d.t)}`,`Telemetry, as of ${tSec(LIVE.d.t)}`)}</p><ul class="ck-plist">${rows.join('')}</ul></div>`;}
// Vitals and surroundings (D3: own panel on the right).
function liveVital(){
  if(!LIVE.d) return `<p class="ck-pempty">${T('Gesundheit, Sauerstoff, Hunger, Durst, Körpertemperatur und Puls kommen live vom Kontostand-Rekorder (ab Version 1.46.0). Oben „Live-Daten verbinden …“ wählen und die Datei zustand.json neben kontostand.jsonl nehmen.','Health, oxygen, hunger, thirst, body temperature and pulse come live from the balance recorder (version 1.46.0 or later). Choose “Connect live data …” at the top and take the file zustand.json next to kontostand.jsonl.')}</p>`;
  if(LIVE.d.verbunden===false&&liveWhy()) return `<p class="ck-pempty">⚠ ${liveWhy()}. ${T('Die Vitalwerte kommen, sobald der Rekorder verbunden ist.','The vitals come once the recorder is connected.')}</p>`;
  if(LIVE.d.verbunden===false) return `<p class="ck-pempty">${T(`Spiel getrennt (Stand ${tSec(LIVE.d.t)}). Die Vitalwerte kommen wieder, sobald das Spiel läuft.`,`Game disconnected (as of ${tSec(LIVE.d.t)}). The vitals return once the game runs.`)}</p>`;
  const fresh=liveFresh(), h=frac(lg(LM.health)), o=frac(lg(LM.o2)), hu=frac(lg(LM.hunger)), th=frac(lg(LM.thirst)), bt=val(lg(LM.body)), pu=val(lg(LM.pulse));
  const g=val(lg(LM.grav)), out=val(lg(LM.out)), air=val(lg(LM.air)), pose=val(lg(LM.pose));
  const row=(l,v,bad)=>v==null?'':`<li><b>${l}</b><span class="${bad?'ck-neg':''}">${v}${bad?' · '+T('kritisch','critical'):''}</span></li>`;
  const vit=[row(T('Gesundheit','Health'),h==null?null:pct(h),h!=null&&h<0.5),row(T('Sauerstoff','Oxygen'),o==null?null:pct(o),o!=null&&o<0.5),
    row(T('Hunger (satt)','Hunger (fed)'),hu==null?null:pct(hu),hu!=null&&hu<0.2),row(T('Durst (getrunken)','Thirst (drunk)'),th==null?null:pct(th),th!=null&&th<0.2),
    row(T('Körpertemperatur','Body temperature'),bt==null?null:`${bt.toLocaleString(C.lang()==='en'?'en-GB':'de-DE',{maximumFractionDigits:1})} °C`,false),
    row(T('Puls','Pulse'),pu==null?null:`${Math.round(pu)} bpm`,false)].join('');
  const env=[row(T('Haltung','Posture'),pose==null?null:pose===1?T('zu Fuß','on foot'):pose===3?T('im Sitz','seated'):String(pose),false),
    row(T('Schwerkraft','Gravity'),g==null?null:`${g.toLocaleString(C.lang()==='en'?'en-GB':'de-DE',{maximumFractionDigits:2})} g`,false),
    row(T('Außentemperatur','Outside temperature'),out==null?null:`${Math.round(out)} °C`,false),
    row(T('Luft','Air'),air==null?null:air===1?T('atembar','breathable'):T('nicht atembar','not breathable'),air===0)].join('');
  if(!vit&&!env) return `<p class="ck-pempty">${T('Die Datei enthält noch keine Vitalwerte (Menü oder Ladebildschirm?).','The file holds no vitals yet (menu or loading screen?).')}</p>`;
  return `<div class="ck-live${fresh?'':' stale'}">${fresh?'':`<p class="ck-livehd">${T(`Stand ${tSec(LIVE.d.t)}`,`as of ${tSec(LIVE.d.t)}`)}</p>`}
    ${vit?`<ul class="ck-plist">${vit}</ul>`:''}${env?`<p class="ck-livehd">${T('Umgebung','Surroundings')}</p><ul class="ck-plist">${env}</ul>`:''}</div>
    <p class="ck-pmore">${T('Bedeutung der Felder aus eigenem Probelauf (29.11.2026) erschlossen, nicht belegt.','Field meanings worked out in our own probe (29 Nov 2026), not confirmed.')}</p>`;}
function liveDraw(){const set=(id,h)=>{const e=document.getElementById(id); if(e&&e.innerHTML!==h) e.innerHTML=h;};
  // The sources panel only when its content changes, so focus on its buttons survives the updates.
  {const s=document.getElementById('ck-src'), h=srcBody(); if(s&&s.dataset.k!==h){const f=s.contains(document.activeElement)?document.activeElement.dataset.src:null; s.innerHTML=h; s.dataset.k=h; if(f) s.querySelector(`[data-src="${f}"]`)?.focus();}}
  // The note on a new recorder, with the same care for the focus.
  {const s=document.getElementById('ck-recnew'), h=recNote(); if(s&&s.dataset.k!==h){const f=s.contains(document.activeElement)?document.activeElement.dataset.src:null; s.innerHTML=h; s.dataset.k=h; if(f) s.querySelector(`[data-src="${f}"]`)?.focus();}}
  set('ck-live-bal',balCell()); set('ck-live-ship',liveShip()); set('ck-live-vital',liveVital()); set('ck-mess-st',messSt());
  // The control only when its state changes, so keyboard focus on its buttons survives the updates.
  const c=document.getElementById('ck-live-ctl'), h=liveCtl(); if(c&&c.dataset.k!==h){const f=c.contains(document.activeElement)?document.activeElement.dataset.live:null; c.innerHTML=h; c.dataset.k=h; if(f) c.querySelector(`[data-live="${f}"]`)?.focus();}}

// Trips of the session from its trades: per commodity, buys then sells; a buy after sells starts the next trip.
function trips(tr){const open={}, done=[];
  for(const x of tr){const key=x.n||'?', o=open[key];
    if(x.buy){if(o&&o.ss){done.push(o); delete open[key];}
      const t=open[key]||(open[key]={n:x.n,bv:0,bs:0,sv:0,ss:0,from:new Set(),to:new Set(),t:x.t,pre:false});
      t.bv+=x.v; t.bs+=x.scu; if(x.w) t.from.add(x.w); t.t=x.t;}
    else{const t=o||(open[key]={n:x.n,bv:0,bs:0,sv:0,ss:0,from:new Set(),to:new Set(),t:x.t,pre:true});
      t.sv+=x.v; t.ss+=x.scu; if(x.w) t.to.add(x.w); t.t=x.t;
      if(t.bs&&t.ss>=t.bs){done.push(t); delete open[key];}}}
  return done.concat(Object.values(open)).sort((a,b)=>String(b.t).localeCompare(String(a.t)));}
// Profit of a trip: sold value minus the bought value of the sold part; null while nothing (or nothing bought) is sold.
const tripGain=t=>t.ss&&t.bs?Math.round(t.sv-t.bv*Math.min(1,t.ss/t.bs)):null;

/* Measurement: the same one as under Pilot → Sessions (scha_messung_v1, start and end time). The overview
   also keeps the balance at start and end (ab, bb), so it shows the delta live; the sessions box measures
   exactly from the balance file and reads the state anew on the event "sc-messung". */
const MESSK='scha_messung_v1';
const messGet=()=>{try{return JSON.parse(localStorage.getItem(MESSK)||'null');}catch(e){return null;}};
const nowBal=()=>{const lb=liveFresh()?val(lg(LM.bal)):null; if(lb!=null) return lb; const b=bord(); return b&&b.k?b.k.bal:null;};
const tDay=s=>new Date(s).toDateString()===new Date().toDateString()?tOnly(s):when(s);
function messSt(){const m=messGet(); if(!m) return '';
  const run=!m.b, end=run?nowBal():m.bb, d=m.ab!=null&&end!=null?end-m.ab:null;
  const span=run?T(`läuft seit ${tDay(m.a)}`,`running since ${tDay(m.a)}`):T(`Messung ${tDay(m.a)}–${tOnly(m.b)}`,`Measurement ${tDay(m.a)}–${tOnly(m.b)}`);
  // A finished measurement can be discarded here as under Pilot (same word, no confirmation there either).
  const del=run?'':` · <button type="button" class="ck-messdel" data-mess="clear">${T('Verwerfen','Discard')}</button>`;
  return `${span}${d!=null?` · ${sgn(d)} aUEC`:''} · <a class="ck-tosess" href="#/pilot">${T('Details unter Pilot','details under Pilot')}</a>${del}`;}
// Long label where the tile is wide; in a narrow tile a short one (CSS container query); the full name stays in the tooltip.
function messBtn(){const m=messGet(), run=!!(m&&!m.b), full=run?T('Messung beenden','Stop measuring'):T('Messung ab jetzt','Measure from now');
  return `<button type="button" class="ck-messbtn" data-mess="${run?'stop':'start'}" title="${full}">${run?'■':'▶'} <span class="ck-msl">${full}</span><span class="ck-mss">${run?T('Ende','Stop'):'Start'}</span></button>`
    +`<small class="ck-messst" id="ck-mess-st" aria-live="polite">${messSt()}</small>`;}
function messAct(k){let m=messGet(); const now=new Date().toISOString();
  if(k==='start') m={a:now,b:null,ab:nowBal()}; else if(k==='stop'&&m){m.b=now; m.bb=nowBal();} else if(k==='clear') m=null;
  try{if(m) localStorage.setItem(MESSK,JSON.stringify(m)); else localStorage.removeItem(MESSK);}catch(e){}
  try{dispatchEvent(new CustomEvent('sc-messung'));}catch(e){}}

const VIEW='sc_bord_ansicht';
const view=()=>{try{return localStorage.getItem(VIEW)==='fahrten'?'fahrten':'buchungen';}catch(e){return 'buchungen';}};
// Balance changes (needs the balance file) or trips (from the log alone), switchable; the choice is remembered.
function konto(){const b=bord(); if(!b) return noSession(); const v=view(), k=b.k;
  const sw=`<div class="ck-bseg" role="group" aria-label="${T('Ansicht','View')}"><button type="button" data-bview="buchungen" aria-pressed="${v==='buchungen'}">${T('Buchungen','Entries')}</button><button type="button" data-bview="fahrten" aria-pressed="${v==='fahrten'}">${T('Fahrten','Trips')}</button></div>`;
  let body='';
  if(v==='buchungen'){
    if(!k) body=`<p class="ck-pempty">${T('Buchungen brauchen die Kontostand-Datei. Fahrten gehen auch ohne: sie kommen aus dem Log.','Entries need the balance file. Trips work without it: they come from the log.')}</p>`;
    else{const rows=(k.rows||[]).slice(-6).reverse(), sm=k.sess&&k.sess.small;
      body=rows.length||sm&&sm.n?`<ul class="ck-plist ck-bmoney">${rows.map(r=>{const l=r.lab;
        const what=l?`${l.buy?'🛒 '+T('Kauf','Buy'):'📦 '+T('Verkauf','Sale')} ${l.scu?nf(l.scu)+' SCU ':''}${esc(comName(l.n)||T('Ware','commodity'))}`:T('ohne Zuordnung','not assigned');
        return `<li><b>${what}</b><small>${tOnly(r.t)}${l&&l.w?' · '+esc(l.w):''}</small><span>${sgn(r.d)}</span></li>`;}).join('')}
        ${sm&&sm.n?`<li><b>${T(`${sm.n} kleine Änderungen unter 1.000`,`${sm.n} small changes below 1,000`)}</b><span>${sgn(sm.sum)}</span></li>`:''}</ul>`
        :`<p class="ck-pempty">${T('In dieser Sitzung hat sich der Kontostand nicht geändert.','The balance did not change in this session.')}</p>`;}}
  else{const t=trips(b.tr||[]).slice(0,6);
    body=t.length?`<ul class="ck-plist ck-bmoney">${t.map(x=>{const g=tripGain(x), route=[[...x.from].join(', ')||(x.pre?T('Einkauf vor dieser Sitzung','bought before this session'):''),[...x.to].join(', ')].filter(Boolean).join(' → ');
      const rest=x.bs>x.ss?(x.ss?T(`noch ${nf(x.bs-x.ss)} SCU`,`${nf(x.bs-x.ss)} SCU left`):T(`${nf(x.bs)} SCU gekauft, noch nicht verkauft`,`${nf(x.bs)} SCU bought, not sold yet`)):'';
      return `<li><b>${esc(comName(x.n)||T('Ware unbekannt','unknown commodity'))} ${nf(Math.max(x.bs,x.ss))} SCU</b><small>${esc(route)}${rest?' · '+rest:''}</small><span>${g!=null?sgn(g):x.pre?sgn(x.sv):'–'}</span></li>`;}).join('')}</ul>`
      :`<p class="ck-pempty">${T('In dieser Sitzung gab es keinen Warenhandel.','No commodity trade in this session.')}</p>`;}
  const sum=v==='buchungen'?(k&&k.sess?`<p class="ck-bsum">${(st=>T(`Gewinn der Spielsitzung${st?` (seit ${st})`:''}`,`Profit of the game session${st?` (since ${st})`:''}`))(b.s&&b.s.start?tDay(b.s.start):'')} <b>${sgn(k.sess.d)} aUEC</b></p>`:'')
    :(()=>{const g=trips(b.tr||[]).map(tripGain).filter(x=>x!=null); return g.length?`<p class="ck-bsum">${T('Gewinn der Fahrten','Profit of the trips')} <b>${sgn(g.reduce((a,c)=>a+c,0))} aUEC</b></p>`:'';})();
  return `<div class="ck-brow">${sw}${k?messBtn():''}</div>`+body+sum+`<p class="ck-pmore">${T(`Sitzung vom ${when(b.s.start)}`,`Session of ${when(b.s.start)}`)}</p>`;}

// Ship in use: the last ship of the newest session, matched to the fleet; with the component planner's top view.
// The top view whose name (without the maker) lies wholly in the ship's name; the longest such name wins
// ("Argo MOLE" for "ARGO_MOLE_Teach", "Anvil F7C Hornet Mk II" for "Hornet F7C Mk2").
// The maker is dropped as one word; only Consolidated Outland has two (UEX: "C.O. Nomad", game: "CNOU_Nomad").
const silOf=name=>{const want=new Set(shipWords(name)); if(!want.size||!UE.sil) return null; let best=null, n=0;
  for(const s of UE.sil){const w=shipWords(s.n.replace(/^Consolidated Outland /,'CO ')).slice(1); if(w.length>n&&w.every(x=>want.has(x))){best=s; n=w.length;}}
  return best;};
function schiff(){const b=bord(), lc=liveFresh()?lg(LM.ship):null; LIVE.shipShown=lc;
  // The ship in use: live from the telemetry while it reports one, else the last ship of the game log.
  const sh=lc?{raw:String(lc),n:String(lc).replace(/_/g,' '),t:LIVE.d.t,live:true}:b&&b.s.ship;
  if(!sh) return {title:T('Schiff','Ship'),body:(b?`<p class="ck-pempty">${T('In der letzten Sitzung saß du in keinem Schiff.','You were not in a ship in the last session.')}</p>`:noSession())+'<div id="ck-live-ship"></div>'};
  const f=fleetShip(sh.raw), model=f?f.model:sh.n, sil=silOf(f?f.model:String(sh.raw).split('_').slice(1).join(' '));
  const led=read('scha_ledger_v1'), kp=read('scsk_kp');
  const rows=[sh.live?`<li><b>${T('gerade genutzt','in use now')}</b><span><span class="ck-livedot" aria-hidden="true"></span>live</span></li>`
    :`<li><b>${T('zuletzt genutzt','last used')}</b><span>${tOnly(sh.t)}${b.s.ended==='open'?'':' · '+T('Sitzung beendet','session ended')}</span></li>`];
  if(f){const at=led&&led.at&&led.at[f.id]&&typeof led.at[f.id].l==='string'?led.at[f.id].l:null;
    const scu=(led&&Array.isArray(led.stock)?led.stock:[]).filter(p=>p&&p.l==='s:'+f.id).reduce((a,p)=>a+(+p.z||0)*(+p.n||0),0);
    const ff=kp&&kp.fit&&kp.fit[f.id]||{}, hv=kp&&kp.have&&kp.have[f.id]||{}, [buy,craft]=missing(ff,hv), mk=SCData.open().filter(m=>m.ship===f.id).length;
    rows.push(`<li><b>${T('In der Flotte','In the fleet')}</b><span>${C.jump('ship',f.id,f.name||f.model)}</span></li>`);
    rows.push(`<li><b>${T('Standort laut Logbuch','Place per the ledger')}</b><span>${at?C.jump('loc',at,at.slice(2).split('|').pop()):'–'}</span></li>`);
    rows.push(`<li><b>${T('Fracht laut Logbuch','Cargo per the ledger')}</b><span>${scu?C.jump('loc','s:'+f.id,nf(scu)+' SCU'):T('leer','empty')}</span></li>`);
    rows.push(`<li><b>${T('Bestückung','Loadout')}</b><span>${Object.keys(ff).length?(buy||craft?[buy?T(`${buy} ${buy===1?'Teil':'Teile'} zu kaufen`,`${buy} ${buy===1?'part':'parts'} to buy`):'',craft?T(`${craft} zu craften`,`${craft} to craft`):''].filter(Boolean).join(' · '):T('alles vorhanden','all in place')):T('Standard','stock')}</span></li>`);
    if(mk) rows.push(`<li><b>${T('Offene Merker','Open reminders')}</b><span>${nf(mk)}</span></li>`);}
  else rows.push(`<li><b>${T('Nicht in deiner Flotte','Not in your fleet')}</b><span><a class="ck-jump" href="#/flotte">${T('Flotte','Fleet')}</a></span></li>`);
  // Own picture of the ship (SCBilder), else the top view; a click on it assigns another one.
  const ref={kind:'Schiff',id:f?f.id:'',model,name:f&&f.name||''}, own=SCBilder.url(ref);
  const art=own?`<img class="ck-bsil ck-bown" src="${own}" alt="${esc(f&&f.name?f.name:model)}">`
    :sil?`<svg class="ck-bsil" viewBox="${esc(sil.vb)}" role="img" aria-label="${esc(T('Draufsicht','Top view')+' '+sil.n)}"><path d="${esc(sil.o)}"/></svg>`
    :`<span class="ck-bsil ck-bnosil" aria-hidden="true">🚀</span>`;
  const pic=`<button type="button" class="scp-btn" ${SCBilder.attr(ref)}>${art}<span class="scp-tag">🖼 ${own?T('Bild ändern','Change picture'):T('Eigenes Bild','Own picture')}</span></button>`;
  return {title:'🚀 '+(f&&f.name?f.name:model),
    body:`${f&&f.name?`<p class="ck-pmore">${esc(f.model)}</p>`:''}<div class="ck-bship${own?' own':''}">${pic}<ul class="ck-plist">${rows.join('')}</ul></div>
      <div id="ck-live-ship">${liveShip()}</div>
      <p class="ck-pmore">${sh.live?T('Schiff, in dem du gerade sitzt (Telemetrie).','The ship you are sitting in (telemetry).'):T('Letztes Schiff im Game.log. Mit Live-Daten zeigt hier das Schiff, in dem du gerade sitzt, mit Treibstoff, Waffen und Täuschkörpern.','Last ship in the game log. With live data this shows the ship you sit in, with fuel, weapons and decoys.')}</p>
      <a class="ck-plink" href="#/flotte">${T('Zur Flotte','To the fleet')} <span aria-hidden="true">→</span></a>`};}

// Session and trip: shard, duration, end, losses, last trip.
function sitzung(){const b=bord(); if(!b) return noSession(); const s=b.s;
  const end={crash:['⚠ '+T('abgestürzt','crashed'),'ck-neg'],ok:['✓ '+T('beendet','closed'),''],open:['… '+T('läuft oder offen','running or open'),'']}[s.ended]||['–',''];
  const t=trips(b.tr||[]).find(x=>tripGain(x)!=null), lost=s.lost||[];
  const tile=(v,l,cls)=>`<div class="ck-btile${cls?' '+cls:''}"><b>${v}</b><small>${l}</small></div>`;
  return `<div class="ck-btiles">
    ${tile(s.loc?(s.loc.id?C.jump('loc',s.loc.id,s.loc.n):esc(s.loc.n)):'–',T('letzter Ort','last place'))}
    ${tile(shardTxt(s),'Shard')}
    ${tile(s.end?dur(s.start,s.end):'–',T('Dauer','Duration'))}
    ${tile(`<span class="${end[1]}">${end[0]}</span>`,T('Ende','End'))}
    ${tile(lost.length?`<span class="ck-neg">💥 ${nf(lost.length)}</span>`:'0',T(lost.length===1?'Schiff verloren':'Schiffe verloren',lost.length===1?'ship lost':'ships lost'),lost.length?'warn':'')}
    ${tile(t?sgn(tripGain(t)):'–',t?T(`letzte Fahrt · ${esc(comName(t.n))}`,`last trip · ${esc(comName(t.n))}`):T('letzte Fahrt','last trip'))}</div>
    ${lost.length?`<ul class="ck-plist">${lost.map(l=>`<li><b>💥 ${esc(l.n)}</b><span>${l.lv>=2?T('zerstört','destroyed'):T('außer Gefecht','disabled')} · ${tOnly(l.t)}</span></li>`).join('')}</ul>`:''}
    <p class="ck-pmore">${T(`Sitzung vom ${when(s.start)}`,`Session of ${when(s.start)}`)}${s.reg?' · '+esc(T(s.reg[0],s.reg[1])):''}</p>${toSessions()}`;}

// Jurisdiction of the last session and reputation.
function recht(){const b=bord(), j=b&&b.s.jur;
  return `<ul class="ck-plist"><li><b>${T('Rechtsgebiet','Jurisdiction')}</b><span>${j?esc(j.n):'–'}</span></li></ul>`+ruf();}
// Reputation as the pilot area last saw it: favourites first, then whoever is closest to the next rank.
function ruf(){const d=read('sc_cockpit_ruf'), rows=d&&Array.isArray(d.o)?d.o:[];
  if(!rows.length) return `<p class="ck-pempty">${T('Noch kein Ruf abgeglichen. Unter „Pilot“ gleichst du einmal Rang und Balken aus dem mobiGlas ab.','No reputation aligned yet. Under “Pilot” you align rank and bar from the mobiGlas once.')}</p>`;
  const list=rows.map(([org,rank,cur,next,nxp,lo,hi,fav])=>{const mid=(lo+hi)/2, pct=next&&nxp>cur?Math.max(0,Math.min(100,Math.round((mid-cur)/(nxp-cur)*100))):null; return {org,rank,next,pct,fav};})
    .sort((a,b)=>b.fav-a.fav||(b.pct??-1)-(a.pct??-1)).slice(0,5);
  return `<ul class="ck-plist">${list.map(r=>`<li><b>${r.fav?'★ ':''}${C.jump('org',r.org,r.org)}</b><small>${esc(r.rank||'')}${r.next?` → ${esc(r.next)}`:''}</small><span>${r.pct==null?T('höchster Rang','top rank'):'≈ '+r.pct+' %'}</span></li>`).join('')}</ul>
    <p class="ck-pmore">${T('Schätzung, Stand','Estimate, as of')} ${esc(when(d.t))}.</p>`;}

// Important items of the ledger's items view: how many, and the five with the most pieces.
function dinge(){const led=read('scha_ledger_v1'), it=(led&&Array.isArray(led.items)?led.items:[]).filter(x=>x&&x.n&&x.c>0);
  if(!it.length) return `<p class="ck-pempty">${T('Noch kein Gegenstand eingetragen. Unter „Fracht → Inventar“ hältst du fest, wo deine Gegenstände liegen, mit Vorschlägen aus dem Katalog des Spiels.','No item entered yet. Under “Cargo → Inventory” you note where your items are, with suggestions from the catalogue of the game.')}</p>`;
  const by={}; for(const x of it){const k=String(x.n).toLowerCase(), g=by[k]||(by[k]={n:x.n,c:0,l:new Set()}); g.c+=+x.c||0; g.l.add(x.l);}
  const all=Object.values(by), places=new Set(it.map(x=>x.l)).size, top=all.sort((a,b)=>b.c-a.c||a.n.localeCompare(b.n)).slice(0,5);
  return `<p class="ck-big">${nf(all.length)} <small>${T(all.length===1?'Gegenstand':'Gegenstände',all.length===1?'item':'items')} ${T('an','at')} ${nf(places)} ${T(places===1?'Ort':'Orten',places===1?'place':'places')}</small></p>
    <ul class="ck-plist">${top.map(g=>`<li><b>${C.jump('item',g.n,g.n)}</b><span>${nf(g.c)} ${T('Stück',g.c===1?'piece':'pieces')} · ${nf(g.l.size)} ${T(g.l.size===1?'Ort':'Orte',g.l.size===1?'place':'places')}</span></li>`).join('')}</ul>
    ${all.length>5?`<p class="ck-pmore">${T(`und ${all.length-5} weitere`,`and ${all.length-5} more`)}</p>`:''}`;}

const panel=(cls,title,body,key,linkTxt)=>`<section class="ck-panel ${cls}"><h2>${esc(title)}</h2>${body}${key?`<a class="ck-plink" href="#/${key}">${esc(linkTxt)} <span aria-hidden="true">→</span></a>`:''}</section>`;
// Map: in which systems something of yours lies (places with cargo, items or parked ships).
function karte(){const led=read('scha_ledger_v1')||{}, locs=new Set();
  for(const p of led.stock||[]) if(p&&p.l&&p.l[0]==='p'&&p.n>0) locs.add(p.l);
  for(const x of led.items||[]) if(x&&x.l&&!x.o&&x.l[0]==='p') locs.add(x.l);
  for(const k in led.at||{}) if(led.at[k]&&led.at[k].l) locs.add(led.at[k].l);
  if(!locs.size) return `<p class="ck-pempty">${T('Die Karte zeigt je System, wo deine Fracht, Gegenstände und Schiffe liegen.','The map shows per system where your cargo, items and ships are.')}</p>`;
  const by={}; for(const l of locs){const s=l.slice(2).split('|')[0]; by[s]=(by[s]||0)+1;}
  return `<ul class="ck-plist">${Object.entries(by).sort((a,b)=>b[1]-a[1]).map(([s,n])=>`<li><b>${esc(s)}</b><span>${nf(n)} ${T(n===1?'Ort':'Orte',n===1?'place':'places')}</span></li>`).join('')}</ul>`;}

// The first of the trade planner's "top legal bulk routes" (same list, same order), profit per SCU.
function route(){const r=UE.route; if(!r) return na(T('Route','Route'));
  return `<div class="ck-route"><small>${T('Top legale Bulk-Route','Top legal bulk route')} · ${T('Stand','as of')} ${esc(r.date)}</small>
    <b>${esc(r.w)}</b> <span>${esc(r.ko)} → ${esc(r.vo)}</span> <span class="ck-pval">+${nf(r.m)} aUEC/SCU</span>
    <a class="ck-plink" href="#/fracht/handel">${T('Alle Routen','All routes')} <span aria-hidden="true">→</span></a></div>`;}

// Workshop: blueprints selected in the blueprint planner and how much of their material is in stock (the planner's
// procurement table: one row per material and minimum quality), and Wikelo trades the inventory already covers.
function werkstatt(){const sel=read('scbp_sel')||{}, stock=read('scbp_stock')||{}, names=Object.keys(sel).filter(n=>sel[n]>0);
  let bp;
  if(!UE.bp) bp=na(T('Baupläne','Blueprints'));
  else if(!names.length) bp=`<p class="ck-pempty">${T('Noch kein Bauplan ausgewählt. Unter „Werkstatt → Baupläne“ wählst du, was du bauen willst.','No blueprint selected yet. Under “Workshop → Blueprints” you pick what to build.')}</p>`;
  else {const agg={}; for(const n of names){const c=UE.bp[n]; if(!c) continue; for(const [m,mq,q] of c){const k=m+'|'+mq; (agg[k]=agg[k]||{n:m,q:0}).q+=q*sel[n];}}
    const rows=Object.values(agg), done=rows.filter(r=>(stock[r.n]||0)>=r.q).length, pcs=names.reduce((a,n)=>a+sel[n],0), any=rows.some(r=>(stock[r.n]||0)>0);
    bp=`<ul class="ck-plist"><li><b><a class="ck-jump" href="#/werkstatt/bauplan">${T('Baupläne','Blueprints')}</a></b><small>${nf(names.length)} ${T('ausgewählt','selected')}${pcs!==names.length?` · ${nf(pcs)} ${T('Stück','pieces')}`:''}</small>
      <span>${any?T(`Material ${done} / ${rows.length} gedeckt`,`material ${done} / ${rows.length} covered`):T(`${rows.length} Materialien, Bestand noch leer`,`${rows.length} materials, stock still empty`)}</span></li></ul>`;}
  // Blueprint Tracker: kept missions and wanted blueprints. Whether a mission is done the tracker knows from the
  // game data, so the overview says "kept"; owned = ticked in the planner or received in the logs read by the tracker.
  let tr='';
  {const l=read('scbt_list_v1')||{}, km=Object.keys(l.mis||{}).length, ws=Object.keys(l.want||{});
    if(km||ws.length){const own=read('scbp_owned')||{}, lg=read('scbt_log_v1')||{}, bpl=lg.bp||{}, got=ws.filter(n=>own[n]||bpl[n]).length;
      tr=`<ul class="ck-plist"><li><b><a class="ck-jump" href="#/werkstatt/tracker">🎯 Blueprint Tracker</a></b><small>${nf(km)} ${km===1?T('Mission gemerkt','mission kept'):T('Missionen gemerkt','missions kept')}</small>
        <span>${ws.length?T(`${got} von ${ws.length} Wunsch-Bauplänen erworben`,`${got} of ${ws.length} wanted blueprints owned`):T('keine Wunsch-Baupläne','no wanted blueprints')}</span></li></ul>`;}}
  let wk;
  if(!UE.wk) wk=na('Wikelo');
  else {const inv=read('sc_wikelo_inv_v1')||{}, acq=read('sc_wikelo_acq_v1')||{};
    if(!Object.keys(inv).length) wk=`<p class="ck-pempty">${T('Noch kein Wikelo-Bestand eingetragen. Unter „Werkstatt → Wikelo“ trägst du ein, was du hast.','No Wikelo inventory entered yet. Under “Workshop → Wikelo” you enter what you have.')}</p>`;
    else {const ready=UE.wk.filter(([rw,mi,rc])=>!acq[mi]&&rc.length&&rc.every(([n,q])=>(inv[n]||0)>=q));
      wk=`<ul class="ck-plist"><li><b><a class="ck-jump" href="#/werkstatt/wikelo">Wikelo</a></b><small>${nf(Object.keys(inv).length)} ${T('Zutaten im Bestand','ingredients in stock')}</small>
        <span>${ready.length?T(`${ready.length} ${ready.length===1?'Tausch':'Tausche'} bereit`,`${ready.length} ${ready.length===1?'trade':'trades'} ready`):T('noch kein Tausch bereit','no trade ready yet')}</span></li>
        ${ready.slice(0,3).map(([rw])=>`<li><b>✓ ${esc(rw)}</b></li>`).join('')}</ul>`;}}
  return bp+tr+wk;}

// Guide to a place: the guides whose places match the home base, the favourites, places with cargo, items or ships,
// and the last session's place. The table comes from the build (hand-made).
function guides(){const g=UE.guides||[], led=read('scha_ledger_v1')||{}, bd=bord(), sess=bd?bd.s:null;
  const nm=l=>String(l||'').slice(2).split('|').pop(), src=[];
  if(led.home) src.push([nm(led.home),T('Homebase','home base')]);
  for(const f of led.fav||[]) src.push([nm(f),T('Favorit','favourite')]);
  for(const p of (led.stock||[]).filter(p=>p&&p.l&&p.l[0]==='p'&&p.n>0)) src.push([nm(p.l),T('Fracht','cargo')]);
  for(const x of led.items||[]) if(x.l&&!x.o&&x.l[0]==='p') src.push([nm(x.l),T('Gegenstände','items')]);
  for(const k in led.at||{}) src.push([nm(led.at[k].l),T('Schiff','ship')]);
  if(sess&&sess.loc) src.push([sess.loc.n,T('letzte Sitzung','last session')]);
  const hits=[]; for(const x of g){const m=src.find(([n])=>x.k.some(k=>n.toLowerCase().includes(k.toLowerCase()))); if(m) hits.push({...x,place:m[0],why:m[1]});}
  if(!hits.length) return `<p class="ck-pempty">${T('Kein Guide passt zu deinen Orten. Alle Guides findest du unter „Guides“.','No guide matches your places. All guides are under “Guides”.')}</p>`;
  return `<ul class="ck-plist">${hits.slice(0,4).map(h=>`<li><b><a class="ck-jump" href="#/guides" data-guide="${esc(h.f)}" data-title="${esc(h.n)}">${esc(h.n)}</a></b><small>${esc(h.place)} · ${esc(h.why)}</small></li>`).join('')}</ul>`;}

// The board ("Bordanzeige", since 0.23.0): balance strip, then three columns like the in-game mobiGlas start page;
// fleet, items, map, workshop and guides in a fold below.
let EL=null, MORE=false;
// The project on GitHub (source code, issues, releases), next to the help button.
const gitLink=()=>`<a class="btn ck-git" href="https://github.com/Jaegerfeld/sc-cockpit" target="_blank" rel="noopener"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>${T('Projekt auf GitHub','Project on GitHub')}<span class="ck-sr"> ${T('(öffnet neuen Tab)','(opens a new tab)')}</span></a>`;
// Tools of other people: name, address, purpose and the key of the picture in UE.ext. The order is the order shown.
const EXTERN=[
  {k:'aaron-halo',n:['Aaron-Halo-Rechner','Aaron Halo calculator'],u:'https://scminer.rocks/calculators/aaron-halo',h:'scminer.rocks',
    d:['Ausstiegspunkte aus dem Quantum-Flug zu den Asteroidenbändern','Quantum drop-out points for the asteroid bands']},
  {k:'erkul',n:['Erkul','Erkul'],u:'https://www.erkul.games/',h:'erkul.games',
    d:['Schiffe bestücken, Schaden und Schutz berechnen','Fit ships, calculate damage and defence']},
  {k:'verseguide',n:['VerseGuide','VerseGuide'],u:'https://verseguide.com/',h:'verseguide.com',
    d:['Orte in Stanton, Pyro und Nyx','Places in Stanton, Pyro and Nyx']}];
const extern=()=>`<ul class="ck-ext">${EXTERN.map(x=>{const ref={kind:'Kachel',id:x.k,model:x.n[0],name:T(...x.n)}, pic=SCBilder.url(ref)||(UE.ext||{})[x.k];
  return `<li><a href="${esc(x.u)}" target="_blank" rel="noopener noreferrer"${pic?` style="background-image:url(${pic})"`:''}><span class="ck-extt"><span class="ck-extn"><b>${esc(T(...x.n))} <span aria-hidden="true">↗</span></b><small>${esc(x.h)}</small></span><small>${esc(T(...x.d))}<span class="ck-sr"> ${T('(öffnet in neuem Tab)','(opens in a new tab)')}</span></small></span></a><button type="button" class="ck-extpic" ${SCBilder.attr(ref)} aria-label="${esc(T('Bild ändern:','Change picture:')+' '+T(...x.n))}" title="${T('Bild ändern','Change picture')}">🖼</button></li>`;}).join('')}</ul>`;
// Frequently asked questions: the "###" headings of that section in the built-in manual (one source, both languages).
// A click opens the manual at the answer (data-help/data-q, see Cockpit.head).
const FAQ=['Häufige Fragen','Frequently asked questions'];
function faqList(){let md=''; try{md=JSON.parse(document.getElementById(T('fhManDe','fhManEn')).textContent)||'';}catch(e){}
  const sec=md.split(/^## /m).find(s=>s.startsWith(T(...FAQ)))||'';
  return [...sec.matchAll(/^### (.+)$/gm)].map(m=>m[1].trim());}
const faq=()=>`<ul class="ck-faq">${faqList().map((q,i)=>`<li><button type="button" class="ck-help" data-help="${FAQ.join('|')}" data-q="${i}" aria-haspopup="dialog">${esc(q)}</button></li>`).join('')}</ul>`;
const faqBtn=()=>`<button type="button" class="btn ck-help ck-faqbtn" data-help="${FAQ.join('|')}" aria-haspopup="dialog">💬 ${esc(T(...FAQ))}</button>`;
function render(el){EL=el; try{const b=JSON.parse(localStorage.getItem('sc_bord_v1')||'null'); if(b) delete b.at; BORDSIG=JSON.stringify(b);}catch(e){}
  const first=!SCData.items().length&&!(window.SCFleet&&SCFleet.read().ships.length)&&!read('scha_ledger_v1')&&!bord();
  const sh=schiff(), open=SCData.open().length;
  el.innerHTML=`${Cockpit.head(['Übersicht','Overview'],['Dein Stand auf einen Blick: Konto, Schiff, Fracht, Ruf und was zu erledigen ist.','Your state at a glance: balance, ship, cargo, reputation and what there is to do.'],['Übersicht','Overview'],faqBtn()+gitLink())}
    ${first?`<p class="ck-note">${T('Hier steht noch nichts von dir. Wähl unter „Flotte“ deine Schiffe, lies unter „Pilot → Sitzungen“ deine Spiel-Logs oder leg rechts einen ersten Merker an.','Nothing of yours is here yet. Pick your ships under “Fleet”, read your game logs under “Pilot → Sessions” or add a first reminder on the right.')}</p>`:''}
    <div class="ck-bord">
      <div id="ck-recnew"></div>
      ${strip()}
      <div class="ck-bgrid">
        <div class="ck-bcol ck-bleft">
          ${panel('ck-ptodo',T('Zu erledigen','To do')+(open?` (${open})`:''),todo())}
          ${panel('ck-pkonto',T('Kontobewegungen','Balance changes'),konto())}
          ${panel('',T('Rechtsgebiet & Ruf','Jurisdiction & reputation'),recht(),'pilot',T('Zum Ruf','To the reputation'))}
        </div>
        <div class="ck-bcol ck-bmid">
          ${panel('ck-pship',sh.title,sh.body)}
          ${panel('ck-psess',T('Sitzung & Fahrt','Session & trip'),sitzung())}
        </div>
        <div class="ck-bcol ck-bright">
          ${panel('ck-pvital',T('Vitalwerte','Vitals'),`<div id="ck-live-vital">${liveVital()}</div>`)}
          ${panel('',T('Fracht','Cargo'),fracht()+route(),'fracht',T('Zum Logbuch','To the ledger'))}
          ${panel('',T('Guide zum Ort','Guide to the place'),guides(),'guides',T('Alle Guides','All guides'))}
        </div>
      </div>
      ${panel('ck-pfaq',T(...FAQ),faq())}
      ${panel('ck-pext',T('Externe Tools','External tools'),extern())}
      <details class="ck-bmore"${MORE?' open':''}><summary>${T('Mehr: Flotte, Inventar, Karte, Werkstatt','More: fleet, inventory, map, workshop')}</summary>
        <div class="ck-board">
          ${panel('',T('Flotte','Fleet'),flotte(),'flotte',T('Zur Flotte','To the fleet'))}
          ${panel('',T('Inventar','Inventory'),dinge(),'fracht/items',T('Zum Inventar','To the inventory'))}
          ${panel('',T('Karte','Map'),karte(),'karte',T('Zur Karte','To the map'))}
          ${panel('',T('Werkstatt','Workshop'),werkstatt(),'werkstatt',T('Zur Werkstatt','To the workshop'))}
        </div></details>
    </div>`;
  const root=el.querySelector('.ck-bord');
  if(!LIVE.started) liveInit(); else liveDraw();
  root.querySelector('.ck-bmore').addEventListener('toggle',e=>{MORE=e.target.open;});
  // Tick a reminder; the board is drawn again by the change, so focus goes to the next open one.
  root.addEventListener('change',e=>{const c=e.target.closest('input[data-id]'); if(!c) return;
    SCData.toggle(c.dataset.id,true); (document.querySelector('#ck-main .ck-ptodo input[data-id]')||document.querySelector('#ck-main h1'))?.focus({preventScroll:true});});
  root.addEventListener('click',e=>{
    const sv=e.target.closest('[data-src]'); if(sv){srcAct(sv.dataset.src); return;}
    const ms=e.target.closest('[data-mess]'); if(ms){messAct(ms.dataset.mess); render(el); el.querySelector('[data-mess]')?.focus(); return;}
    const v=e.target.closest('[data-bview]'); if(v){try{localStorage.setItem(VIEW,v.dataset.bview);}catch(x){} render(el); el.querySelector(`[data-bview="${v.dataset.bview}"]`)?.focus(); return;}
    // Links to the sessions open the sessions tab of the pilot. Names are jump points (Cockpit.jump).
    if(e.target.closest('.ck-tosess')) C.intent={tab:'sessions'};
    const g=e.target.closest('a[data-guide]'); if(g) C.intent={guide:{url:'https://jaegerfeld.github.io/sc-guides/'+g.dataset.guide,title:g.dataset.title}};});}
// A new summary from the sessions tab (this page or another tab of the same site) redraws the board, but only while
// it is shown: all areas draw into the same main element, so a connected element alone is not enough.
let BORDSIG='';
const again=()=>{if(!(EL&&EL.isConnected&&EL.querySelector('.ck-bord'))) return;
  let sig=''; try{const b=JSON.parse(localStorage.getItem('sc_bord_v1')||'null'); if(b) delete b.at; sig=JSON.stringify(b);}catch(e){}
  if(sig===BORDSIG) return liveDraw(); BORDSIG=sig; render(EL);};
document.addEventListener('sc:bord',again);
document.addEventListener('sc:bilder',()=>{if(EL&&EL.isConnected&&EL.querySelector('.ck-bord')) render(EL);});
// The browser offers or withdraws its install prompt, or the app was installed: redraw the sources parts.
document.addEventListener('ck:install',()=>{if(EL&&EL.isConnected&&EL.querySelector('.ck-bord')) liveDraw();});
window.addEventListener('storage',e=>{if(e.key==='sc_bord_v1'||e.key===VIEW) again();});
Cockpit.register('uebersicht',{render});
})();
""",
    "flotte": r"""
/* ---------- fleet: fallback when the component planner could not be built ---------- */
Cockpit.register('flotte',{render(el){const C=Cockpit, s=SCData.summary();
  C.placeholder(el,{title:['Flotte','Fleet'],
    lede:['Deine Schiffe mit eigenen Namen, ihre Bestückung im Komponenten-Planer und der Schiffskauf. Die Daten des Komponenten-Planers waren beim letzten Bau nicht erreichbar; der nächste Bau holt sie neu.','Your ships with their own names, their loadout in the component planner, and ship purchase. The component planner data was unavailable at the last build; the next build fetches it again.'],
    facts:[C.fact(s.ships,s.ships===1?'Schiff in deiner Flotte':'Schiffe in deiner Flotte',s.ships===1?'ship in your fleet':'ships in your fleet')],
    tools:[{ico:'🚀',name:['Schiffskauf-Planer','Ship purchase planner'],what:['Reiter „Komponenten“: Schiffe ansehen, Teile tauschen, Einkaufsliste. Dazu Preise und Standorte kaufbarer Schiffe.','“Components” tab: view ships, swap parts, shopping list. Plus prices and locations of buyable ships.'],url:'__schiffskauf__'}],
    note:['Die Flotte ist schon gemeinsam: Schiffe, die du im Schiffskauf-Planer oder im Fracht-Logbuch anlegst, zählt das Cockpit online mit.','The fleet is already shared: online the cockpit counts the ships you add in the ship purchase planner or the cargo ledger.']});}});
""",
    "fracht": r"""
/* ---------- cargo: fallback when the cargo ledger could not be built ---------- */
Cockpit.register('fracht',{render(el){const C=Cockpit, s=SCData.summary();
  C.placeholder(el,{title:['Fracht','Cargo'],
    lede:['Das Fracht-Logbuch mit Notizen je Ort und Schiff, Handelsrouten, Warenlisten und der Screenshot-Auswerter für Handelskonsolen.','The cargo ledger with notes per place and ship, trade routes, commodity lists and the screenshot reader for trade consoles.'],
    facts:[C.fact(s.scu,'SCU im Logbuch','SCU in the ledger'),C.fact(s.places,s.places===1?'Ort mit Fracht':'Orte mit Fracht',s.places===1?'place with cargo':'places with cargo'),
      C.fact(s.notes,s.notes===1?'Notiz':'Notizen',s.notes===1?'note':'notes'),C.fact(s.cargoShips,s.cargoShips===1?'Frachtschiff':'Frachtschiffe',s.cargoShips===1?'cargo ship':'cargo ships')],
    tools:[{ico:'📈',name:['Handels-Planer','Trade planner'],what:['Fracht-Logbuch mit Notizen, Routen, alle Waren, Kauf- und Verkaufsorte.','Cargo ledger with notes, routes, all commodities, buy and sell places.'],url:'__handel__'},
      {ico:'📷',name:['Screenshot-Auswerter','Screenshot reader'],what:['Liest Preise aus Screenshots der Handelskonsolen.','Reads prices from screenshots of the trade consoles.'],url:'__auswerter__'}],
    note:['Die Daten des Fracht-Logbuchs waren beim letzten Bau nicht erreichbar; der nächste Bau holt sie neu. Bis dahin führst du das Logbuch im Handels-Planer.','The cargo ledger data was unavailable at the last build; the next build fetches it again. Until then keep the ledger in the trade planner.']});}});
""",
    "werkstatt": r"""
/* ---------- workshop: fallback when the planners could not be built ---------- */
Cockpit.register('werkstatt',{render(el){Cockpit.placeholder(el,{title:['Werkstatt','Workshop'],
    lede:['Baupläne, welche Mission sie gibt, und der Tauschhandel bei Wikelo: was du brauchst, was du hast, was noch fehlt.','Blueprints, which mission gives them, and the trade with Wikelo: what you need, what you have, what is still missing.'],
    tools:[{ico:'🛠️',name:['Bauplan-Planer','Blueprint planner'],what:['Baupläne wählen, Material und Bestand gegenrechnen.','Pick blueprints, set material against stock.'],url:'__bauplan__'},
      {ico:'🎯',name:['Blueprint Tracker','Blueprint Tracker'],what:['Welche Mission gibt welchen Bauplan; Missionen merken und abhaken.','Which mission gives which blueprint; keep and tick off missions.'],url:'__tracker__'},
      {ico:'🧮',name:['Wikelo-Planer','Wikelo planner'],what:['Wikelo-Tauschgeschäfte planen und den Fortschritt verfolgen.','Plan Wikelo trades and track the progress.'],url:'__wikelo__'}]});}});
""",
    "guides": r"""
/* ---------- guides: fallback when the guide index could not be built ---------- */
Cockpit.register('guides',{render(el){Cockpit.placeholder(el,{title:['Guides','Guides'],
    lede:['Flyer und Karten zu Schiffen, Orten und Spielweisen, zum Lesen und Ausdrucken.','Flyers and maps on ships, places and play styles, to read and to print.'],
    tools:[{ico:'📚',name:['Guides-Übersicht','Guides overview'],what:['Alle Guides auf Deutsch und Englisch, als Seite und PDF.','All guides in German and English, as page and PDF.'],url:'__guides__'}]});}});
""",
    "pilot": r"""
/* ---------- pilot: fallback when reputation and sessions could not be built ---------- */
Cockpit.register('pilot',{render(el){Cockpit.placeholder(el,{title:['Pilot','Pilot'],
    lede:['Was an dir als Spieler hängt: der Ruf je Organisation und deine Spielsitzungen mit Shard, Ort, Schiff und Absturz.','What belongs to you as a player: reputation per organisation and your play sessions with shard, place, ship and crash.'],
    tools:[{ico:'📈',name:['Handels-Planer','Trade planner'],what:['Reiter „Ruf“ und „Sitzungen“. Beide lesen deine Spiel-Logs nur auf deinem Rechner.','“Reputation” and “Sessions” tabs. Both read your game logs on your computer only.'],url:'__handel__'}]});}});
""",
}


#: Fleet area with the component planner. The planner itself (markup, styles, script, data) comes from
#: the StarCitizen-Schiffskauf-Planer sources at build time; this wrapper gives it what its own page
#: provided: the storage helpers ``load``/``save`` and a place in the document.
FLOTTE_JS = r"""
/* ---------- fleet: my ships and the component planner (source: StarCitizen-Schiffskauf-Planer) ---------- */
(function(){
// The planner binds its handlers to its own elements once, so its node is built once and re-attached on
// every render instead of being drawn again.
let node=null;
const HEAD=Cockpit.head(['Flotte','Fleet'],['Deine Schiffe und ihre Bestückung, dazu der Schiffskauf mit Preisen und Standorten.','Your ships and their loadouts, plus ship purchase with prices and locations.'],['Flotte und Komponenten','Fleet and components']);
// Sub-tabs: the planner itself, and the ship purchase planner as a whole tool (loaded on first use).
const TABS=`<div class="ck-subtabs" role="tablist" aria-label="Flotte / Fleet">
  <button type="button" role="tab" data-t="kp"><span class="de">Meine Schiffe</span><span class="en">My ships</span></button>
  <button type="button" role="tab" data-t="schiffskauf"><span class="de">Schiffskauf</span><span class="en">Ship purchase</span></button></div>`;
const PANES={kp:null,schiffskauf:{de:'Schiffskauf',en:'Ship purchase',url:'__schiffskauf__'}};
let pane='kp';
function show(p){pane=p in PANES?p:'kp';
  node.querySelectorAll('[data-pane]').forEach(h=>{h.hidden=h.dataset.pane!==pane;});
  node.querySelectorAll('.ck-subtabs [data-t]').forEach(x=>x.setAttribute('aria-selected',String(x.dataset.t===pane)));
  if(PANES[pane]) Cockpit.tool(node.querySelector(`[data-pane="${pane}"]`),pane,PANES[pane]);}
// Storage helpers the planner expects from its page.
function load(k){try{const v=localStorage.getItem(k);return v?JSON.parse(v):null;}catch(e){return null;}}
function save(k,v){try{localStorage.setItem(k,JSON.stringify(v));}catch(e){}}
function boot(){
/*KP_JS*/
}
function start(el){
  const st=document.createElement('style'); st.textContent=/*KP_CSS*/''+CSS_HOST; document.head.appendChild(st);
  node=document.createElement('div'); node.className='ck-kp'; node.innerHTML=HEAD+TABS+'<div data-pane="kp">'+/*KP_HTML*/''+'</div><div data-pane="schiffskauf" hidden></div>';
  el.replaceChildren(node);
  node.querySelector('.ck-subtabs').addEventListener('click',e=>{const x=e.target.closest('[data-t]'); if(x) show(x.dataset.t);});
  boot();
  // The planner switches to one column by window width; inside the cockpit its column is narrower than
  // the window, so the switch follows the width of the planner itself.
  new ResizeObserver(()=>{const w=node.clientWidth; if(!w) return; node.classList.toggle('narrow',w<860); node.classList.toggle('midw',w<960);}).observe(node);
  // A loadout link ("#kp=…") has been taken over by the planner; show the area's own address again.
  if(!/^#\//.test(location.hash)) history.replaceState(null,'','#/flotte');
}
// What the planner's page styled for it (table, notes), the one-column layout by own width, and the
// drawer, which must not push the page aside here.
const CSS_HOST=`
  #kpPanel{display:block}
  .ck-kp table{width:100%;border-collapse:collapse;background:var(--panel)}
  .ck-kp th,.ck-kp td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;font-size:14px}
  .ck-kp th{font-family:var(--disp);font-size:13.5px;color:var(--muted);background:var(--panel2);white-space:nowrap}
  .ck-kp td.num,.ck-kp th.num{text-align:right;white-space:nowrap}
  .ck-kp .note{color:var(--muted);font-size:12.5px}
  .ck-kp #kpPanel h2{font-size:20px}
  .ck-kp.narrow #kpPanel .kp-stage,.ck-kp.midw #kpPanel .kp-stage.wide{grid-template-columns:minmax(0,1fr)}
  .ck-kp.narrow #kpPanel .kp-ship,.ck-kp.midw #kpPanel .kp-stage.wide .kp-ship{order:-1;max-width:420px;width:100%;margin:0 auto}
  .ck-kp.narrow #kp-wires,.ck-kp.midw .kp-stage.wide #kp-wires{display:none}
  .ck-kp.narrow #kpPanel .kp-sd{display:inline}
  body.kp-open{padding-right:0!important}`;
Cockpit.register('flotte',{render(el){if(!node) start(el); else if(node.parentNode!==el) el.replaceChildren(node);
  const it=Cockpit.intent; if(it&&it.pane){pane=it.pane; Cockpit.intent=null;}
  // A jump from a ship's name: open that ship in the planner; ships without a top view only open the fleet.
  if(it&&it.ship!=null){Cockpit.intent=null; pane='kp';
    if(!(window.KPX&&KPX.open(it.ship))) Cockpit.toast(Cockpit.T('Für dieses Schiff gibt es hier noch keine Draufsicht. Unter „Schiffe …“ steht es in deiner Flotte.','There is no top view for this ship here yet. It is listed in your fleet under “Ships …”.'));}
  show(pane);}});
})();
"""


def flotte_script(kp_html: str, kp_css: str, kp_js: str) -> str:
    """Return the fleet area script with the component planner built in.

    Args:
        kp_html: Panel markup of the planner (``KP_HTML`` of the Schiffskauf-Planer).
        kp_css: Its styles (``KP_CSS``).
        kp_js: Its script with the data already inserted (``KP_JS``).

    Returns:
        JavaScript source of ``bereiche/flotte.js``.

    Raises:
        ValueError: If a mark of the template is missing.
    """
    js = FLOTTE_JS
    # The planner finds its elements by id in the document. In the cockpit its node leaves the document when
    # another area opens, while its observers (size, language) keep firing; looked up in its own node,
    # the elements stay found (the lines then see a zero width and stop).
    for old, new in [("document.getElementById('kp-'+id)", "node.querySelector('#'+CSS.escape('kp-'+id))"),
                     ("document.getElementById('kpPanel')", "node.querySelector('#kpPanel')")]:
        if kp_js.count(old) != 1:
            raise ValueError(f"{old} fehlt im Komponenten-Planer")
        kp_js = kp_js.replace(old, new)
    for mark, value in [("/*KP_CSS*/''", json.dumps(kp_css, ensure_ascii=False)),
                        ("/*KP_HTML*/''", json.dumps(kp_html, ensure_ascii=False)),
                        ("/*KP_JS*/", kp_js), ("__schiffskauf__", URL["schiffskauf"])]:
        if js.count(mark) != 1:
            raise ValueError(f"Marke {mark} fehlt in der Flotten-Vorlage")
        js = js.replace(mark, value)
    return js.strip() + "\n"


#: Cargo area with the cargo ledger. The ledger itself (markup, styles, script, master data) comes from
#: the StarCitizen-Handels-Planer sources at build time; this wrapper stands in for its page: the toast,
#: the view switch (not needed here) and a place in the document.
FRACHT_JS = r"""
/* ---------- cargo: the cargo ledger with notes and reminders (source: StarCitizen-Handels-Planer) ---------- */
(function(){
// The ledger binds its handlers to its own elements once, so its node is built once and re-attached.
let node=null, LBX=null;
const HEAD=Cockpit.head(['Fracht','Cargo'],['Was wo liegt: Fracht und Gegenstände je Ort und Schiff, dazu Routen und der Screenshot-Auswerter.','What is where: cargo and items per place and ship, plus routes and the screenshot reader.'],['Fracht und Merker am Ort','Cargo and reminders at their place']);
// Sub-tabs: the ledger itself; routes and commodities and the screenshot reader as whole tools (loaded on first use).
const TABS=`<div class="ck-subtabs" role="tablist" aria-label="Fracht / Cargo">
  <button type="button" role="tab" data-t="lb"><span class="de">Logbuch</span><span class="en">Ledger</span></button>
  <button type="button" role="tab" data-t="items"><span class="de">Inventar</span><span class="en">Inventory</span></button>
  <button type="button" role="tab" data-t="handel"><span class="de">Routen &amp; Waren</span><span class="en">Routes &amp; commodities</span></button>
  <button type="button" role="tab" data-t="auswerter"><span class="de">Auswerter</span><span class="en">Screenshot reader</span></button></div>`;
const PANES={lb:null,items:null,handel:{de:'Routen & Waren',en:'Routes & commodities',url:'__handel__'},
  auswerter:{de:'Auswerter',en:'Screenshot reader',url:'__auswerter__'}};
let pane='lb';
// "Gegenstände" is the ledger's second view (important items); it lives in the ledger's own pane.
const marks=()=>node.querySelectorAll('.ck-subtabs [data-t]').forEach(x=>x.setAttribute('aria-selected',String(x.dataset.t===pane)));
function show(p){pane=p in PANES?p:'lb'; const host=pane==='items'?'lb':pane;
  node.querySelectorAll('[data-pane]').forEach(h=>{h.hidden=h.dataset.pane!==host;});
  marks();
  if(host==='lb'&&LBX&&LBX.mode) LBX.mode(pane==='items'?'items':'cargo');
  if(PANES[pane]) Cockpit.tool(node.querySelector(`[data-pane="${pane}"]`),pane,PANES[pane]);}
// A ledger sent with "To the phone": decode it and hand it to the ledger (it asks before replacing a state).
function recv(code){const bad=()=>Cockpit.toast(Cockpit.T('Der Link ist unvollständig oder beschädigt – bitte am PC neu erzeugen.','The link is incomplete or damaged – please create it again on the PC.'));
  if(typeof HY==='undefined'){bad(); return;}
  HY._dec(code).then(d=>{try{LBX.fromHandy(d);}catch(e){bad();}},bad);}
// What the ledger expects from its page.
function toast(m){Cockpit.toast(m);}
function showView(){}
// A commodity's name in the ledger: open "Routes & commodities" on "All commodities" with this commodity
// (the ledger finds the row; Handels-Planer 1.43.0+). Older ledgers without waresJump only switch the tab.
async function openWares(name){pane='handel'; show(pane); const host=node.querySelector('[data-pane="handel"]');
  try{await Cockpit.tool(host,'handel',PANES.handel);}catch(e){return;}
  if(host.shadowRoot&&LBX&&LBX.waresJump) LBX.waresJump(host.shadowRoot,name);}
// Item catalogue of the inventory (Handels-Planer 1.48.0+): its own file, loaded on the first visit of the inventory.
const LB_KATALOG_URL=Cockpit.asset?Cockpit.asset('katalog'):'bereiche/katalog.js';
function boot(){
/*LB_JS*/
return LB;
}
// The ledger's columns follow its own width here (inside the cockpit its column is narrower than the window).
const CSS_HOST=`
  .ck-lb #view-ledger{display:block}
  .ck-lb #view-ledger .lb-mode{display:none}
  .ck-lb.midw #view-ledger .lb-grid{grid-template-columns:210px minmax(0,1fr) 230px}
  .ck-lb.narrow #view-ledger .lb-grid{grid-template-columns:minmax(0,1fr)}
  .ck-lb.narrow #view-ledger .lb-mid{order:-1}`;
function start(el){
  const st=document.createElement('style'); st.textContent=/*LB_CSS*/''+CSS_HOST; document.head.appendChild(st);
  node=document.createElement('div'); node.className='ck-lb'; node.innerHTML=HEAD+TABS+'<div data-pane="lb">'+/*LB_HTML*/''+'</div><div data-pane="handel" hidden></div><div data-pane="auswerter" hidden></div>';
  el.replaceChildren(node);
  node.querySelector('#view-ledger').classList.remove('hide');
  node.querySelector('.ck-subtabs').addEventListener('click',e=>{const x=e.target.closest('[data-t]'); if(x) show(x.dataset.t);});
  LBX=boot();
  // The ledger changed its view itself (a jump between cargo and items): the sub-tabs follow.
  node.addEventListener('lb-mode',e=>{const want=e.detail==='items'?'items':'lb'; if((pane==='lb'||pane==='items')&&pane!==want){pane=want; marks();}});
  new ResizeObserver(()=>{const w=node.clientWidth; if(!w) return; node.classList.toggle('narrow',w<720); node.classList.toggle('midw',w<980);}).observe(node);
}
// Every draw (language, reminders, fleet) takes over fleet changes and redraws the ledger.
Cockpit.register('fracht',{
  // Hidden at start (see invFresh in the page): the inventory loads and hands its stock to the workshop planners.
  // The ledger finds its elements in the document, so the hidden holder sits in it; a visit moves the view over.
  bg(){if(!node){const h=document.createElement('div'); h.hidden=true; document.body.appendChild(h); start(h);}},
  render(el){if(!node) start(el); else if(node.parentNode!==el) el.replaceChildren(node);
  if(!LBX){show(pane); return;}
  // A jump from the overview ("In the ledger"): select that place, found by its id or by the shop text.
  // A jump from an item's name opens the items view filtered to that name.
  let find=null;
  const it=Cockpit.intent; if(it){Cockpit.intent=null; if(it.pane) pane=it.pane;
    if(it.handy&&it.handy.kind==='lb'){pane='lb'; recv(it.handy.code);}
    const loc=it.loc||(LBX.shopPlace?LBX.shopPlace(it.shop):null); if(loc){pane='lb'; LBX.openLoc(loc);}
    if(it.item!=null){pane='items'; find=it.item;}}
  show(pane); if(find!=null&&LBX.findItem) LBX.findItem(find); if(LBX.sync) LBX.sync(); LBX.render();}});
})();
"""


def fracht_script(lb_html: str, lb_css: str, lb_js: str) -> str:
    """Return the cargo area script with the cargo ledger built in.

    Args:
        lb_html: Panel markup of the ledger (``LB_HTML`` of the Handels-Planer).
        lb_css: Its styles (``LB_CSS``).
        lb_js: Its script with the master data already inserted (``LB_JS``).

    Returns:
        JavaScript source of ``bereiche/fracht.js``.

    Raises:
        ValueError: If a mark of the template is missing.
    """
    js = FRACHT_JS
    for mark, value in [("/*LB_CSS*/''", json.dumps(lb_css, ensure_ascii=False)),
                        ("/*LB_HTML*/''", json.dumps(lb_html, ensure_ascii=False)),
                        ("/*LB_JS*/", lb_js), ("__handel__", URL["handel"]), ("__auswerter__", URL["auswerter"])]:
        if js.count(mark) != 1:
            raise ValueError(f"Marke {mark} fehlt in der Fracht-Vorlage")
        js = js.replace(mark, value)
    return js.strip() + "\n"


#: Pilot area with reputation and sessions. Both tabs (markup, styles, script, reputation table) come from
#: the StarCitizen-Handels-Planer sources at build time. The wrapper gives them the two things they took
#: from their page: the places of the cargo ledger (to name the last place of a session) and the jump there.
PILOT_JS = r"""
/* ---------- pilot: reputation and sessions (source: StarCitizen-Handels-Planer) ---------- */
(function(){
let node=null, X=null, tab='rep', sumTimer=0;
// The sessions tab looks up its elements in this view (SZ_NODE), also while another area is shown.
const SZ_NODE=()=>node;
const HEAD=`${Cockpit.head('Pilot',['Dein Ruf je Organisation und deine Spielsitzungen, gelesen aus deinen Spiel-Logs nur auf deinem Rechner.','Your reputation per organisation and your play sessions, read from your game logs on your computer only.'],['Pilot: Ruf, Sitzungen und Game.log','Pilot: reputation, sessions and Game.log'])}
  <div class="ck-subtabs" role="tablist" aria-label="Pilot">
    <button type="button" role="tab" data-t="rep"><span class="de">Ruf</span><span class="en">Reputation</span></button>
    <button type="button" role="tab" data-t="sessions"><span class="de">Sitzungen</span><span class="en">Sessions</span></button>
    <button type="button" role="tab" data-t="gamelog">Game.log</button></div>`;
// Stand-in for the cargo ledger of the trade planner page: its places, and "open this place" as a jump to Cargo.
// learnPlaces (Handels-Planer 1.88.0): bases the sessions tab found in the Game.log (Starchitect planets such as
// Nyx I) join this list and the ledger's stored state (lp, with a journal line); an open Cargo area takes them
// over through the event 'sc-lp' and saves them itself, so nothing is written twice.
const LKEY='scha_ledger_v1', lpId=p=>p.sys+'|'+p.n;
const lpPlace=p=>({id:lpId(p),n:p.n,sys:p.sys,body:p.body||'',max:0,lg:1,...(p.body?{pl:p.body}:{})});
const LB={places:/*PLACES*/[], openLoc(loc){Cockpit.intent={loc}; Cockpit.go('fracht');},
  learnPlaces(list){let led=null; try{led=JSON.parse(localStorage.getItem(LKEY)||'null');}catch(e){}
    if(!led||typeof led!=='object') led={v:1,ships:[],stock:[],log:[]};
    const known=new Set((Array.isArray(led.lp)?led.lp:[]).map(lpId)), add=[];
    for(const p of list){const id=lpId(p); if(!LB.places.some(q=>q.id===id)) LB.places.push(lpPlace(p));
      if(!known.has(id)&&!KD_IDS.has(id)){known.add(id); add.push(p);}}
    if(!add.length) return [];
    const T=Cockpit.T, txt=add.map(p=>`${p.n}${p.body?` (${p.body})`:''}`).join(', ');
    led.lp=(Array.isArray(led.lp)?led.lp:[]).concat(add); led.log=Array.isArray(led.log)?led.log:[];
    led.log.unshift({t:new Date().toISOString(),x:T(`${add.length===1?'Neuer Ort':'Neue Orte'} aus dem Game.log: ${txt}`,`${add.length===1?'New place':'New places'} from the Game.log: ${txt}`)});
    try{localStorage.setItem(LKEY,JSON.stringify(led));}catch(e){}
    window.dispatchEvent(new CustomEvent('sc-lp',{detail:add}));
    Cockpit.toast(T(`${add.length===1?'Neuer Ort':`${add.length} neue Orte`} aus dem Game.log: ${txt} – steht jetzt unter Fracht und auf der Karte.`,`${add.length===1?'New place':`${add.length} new places`} from the Game.log: ${txt} – now listed under Cargo and on the map.`));
    return add;}};
// Ids of the master data's places: a learned place with the same id is no new place.
const KD_IDS=new Set(LB.places.map(p=>p.id));
// Places learned earlier, so that the sessions tab finds them before the next read.
try{for(const p of (JSON.parse(localStorage.getItem(LKEY)||'null')||{}).lp||[]) if(p&&p.n&&p.sys&&!KD_IDS.has(lpId(p))) LB.places.push(lpPlace(p));}catch(e){}
function boot(){
/*SZ_JS*/
/*GL_JS*/
/*RF_JS*/
return {SZ,GL,RF};
}
function show(t){tab=t==='sessions'||t==='gamelog'?t:'rep';
  for(const k of ['rep','sessions','gamelog']) node.querySelector('#view-'+k).classList.toggle('hide',tab!==k);
  node.querySelectorAll('.ck-subtabs [data-t]').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.t===tab)));
  ({rep:X.RF,sessions:X.SZ,gamelog:X.GL})[tab].render(); summary();}
// Short reputation state for the status board of the overview (aligned organisations with rank and estimate).
// Written a moment after every interaction, because reading the logs changes the estimate later.
function summary(){clearTimeout(sumTimer); sumTimer=setTimeout(()=>{try{const d=X.RF.handyData(); if(d&&d.o) localStorage.setItem('sc_cockpit_ruf',JSON.stringify(d));}catch(e){} lastPlace();},800);}
// Ledger place of the last read session, for the overview's jump point. The sessions tab knows how an
// internal place name maps to a place (its _placeOf); the overview has no place list of its own.
function lastPlace(){try{const c=JSON.parse(localStorage.getItem('scha_sessions_cache_v2')||'null'), all=c&&typeof c==='object'?Object.values(c).filter(s=>s&&s.start):[];
    if(!all.length) return; const s=all.sort((a,b)=>String(b.start).localeCompare(String(a.start)))[0], p=s.loc&&X.SZ._placeOf?X.SZ._placeOf(s.loc.raw):null;
    localStorage.setItem('sc_cockpit_sitzung',JSON.stringify({start:s.start,loc:p?'p:'+p.id:null,locName:p?p.n:null}));}catch(e){}}
function start(el){
  const st=document.createElement('style'); st.textContent=/*CSS*/''; document.head.appendChild(st);
  node=document.createElement('div'); node.className='ck-pilot'; node.innerHTML=HEAD+/*HTML*/'';
  el.replaceChildren(node);
  // "To the phone" needs the phone module (HY) the cockpit page carries.
  const h=node.querySelector('#rf-handy'); if(h) h.hidden=typeof HY==='undefined';
  X=boot();
  node.querySelector('.ck-subtabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]'); if(b) show(b.dataset.t);});
  node.addEventListener('click',summary); node.addEventListener('change',summary);
  // Reading logs ends some time after the click: follow the sessions view as it is drawn.
  const sv=node.querySelector('#view-sessions'); if(sv) new MutationObserver(summary).observe(sv,{childList:true,subtree:true});
  summary();
}
Cockpit.register('pilot',{
  // Background reader for the overview's data sources: build the view off screen and start reading.
  bg(){if(!node) start(document.createElement('div')); X.SZ.start(); return X.SZ;},
  render(el){if(!node) start(el); else if(node.parentNode!==el) el.replaceChildren(node);
  // A jump names the tab as {tab}; an address "#/pilot/sessions" (rep, sessions, gamelog) arrives as {pane}.
  const it=Cockpit.intent; if(it&&(it.tab||it.pane)){tab=it.tab||it.pane; Cockpit.intent=null;}
  // A reputation state sent with "To the phone": the tab shows it as the state from the PC.
  if(it&&it.handy&&it.handy.kind==='ruf'){tab='rep'; Cockpit.intent=null; const bad=()=>Cockpit.toast(Cockpit.T('Der Link ist unvollständig oder beschädigt – bitte am PC neu erzeugen.','The link is incomplete or damaged – please create it again on the PC.'));
    if(typeof HY==='undefined') bad(); else HY._dec(it.handy.code).then(d=>{try{X.RF.fromHandy(d); summary();}catch(e){bad();}},bad);}
  show(tab);
  // A jump from an organisation's name: bring its card into view and mark it for a moment.
  if(it&&it.org){Cockpit.intent=null; requestAnimationFrame(()=>{const c=[...node.querySelectorAll('#view-rep [data-org]')].find(x=>x.dataset.org===it.org);
    if(!c) return; const g=c.closest('details'); if(g) g.open=true; c.scrollIntoView({block:'center'}); c.classList.add('ck-hit'); setTimeout(()=>c.classList.remove('ck-hit'),2200);});}}});
})();
"""


def pilot_script(html: str, css: str, sz_js: str, gl_js: str, rf_js: str, places: list) -> str:
    """Return the pilot area script with the reputation, sessions and Game.log tabs built in.

    Args:
        html: Markup of the panels (``SZ_HTML`` + ``GL_HTML`` + ``RF_HTML`` of the Handels-Planer).
        css: Their styles.
        sz_js: Script of the sessions tab (``SZ_JS``).
        gl_js: Script of the Game.log tab (``GL_JS``).
        rf_js: Script of the reputation tab with its table already inserted (``RF_JS``).
        places: Places of the cargo ledger, for naming the last place of a session.

    Returns:
        JavaScript source of ``bereiche/pilot.js``.

    Raises:
        ValueError: If a mark of the template is missing.
    """
    js = PILOT_JS
    for mark, value in [("/*CSS*/''", json.dumps(css, ensure_ascii=False)), ("/*HTML*/''", json.dumps(html, ensure_ascii=False)),
                        ("/*PLACES*/[]", json.dumps(places, ensure_ascii=False, separators=(",", ":"))),
                        ("/*SZ_JS*/", sz_js), ("/*GL_JS*/", gl_js), ("/*RF_JS*/", rf_js)]:
        if js.count(mark) != 1:
            raise ValueError(f"Marke {mark} fehlt in der Pilot-Vorlage")
        js = js.replace(mark, value)
    return js.strip() + "\n"


#: Workshop area with the blueprint planner and the Wikelo planner. Both are whole pages of their own
#: (one template each, with global styles and plain ids), not panels. Each one is therefore mounted from
#: its finished page into its own shadow root: styles and ids stay inside, and the page script runs with
#: a stand-in ``document`` that points at that root. Nothing in the two tools has to change for this.
WERKSTATT_JS = r"""
/* ---------- workshop: blueprint planner, Blueprint Tracker and Wikelo planner, each in its own shadow root ---------- */
(function(){
const C=Cockpit;
// Per tool: styles (with :root/html/body mapped to .sc-root), body markup, attributes of its <html>, and
// its page script as a function of the stand-in document.
const TOOLS={
/*TOOLS*/
};
// Inside the cockpit the tool's own title, language and theme switches and its links to the other tools
// are not needed; its action row (manual, what's new, tool actions) stays.
const EXTRA=`
  .sc-root{background:transparent!important;min-height:0!important;overflow:visible!important}
  .hazard,.fh .fh-eyebrow,.fh .fh-title,.fh .fh-lede,.fh .fh-navd,.fh .fh-seg,.fh #themeBtn{display:none!important}
  .fh{padding:0 0 6px!important} .fh .fh-actions{margin-top:0!important}
  .qbtn{min-width:28px!important;min-height:28px!important} input[type=checkbox],input[type=radio]{width:20px;height:20px}
  .wrap,.fhwrap,main{max-width:none!important;padding-left:0!important;padding-right:0!important}`;
let node=null, tab='bauplan';
const NAMES={bauplan:{de:'Baupläne',en:'Blueprints'},tracker:{de:'Blueprint Tracker',en:'Blueprint Tracker'},wikelo:{de:'Wikelo',en:'Wikelo'}};
const M={};
const html=document.documentElement;
// Stand-in for `document` inside a tool: lookups and listeners go to the shadow root, <html> and <body>
// are the tool's root element, everything else is the real document.
function standIn(root,el){return {
  getElementById:id=>root.getElementById(id), querySelector:s=>root.querySelector(s), querySelectorAll:s=>root.querySelectorAll(s),
  addEventListener:(t,f,o)=>root.addEventListener(t,f,o), removeEventListener:(t,f,o)=>root.removeEventListener(t,f,o),
  createElement:t=>document.createElement(t), createElementNS:(n,t)=>document.createElementNS(n,t),
  createTextNode:t=>document.createTextNode(t), createDocumentFragment:()=>document.createDocumentFragment(),
  get documentElement(){return el;}, get body(){return el;}, get head(){return document.head;},
  get activeElement(){return root.activeElement;}, readyState:'complete',
  get title(){return document.title;}, set title(v){}, get hidden(){return document.hidden;}, get visibilityState(){return document.visibilityState;}};}
// The tool follows the cockpit: theme as an attribute on its root, language through its own switch
// (so its script redraws and remembers the language as usual).
function follow(key){const m=M[key]; if(!m||m.failed) return;
  m.el.setAttribute('data-theme',html.getAttribute('data-theme')||'dark');
  const want=C.lang(), cur=(m.el.getAttribute('data-lang')||m.el.getAttribute('lang')||'de').slice(0,2);
  if(cur!==want){const b=m.root.querySelector(`.fh-seg [data-lang="${want}"]`); if(b) b.click();}}
function mount(key){const t=TOOLS[key], host=node.querySelector(`[data-tool="${key}"]`), root=host.attachShadow({mode:'open'});
  const st=document.createElement('style'); st.textContent=t.css+EXTRA; root.appendChild(st);
  const el=document.createElement('div'); el.className='sc-root'; for(const k in t.attrs) el.setAttribute(k,t.attrs[k]);
  el.setAttribute('data-theme',html.getAttribute('data-theme')||'dark'); el.innerHTML=t.html; root.appendChild(el);
  M[key]={root,el};
  try{t.boot(standIn(root,el)); C.toolNames(root,key,NAMES[key]);}
  catch(e){M[key].failed=true; console.error(e);
    el.innerHTML=`<p style="color:var(--muted);padding:20px 4px">${C.esc(C.T('Dieses Werkzeug ließ sich hier nicht starten:','This tool could not be started here:'))} ${C.esc(e.message)}. <a href="${C.esc(t.url)}" target="_blank" rel="noopener" style="color:var(--accent2)">${C.esc(C.T('Im bisherigen Tool öffnen ↗','Open in the existing tool ↗'))}</a></p>`;}
  follow(key);}
function show(k){tab=TOOLS[k]?k:'bauplan';
  node.querySelectorAll('[data-tool]').forEach(h=>{h.hidden=h.dataset.tool!==tab;});
  node.querySelectorAll('.ck-subtabs [data-t]').forEach(b=>b.setAttribute('aria-selected',String(b.dataset.t===tab)));
  if(!M[tab]) mount(tab); else follow(tab);}
function start(el){
  node=document.createElement('div'); node.className='ck-werk';
  node.innerHTML=`${Cockpit.head(['Werkstatt','Workshop'],['Baupläne, welche Mission sie gibt, und der Tauschhandel bei Wikelo: was du brauchst, was du hast, was noch fehlt.','Blueprints, which mission gives them, and the trade with Wikelo: what you need, what you have, what is still missing.'],['Werkstatt: Baupläne und Wikelo','Workshop: blueprints and Wikelo'])}
    <div class="ck-subtabs" role="tablist" aria-label="Werkstatt / Workshop">
      <button type="button" role="tab" data-t="bauplan"><span class="de">Baupläne</span><span class="en">Blueprints</span></button>
      <button type="button" role="tab" data-t="tracker">Blueprint Tracker</button>
      <button type="button" role="tab" data-t="wikelo">Wikelo</button></div>
    <div data-tool="bauplan"></div><div data-tool="tracker" hidden></div><div data-tool="wikelo" hidden></div>`;
  el.replaceChildren(node);
  node.querySelector('.ck-subtabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]'); if(b) show(b.dataset.t);});
  // The theme button of the cockpit does not redraw the areas; follow the attribute directly.
  new MutationObserver(()=>{for(const k in M) follow(k);}).observe(html,{attributes:true,attributeFilter:['data-theme']});
}
Cockpit.register('werkstatt',{render(el){if(!node) start(el); else if(node.parentNode!==el) el.replaceChildren(node);
  // A jump names the tool as {tool}; an address "#/werkstatt/<tool>" arrives as {pane}.
  const it=Cockpit.intent; if(it&&(it.tool||it.pane)){tab=it.tool||it.pane; Cockpit.intent=null;}
  show(tab); for(const k in M) follow(k);}});
})();
"""


def werkstatt_script(tools: dict[str, dict]) -> str:
    """Return the workshop area script with the given tool pages built in.

    Args:
        tools: Tool key -> ``{"css", "html", "attrs", "js", "url"}`` as produced by the build.

    Returns:
        JavaScript source of ``bereiche/werkstatt.js``.

    Raises:
        ValueError: If the template mark is missing.
    """
    dump = lambda v: json.dumps(v, ensure_ascii=False)  # noqa: E731
    parts = [f"{key}:{{css:{dump(t['css'])},html:{dump(t['html'])},attrs:{dump(t['attrs'])},url:{dump(t['url'])},\n"
             f"boot:function(document){{\n{t['js']}\n}}}}" for key, t in tools.items()]
    if WERKSTATT_JS.count("/*TOOLS*/") != 1:
        raise ValueError("Marke /*TOOLS*/ fehlt in der Werkstatt-Vorlage")
    return WERKSTATT_JS.replace("/*TOOLS*/", ",\n".join(parts)).strip() + "\n"


def tool_script(key: str, tool: dict) -> str:
    """Return the script of one whole tool; the shell loads it on first use and mounts it in a shadow root.

    Args:
        key: Tool key (file ``bereiche/tool_<key>.js``).
        tool: ``{"css", "html", "attrs", "js", "url", "ext"}`` as produced by the build.

    Returns:
        JavaScript source that puts the tool into ``Cockpit.TOOLS``.
    """
    dump = lambda v: json.dumps(v, ensure_ascii=False)  # noqa: E731
    return (f"/* ---------- whole tool for the cockpit: {key} ---------- */\n"
            f"Cockpit.TOOLS[{dump(key)}]={{css:{dump(tool['css'])},html:{dump(tool['html'])},attrs:{dump(tool['attrs'])},"
            f"url:{dump(tool['url'])},ext:{dump(tool.get('ext', []))},\n"
            f"boot:function(document,location,history){{\n{tool['js']}\n}}}};\n")


#: Guides area: the index of the guide site in a shadow root (its cards, in its own styles), and a reader
#: that shows a chosen guide inside the cockpit. Guides are documents, so the reader is a frame on the
#: published guide page; flyers and PDFs open in a new tab.
GUIDES_JS = r"""
/* ---------- guides: index of the guide site and a reader (source: sc-guides) ---------- */
(function(){
const C=Cockpit, T=C.T, html=document.documentElement;
const PAGE={css:/*CSS*/'',html:/*HTML*/'',attrs:/*ATTRS*/{},url:/*URL*/''};
// The index's own header (title, language and theme switches) is replaced by the cockpit's.
const EXTRA=`.sc-root{background:transparent!important;min-height:0!important}
  header,.hazard{display:none!important} .wrap,main{max-width:none!important;padding-left:0!important;padding-right:0!important}`;
let node=null, el=null, open=null;
// The index follows language and theme through the attributes its styles look at.
function follow(){if(!el) return; el.setAttribute('data-theme',html.getAttribute('data-theme')||'dark');
  if(C.lang()==='en'){el.setAttribute('data-lang','en'); el.setAttribute('lang','en');} else {el.removeAttribute('data-lang'); el.setAttribute('lang','de');}
  // Cards with an English twin (data-en, e.g. the cockpit flyer) point to the file of the chosen language.
  for(const a of el.querySelectorAll('a[data-en]')){if(!a.dataset.de) a.dataset.de=a.getAttribute('href');
    a.setAttribute('href',C.lang()==='en'?a.dataset.en:a.dataset.de);}}
// Reader: the chosen guide in a frame, with the way back and the way out next to its title.
// The address carries the language: every guide remembers its own and would open in German otherwise.
const inLang=u=>/^https:\/\/jaegerfeld\.github\.io\/sc-guides\/[^?#]+$/.test(u)?u+'?lang='+C.lang():u;
function reader(){const r=node.querySelector('.ck-reader'), idx=node.querySelector('[data-idx]');
  idx.hidden=!!open; r.hidden=!open; if(!open){r.innerHTML=''; return;}
  const url=inLang(open.url), title=Array.isArray(open.title)?T(...open.title):open.title;
  if(r.dataset.url!==url){r.dataset.url=url;
    r.innerHTML=`<div class="ck-readbar"><button type="button" class="btn" data-back>← <span class="de">Alle Guides</span><span class="en">All guides</span></button>
      <b></b><a class="btn" target="_blank" rel="noopener"><span class="de">In neuem Tab</span><span class="en">In a new tab</span> <span aria-hidden="true">↗</span></a></div>
      <iframe referrerpolicy="no-referrer"></iframe>`;
    r.querySelector('b').textContent=title; r.querySelector('a').href=url;
    const f=r.querySelector('iframe'); f.title=title; f.src=url;}}
function start(host){
  node=document.createElement('div'); node.className='ck-guides';
  node.innerHTML=`${Cockpit.head('Guides',['Feldhandbücher und Flyer; ein Klick auf eine Karte öffnet den Guide.','Field handbooks and flyers; a click on a card opens the guide.'],['Guides','Guides'])}
    <div data-idx></div><div class="ck-reader" hidden></div>`;
  host.replaceChildren(node);
  const root=node.querySelector('[data-idx]').attachShadow({mode:'open'});
  const st=document.createElement('style'); st.textContent=PAGE.css+EXTRA; root.appendChild(st);
  el=document.createElement('div'); el.className='sc-root'; for(const k in PAGE.attrs) el.setAttribute(k,PAGE.attrs[k]);
  el.innerHTML=PAGE.html; root.appendChild(el);
  // The index also lists the planners; inside the cockpit they are the areas of the sidebar.
  for(const h of el.querySelectorAll('h2')) if(/Planer|Planners|Tools/.test(h.textContent)){h.hidden=true; if(h.nextElementSibling) h.nextElementSibling.hidden=true;}
  // Guide pages open in the reader; everything else (flyers, PDFs, other sites) leaves in a new tab.
  root.addEventListener('click',e=>{const a=e.target.closest('a[href]'); if(!a) return;
    const u=a.href; if(/^https:\/\/jaegerfeld\.github\.io\/sc-guides\/[^/?#]+\.html$/.test(u)){e.preventDefault();
      const h=a.querySelector('h3')||a, part=k=>(h.querySelector(k)||h).textContent.trim(); open={url:u,title:[part('.de'),part('.en')]}; reader(); node.querySelector('[data-back]').focus(); window.scrollTo({top:0});}
    else {a.target='_blank'; a.rel='noopener';}});
  node.querySelector('.ck-reader').addEventListener('click',e=>{if(e.target.closest('[data-back]')){open=null; reader(); window.scrollTo({top:0});}});
  new MutationObserver(follow).observe(html,{attributes:true,attributeFilter:['data-theme']});
}
Cockpit.register('guides',{render(host){if(!node) start(host); else if(node.parentNode!==host) host.replaceChildren(node);
  // A guide handed over by the overview ("Guide zum Ort") opens in the reader.
  const it=C.intent; if(it&&it.guide){C.intent=null; open=it.guide;}
  follow(); reader();}});
})();
"""


def guides_script(page: dict) -> str:
    """Return the guides area script with the index page of the guide site built in.

    Args:
        page: ``{"css", "html", "attrs", "url"}`` of the index page, as produced by the build.

    Returns:
        JavaScript source of ``bereiche/guides.js``.

    Raises:
        ValueError: If a mark of the template is missing.
    """
    js = GUIDES_JS
    for mark, key in [("/*CSS*/''", "css"), ("/*HTML*/''", "html"), ("/*ATTRS*/{}", "attrs"), ("/*URL*/''", "url")]:
        if js.count(mark) != 1:
            raise ValueError(f"Marke {mark} fehlt in der Guides-Vorlage")
        js = js.replace(mark, json.dumps(page[key], ensure_ascii=False))
    return js.strip() + "\n"


def scripts() -> dict[str, str]:
    """Return the area scripts with the tool addresses filled in.

    Returns:
        Area key -> JavaScript source of ``bereiche/<key>.js``.
    """
    out = {}
    for key, js in BEREICHE.items():
        for name, url in URL.items():
            js = js.replace(f"__{name}__", url)
        out[key] = js.strip() + "\n"
    return out
