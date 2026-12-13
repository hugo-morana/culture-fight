"""Adaptation unique du gabarit de pm-chimie au palais des combattants (déjà appliquée ;
gardé pour mémoire). Entrée : gabarit pm-chimie copié dans template.html ; sortie : template.html."""
import re
L = open('template.html').read().split('\n')
coeur = open('bloc_coeur.js').read().rstrip('\n').split('\n')
assert L[290].startswith('const ELS = __DATA__;') and L[544].startswith('/* ======================= caméra')
L = L[:290] + coeur + [''] + L[544:]
s = '\n'.join(L)


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90])
    s = s.replace(a, b)


# --- tête ---
rep('<title>Palais des éléments chimiques</title>', '<title>Palais des combattants · Culture Fight</title>')
s = re.sub(r'<link rel="preconnect"[^\n]*\n<link rel="preconnect"[^\n]*\n<link rel="stylesheet" href="https://fonts.googleapis.com[^\n]*\n', '', s)
rep('<script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"></script>', '<script src="three.min.js"></script>')
rep('--f-display:"Unbounded","Arial Black",system-ui,sans-serif;', '--f-display:-apple-system,"Avenir Next","Arial Black",system-ui,sans-serif;')
rep('--f-body:"Atkinson Hyperlegible",system-ui,-apple-system,"Segoe UI",sans-serif;', '--f-body:-apple-system,system-ui,"Segoe UI",sans-serif;')
rep('--f-mono:"JetBrains Mono",ui-monospace,"SFMono-Regular",Menlo,monospace;', '--f-mono:ui-monospace,"SFMono-Regular",Menlo,monospace;')
rep('@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){', '@media all{:root{')
s = s.replace('--accent:#e08a52; --accent-ink:#1a1206; --accent-soft:rgba(224,138,82,.18);', '--accent:#d4a943; --accent-ink:#141a33; --accent-soft:rgba(212,169,67,.18);')
s = s.replace('--glass:rgba(24,27,31,.9); --glass-2:rgba(32,36,41,.96);', '--glass:rgba(16,22,48,.9); --glass-2:rgba(24,31,64,.96);')
rep('--scene:#1b1e22;', '--scene:#0b1028;')
rep('<div id="loading">Montage du laboratoire…</div>', '<div id="loading">Ouverture du palais…</div>')
rep('<nav id="rooms" class="glass" aria-label="Pièces"></nav>', '<button class="ibtn glass" id="closeBtn" hidden aria-label="Fermer le palais">✕</button>\n  <nav id="rooms" class="glass" aria-label="Pièces"></nav>')
rep('<button class="ibtn glass" id="chainBtn" aria-pressed="false"', '<button class="ibtn glass" id="chainBtn" hidden aria-pressed="false"')
rep('<p class="deco"><span class="lbl">Décryptage</span><span id="fDeco"></span></p>', '<p class="deco"><span class="lbl">Classement</span><span id="fDeco"></span></p>\n        <p class="deco" id="fPoss"></p>\n        <button class="btn primary" id="fOpen" hidden style="width:100%">Voir la fiche du combattant</button>')
rep('<b>Apprendre de nouveaux éléments</b>', '<b>Apprendre de nouveaux combattants</b>')
rep('<button class="mode" id="tSuite">', '<button class="mode" id="tSuite" hidden>')
rep('<button class="mode" id="tChain">', '<button class="mode" id="tChain" hidden>')
rep("<span>Un numéro, retrouve l'image et son emplacement</span>", "<span>Un numéro, retrouve le combattant et son emplacement</span>")
rep('<span>Une image sans son nom, retrouve son numéro</span>', '<span>Un combattant sans son nom, retrouve son numéro</span>')
rep('<h3>Dizaines étudiées</h3>', '<h3>Pièces étudiées</h3>')
rep("<p class=\"note\">Chaque case : triangle haut-gauche = emplacement, triangle bas-droit = lien vers l'élément suivant. Intervalles : 0, 1, 2, 4, 8, 16 jours.</p>", "<p class=\"note\">Progression de la pièce où tu te trouves. Intervalles : 0, 1, 2, 4, 8, 16 jours.</p>")
rep('aria-label="Plan des deux laboratoires et du couloir"', 'aria-label="Plan des dix pièces et du couloir"')
rep("<p class=\"note\">Touche une pièce pour y aller. Le couloir relie l'entrée des deux laboratoires.</p>", "<p class=\"note\">Touche une pièce pour y aller. Le couloir relie l'entrée des dix pièces, une par domaine.</p>")
rep("tween={kind:'walk',curve,from:{p:camPos.clone(),t:camTgt.clone()},to:v,t0:performance.now(),dur:Math.max(2600,len/9*1000),onDone};", "tween={kind:'walk',curve,from:{p:camPos.clone(),t:camTgt.clone()},to:v,t0:performance.now(),dur:clamp(len/9*1000,2600,6500),onDone};")
a = s.rindex('const imgTex={};\nfunction loadTex(n){')
b = s.index('let neutronCv=null;\n') + len('let neutronCv=null;\n')
assert a < b and b - a < 600
s = s[:a] + s[b:]
rep("lvl:lsGet('pm.lvl',2)", "lvl:lsGet('cf.lvl',2)")
rep("lsSet('pm.lvl',state.lvl)", "lsSet('cf.lvl',state.lvl)")
rep('''function refreshSlotLook(){
  const lvl=state.lvl, cur=state.n;''', '''function refreshSlotLook(){
  gererPanneaux(state.room);
  const lvl=state.lvl, cur=state.n;''')
