# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/sc-cockpit
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       26.11.2026
# Geändert:       28.12.2026 (Sicherungsordner, Verlauf, Prüfsumme für die Automatik je Server)
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Die Sicherungsdatei des Cockpits als ``window.SCBackup``: eine JSON-Datei
#   mit allem, was der Spieler in den Bereichen angelegt hat (Entscheidung C5,
#   26.11.2026). Sie trägt die Daten von der Online-Version ins Offline-Paket,
#   auf einen zweiten Rechner oder in einen anderen Browser, denn jede dieser
#   Stellen hat ihren eigenen Browser-Speicher.
#
#   Gesichert wird, was sich nicht neu holen lässt: Flotte, Bestückungen,
#   Merker, Fracht-Logbuch mit Notizen, Ruf-Abgleiche, Auswahl und Bestand der
#   Werkstatt, Merkliste des Schiffskaufs. NICHT gesichert werden
#   Zwischenspeicher (Preisdaten, gelesene Sitzungen – die enthalten Server-
#   Adressen aus den Spiel-Logs und lassen sich neu einlesen) und Sprache,
#   Hell/Dunkel sowie die eingeklappte Leiste, weil die zum Gerät gehören.
#
#   Einlesen ersetzt: Danach steht in jedem gesicherten Schlüssel der Stand der
#   Datei; was die Datei nicht enthält, ist leer. Der Stand davor bleibt als
#   ein Rückweg im Browser liegen (oder wird als Datei gespeichert, wenn der
#   Speicher dafür nicht reicht).
#
#   Sicherungsordner (ab 0.51.0, Chrome/Edge): Der Spieler kann einen Ordner
#   wählen (gemerkt in IndexedDB). Dort liegt immer die neueste Sicherung als
#   SC_Cockpit_Sicherung.json, dazu Verlauf\SC_Cockpit_Sicherung_<Zeit>.json
#   (die letzten VERLAUF_MAX). Die Prüfsumme der gesicherten Schlüssel und der
#   Zeitpunkt der zuletzt geladenen oder geschriebenen Datei (sync) sagen der
#   Automatik, ob hier seit dem letzten Abgleich etwas geändert wurde und ob die
#   Datei neuer ist (Konzept_Sicherung_Ort_und_Automatik v0.1, E1–E6).
# =============================================================================
"""Backup file of the cockpit: everything the player created, as one JSON file."""
from __future__ import annotations

