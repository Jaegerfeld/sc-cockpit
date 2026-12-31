# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/sc-cockpit
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       15.12.2026
# Geändert:       31.12.2026 (ZIP herunterladen/übernehmen, Vorgabebilder der Schiffe)
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Eigene Bilder des Spielers als ``window.SCBilder``: Ein Klick auf ein
#   Schiffsbild (Übersicht, Flotte) oder auf den Bildknopf einer Kachel öffnet
#   einen Dialog, in dem man ein Bild wählt, einfügt oder hineinzieht.
#
#   Jedes Bild liegt an zwei Stellen. Im Browser (IndexedDB), damit es beim
#   Öffnen sofort da ist, denn die Erlaubnis für einen Ordner gilt nach einem
#   Neustart oft nicht mehr. Und als Datei in einem Ordner, den der Spieler
#   wählt und jederzeit wechseln kann; daraus holen sich auch die Offline-Kopie,
#   ein anderer Browser oder ein zweiter Rechner die Bilder zurück. Der Datei-
#   name nennt Schiff und Kennung, eine eigene Liste braucht es deshalb nicht:
#   „Schiff_Argo MOLE__mole.jpg“, „Kachel_Erkul__erkul.jpg“.
#
#   Andere Skripte (auch der Komponenten-Planer aus dem Schiffskauf-Planer)
#   brauchen nur ``SCBilder.url(ref)`` und ``SCBilder.attr(ref)``; ein Klick auf
#   ein Element mit diesem Attribut öffnet den Dialog. Nach jeder Änderung
#   meldet ``sc:bilder`` am Dokument, dass neu zu zeichnen ist.
# =============================================================================
"""The player's own pictures: dialog, browser store and picture folder."""
from __future__ import annotations

#: Styles of the dialog and of picture buttons.
BILDER_CSS = r"""
/* ===== Own pictures (cockpit_bilder.py) ===== */
.scp-prev{display:grid;place-items:center;min-height:170px;border:2px dashed var(--line);border-radius:12px;background:var(--panel2);overflow:hidden;color:var(--muted);text-align:center;padding:10px;font-size:14.5px}
.scp-prev.has{padding:0;border-style:solid} .scp-prev.over{border-color:var(--accent)}
.scp-prev img{display:block;width:100%;max-height:320px;object-fit:contain}
.scp-acts{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0} .scp-acts .btn,.scp-store .btn{min-height:44px}
.scp-say{min-height:1.4em}
.ck-bkbody .scp-say.bad{color:var(--bad)}
.scp-store{border-top:1px solid var(--line);margin-top:4px} .scp-row{display:flex;flex-wrap:wrap;gap:8px}
.scp-btn{position:relative;display:block;width:100%;padding:0;border:0;background:none;color:inherit;font:inherit;cursor:pointer;text-align:center}
.scp-btn:focus-visible{outline:3px solid var(--accent);outline-offset:2px;border-radius:10px}
.scp-tag{position:absolute;right:8px;bottom:8px;padding:4px 9px;border-radius:7px;background:rgba(5,9,14,.82);color:#fff;font-size:12.5px;line-height:1.3;border:1px solid rgba(255,255,255,.25)}
.scp-btn:hover .scp-tag{border-color:var(--accent)}
"""