rep("if(opts.link && prev>=0 && n>=0 && Math.abs(prev-n)===1){", "if(opts.link && prev>=0 && n>=0 && Math.abs(prev-n)===1 && ELS[Math.min(prev,n)] && ELS[Math.min(prev,n)].lien){")
rep("if(state.n<0){ n = d>0 ? ROOMS[state.room].first : (state.room===0? MAXN : ROOMS[state.room].first-1); }\n  else n=(state.n+d+MAXN+1)%(MAXN+1);", "if(state.n<0){ n = d>0 ? vers(ROOMS[state.room].first-1,1) : vers(ROOMS[state.room].first,-1); }\n  else n=vers(state.n,d);")
rep("else { n= cur%10 ? Math.floor(cur/10)*10 : cur-10; if(n<0) n=Math.floor(MAXN/10)*10; }\n", "else { n= cur%10 ? Math.floor(cur/10)*10 : cur-10; if(n<0) n=Math.floor(MAXN/10)*10; }\n  if(!ELS[n]) n=vers(n,d>0?1:-1);\n")
rep("if(state.n<0 && state.lvl>0) state.n=ROOMS[state.room].first;", "if(state.n<0 && state.lvl>0) state.n=vers(ROOMS[state.room].first-1,1);")
rep('''      if(R.style==='m' && Math.abs(lx)<3.1 && lz>-4.2 && lz<-1.75) return false;
      if(R.style==='a' && Math.hypot(lx,lz+3)<2.5) return false;''', '''      if(Math.hypot(lx,lz+3)<(RAYON_REPERE[R.T.repere]||1.5)) return false;''')
rep("return z>8.5 && z<11.5 && x>-7.4 && x<ROOMS[1].o.x+7.4;", "return z>8.5 && z<11.5 && x>-7.4 && x<ROOMS[ROOMS.length-1].o.x+7.4;")
rep('''  const alch=state.room===1;
  for(let d=0;d<10;d++){ const i=document.createElement('i'); i.textContent=(alch?'1':'')+d+'x'; i.style.background=DIZ[d]; i.style.color=lum(DIZ[d])<0.42?'#fff':'#111'; i.title=`${(alch?100:0)+d*10}–${(alch?100:0)+d*10+9} · ${SURFNAME[d]} · ${DIZNAME[d]}`; L.appendChild(i); }''', '''  const r=state.room, pre=r?String(r):'';
  for(let d=0;d<10;d++){ const i=document.createElement('i'); i.textContent=pre+d+'x'; i.style.background=DIZ[d]; i.style.color=lum(DIZ[d])<0.42?'#fff':'#111'; i.title=`${r*100+d*10}–${r*100+d*10+9} · ${FAMS[r][d]||''} · ${SURFNAME[d]} · ${DIZNAME[d]}`; L.appendChild(i); }''')