#: Backup API as ``window.SCBackup``; runs before the cockpit shell.
SICHERUNG_JS = r"""
/* ===== Backup file (cockpit_sicherung.py) ===== */
window.SCBackup=(function(){
  const APP='sc-cockpit-sicherung', PREV='sc_cockpit_vorher';
  // What a backup holds: section -> storage keys of the tool that owns them. Values are kept as the raw
  // strings the tools wrote, so a backup never depends on their inner format.
  const GROUPS=[
    {id:'flotte',de:'Flotte',en:'Fleet',keys:['sc_flotte_v1']},
    {id:'fit',de:'Bestückungen',en:'Loadouts',keys:['scsk_kp']},
    {id:'merker',de:'Merker',en:'Reminders',keys:['sc_merker_v1']},
    {id:'fracht',de:'Fracht-Logbuch mit Notizen',en:'Cargo ledger with notes',keys:['scha_ledger_v1','sc_handel_ship']},
    {id:'ruf',de:'Ruf',en:'Reputation',keys:['scha_rep_v1','scha_rep_hide','scha_rep_gclosed','scha_rep_view','scha_rep_sort','scha_rep_texts','sc_cockpit_ruf']},
    {id:'bauplan',de:'Baupläne',en:'Blueprints',keys:['scbp_sel','scbp_stock','scbp_owned','scbp_ownmeta','scbp_onlysel']},
    {id:'tracker',de:'Blueprint Tracker (Merkliste)',en:'Blueprint Tracker (my list)',keys:['scbt_list_v1','scbt_log_v1','scbt_view','scbt_onlymis']},
    {id:'wikelo',de:'Wikelo',en:'Wikelo',keys:['sc_wikelo_inv_v1','sc_wikelo_acq_v1','sc_wikelo_pref_v1']},
    {id:'kauf',de:'Schiffskauf (Merkliste, Filter)',en:'Ship purchase (wish list, filters)',keys:['scsk_state']}];
  const KEYS=GROUPS.flatMap(g=>g.keys);
  const get=k=>{try{return localStorage.getItem(k);}catch(e){return null;}};
  const parse=s=>{try{return JSON.parse(s);}catch(e){return null;}};
  // Everything of this browser that belongs into a backup: {key: raw string}.
  function collect(){const data={}; for(const k of KEYS){const v=get(k); if(v!==null) data[k]=v;} return data;}
  function file(version){return {app:APP,v:1,saved:new Date().toISOString(),cockpit:version||'',data:collect()};}
  // Check a parsed file; returns its data or throws Error('format').
  function check(o){if(!o||o.app!==APP||o.v!==1||!o.data||typeof o.data!=='object') throw new Error('format');
    const data={}; for(const k of KEYS) if(typeof o.data[k]==='string') data[k]=o.data[k]; return data;}
  // What a data set holds, one short fact per section (German, English); empty sections say so.
  function describe(data){const n=(de1,deN,en1,enN)=>c=>[`${c} ${c===1?de1:deN}`,`${c} ${c===1?en1:enN}`];
    const count={
      flotte:d=>{const o=parse(d.sc_flotte_v1), c=o&&Array.isArray(o.ships)?o.ships.length:0; return c?n('Schiff','Schiffe','ship','ships')(c):null;},
      fit:d=>{const o=parse(d.scsk_kp), c=o&&o.fit?Object.keys(o.fit).length:0; return c?n('Schiff mit eigener Bestückung','Schiffe mit eigener Bestückung','ship with its own loadout','ships with their own loadout')(c):null;},
      merker:d=>{const o=parse(d.sc_merker_v1), a=o&&Array.isArray(o.items)?o.items:[]; const op=a.filter(m=>!m.done).length;
        return a.length?[`${op} offen, ${a.length-op} erledigt`,`${op} open, ${a.length-op} done`]:null;},
      fracht:d=>{const o=parse(d.scha_ledger_v1); if(!o) return null; const st=Array.isArray(o.stock)?o.stock:[], scu=st.reduce((a,p)=>a+(+p.z||0)*(+p.n||0),0), nt=o.notes?Object.keys(o.notes).length:0;
        return st.length||nt?[`${scu} SCU in ${st.length} Posten, ${nt} ${nt===1?'Notiz':'Notizen'}`,`${scu} SCU in ${st.length} posts, ${nt} ${nt===1?'note':'notes'}`]:null;},
      ruf:d=>{const o=parse(d.scha_rep_v1), c=o&&o.orgs?Object.values(o.orgs).filter(x=>x&&x.cals&&x.cals.length).length:0; return c?n('Organisation abgeglichen','Organisationen abgeglichen','organisation aligned','organisations aligned')(c):null;},
      bauplan:d=>{const s=parse(d.scbp_sel), c=s?Object.keys(s).length:0, b=parse(d.scbp_stock), cb=b?Object.keys(b).length:0;
        return c||cb?[`${c} gewählt, Bestand zu ${cb} ${cb===1?'Material':'Materialien'}`,`${c} selected, stock of ${cb} ${cb===1?'material':'materials'}`]:null;},
      tracker:d=>{const o=parse(d.scbt_list_v1), m=o&&o.mis?Object.keys(o.mis).length:0, w=o&&o.want?Object.keys(o.want).length:0;
        return m||w?[`${m} ${m===1?'Mission':'Missionen'}, ${w} Wunsch-${w===1?'Bauplan':'Baupläne'}`,`${m} ${m===1?'mission':'missions'}, ${w} wanted ${w===1?'blueprint':'blueprints'}`]:null;},
      wikelo:d=>{const o=parse(d.sc_wikelo_inv_v1), c=o?Object.keys(o).length:0, a=parse(d.sc_wikelo_acq_v1), ca=a?(Array.isArray(a)?a.length:Object.keys(a).length):0;
        return c||ca?[`Bestand zu ${c} ${c===1?'Ressource':'Ressourcen'}, ${ca} erworben`,`stock of ${c} ${c===1?'resource':'resources'}, ${ca} acquired`]:null;},
      kauf:d=>d.scsk_state?['vorhanden','present']:null};
    return GROUPS.map(g=>({id:g.id,de:g.de,en:g.en,fact:count[g.id](data)}));}
  // Replace this browser's state with a data set. The state before is kept for one way back; returns
  // 'slot' if it sits in the browser, or the previous state as text if the storage had no room for it
  // (the caller then saves it as a file).
  function apply(data){const before=JSON.stringify({saved:new Date().toISOString(),data:collect()}); let kept='slot';
    try{localStorage.setItem(PREV,before);}catch(e){kept=before;}
    for(const k of KEYS){try{if(typeof data[k]==='string') localStorage.setItem(k,data[k]); else localStorage.removeItem(k);}catch(e){throw new Error('storage');}}
    return kept;}
  // The state kept before the last import, or null.
  function previous(){const o=parse(get(PREV)); return o&&o.data?o:null;}
  function restore(){const p=previous(); if(!p) return false;
    for(const k of KEYS){try{if(typeof p.data[k]==='string') localStorage.setItem(k,p.data[k]); else localStorage.removeItem(k);}catch(e){return false;}}
    try{localStorage.removeItem(PREV);}catch(e){} return true;}
  // ---- backup folder (Chrome/Edge): newest file + history, remembered handle, checksum of the state ----
  const LATEST='SC_Cockpit_Sicherung.json', HIST='Verlauf', HIST_MAX=20, SYNC='sc_cockpit_bksync';
  // Checksum of a data set (keys in fixed order), to tell whether the state changed since the last sync. Keys the
  // cockpit rebuilds by itself (DERIVED: the reputation summary, rewritten with a new time every few seconds) stay
  // out, or every state would count as changed.
  const DERIVED=new Set(['sc_cockpit_ruf']);
  function sum(data){const s=KEYS.filter(k=>!DERIVED.has(k)).map(k=>k+'\u0001'+(typeof data[k]==='string'?data[k]:'')).join('\u0002');
    let a=5381,b=52711; for(let i=0;i<s.length;i++){const c=s.charCodeAt(i); a=((a<<5)+a)^c; b=((b<<5)+b)^c;}
    return (a>>>0).toString(36)+(b>>>0).toString(36)+s.length.toString(36);}
  const sync=()=>{const o=parse(get(SYNC)); return o&&typeof o==='object'?o:null;};
  function setSync(hash,saved){try{localStorage.setItem(SYNC,JSON.stringify({hash,saved,t:new Date().toISOString()}));}catch(e){}}
  // Changed here since the last load or save? Without any sync: changed if there is anything to lose.
  function changedHere(){const s=sync(), d=collect(); return s?s.hash!==sum(d):Object.keys(d).length>0;}
  const idb=()=>new Promise((ok,no)=>{const r=indexedDB.open('sc_cockpit_bk',1); r.onupgradeneeded=()=>r.result.createObjectStore('h');
    r.onsuccess=()=>ok(r.result); r.onerror=()=>no(r.error);});
  async function dirGet(){try{const db=await idb(); return await new Promise(ok=>{const q=db.transaction('h').objectStore('h').get('dir'); q.onsuccess=()=>ok(q.result||null); q.onerror=()=>ok(null);});}catch(e){return null;}}
  async function dirSet(h){const db=await idb(); await new Promise((ok,no)=>{const tx=db.transaction('h','readwrite'); tx.objectStore('h').put(h,'dir'); tx.oncomplete=ok; tx.onerror=()=>no(tx.error);});}
  async function dirPerm(h,ask){if(!h) return false; try{let p=await h.queryPermission({mode:'readwrite'}); if(p!=='granted'&&ask) p=await h.requestPermission({mode:'readwrite'}); return p==='granted';}catch(e){return false;}}
  const canDir=()=>typeof window.showDirectoryPicker==='function';
  const stamp=d=>d.toISOString().slice(0,19).replace('T','_').replace(/:/g,'');
  async function put(dir,name,text){const fh=await dir.getFileHandle(name,{create:true}); const w=await fh.createWritable(); await w.write(text); await w.close();}
  // Write a backup into the folder: newest file (the browser swaps it in when the writer closes) and a copy in the
  // history; keeps the last HIST_MAX. prefix names the history copy (also for "state before loading").
  async function writeDir(dir,version,prefix){const f=file(version), text=JSON.stringify(f,null,1);
    if(!prefix) await put(dir,LATEST,text);
    const h=await dir.getDirectoryHandle(HIST,{create:true}); await put(h,`${prefix||'SC_Cockpit_Sicherung'}_${stamp(new Date(f.saved))}.json`,text);
    const names=[]; for await (const [n,e] of h.entries()) if(e.kind==='file'&&/^SC_Cockpit_Sicherung_.*\.json$/.test(n)) names.push(n);
    names.sort(); for(const n of names.slice(0,Math.max(0,names.length-HIST_MAX))){try{await h.removeEntry(n);}catch(e){}}
    if(!prefix) setSync(sum(f.data),f.saved);
    return f;}
  // The newest backup in the folder: {saved, data} or null (none, unreadable, not a backup).
  async function readDir(dir){const r=await peekDir(dir); return r.state==='ok'?r:null;}
  // The same with the reason: {state:'none'} (no file yet), {state:'bad'} (unreadable or not a backup – never
  // write over it), {state:'ok', saved, data}.
  async function peekDir(dir){let fh; try{fh=await dir.getFileHandle(LATEST);}catch(e){return {state:e&&e.name==='NotFoundError'?'none':'bad'};}
    try{const o=JSON.parse(await (await fh.getFile()).text()); return {state:'ok',saved:o.saved||'',data:check(o)};}catch(e){return {state:'bad'};}}
  // After taking over a file: the state here equals it.
  function synced(data,saved){setSync(sum(data),saved);}
  return {APP,GROUPS,KEYS,collect,file,check,describe,apply,previous,restore,
    LATEST,HIST,HIST_MAX,sum,sync,setSync,changedHere,dirGet,dirSet,dirPerm,canDir,writeDir,readDir,peekDir,synced};
})();
"""