#: Picture API as ``window.SCBilder``; runs before the cockpit shell.
BILDER_JS = r"""
/* ===== Own pictures (cockpit_bilder.py) ===== */
window.SCBilder=(function(){
  // ref: {kind:'Schiff'|'Kachel', id, model}. Record: {key, kind, id, model, blob, t, dirty} or {key, …, del:true, t}.
  // t = time of the last change (the file's own time once it is written); dirty = not in the folder yet.
  const DBN='sc_bilder_v1', MAX=1280, NAME=/^(Schiff|Kachel)_(.+?)(?:__(.+))?\.(?:jpe?g|png|webp)$/i;
  const DIRS=typeof window.showDirectoryPicker==='function';
  const en=()=>document.documentElement.lang==='en', T=(d,e)=>en()?e:d;
  const esc=s=>String(s==null?'':s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
  const norm=s=>String(s||'').toLowerCase().replace(/[^a-z0-9]+/g,'');
  const keyOf=r=>r.kind+':'+(r.id?r.id:'m:'+norm(r.model));
  const fileOf=r=>`${r.kind}_${String(r.model||'').replace(/[\\/:*?"<>|]+/g,' ').trim()}${r.id?'__'+encodeURIComponent(r.id).replace(/\*/g,'%2A'):''}.jpg`;
  const refOf=name=>{const m=NAME.exec(name); if(!m) return null; let id=m[3]||''; try{id=decodeURIComponent(id);}catch(e){}
    return {kind:m[1][0].toUpperCase()+m[1].slice(1).toLowerCase(),id,model:m[2]};};
  const REC=new Map(), URLS=new Map(), VOR={};
  let DIR=null, PERM=false, DIRERR='', dlg=null, cur=null, busy=null, dbp=null;

  /* ---------- browser store ---------- */
  function db(){return dbp||(dbp=new Promise((ok,no)=>{const r=indexedDB.open(DBN,1);
    r.onupgradeneeded=()=>{r.result.createObjectStore('b',{keyPath:'key'}); r.result.createObjectStore('h');};
    r.onsuccess=()=>ok(r.result); r.onerror=()=>no(r.error);}));}
  async function tx(store,mode,fn){const d=await db(); return new Promise((ok,no)=>{const t=d.transaction(store,mode), q=fn(t.objectStore(store));
    t.oncomplete=()=>ok(q&&q.result); t.onerror=t.onabort=()=>no(t.error);});}
  // The address of an unchanged picture stays valid: images on the page may still be loading from it.
  function keep(rec){const o=REC.get(rec.key), u=URLS.get(rec.key); if(u&&o&&o.blob===rec.blob){REC.set(rec.key,rec); return;}
    if(u) URL.revokeObjectURL(u); URLS.delete(rec.key); REC.set(rec.key,rec); if(rec.blob) URLS.set(rec.key,URL.createObjectURL(rec.blob));}
  function drop(key){const u=URLS.get(key); if(u) URL.revokeObjectURL(u); URLS.delete(key); REC.delete(key);}
  const put=async rec=>{await tx('b','readwrite',s=>s.put(rec)); keep(rec);};
  const del=async key=>{await tx('b','readwrite',s=>s.delete(key)); drop(key);};
  const chan=typeof BroadcastChannel==='function'?new BroadcastChannel(DBN):null;
  const tell=far=>{document.dispatchEvent(new CustomEvent('sc:bilder')); if(far!==false&&chan) chan.postMessage(1);};
  async function load(){const all=await tx('b','readonly',s=>s.getAll())||[]; for(const k of [...REC.keys()]) drop(k); all.forEach(keep);}

  /* ---------- picture folder ---------- */
  const write=async rec=>{const h=await DIR.getFileHandle(fileOf(rec),{create:true}), w=await h.createWritable(); await w.write(rec.blob); await w.close();
    await put({...rec,t:(await h.getFile()).lastModified,dirty:false});};
  // Folder and browser brought to the same state: the newer picture wins, a removed one is removed, nothing else is touched.
  async function syncNow(){if(!DIR||!PERM) return false; let ch=false; DIRERR='';
    try{const seen=new Set();
      for await(const [name,h] of DIR.entries()){if(h.kind!=='file') continue; const ref=refOf(name); if(!ref) continue;
        const key=keyOf(ref), rec=REC.get(key), f=await h.getFile(); if(seen.has(key)) continue; seen.add(key);
        if(rec&&f.lastModified<=rec.t){if(rec.del){await DIR.removeEntry(name); await del(key); ch=true;} else if(rec.dirty) await write(rec); continue;}
        const blob=new Blob([await f.arrayBuffer()],{type:f.type||'image/jpeg'}); await put({...ref,key,blob,t:f.lastModified,dirty:false}); ch=true;}
      for(const rec of [...REC.values()]) if(!seen.has(rec.key)){if(rec.del) await del(rec.key); else await write(rec);}
    }catch(e){DIRERR=(e&&e.name)||'Error'; if(DIRERR==='NotAllowedError') PERM=false;}
    if(ch) tell(); return !DIRERR;}
  const sync=()=>busy=(busy||Promise.resolve()).then(syncNow,syncNow);
  async function pickDir(){const d=await window.showDirectoryPicker({id:'sc-bilder',mode:'readwrite',startIn:'pictures'});
    DIR=d; PERM=true; await tx('h','readwrite',s=>s.put(d,'dir')); return sync();}
  async function allow(){try{PERM=(await DIR.requestPermission({mode:'readwrite'}))==='granted';}catch(e){PERM=false;} return PERM?sync():false;}

  /* ---------- assigning ---------- */
  // Any picture the browser can read, as JPEG of at most MAX px width; the original stays untouched.
  async function shrink(file){const b=await createImageBitmap(file), k=Math.min(1,MAX/b.width,MAX/b.height), c=document.createElement('canvas');
    c.width=Math.max(1,Math.round(b.width*k)); c.height=Math.max(1,Math.round(b.height*k)); const x=c.getContext('2d');
    x.fillStyle='#0b1016'; x.fillRect(0,0,c.width,c.height); x.drawImage(b,0,0,c.width,c.height); b.close();
    return new Promise((ok,no)=>c.toBlob(r=>r?ok(r):no(new Error('encode')),'image/jpeg',.87));}
  async function assign(ref,file){const blob=await shrink(file); await put({kind:ref.kind,id:ref.id||'',model:ref.model,key:keyOf(ref),blob,t:Date.now(),dirty:true}); tell(); if(DIR&&PERM) await sync();}
  async function clear(ref){const key=keyOf(ref); await put({kind:ref.kind,id:ref.id||'',model:ref.model,key,del:true,t:Date.now()}); tell(); if(DIR&&PERM) await sync();}
  const own=ref=>URLS.get(keyOf(ref))||null;
  // Own picture of this ship, else the newest one of another ship of the same model, else the cockpit's default.
  function url(ref){const u=own(ref); if(u||!ref.model) return u; const n=norm(ref.model); let best=null;
    for(const r of REC.values()) if(r.blob&&r.kind===ref.kind&&norm(r.model)===n&&(!best||r.t>best.t)) best=r;
    return best?URLS.get(best.key):ref.kind==='Schiff'&&VOR[n]||null;}
  const isDefault=ref=>{const u=url(ref); return !!u&&u===(ref.kind==='Schiff'&&VOR[norm(ref.model)]);};
  // Default pictures {model key: data URI} from bereiche/schiffsbilder.js; they are never written or downloaded.
  function vorgabe(m){Object.assign(VOR,m||{}); tell(false);}
  const attr=ref=>`data-scp="${esc(JSON.stringify([ref.kind,ref.id||'',ref.model||'',ref.name||'']))}"`;

  /* ---------- all pictures as one ZIP file (to pass them on) ---------- */
  // Stored ZIP (no compression: the pictures are JPEG already), names as in the picture folder.
  const CRC=(()=>{const t=new Uint32Array(256); for(let n=0;n<256;n++){let c=n; for(let k=0;k<8;k++) c=c&1?0xEDB88320^(c>>>1):c>>>1; t[n]=c>>>0;} return t;})();
  const crc=b=>{let c=0xFFFFFFFF; for(let i=0;i<b.length;i++) c=CRC[(c^b[i])&255]^(c>>>8); return (c^0xFFFFFFFF)>>>0;};
  function zip(files){const enc=new TextEncoder(), parts=[], cen=[]; let off=0;
    for(const f of files){const nm=enc.encode(f.name), d=new Date(f.t||Date.now());
      const tm=(d.getHours()<<11)|(d.getMinutes()<<5)|(d.getSeconds()>>1), dt=((Math.max(1980,d.getFullYear())-1980)<<9)|((d.getMonth()+1)<<5)|d.getDate();
      const h=(sig,cent)=>{const b=new DataView(new ArrayBuffer(cent?46:30)); let i=0; const w2=v=>{b.setUint16(i,v,true);i+=2;}, w4=v=>{b.setUint32(i,v>>>0,true);i+=4;};
        w4(sig); if(cent) w2(20); w2(20); w2(0x0800); w2(0); w2(tm); w2(dt); w4(f.crc); w4(f.data.length); w4(f.data.length); w2(nm.length); w2(0);
        if(cent){w2(0); w2(0); w2(0); w4(0); w4(off);} return new Uint8Array(b.buffer);};
      cen.push(h(0x02014b50,1),nm); const l=h(0x04034b50,0); parts.push(l,nm,f.data); off+=l.length+nm.length+f.data.length;}
    const cs=cen.reduce((a,b)=>a+b.length,0), e=new DataView(new ArrayBuffer(22));
    e.setUint32(0,0x06054b50,true); e.setUint16(8,files.length,true); e.setUint16(10,files.length,true); e.setUint32(12,cs,true); e.setUint32(16,off,true);
    return new Blob([...parts,...cen,new Uint8Array(e.buffer)],{type:'application/zip'});}
  const mineAll=()=>[...REC.values()].filter(r=>r.blob&&!r.del);
  const README=()=>T(`Eigene Bilder aus dem SC Spieler-Cockpit\r\n\r\nSo übernimmst du sie:\r\nKlick im Cockpit auf ein Schiffsbild, dann auf „Bilder aus ZIP übernehmen …“, und wähl diese Datei, oder zieh sie in den Dialog. Das geht in jedem Browser.\r\nOder: Entpack die Datei in deinen Bilderordner des Cockpits (Chrome oder Edge) und lad das Cockpit neu.\r\n\r\nDer Dateiname nennt das Schiffsmodell. Deine Schiffe desselben Modells ohne eigenes Bild zeigen es dann. Ein eigenes Bild, das du schon hast, wird nur ersetzt, wenn die Datei neuer ist.\r\n`,
    `Own pictures from the SC Player Cockpit\r\n\r\nHow to take them over:\r\nClick a ship picture in the cockpit, then “Take over pictures from ZIP …”, and choose this file, or drop it into the dialog. This works in any browser.\r\nOr: unpack the file into your cockpit picture folder (Chrome or Edge) and reload the cockpit.\r\n\r\nThe file name names the ship model. Your ships of the same model without a picture of their own then show it. A picture you already have is replaced only if the file is newer.\r\n`);
  async function saveAll(){const recs=mineAll(); if(!recs.length) return 0;
    const files=[]; for(const r of recs){const data=new Uint8Array(await r.blob.arrayBuffer()); files.push({name:fileOf(r),data,crc:crc(data),t:r.t});}
    const rd=new TextEncoder().encode(README()); files.push({name:T('LIESMICH.txt','README.txt'),data:rd,crc:crc(rd),t:Date.now()});
    const d=new Date(), p=n=>String(n).padStart(2,'0'), a=document.createElement('a');
    a.href=URL.createObjectURL(zip(files)); a.download=`SC_Cockpit_Bilder_${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}.zip`;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(()=>URL.revokeObjectURL(a.href),60000); return recs.length;}
  // Reads a ZIP file (our own, or one packed again by Windows: stored or deflated) from its central directory.
  async function unzip(file){const buf=new Uint8Array(await file.arrayBuffer()), v=new DataView(buf.buffer), dec=new TextDecoder();
    let e=-1; for(let i=buf.length-22;i>=Math.max(0,buf.length-65557);i--) if(v.getUint32(i,true)===0x06054b50){e=i; break;}
    if(e<0) throw new Error('nozip');
    const n=v.getUint16(e+10,true), out=[]; let c=v.getUint32(e+16,true);
    for(let k=0;k<n;k++){if(v.getUint32(c,true)!==0x02014b50) throw new Error('nozip');
      const meth=v.getUint16(c+10,true), tm=v.getUint16(c+12,true), dt=v.getUint16(c+14,true), size=v.getUint32(c+20,true);
      const nl=v.getUint16(c+28,true), xl=v.getUint16(c+30,true), cl=v.getUint16(c+32,true), lo=v.getUint32(c+42,true);
      const name=dec.decode(buf.subarray(c+46,c+46+nl)); c+=46+nl+xl+cl;
      const at=lo+30+v.getUint16(lo+26,true)+v.getUint16(lo+28,true), raw=buf.subarray(at,at+size);
      const t=new Date(((dt>>9)&127)+1980,((dt>>5)&15)-1,dt&31,(tm>>11)&31,(tm>>5)&63,(tm&31)*2).getTime();
      out.push({name:name.split('/').pop(),meth,raw,t});}
    return out;}
  async function inflate(raw){return new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());}
  // Pictures from a ZIP file: named as in the picture folder; one of your own that is newer stays.
  async function loadZip(file){let took=0, kept=0;
    for(const f of await unzip(file)){const ref=refOf(f.name); if(!ref||(f.meth!==0&&f.meth!==8)) continue;
      const key=keyOf(ref), rec=REC.get(key); if(rec&&!rec.del&&rec.t>=f.t){kept++; continue;}
      const data=f.meth===8?await inflate(f.raw):f.raw;
      await put({...ref,key,blob:new Blob([data],{type:/\.png$/i.test(f.name)?'image/png':/\.webp$/i.test(f.name)?'image/webp':'image/jpeg'}),t:f.t,dirty:true}); took++;}
    if(took){tell(); if(DIR&&PERM) await sync();}
    return {took,kept};}

  /* ---------- dialog ---------- */
  const $=s=>dlg.querySelector(s);
  function storeTxt(){const n=[...REC.values()].filter(r=>r.dirty).length;
    const b=(a,t,p)=>`<button type="button" class="btn${p?' pri':''}" data-a="${a}">${t}</button>`;
    if(!DIRS) return `<p>${T('Dieser Browser kann keinen Ordner beschreiben. Das Bild bleibt nur in diesem Browser. In Chrome oder Edge legt das Cockpit die Bilder zusätzlich als Dateien ab.','This browser cannot write to a folder. The picture stays in this browser only. In Chrome or Edge the cockpit also keeps the pictures as files.')}</p>`;
    if(!DIR) return `<p>${T('<b>Noch kein Ordner gewählt.</b> Die Bilder liegen nur in diesem Browser und sind weg, wenn du seine Daten löschst. Wähl einen Ordner, dann legt das Cockpit sie dort als Dateien ab und lädt sie auch in der Offline-Kopie oder einem anderen Browser.','<b>No folder chosen yet.</b> The pictures are in this browser only and are gone if you clear its data. Choose a folder and the cockpit keeps them there as files and can load them in the offline copy or another browser too.')}</p><p>${b('dir','📁 '+T('Bilderordner wählen …','Choose picture folder …'),1)}</p>`;
    const nm=`„${esc(DIR.name)}“`;
    if(!PERM) return `<p>${T(`Ordner ${nm} ist gemerkt, der Browser braucht wieder deine Erlaubnis.${n?` ${n} ${n===1?'Bild wartet':'Bilder warten'} aufs Ablegen.`:''}`,`Folder ${nm} is remembered; the browser needs your permission again.${n?` ${n} ${n===1?'picture is':'pictures are'} waiting to be written.`:''}`)}</p><p>${b('allow','🔓 '+T('Ordner erlauben','Allow folder'),1)} ${b('dir',T('Anderer Ordner …','Other folder …'))}</p>`;
    return `<p>${DIRERR?'⚠ '+T(`Ordner ${nm} lässt sich nicht lesen oder beschreiben (${esc(DIRERR)}). Verschoben oder gelöscht? Wähl ihn neu. Die Bilder liegen weiter in diesem Browser.`,`Folder ${nm} cannot be read or written (${esc(DIRERR)}). Moved or deleted? Choose it again. The pictures are still in this browser.`)
      :'✓ '+T(`Abgelegt im Ordner ${nm}.`,`Kept in the folder ${nm}.`)}</p><p>${b('dir',T('Anderer Ordner …','Other folder …'))}</p>`;}
  function draw(msg,bad){if(!dlg||!cur) return; const mine=own(cur), u=url(cur);
    $('h2').textContent=T('Bild: ','Picture: ')+(cur.name||cur.model);
    $('.scp-prev').classList.toggle('has',!!u);
    $('.scp-prev').innerHTML=u?`<img src="${u}" alt="${esc(T('Zugeordnetes Bild','Assigned picture'))}">`:`<span>${T('Noch kein eigenes Bild.<br>Bild hierher ziehen oder mit Strg+V einfügen.','No picture of your own yet.<br>Drop one here or paste it with Ctrl+V.')}</span>`;
    $('.scp-acts').innerHTML=`<button type="button" class="btn pri" data-a="pick">🖼 ${mine?T('Anderes Bild wählen …','Choose another picture …'):T('Bild wählen …','Choose picture …')}</button>${mine?`<button type="button" class="btn" data-a="clear">${T('Eigenes Bild entfernen','Remove own picture')}</button>`:''}`;
    const s=$('.scp-say'); s.className='scp-say'+(bad?' bad':''); s.textContent=msg||(u&&!mine&&isDefault(cur)?T('Vorgabebild des Cockpits. Ein eigenes Bild ersetzt es.','Default picture of the cockpit. A picture of your own replaces it.'):u&&!mine?T('Übernommen von einem anderen Schiff desselben Modells.','Taken from another ship of the same model.'):u?T('Auch Hineinziehen oder Strg+V ersetzt das Bild.','Dropping or Ctrl+V replaces the picture too.'):'');
    const all=mineAll().length;
    $('.scp-store').innerHTML=`<h3>${T('Ablage auf deinem Rechner','Storage on your computer')}</h3>${storeTxt()}<h3>${T('Weitergeben und übernehmen','Pass on and take over')}</h3><p>${T('Alle eigenen Bilder in einer ZIP-Datei, zum Beispiel für einen Mitspieler. Bilder aus so einer Datei übernimmst du mit „Bilder aus ZIP übernehmen“ oder ziehst die Datei hierher.','All your own pictures in one ZIP file, for example for another player. You take over pictures from such a file with “Take over pictures from ZIP”, or drop the file here.')}</p><p class="scp-row">${all?`<button type="button" class="btn" data-a="zip">⬇ ${T(`Alle eigenen Bilder herunterladen (${all})`,`Download all own pictures (${all})`)}</button>`:''}<button type="button" class="btn" data-a="unzip">⬆ ${T('Bilder aus ZIP übernehmen …','Take over pictures from ZIP …')}</button></p>`;}
  async function takeZip(file){draw(T('ZIP-Datei wird gelesen …','Reading the ZIP file …'));
    try{const {took,kept}=await loadZip(file);
      if(!took&&!kept) return draw(T('In der Datei sind keine Bilder aus dem Cockpit. Sie heißen zum Beispiel „Schiff_Argo MOLE__mole.jpg“.','The file holds no cockpit pictures. They are named like “Schiff_Argo MOLE__mole.jpg”.'),true);
      draw('✓ '+T(`${took} ${took===1?'Bild':'Bilder'} übernommen.`,`${took} ${took===1?'picture':'pictures'} taken over.`)+(kept?' '+T(`${kept} behalten, weil dein eigenes Bild neuer ist.`,`${kept} kept because your own picture is newer.`):''));}
    catch(e){console.error('SCBilder',e); draw(T('Die Datei ließ sich nicht als ZIP-Datei lesen.','The file could not be read as a ZIP file.'),true);}}
  const isZip=f=>/\.zip$/i.test(f.name||'')||/zip/.test(f.type||'');
  async function take(file){if(!cur||!file) return; const ref=cur; if(isZip(file)) return takeZip(file);
    if(!/^image\//.test(file.type||'')) return draw(T('Das ist keine Bilddatei. Geeignet sind JPG, PNG und WebP.','That is not a picture file. JPG, PNG and WebP work.'),true);
    draw(T('Bild wird übernommen …','Taking over the picture …'));
    try{await assign(ref,file); draw('✓ '+T('Bild zugeordnet.','Picture assigned.'));}
    catch(e){console.error('SCBilder',e); draw(T('Das Bild ließ sich nicht lesen oder speichern. Versuch es als JPG oder PNG.','The picture could not be read or stored. Try it as JPG or PNG.'),true);}}
  async function act(a){try{
      if(a==='pick') return $('input').click();
      if(a==='clear'){await clear(cur); return draw(T('Entfernt. Deine Originaldatei bleibt, wo sie ist.','Removed. Your original file stays where it is.'));}
      if(a==='dir'){await pickDir(); return draw();}
      if(a==='unzip') return $('input.scp-zipin').click();
      if(a==='zip'){const n=await saveAll(); return draw('✓ '+T(`${n} ${n===1?'Bild':'Bilder'} als ZIP-Datei heruntergeladen.`,`${n} ${n===1?'picture':'pictures'} downloaded as a ZIP file.`));}
      if(a==='allow'){await allow(); return draw(PERM?'':T('Nicht erlaubt. „Ordner erlauben“ fragt noch einmal.','Not allowed. “Allow folder” asks again.'),!PERM);}
    }catch(e){if(e&&e.name!=='AbortError'){console.error('SCBilder',e); draw(T('Das hat nicht geklappt. Wähl einen normalen Ordner, zum Beispiel unter Bilder oder Dokumente.','That did not work. Choose an ordinary folder, for example under Pictures or Documents.'),true);}}}
  function open(ref){cur=ref;
    if(!dlg){dlg=document.createElement('dialog'); dlg.className='ck-bk'; dlg.setAttribute('aria-labelledby','scp-h');
      dlg.innerHTML=`<div class="ck-bkhead"><h2 id="scp-h"></h2><button type="button" class="ck-bkx" data-a="x" aria-label="Schließen / Close">✕</button></div>
        <div class="ck-bkbody"><div class="scp-prev"></div><div class="scp-acts"></div><p class="scp-say" role="status"></p><div class="scp-store"></div></div><input type="file" accept="image/*" hidden><input type="file" class="scp-zipin" accept=".zip,application/zip" hidden>`;
      document.body.appendChild(dlg);
      dlg.addEventListener('click',e=>{const b=e.target.closest('[data-a]'); if(b) b.dataset.a==='x'?dlg.close():act(b.dataset.a);});
      $('input').addEventListener('change',e=>{const f=e.target.files[0]; e.target.value=''; take(f);});
      $('input.scp-zipin').addEventListener('change',e=>{const f=e.target.files[0]; e.target.value=''; if(f) takeZip(f);});
      dlg.addEventListener('paste',e=>{const f=[...(e.clipboardData?.files||[])].find(x=>/^image\//.test(x.type)); e.preventDefault(); if(f) take(f); else draw(T('In der Zwischenablage liegt kein Bild.','There is no picture in the clipboard.'),true);});
      dlg.addEventListener('dragover',e=>{e.preventDefault(); $('.scp-prev').classList.add('over');});
      dlg.addEventListener('dragleave',()=>$('.scp-prev').classList.remove('over'));
      dlg.addEventListener('drop',e=>{e.preventDefault(); $('.scp-prev').classList.remove('over'); take(e.dataTransfer.files[0]);});
      // The page behind may have been drawn again: give the focus back to the same picture.
      dlg.addEventListener('close',()=>{const a=cur&&attr(cur).slice(10,-1); cur=null; [...document.querySelectorAll('[data-scp]')].find(x=>esc(x.dataset.scp)===a)?.focus({preventScroll:true});});}
    draw(); dlg.showModal();}
  document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-scp]'); if(!b) return; e.preventDefault();
    const [kind,id,model,name]=JSON.parse(b.dataset.scp); open({kind,id,model,name});});

  /* ---------- start ---------- */
  if(chan) chan.onmessage=()=>load().then(()=>tell(false)).catch(()=>{});
  const ready=(async()=>{try{await load(); if(REC.size) tell(false);
      const d=DIRS?await tx('h','readonly',s=>s.get('dir')):null;
      if(d){DIR=d; try{PERM=(await d.queryPermission({mode:'readwrite'}))==='granted';}catch(e){} if(PERM) await sync();}
    }catch(e){console.warn('SCBilder: Speicher nicht verfügbar',e);}})();
  return {url,own,attr,open,assign,clear,ready,refOf,fileOf,saveAll,zip,unzip,loadZip,vorgabe,isDefault};
})();
"""