rep("function whereText(n){ const S=SLOTS[n]; const R=ROOMS[S.room]; return `${R.short} · ${(S.room?'1':'')+S.d}x ${SURFNAME[S.d]} · case ${S.k}`; }", "function whereText(n){ const S=SLOTS[n]; const R=ROOMS[S.room]; return `${R.short} · ${(S.room?S.room:'')+''+S.d}x ${FAMS[S.room][S.d]||''} · case ${S.k}`; }")
rep("$('fZ').textContent=n; $('fSym').textContent=ELS[n].s; }", "$('fZ').textContent=ROOMS[S.room].short; $('fSym').textContent=n; }")
a = s.index('function renderFiche(){')
b = s.index('let bnTimer=0;')
s = s[:a] + '''function renderFiche(){
  const T=state.testing;
  const n=state.n;
  $('ficheIntro').hidden=n>=0; $('ficheMain').hidden=n<0;
  if(n<0){ const R=ROOMS[state.room]; $('introTxt').innerHTML=`<b>${R.name}</b> · ${R.range}. Appuie sur <b>›</b> pour commencer au premier combattant.`; return; }
  const E=ELS[n]||{nom:'Emplacement libre',style:'',spe:'',fam:'',rar:''};
  const mask=T&&T.mask;
  setTile(n);
  $('fWhere').textContent=whereText(n);
  $('fName').textContent=mask?'?':E.nom;
  $('fImg').textContent=mask?'':[E.style,E.spe].filter(Boolean).join(' · ');
  if(T&&T.maskAll){ $('fZ').textContent='?'; $('fSym').textContent='?'; $('fWhere').textContent=''; $('fTile').style.setProperty('--tc','#888'); $('fTile').style.setProperty('--uc','#888'); }
  $('fThumb').classList.toggle('black',!!(T&&T.hideImg===n));
  $('fThumbImg').src=imgURL(n);
  $('fDeco').textContent=mask?'':[ROOMS[SLOTS[n].room].dom,E.fam,E.rar].filter(Boolean).join(' · ');
  $('fPoss').textContent=mask||!ELS[n]?'':(possede(n)?'✓ Dans ta collection':'Pas encore dans ta collection');
  $('fOpen').hidden=!DANS_APP||!ELS[n]||!!T;
  const ln=E.lien;
  if(ln && n<MAXN && ELS[n+1]){ $('fNext').hidden=false; $('fNextImg').src=imgURL(n+1); $('fNextLbl').textContent=`⟶ vers ${n+1} · ${ELS[n+1].nom}`; $('fNextTxt').textContent=ln; } else $('fNext').hidden=true;
  if(n>0 && ELS[n-1] && ELS[n-1].lien){ $('fPrev').hidden=false; $('fPrevImg').src=imgURL(n-1); $('fPrevLbl').textContent=`⟵ depuis ${n-1} · ${ELS[n-1].nom}`; $('fPrevTxt').textContent=ELS[n-1].lien; } else $('fPrev').hidden=true;
  $('fBody').hidden=!!(T && T.compact);
}
''' + s[b:]
rep("function showBanner(a,b){ $('bnArrow')", "function showBanner(a,b){ if(!ELS[a]||!ELS[a].lien) return; $('bnArrow')")
rep("$('lbTxt').textContent=(T&&T.mask)?'':`${state.n} · ${ELS[state.n].nom}`;", "$('lbTxt').textContent=(T&&T.mask)?'':`${state.n} · ${nom(state.n)}`;")
rep("$('fNextImg').onclick=()=>{ if(state.n<MAXN){", "$('fNextImg').onclick=()=>{ if(state.n<MAXN && ELS[state.n+1]){")
rep("const ink=css.getPropertyValue('--ink').trim(),", "S.setAttribute('viewBox',`-12 -10 ${ROOMS[ROOMS.length-1].o.x+24} 26`);\n  const ink=css.getPropertyValue('--ink').trim(),")
rep('let h=`<rect x="-8" y="8" width="${ROOMS[1].o.x+16}" height="4"', 'let h=`<rect x="-8" y="8" width="${ROOMS[ROOMS.length-1].o.x+16}" height="4"')
rep('h+=`<text x="${ROOMS[1].o.x/2}" y="10.5"', 'h+=`<text x="${ROOMS[ROOMS.length-1].o.x/2}" y="10.5"')
rep('cx="${clamp(me.x,-11,46)}"', 'cx="${clamp(me.x,-11,ROOMS[ROOMS.length-1].o.x+10)}"')
s = s.replace('font-family="Unbounded, Arial, sans-serif"', 'font-family="-apple-system, Arial, sans-serif"')
rep("const DZ_COUNT=Math.floor(MAXN/10)+1; // 12 dizaines : 0x..11x\nlet SRS={v:1,cards:{},sel:[0,1,2,3,4,5,6,7,8,9,10,11],newPer:8,updated:0};", "const DZ_COUNT=ROOMS.length; // sélection par pièce\nlet SRS={v:1,cards:{},sel:[0,1,2,3,4,5,6,7,8,9],newPer:8,updated:0};")
s = s.replace("lsGet('pm.srs',null)", "lsGet('cf.srs',null)").replace("lsSet('pm.srs',SRS)", "lsSet('cf.srs',SRS)")
rep("function inSel(n){ return SRS.sel.includes(Math.floor(n/10)); }", "function inSel(n){ return !!ELS[n] && SRS.sel.includes(Math.floor(n/100)); }")
a = s.index('function renderTests(){')
b = s.index("$('testsBtn').onclick=")
s = s[:a] + '''function renderTests(){
  const C=$('dzChips'); C.innerHTML='';
  for(let r=0;r<DZ_COUNT;r++){ const b=document.createElement('button'); b.className='chip'; b.innerHTML=`<i style="background:${ROOMS[r].T.acc}"></i>${ROOMS[r].short}`; b.title=ROOMS[r].range; b.setAttribute('aria-pressed',SRS.sel.includes(r)); b.onclick=()=>{ const i=SRS.sel.indexOf(r); if(i>=0) SRS.sel.splice(i,1); else SRS.sel.push(r); persist(); renderTests(); }; C.appendChild(b); }
  $('npVal').textContent=SRS.newPer;
  const nc=newCount(), dc=dueCards().length;
  $('tLearnSub').textContent= nc? `${Math.min(nc,SRS.newPer)} nouveaux sur ${nc} restants, chacun à sa place dans le palais` : 'Tous les combattants sélectionnés sont déjà appris';
  $('tReviewSub').textContent= dc? `${dc} fiche${dc>1?'s':''} à revoir aujourd'hui` : 'Rien à revoir aujourd’hui dans cette sélection';
  const G=$('grid'); G.innerHTML='';
  const boxCol=b=>b===undefined?'transparent':['#9e9e9e','#ef9a9a','#ffcc80','#fff176','#a5d6a7','#43a047'][b];
  const r=state.room, pre=r?String(r):'';
  for(let d=0;d<10;d++){ const h=document.createElement('div'); h.className='rh'; h.textContent=pre+d+'x'; G.appendChild(h);
    for(let k=0;k<10;k++){ const n=r*100+d*10+k; const c=document.createElement('div'); c.className='cell'; if(!ELS[n]){ c.classList.add('none'); G.appendChild(c); continue; }
      const p=card('P'+n); c.innerHTML=`<div class="a" style="background:${p?boxCol(p[0]):'transparent'}"></div><div class="b" style="background:${p?boxCol(p[0]):'transparent'}"></div><em>${n%100}</em>`; c.title=`${n} ${ELS[n].nom} · ${p?'boîte '+p[0]:'nouveau'}`; G.appendChild(c); } }
  $('lg2').innerHTML=['nouveau','à revoir','1 j','2 j','4 j','8 j','16 j'].map((t,i)=>`<span><i style="background:${i===0?'transparent':['#9e9e9e','#ef9a9a','#ffcc80','#fff176','#a5d6a7','#43a047'][i-1]};border:1px solid var(--line)"></i>${t}</span>`).join('');
}
''' + s[b:]
rep("if(!nums.length){ $('tLearnSub').textContent='Choisis au moins une dizaine.'; return; }", "if(!nums.length){ $('tLearnSub').textContent='Choisis au moins une pièce.'; return; }")
rep("else return endSession('Séance terminée : '+S.total+' nouveaux éléments appris');", "else return endSession('Séance terminée : '+S.total+' nouveaux combattants appris');")
rep("const lk=n>0?`<p class=\"sub\" style=\"text-align:left;margin:0\">Lien depuis ${n-1} · ${ELS[n-1].nom} : ${ELS[n-1].lien}</p>`:'';", "const lk=`<p class=\"sub\" style=\"text-align:left;margin:0\">${[E.style,E.spe].filter(Boolean).join(' · ')} · ${FAMS[SLOTS[n].room][SLOTS[n].d]}</p>`;")
rep("ctl(`<span class=\"lbl\" style=\"width:100%\">Nouvel élément · ${n} ${E.nom}</span>", "ctl(`<span class=\"lbl\" style=\"width:100%\">Nouveau combattant · ${n} ${E.nom}</span>")
rep("    if(n>0) showWire(n-1,n,900);\n", "")
rep("<h3>Quelle image est à l'emplacement ${n} ?</h3><p class=\"sub\">Visualise-la à sa place, puis révèle.</p>", "<h3>Quel combattant est à l'emplacement ${n} ?</h3><p class=\"sub\">Visualise-le à sa place, puis révèle.</p>")
rep("<h3>À quel numéro est cette image ?</h3>", "<h3>À quel numéro est ce combattant ?</h3>")
rep("else if(n>0 && c.type==='rehearse'){ from=n-1; }", "")
rep("SRS.cards['P'+n]=[1,today()+1]; if(n>0) SRS.cards['L'+(n-1)]=SRS.cards['L'+(n-1)]||[1,today()+1]; persist();", "SRS.cards['P'+n]=[1,today()+1]; persist();")
rep("  stepWire(now);\n", "  stepWire(now);\n  const tt=now/1000; for(const a of ANIMES) a.f(tt,a.obj);\n")
a = s.index('async function boot(){')
b = s.index('boot();\n</script>')
s = s[:a] + '''async function boot(){
  ROOMS.forEach(buildRoom); buildCorridor();
  renderRooms(); renderZoom();
  resize(); ready=true;
  let start=lsGet('cf.n',0)|0; if(window.CF_DEPART && ID2N[window.CF_DEPART]!==undefined) start=ID2N[window.CF_DEPART];
  start=clamp(start,0,MAXN); if(!ELS[start]) start=vers(start,1);
  state.n=start; state.room=SLOTS[state.n].room;
  const v=viewFor(state.n,state.lvl); camPos.copy(v.p); camTgt.copy(v.t); lastTarget=v; afterArrive();
  renderFiche(); refreshSlotLook(); renderTests(); renderRooms();
  $('loading').hidden=true;
  requestAnimationFrame(loop);
  setInterval(()=>{ if(state.n>=0) lsSet('cf.n',state.n); },2000);
  if(DANS_APP){ $('closeBtn').hidden=false; $('closeBtn').onclick=()=>window.webkit.messageHandlers.culture.postMessage({fermer:true}); }
  $('fOpen').onclick=()=>{ if(DANS_APP && ELS[state.n]) window.webkit.messageHandlers.culture.postMessage({fiche:ELS[state.n].id}); };
  window.__pm={state,go,stepN,stepD,cycleZoom,setMode,goRoom,startSession,SRS:()=>SRS,camPos,camTgt,free,finishTween,ELS,FAMS};
}
''' + s[b:]
open('template.html', 'w').write(s)
print('ok')
