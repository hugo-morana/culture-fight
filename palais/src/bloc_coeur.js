const BRUTS = (window.CF_DONNEES && window.CF_DONNEES.length) ? window.CF_DONNEES : __DATA__;
const POSSEDES = new Set(window.CF_POSSEDES || []);
const DANS_APP = !!(window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.culture);
const V3 = THREE.Vector3;
const DEG = Math.PI/180;
const DIZ = ['#f5f5f2','#e53935','#fb8c00','#fdd835','#43a047','#1e88e5','#8e24aa','#7b5236','#f48fb1','#9e9e9e'];
const DIZNAME = ['blanc','rouge','orange','jaune','vert','bleu','violet','marron','rose','gris'];
const SURFNAME = ['mur gauche','diagonale gauche','mur du fond','diagonale droite','mur droit','sol à droite','sol au centre','sol à gauche','plafond à gauche','plafond à droite'];
const LS = (()=>{ try{ const k='__t'; localStorage.setItem(k,'1'); localStorage.removeItem(k); return localStorage; }catch(e){ return null; } })();
function lsGet(k,d){ try{ const v=LS&&LS.getItem(k); return v?JSON.parse(v):d; }catch(e){ return d; } }
function lsSet(k,v){ try{ LS&&LS.setItem(k,JSON.stringify(v)); }catch(e){} }
const $ = id => document.getElementById(id);
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const ease=t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
function lum(hex){ const c=parseInt(hex.slice(1),16); const r=(c>>16)/255,g=(c>>8&255)/255,b=(c&255)/255; return .2126*r+.7152*g+.0722*b; }

/* ======================= les dix pièces : un domaine chacune ======================= */
// Décor de chaque domaine : couleurs des murs, du sol et du plafond, et objet repère au centre.
const THEMES=[
  {dom:'Matière', nom:'Laboratoire de la Matière', court:'Matière', slug:'matiere', mur:'#3d5566', mur2:'#2c3f4d', sol:'#c9d0d6', sol2:'#a7b0b8', plaf:'#e6ebef', acc:'#e0661a', repere:'atome'},
  {dom:'Univers', nom:"Observatoire de l'Univers", court:'Univers', slug:'univers', mur:'#18204a', mur2:'#0f1533', sol:'#2a2f55', sol2:'#1c2045', plaf:'#070a1f', acc:'#7d8cff', repere:'planete', etoiles:true},
  {dom:'Terre', nom:'Grotte de la Terre', court:'Terre', slug:'terre', mur:'#6b4a33', mur2:'#4e3424', sol:'#8a6a4c', sol2:'#6f533a', plaf:'#3a2a1e', acc:'#d9481c', repere:'volcan'},
  {dom:'Vivant', nom:'Serre du Vivant', court:'Vivant', slug:'vivant', mur:'#2f5d3a', mur2:'#22462b', sol:'#7a6243', sol2:'#5d4a31', plaf:'#d8eed8', acc:'#5cc26b', repere:'arbre'},
  {dom:'Corps humain', nom:'Amphithéâtre du Corps humain', court:'Corps humain', slug:'corps-humain', mur:'#8a3c4a', mur2:'#6b2c38', sol:'#d9d2cc', sol2:'#bdb4ac', plaf:'#f2e8e4', acc:'#e8505b', repere:'adn'},
  {dom:'Pays et cultures', nom:'Salle des cartes du Monde', court:'Monde', slug:'monde', mur:'#a87b45', mur2:'#86602f', sol:'#7c4b2a', sol2:'#5f381e', plaf:'#efe3c8', acc:'#2f8fd0', repere:'globe'},
  {dom:'Histoire', nom:"Temple de l'Histoire", court:'Histoire', slug:'histoire', mur:'#c4a574', mur2:'#a88a5c', sol:'#e1d6c0', sol2:'#c7b997', plaf:'#efe6d2', acc:'#b5432a', repere:'colonnes'},
  {dom:'Arts', nom:'Musée des Arts', court:'Arts', slug:'arts', mur:'#6d1f2c', mur2:'#541722', sol:'#6a4528', sol2:'#52341d', plaf:'#f0ebe2', acc:'#d4a74a', repere:'chevalet'},
  {dom:'Lettres et mythes', nom:'Bibliothèque des Lettres et mythes', court:'Lettres', slug:'lettres-et-mythes', mur:'#4a2f1d', mur2:'#362214', sol:'#5c3b22', sol2:'#452b18', plaf:'#2a1b10', acc:'#c79a3c', repere:'livre'},
  {dom:'Maths et techniques', nom:'Atelier des Maths et techniques', court:'Maths', slug:'maths-et-techniques', mur:'#1d4f86', mur2:'#163c66', sol:'#9fb3c8', sol2:'#8299b0', plaf:'#e8eef5', acc:'#ffd23f', repere:'polyedres', grille:true},
];
const ALIAS_DOM={'Pays et culture':'Pays et cultures','Monde':'Pays et cultures','Savoirs':'Maths et techniques'};
// Regroupements validés (13/12) : 10 panneaux par domaine.
const REGROUPE={
  'Terre':{'Minéraux':'Minéraux et roches','Reliefs':['Montagnes','Îles','Déserts']},
  'Pays et cultures':{'France':'France : régions et départements','Villes et populations':['Grandes villes','Populations']},
  'Histoire':{'Antiquité':['Égypte ancienne','Grèce antique','Rome antique'],'Temps modernes':['Renaissance et grandes découvertes','Ancien Régime','Révolution et Empire'],'Époque contemporaine':'Révolution et Empire'},
};
const ORDRE_FAMILLES={
  'Histoire':['Préhistoire','Égypte ancienne','Grèce antique','Rome antique','Moyen Âge','Renaissance et grandes découvertes','Ancien Régime','Révolution et Empire','XIXe siècle','XXe siècle'],
};
const ELS=[]; // ELS[n] = combattant à l'emplacement n (0..999), ou null
const FAMS=[]; // FAMS[r][d] = nom du panneau (famille)
(function disposer(){
  for(let r=0;r<10;r++){
    const dom=THEMES[r].dom;
    const ici=BRUTS.filter(c=>(ALIAS_DOM[c.dom]||c.dom)===dom);
    const regle=REGROUPE[dom]||{};
    const groupes=new Map(); const partages=[];
    for(const c of ici){
      const cible=regle[c.fam];
      if(Array.isArray(cible)) partages.push([c,cible]);
      else { const f=cible||c.fam; if(!groupes.has(f)) groupes.set(f,[]); groupes.get(f).push(c); }
    }
    for(const [c,cibles] of partages){ const f=cibles.find(x=>groupes.has(x)&&groupes.get(x).length<10)||cibles[0]; if(!groupes.has(f)) groupes.set(f,[]); groupes.get(f).push(c); }
    let noms=[...groupes.keys()];
    const ordre=ORDRE_FAMILLES[dom]; if(ordre) noms.sort((a,b)=>(ordre.indexOf(a)+1||99)-(ordre.indexOf(b)+1||99));
    // Au-delà de 10 familles ou de 10 combattants par famille : le reste remplit les places libres.
    const panneaux=noms.slice(0,10).map(f=>({f,l:groupes.get(f).slice(0,10)}));
    const reste=[]; noms.forEach((f,i)=>{ const l=groupes.get(f); if(i>=10) reste.push(...l); else reste.push(...l.slice(10)); });
    while(panneaux.length<10) panneaux.push({f:'',l:[]});
    for(const c of reste){ const p=panneaux.find(p=>p.l.length<10); if(p) p.l.push(c); }
    FAMS[r]=panneaux.map(p=>p.f);
    panneaux.forEach((p,d)=>{ for(let k=0;k<10;k++) ELS[r*100+d*10+k]=p.l[k]||null; });
  }
})();
const MAXN=999;
const NB=ELS.filter(Boolean).length;
const ID2N={}; ELS.forEach((e,n)=>{ if(e) ID2N[e.id]=n; });
function nom(n){ return ELS[n]?ELS[n].nom:'Emplacement libre'; }
function possede(n){ return !!(ELS[n] && POSSEDES.has(ELS[n].id)); }
function vers(n,d){ let m=n; for(let i=0;i<1000;i++){ m=(m+d+1000)%1000; if(ELS[m]) return m; } return n; }

/* ======================= scène ======================= */
const canvas=$('c');
const renderer=new THREE.WebGLRenderer({canvas,antialias:true,powerPreference:'high-performance'});
renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.75));
renderer.outputEncoding=THREE.sRGBEncoding;
const scene=new THREE.Scene();
scene.background=new THREE.Color(0x0b1028);
const camera=new THREE.PerspectiveCamera(60,1,0.05,260);
camera.rotation.order='YXZ';
scene.add(new THREE.HemisphereLight(0xffffff,0x6f6a80,0.78));
const sun=new THREE.DirectionalLight(0xfff4e0,0.5); sun.position.set(8,20,14); scene.add(sun);
const amb=new THREE.AmbientLight(0xffffff,0.22); scene.add(amb);

function ctex(w,h,draw,rep){ const cv=document.createElement('canvas'); cv.width=w; cv.height=h; const g=cv.getContext('2d'); draw(g,w,h); const t=new THREE.CanvasTexture(cv); t.encoding=THREE.sRGBEncoding; t.anisotropy=Math.min(8,renderer.capabilities.getMaxAnisotropy()); if(rep){ t.wrapS=t.wrapT=THREE.RepeatWrapping; } return t; }
function rnd(seed){ let s=seed>>>0; return ()=>{ s=(s*1664525+1013904223)>>>0; return s/4294967296; }; }
function noise(g,w,h,alpha,seed,n){ const r=rnd(seed); for(let i=0;i<n;i++){ g.fillStyle=`rgba(${r()<.5?0:255},${r()<.5?0:255},${r()<.5?0:255},${alpha*r()})`; g.fillRect(r()*w,r()*h,1+r()*2,1+r()*2); } }

// Textures procédurales d'une pièce, d'après son thème.
function texturesPiece(T,i){
  const sol=ctex(256,256,(g,w,h)=>{ const r=rnd(3+i); for(let y=0;y<4;y++)for(let x=0;x<4;x++){ g.fillStyle=(x+y)%2?T.sol:T.sol2; g.fillRect(x*64,y*64,64,64); g.fillStyle=`rgba(255,255,255,${.05+r()*.06})`; g.fillRect(x*64,y*64,64,32); } g.strokeStyle='rgba(0,0,0,.25)'; g.lineWidth=2; for(let k=0;k<=4;k++){ g.beginPath(); g.moveTo(k*64,0); g.lineTo(k*64,h); g.moveTo(0,k*64); g.lineTo(w,k*64); g.stroke(); } noise(g,w,h,.08,5+i,900); },true);
  const mur=ctex(256,256,(g,w,h)=>{ g.fillStyle=T.mur; g.fillRect(0,0,w,h); const r=rnd(7+i); for(let x=0;x<4;x++){ g.fillStyle=T.mur2; g.fillRect(x*64+4,10,56,h-20); g.fillStyle=T.mur; g.fillRect(x*64+8,14,48,h-28); }
    if(T.grille){ g.strokeStyle='rgba(255,255,255,.18)'; g.lineWidth=1; for(let k=0;k<=16;k++){ g.beginPath(); g.moveTo(k*16,0); g.lineTo(k*16,h); g.moveTo(0,k*16); g.lineTo(w,k*16); g.stroke(); } }
    if(T.etoiles){ for(let k=0;k<70;k++){ g.fillStyle=`rgba(255,255,255,${.3+r()*.7})`; g.fillRect(r()*w,r()*h,1+r()*1.5,1+r()*1.5); } }
    noise(g,w,h,.06,9+i,600); },true);
  const plaf=ctex(256,256,(g,w,h)=>{ g.fillStyle=T.plaf; g.fillRect(0,0,w,h); const r=rnd(11+i);
    if(T.etoiles){ for(let k=0;k<160;k++){ const s=r()*2.2; g.fillStyle=`rgba(${200+r()*55|0},${200+r()*55|0},255,${.4+r()*.6})`; g.beginPath(); g.arc(r()*w,r()*h,s,0,7); g.fill(); } }
    else { g.strokeStyle='rgba(0,0,0,.12)'; g.lineWidth=6; g.strokeRect(0,0,w,h); g.strokeRect(w/2-2,0,4,h); g.strokeRect(0,h/2-2,w,4); } },true);
  return {sol,mur,plaf};
}

function matT(t,rx,ry,extra){ const tt=t.clone(); tt.needsUpdate=true; tt.repeat.set(rx,ry); return new THREE.MeshLambertMaterial(Object.assign({map:tt},extra||{})); }
const M={
  or:new THREE.MeshPhongMaterial({color:0xd4a943,specular:0xfff0b0,shininess:70}),
  orSombre:new THREE.MeshPhongMaterial({color:0x8a6a24,specular:0xaa8840,shininess:40}),
  bois:new THREE.MeshLambertMaterial({color:0x7a4825}),
  boisSombre:new THREE.MeshLambertMaterial({color:0x4d2b14}),
  pierre:new THREE.MeshLambertMaterial({color:0xe6dcc6}),
  lamp:new THREE.MeshBasicMaterial({color:0xfffbe8}),
  glow:new THREE.MeshBasicMaterial({color:0xffd9a0}),
  black:new THREE.MeshBasicMaterial({color:0x111111}),
};
const ANIMES=[]; // objets repères animés : {obj, f(t)}

/* ---------- géométrie des pièces (repère local, entrée vers +z) ---------- */
const ESPACE=24;
const ROOMS=THEMES.map((T,i)=>({id:i,name:T.nom,short:T.court,dom:T.dom,range:`${i*100} – ${i*100+99}`,o:new V3(i*ESPACE,0,0),T,first:i*100,last:i*100+99}));
const H=9.5;
const POLY=[[-8,8],[-8,-3],[-4,-7],[4,-7],[8,-3],[8,8]];
const WALK=[[-6.85,7.6],[-6.85,-2.4],[-3.45,-5.8],[3.45,-5.8],[6.85,-2.4],[6.85,7.6]];
function nrm(x,y,z){ return new V3(x,y,z).normalize(); }
const SURF=[
  {c:[-7.96,4.05,1.6],n:nrm(1,0,0)},
  {c:[-5.97,4.05,-4.97],n:nrm(1,0,1)},
  {c:[0,4.05,-6.96],n:nrm(0,0,1)},
  {c:[5.97,4.05,-4.97],n:nrm(-1,0,1)},
  {c:[7.96,4.05,1.6],n:nrm(-1,0,0)},
  {c:[5.2,0.42,3.3],n:nrm(0,1,0.18)},
  {c:[0,0.42,3.3],n:nrm(0,1,0.18)},
  {c:[-5.2,0.42,3.3],n:nrm(0,1,0.18)},
  {c:[-3.75,8.05,1.1],n:nrm(0.3,-1,0.62)},
  {c:[3.75,8.05,1.1],n:nrm(-0.3,-1,0.62)},
];
const PL=-1.65,PR=1.65,PB=-2.3,PT=1.85, PPU=128;
const COLX=[-0.9,0,0.9], ROWY=[0.25,-0.65,-1.55];
const CELLRC={1:[0,0],2:[0,1],3:[0,2],6:[1,0],5:[1,1],4:[1,2],7:[2,0],8:[2,1],9:[2,2]};
function cellLocal(k){ if(k===0) return [-0.9,1.27]; const rc=CELLRC[k]; return [COLX[rc[1]],ROWY[rc[0]]]; }
function basis(R,d){ const s=SURF[d]; const n=s.n.clone(); const u=new V3(n.z,0,-n.x).normalize(); const v=new V3().crossVectors(n,u).normalize(); const c=new V3(...s.c).add(R.o); return {c,n,u,v}; }
function l2w(B,lx,ly,off){ return B.c.clone().addScaledVector(B.u,lx).addScaledVector(B.v,ly).addScaledVector(B.n,off||0); }
function orient(mesh,B){ mesh.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(B.u,B.v,B.n)); }

const SLOTS=[]; // 0..999 : positions calculées d'emblée ; images créées à l'entrée dans la pièce
const slotMeshes=[];
const overviewHidden=[];
const roomGroups=[];
const PANELS=[]; // [room][d] = {B,center}
const floorMeshes=[];

function plane(w,h,mat){ return new THREE.Mesh(new THREE.PlaneGeometry(w,h),mat); }
function scaleUV(geo,sx,sy){ const uv=geo.attributes.uv; for(let i=0;i<uv.count;i++) uv.setXY(i,uv.getX(i)*sx,uv.getY(i)*sy); uv.needsUpdate=true; return geo; }
function wallPiece(G,ax,az,bx,bz,y0,y1,tex,unit,R){ const dx=bx-ax,dz=bz-az, L=Math.hypot(dx,dz), h=y1-y0; const geo=scaleUV(new THREE.PlaneGeometry(L,h),L/unit,h/unit); const m=new THREE.Mesh(geo,tex); const nx=-dz/L, nz=dx/L;
  m.position.set((ax+bx)/2,(y0+y1)/2,(az+bz)/2); m.rotation.y=Math.atan2(nx,nz); G.add(m); return m; }
function box(G,w,h,d,mat,x,y,z,ry){ const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mat); m.position.set(x,y,z); if(ry) m.rotation.y=ry; G.add(m); return m; }
function cyl(G,rt,rb,h,mat,x,y,z,seg){ const m=new THREE.Mesh(new THREE.CylinderGeometry(rt,rb,h,seg||16),mat); m.position.set(x,y,z); G.add(m); return m; }
function sphere(G,r,mat,x,y,z,seg){ const m=new THREE.Mesh(new THREE.SphereGeometry(r,seg||24,Math.round((seg||24)*0.7)),mat); m.position.set(x,y,z); G.add(m); return m; }
function phong(c,extra){ return new THREE.MeshPhongMaterial(Object.assign({color:c,shininess:50,specular:0x444444},extra||{})); }
function lueur(c){ return new THREE.MeshBasicMaterial({color:c}); }

// Panneau d'une famille : fond à la couleur de la dizaine, cartouche « 3x » et nom de la famille.
function drawPanelCanvas(R,d){
  const W=Math.round((PR-PL)*PPU), Hh=Math.round((PT-PB)*PPU);
  const f=PPU/180;
  return ctex(W,Hh,(g)=>{
    const px=x=>(x-PL)*PPU, py=y=>(PT-y)*PPU;
    const base=DIZ[d];
    g.fillStyle=base; g.fillRect(0,0,W,Hh);
    noise(g,W,Hh,.05,31+d,900);
    const cs=0.9*PPU;
    for(let k=0;k<10;k++){
      const [lx,ly]=cellLocal(k);
      const x0=px(lx-0.45), y0=py(ly+0.45);
      const n=R.id*100+d*10+k;
      g.fillStyle=base; g.fillRect(x0,y0,cs,cs);
      g.lineWidth=7*f; g.strokeStyle='#121212'; g.strokeRect(x0+3*f,y0+3*f,cs-6*f,cs-6*f);
      const dark=lum(base)<0.42;
      g.fillStyle=dark?'#ffffff':'#111111';
      g.font=`700 ${32*f}px -apple-system, "Avenir Next", Arial, sans-serif`;
      g.textBaseline='top';
      g.fillText(String(n),x0+11*f,y0+8*f);
      if(!ELS[n]){ g.fillStyle=dark?'rgba(255,255,255,.18)':'rgba(0,0,0,.12)'; g.fillRect(x0+cs*.3,y0+cs*.3,cs*.55,cs*.55); }
    }
    // cartouche : dizaine et famille
    const cx=px(-0.2), cy=py(1.72), cw=1.75*PPU, ch=0.8*PPU;
    g.fillStyle='#141a33'; g.beginPath(); g.roundRect?g.roundRect(cx,cy,cw,ch,16*f):g.rect(cx,cy,cw,ch); g.fill();
    g.strokeStyle='#d4a943'; g.lineWidth=5*f; g.stroke();
    g.fillStyle='#ffffff'; g.textAlign='center'; g.textBaseline='middle';
    g.font=`800 ${58*f}px -apple-system, "Avenir Next", "Arial Black", sans-serif`;
    g.fillText((R.id?R.id:'')+String(d)+'x',cx+cw/2,cy+ch*0.34);
    const fam=FAMS[R.id][d]||'—';
    let taille=30*f; g.font=`700 ${taille}px -apple-system, "Avenir Next", Arial, sans-serif`;
    while(g.measureText(fam).width>cw-16*f && taille>12*f){ taille-=1; g.font=`700 ${taille}px -apple-system, "Avenir Next", Arial, sans-serif`; }
    g.fillStyle='#f3d98a'; g.fillText(fam,cx+cw/2,cy+ch*0.76);
    g.textAlign='left';
    g.lineWidth=12*f; g.strokeStyle='#5b4512'; g.strokeRect(6*f,6*f,W-12*f,Hh-12*f);
  });
}

/* ---------- images des combattants : réduites à la volée, seulement autour de la pièce courante ---------- */
const imgURL=n=>ELS[n]?'combattant-'+ELS[n].id+'.jpg':'';
const imgTex={};
function loadTex(n){
  if(imgTex[n]) return imgTex[n];
  const cv=document.createElement('canvas'); cv.width=cv.height=192;
  const g=cv.getContext('2d'); g.fillStyle='#1b2140'; g.fillRect(0,0,192,192);
  const t=new THREE.CanvasTexture(cv); t.encoding=THREE.sRGBEncoding; t.anisotropy=4; imgTex[n]=t;
  if(ELS[n]){ const im=new Image(); im.onload=()=>{ const s=Math.min(im.width,im.height); g.drawImage(im,(im.width-s)/2,0,s,s,0,0,192,192); t.needsUpdate=true; }; im.src=imgURL(n); }
  return t;
}
function dropTex(n){ const t=imgTex[n]; if(t){ t.dispose(); delete imgTex[n]; } }
// Pastille dorée des combattants possédés.
const badgeMat=new THREE.MeshBasicMaterial({transparent:true,map:ctex(64,64,(g)=>{ g.fillStyle='#d4a943'; g.beginPath(); g.arc(32,32,29,0,7); g.fill(); g.strokeStyle='#5b4512'; g.lineWidth=4; g.stroke(); g.strokeStyle='#1b1406'; g.lineWidth=8; g.lineCap='round'; g.lineJoin='round'; g.beginPath(); g.moveTo(18,33); g.lineTo(28,43); g.lineTo(46,21); g.stroke(); })});

// Panneaux et images d'une pièce, construits à la demande (la mémoire reste raisonnable).
const panneauxFaits={};
function ensurePanels(rid){
  if(panneauxFaits[rid]) return;
  const R=ROOMS[rid]; const G=new THREE.Group(); scene.add(G); const objs={G,meshes:[]};
  for(let d=0;d<10;d++){
    const B=PANELS[rid][d].B;
    const W=PR-PL, Hh=PT-PB, cy0=(PT+PB)/2;
    const frame=new THREE.Mesh(new THREE.BoxGeometry(W+0.22,Hh+0.22,0.08), M.or);
    frame.position.copy(l2w(B,0,cy0,-0.045)); orient(frame,B); G.add(frame);
    const pm=plane(W,Hh,new THREE.MeshBasicMaterial({map:drawPanelCanvas(R,d)}));
    pm.position.copy(l2w(B,0,cy0,0.0)); orient(pm,B); G.add(pm);
    for(let k=0;k<10;k++){
      const n=rid*100+d*10+k; if(!ELS[n]) continue;
      const [lx,ly]=cellLocal(k);
      const im=plane(0.6,0.6,new THREE.MeshBasicMaterial({color:0xffffff}));
      im.position.copy(l2w(B,lx+0.12,ly-0.12,0.014)); orient(im,B); im.userData.n=n; G.add(im);
      SLOTS[n].img=im; slotMeshes.push(im); objs.meshes.push(im);
      if(possede(n)){ const b=plane(0.2,0.2,badgeMat); b.position.copy(l2w(B,lx+0.33,ly+0.2,0.02)); orient(b,B); G.add(b); }
    }
  }
  panneauxFaits[rid]=objs;
}
function dropPanels(rid){
  const o=panneauxFaits[rid]; if(!o) return;
  scene.remove(o.G);
  o.G.traverse(m=>{ if(m.geometry) m.geometry.dispose(); if(m.material && m.material!==badgeMat && m.material!==M.or){ if(m.material.map && !Object.values(imgTex).includes(m.material.map)) m.material.map.dispose(); m.material.dispose(); } });
  for(const im of o.meshes){ const i=slotMeshes.indexOf(im); if(i>=0) slotMeshes.splice(i,1); SLOTS[im.userData.n].img=null; dropTex(im.userData.n); }
  delete panneauxFaits[rid];
}
// Garde construites la pièce courante et ses voisines ; libère les autres.
function gererPanneaux(rid){
  for(const r of [rid,rid-1,rid+1]) if(r>=0 && r<ROOMS.length) ensurePanels(r);
  for(const k of Object.keys(panneauxFaits)){ if(Math.abs(+k-rid)>1) dropPanels(+k); }
}

// Objet repère au centre de chaque pièce, tiré de son domaine ; certains bougent.
function repere(LG,T){
  const acc=new THREE.Color(T.acc);
  switch(T.repere){
    case 'atome':{ cyl(LG,0.7,0.9,0.9,M.orSombre,0,0.45,-3); const g=new THREE.Group(); g.position.set(0,3.2,-3); LG.add(g);
      const cols=[0xe53935,0x1e88e5]; for(let i=0;i<9;i++){ sphere(g,0.32,phong(cols[i%2]),(i%3-1)*0.32,(Math.floor(i/3)-1)*0.32,((i*7)%3-1)*0.25,16); }
      for(let i=0;i<3;i++){ const o=new THREE.Group(); o.rotation.set(i*1.05,i*0.6,0); g.add(o); const t=new THREE.Mesh(new THREE.TorusGeometry(1.8,0.035,8,60),lueur(0x9fd8ff)); o.add(t); const e=sphere(o,0.14,lueur(0xffffff),1.8,0,0,12); ANIMES.push({obj:o,f:(tt,ob)=>{ ob.rotation.z=tt*(0.9+i*0.35); }}); }
      ANIMES.push({obj:g,f:(tt,ob)=>{ ob.rotation.y=tt*0.3; }}); break; }
    case 'planete':{ cyl(LG,0.6,0.9,0.8,M.orSombre,0,0.4,-3); const p=sphere(LG,1.4,phong(0xd9a35b,{emissive:0x2a1806}),0,3.4,-3,40);
      const anneau=new THREE.Mesh(new THREE.RingGeometry(1.9,2.7,64),new THREE.MeshBasicMaterial({color:0xe8d2a0,side:THREE.DoubleSide,transparent:true,opacity:.75})); anneau.position.set(0,3.4,-3); anneau.rotation.x=-1.2; LG.add(anneau);
      const lune=sphere(LG,0.3,phong(0xcfd6e6),0,3.4,-3,16); ANIMES.push({obj:lune,f:(tt,ob)=>{ ob.position.set(Math.cos(tt*0.6)*3.3,3.4+Math.sin(tt*0.6)*0.6,-3+Math.sin(tt*0.6)*3.3); }});
      ANIMES.push({obj:p,f:(tt,ob)=>{ ob.rotation.y=tt*0.25; }}); break; }
    case 'volcan':{ const c=new THREE.Mesh(new THREE.CylinderGeometry(0.55,2.4,3.2,24,1,true),phong(0x5a3a28)); c.position.set(0,1.6,-3); LG.add(c);
      const lave=cyl(LG,0.5,0.5,0.06,lueur(0xff5a1f),0,3.18,-3,20); const fum=[];
      for(let i=0;i<5;i++){ fum.push(sphere(LG,0.35,new THREE.MeshLambertMaterial({color:0x777777,transparent:true,opacity:.5}),0,3.5,-3,10)); }
      fum.forEach((s,i)=>ANIMES.push({obj:s,f:(tt,ob)=>{ const u=((tt*0.25+i/5)%1); ob.position.set(Math.sin(u*6+i)*0.4,3.4+u*4,-3); ob.scale.setScalar(0.6+u*1.8); ob.material.opacity=0.55*(1-u); }}));
      ANIMES.push({obj:lave,f:(tt,ob)=>{ ob.material.color.setHSL(0.04,1,0.45+0.1*Math.sin(tt*4)); }}); break; }
    case 'arbre':{ cyl(LG,0.35,0.55,3.2,M.boisSombre,0,1.6,-3,12); const feu=new THREE.Group(); feu.position.set(0,3.8,-3); LG.add(feu);
      for(let i=0;i<7;i++){ const a=i/7*Math.PI*2; sphere(feu,1.0+((i*13)%5)/10,phong([0x3f9a4c,0x58b860,0x2e7d3a][i%3]),Math.cos(a)*1.1,((i*7)%3-1)*0.4,Math.sin(a)*1.1,14); }
      sphere(feu,1.3,phong(0x4caf50),0,0.6,0,16);
      for(let i=0;i<6;i++){ const a=i/6*Math.PI*2; sphere(feu,0.14,phong(0xe53935),Math.cos(a)*1.6,-0.6,Math.sin(a)*1.6,10); }
      ANIMES.push({obj:feu,f:(tt,ob)=>{ ob.rotation.z=Math.sin(tt*0.8)*0.04; ob.rotation.x=Math.cos(tt*0.6)*0.03; }}); break; }
    case 'adn':{ cyl(LG,0.7,0.9,0.5,M.orSombre,0,0.25,-3); const g=new THREE.Group(); g.position.set(0,0.6,-3); LG.add(g);
      for(let i=0;i<24;i++){ const y=i*0.22, a=i*0.45; const p1=new V3(Math.cos(a)*0.9,y,Math.sin(a)*0.9), p2=new V3(-Math.cos(a)*0.9,y,-Math.sin(a)*0.9);
        sphere(g,0.13,phong(0xe8505b),p1.x,p1.y,p1.z,10); sphere(g,0.13,phong(0x4d8be8),p2.x,p2.y,p2.z,10);
        const b=new THREE.Mesh(new THREE.CylinderGeometry(0.035,0.035,1.8,6),phong(0xf2e8e4)); b.position.set(0,y,0); b.rotation.z=Math.PI/2; b.rotation.y=-a; g.add(b); }
      ANIMES.push({obj:g,f:(tt,ob)=>{ ob.rotation.y=tt*0.5; }}); break; }
    case 'globe':{ cyl(LG,0.5,0.8,0.3,M.boisSombre,0,0.15,-3); cyl(LG,0.08,0.08,2.0,M.or,0,1.2,-3,8);
      const tex=ctex(512,256,(g,w,h)=>{ g.fillStyle='#2f7fc0'; g.fillRect(0,0,w,h); const r=rnd(77); g.fillStyle='#d9c27a'; for(let i=0;i<14;i++){ g.beginPath(); g.ellipse(r()*w,h*0.2+r()*h*0.6,20+r()*60,12+r()*40,r()*3,0,7); g.fill(); } g.fillStyle='#7fb069'; for(let i=0;i<10;i++){ g.beginPath(); g.ellipse(r()*w,h*0.25+r()*h*0.5,10+r()*30,8+r()*20,r()*3,0,7); g.fill(); } g.strokeStyle='rgba(255,255,255,.35)'; g.lineWidth=1; for(let k=1;k<8;k++){ g.beginPath(); g.moveTo(0,k*h/8); g.lineTo(w,k*h/8); g.stroke(); g.beginPath(); g.moveTo(k*w/8,0); g.lineTo(k*w/8,h); g.stroke(); } });
      const gl=new THREE.Mesh(new THREE.SphereGeometry(1.3,40,28),new THREE.MeshPhongMaterial({map:tex,shininess:60})); gl.position.set(0,3.4,-3); gl.rotation.z=0.4; LG.add(gl);
      const m=new THREE.Mesh(new THREE.TorusGeometry(1.45,0.05,8,60,Math.PI*1.4),M.or); m.position.set(0,3.4,-3); m.rotation.y=Math.PI/2; LG.add(m);
      ANIMES.push({obj:gl,f:(tt,ob)=>{ ob.rotation.y=tt*0.35; }}); break; }
    case 'colonnes':{ for(let i=0;i<6;i++){ const a=i/6*Math.PI*2; const x=Math.cos(a)*2.1, z=-3+Math.sin(a)*2.1; cyl(LG,0.25,0.28,4.2,M.pierre,x,2.1,z,14); box(LG,0.7,0.2,0.7,M.pierre,x,4.3,z); box(LG,0.7,0.2,0.7,M.pierre,x,0.1,z); }
      const t=new THREE.Mesh(new THREE.TorusGeometry(2.1,0.18,8,40),M.pierre); t.rotation.x=Math.PI/2; t.position.set(0,4.5,-3); LG.add(t);
      const amph=new THREE.Group(); amph.position.set(0,0,-3); LG.add(amph); cyl(amph,0.5,0.6,0.6,M.pierre,0,0.3,0); const corps=new THREE.Mesh(new THREE.LatheGeometry([[0,0],[0.25,0],[0.55,0.4],[0.6,0.9],[0.35,1.4],[0.2,1.6],[0.28,1.75]].map(p=>new THREE.Vector2(p[0],p[1])),24),phong(0xb5582a)); corps.position.y=0.6; amph.add(corps);
      ANIMES.push({obj:amph,f:(tt,ob)=>{ ob.rotation.y=tt*0.2; }}); break; }
    case 'chevalet':{ const g=new THREE.Group(); g.position.set(0,0,-3); LG.add(g);
      for(const s of [-1,1]){ const p=box(g,0.08,3.2,0.08,M.bois,s*0.7,1.6,0); p.rotation.z=s*-0.12; } box(g,0.08,3.0,0.08,M.bois,0,1.5,-0.6).rotation.x=-0.3;
      const tab=ctex(256,200,(c,w,h)=>{ const gr=c.createLinearGradient(0,0,0,h); gr.addColorStop(0,'#f6c869'); gr.addColorStop(1,'#e2703a'); c.fillStyle=gr; c.fillRect(0,0,w,h); c.fillStyle='#fff3c0'; c.beginPath(); c.arc(170,70,28,0,7); c.fill(); c.fillStyle='#2e5d4b'; c.beginPath(); c.moveTo(0,h); c.lineTo(80,100); c.lineTo(150,150); c.lineTo(256,110); c.lineTo(256,h); c.fill(); c.strokeStyle='#5b3a1a'; c.lineWidth=12; c.strokeRect(0,0,w,h); });
      box(g,1.9,1.5,0.06,new THREE.MeshLambertMaterial({map:tab}),0,2.3,0.08); box(g,1.7,0.08,0.3,M.bois,0,1.5,0.1);
      const buste=new THREE.Group(); buste.position.set(2.4,0,-1.8); LG.add(buste); cyl(buste,0.45,0.5,1.1,M.pierre,0,0.55,0); sphere(buste,0.35,M.pierre,0,1.55,0,20); cyl(buste,0.12,0.15,0.3,M.pierre,0,1.25,0); box(buste,0.9,0.4,0.45,M.pierre,0,1.0,0);
      ANIMES.push({obj:buste,f:(tt,ob)=>{ ob.rotation.y=Math.sin(tt*0.4)*0.6; }}); break; }
    case 'livre':{ cyl(LG,0.7,0.9,1.0,M.boisSombre,0,0.5,-3); const g=new THREE.Group(); g.position.set(0,1.4,-3); LG.add(g);
      const page=ctex(256,320,(c,w,h)=>{ c.fillStyle='#f4ead2'; c.fillRect(0,0,w,h); c.fillStyle='#8a6a3a'; for(let y=30;y<h-20;y+=14){ c.fillRect(20,y,w-40-((y*7)%50),3); } c.fillStyle='#b0402a'; c.font='bold 54px Georgia, serif'; c.fillText('A',20,70); });
      for(const s of [-1,1]){ const p=box(g,1.3,0.06,1.7,new THREE.MeshLambertMaterial({map:page}),s*0.66,0.1,0); p.rotation.z=s*0.18; }
      box(g,2.8,0.12,1.8,phong(0x7a1f1f),0,-0.02,0);
      const plume=new THREE.Group(); plume.position.set(0.9,0.9,0.2); g.add(plume); const pl=new THREE.Mesh(new THREE.ConeGeometry(0.12,1.3,8),phong(0xf5f0e6)); pl.rotation.z=-0.6; plume.add(pl);
      ANIMES.push({obj:plume,f:(tt,ob)=>{ ob.position.y=0.9+Math.sin(tt*1.4)*0.12; ob.rotation.y=Math.sin(tt*0.7)*0.5; }});
      ANIMES.push({obj:g,f:(tt,ob)=>{ ob.rotation.y=Math.sin(tt*0.3)*0.25; }}); break; }
    case 'polyedres':{ cyl(LG,0.7,0.9,0.9,M.orSombre,0,0.45,-3); const g=new THREE.Group(); g.position.set(0,3.4,-3); LG.add(g);
      const formes=[new THREE.IcosahedronGeometry(0.9),new THREE.OctahedronGeometry(0.7),new THREE.DodecahedronGeometry(0.65),new THREE.TetrahedronGeometry(0.75)];
      formes.forEach((geo,i)=>{ const a=i/4*Math.PI*2; const m=new THREE.Mesh(geo,phong([0xffd23f,0x4fc3f7,0xef5350,0x66bb6a][i],{flatShading:true})); m.position.set(Math.cos(a)*1.6,Math.sin(i)*0.4,Math.sin(a)*1.6); g.add(m);
        const w=new THREE.LineSegments(new THREE.EdgesGeometry(geo),new THREE.LineBasicMaterial({color:0xffffff})); m.add(w); ANIMES.push({obj:m,f:(tt,ob)=>{ ob.rotation.x=tt*(0.5+i*0.2); ob.rotation.y=tt*(0.3+i*0.1); }}); });
      ANIMES.push({obj:g,f:(tt,ob)=>{ ob.rotation.y=tt*0.25; }}); break; }
  }
}
// Rayon autour du centre de la pièce qu'on ne traverse pas en visite libre.
const RAYON_REPERE={atome:1.2,planete:1.2,volcan:2.5,arbre:2.0,adn:1.2,globe:1.0,colonnes:2.6,chevalet:2.8,livre:1.6,polyedres:1.2};

function buildRoom(R){
  const T=R.T; const G=new THREE.Group(); scene.add(G); roomGroups.push(G);
  const tx=texturesPiece(T,R.id);
  const shp=new THREE.Shape(POLY.map(p=>new THREE.Vector2(p[0],-p[1])));
  const fg=new THREE.ShapeGeometry(shp); fg.rotateX(-Math.PI/2);
  tx.sol.repeat.set(1/2.4,1/2.4);
  const floor=new THREE.Mesh(fg,new THREE.MeshLambertMaterial({map:tx.sol})); floor.position.copy(R.o); floor.userData.floor=true; G.add(floor); floorMeshes.push(floor);
  const cshp=new THREE.Shape(POLY.map(p=>new THREE.Vector2(p[0],p[1])));
  const cg=new THREE.ShapeGeometry(cshp); cg.rotateX(Math.PI/2);
  tx.plaf.repeat.set(1/4,1/4);
  const ceil=new THREE.Mesh(cg,new THREE.MeshBasicMaterial({map:tx.plaf})); ceil.position.set(R.o.x,H,R.o.z); G.add(ceil);
  const LG=new THREE.Group(); LG.position.copy(R.o); G.add(LG);
  const wmat=new THREE.MeshLambertMaterial({map:tx.mur});
  for(let i=0;i<POLY.length-1;i++){ const a=POLY[i],b=POLY[i+1]; wallPiece(LG,a[0],a[1],b[0],b[1],0,H,wmat,3); }
  wallPiece(LG,8,8,2.2,8,0,H,wmat,3); wallPiece(LG,-2.2,8,-8,8,0,H,wmat,3); wallPiece(LG,2.2,8,-2.2,8,3.2,H,wmat,3);
  overviewHidden.push(box(LG,0.25,3.4,0.5,M.orSombre,-2.3,1.7,8), box(LG,0.25,3.4,0.5,M.orSombre,2.3,1.7,8), box(LG,4.85,0.3,0.5,M.orSombre,0,3.35,8));
  // plinthes et frise dorée
  const segs=[[[-8,7.4],[-8,-3]],[[-8,-3],[-4,-7]],[[-4,-7],[4,-7]],[[4,-7],[8,-3]],[[8,-3],[8,7.4]]];
  const frise=phong(new THREE.Color(T.acc).getHex(),{emissive:new THREE.Color(T.acc).multiplyScalar(0.25).getHex()});
  for(const [a,b] of segs){ const dx=b[0]-a[0],dz=b[1]-a[1],L=Math.hypot(dx,dz); const nx=-dz/L,nz=dx/L; const ry=Math.atan2(nx,nz);
    box(LG,L-0.1,0.5,0.14,M.boisSombre,(a[0]+b[0])/2+nx*0.07,0.25,(a[1]+b[1])/2+nz*0.07,ry);
    box(LG,L-0.1,0.12,0.1,frise,(a[0]+b[0])/2+nx*0.05,7.2,(a[1]+b[1])/2+nz*0.05,ry); }
  // tapis d'accueil aux couleurs du domaine
  const tapis=plane(5.5,4,new THREE.MeshLambertMaterial({map:ctex(256,192,(g,w,h)=>{ g.fillStyle=T.mur2; g.fillRect(0,0,w,h); g.strokeStyle=T.acc; g.lineWidth=8; g.strokeRect(10,10,w-20,h-20); g.lineWidth=3; g.strokeRect(24,24,w-48,h-48); })})); tapis.rotation.x=-Math.PI/2; tapis.position.set(0,0.01,-3); LG.add(tapis);
  // lumière d'ambiance
  for(const z of [-4,0.5,5]) box(LG,0.25,0.05,2.6,M.lamp,0,H-0.05,z);
  repere(LG,T);
  // positions des panneaux et des emplacements (sans les construire)
  PANELS[R.id]=[];
  for(let d=0;d<10;d++){
    const B=basis(R,d); const cy0=(PT+PB)/2;
    PANELS[R.id][d]={B,center:l2w(B,0,cy0,0)};
    for(let k=0;k<10;k++){ const n=R.id*100+d*10+k; const [lx,ly]=cellLocal(k); SLOTS[n]={n,room:R.id,d,k,pos:l2w(B,lx,ly,0.012),B,img:null}; }
  }
  // enseigne côté couloir, avec le logo du domaine
  const sc=document.createElement('canvas'); sc.width=1040; sc.height=200; const sg=sc.getContext('2d');
  const dessinerEnseigne=(logo)=>{ sg.fillStyle='#141a33'; sg.fillRect(0,0,1040,200); sg.strokeStyle='#d4a943'; sg.lineWidth=8; sg.strokeRect(6,6,1028,188); if(logo) sg.drawImage(logo,24,20,160,160); sg.fillStyle='#fff'; sg.textAlign='center'; sg.textBaseline='middle'; let t=56; sg.font=`800 ${t}px -apple-system, "Avenir Next", Arial, sans-serif`; while(sg.measureText(R.name).width>780&&t>30){ t-=2; sg.font=`800 ${t}px -apple-system, "Avenir Next", Arial, sans-serif`; } sg.fillText(R.name,600,82); sg.font='600 38px ui-monospace, Menlo, monospace'; sg.fillStyle='#f3d98a'; sg.fillText(R.range,600,150); };
  dessinerEnseigne(null);
  const stx=new THREE.CanvasTexture(sc); stx.encoding=THREE.sRGBEncoding;
  const logo=new Image(); logo.onload=()=>{ dessinerEnseigne(logo); stx.needsUpdate=true; }; logo.src='domaine-'+T.slug+'.png';
  const sign=plane(5.2,1.0,new THREE.MeshBasicMaterial({map:stx}));
  sign.position.set(R.o.x,3.85,8.02); scene.add(sign); overviewHidden.push(sign);
}

function buildCorridor(){
  const G=new THREE.Group(); scene.add(G);
  const x0=-8, x1=ROOMS[ROOMS.length-1].o.x+8, z0=8, z1=12, hc=4.2;
  const ct=ctex(256,256,(g,w,h)=>{ g.fillStyle='#1d2547'; g.fillRect(0,0,w,h); noise(g,w,h,.12,19,1500); g.strokeStyle='#d4a943'; g.lineWidth=3; g.strokeRect(0,0,w,h); },true);
  const fl=new THREE.Mesh(scaleUV(new THREE.PlaneGeometry(x1-x0,z1-z0),(x1-x0)/2,(z1-z0)/2),new THREE.MeshLambertMaterial({map:ct})); fl.rotation.x=-Math.PI/2; fl.position.set((x0+x1)/2,0.005,(z0+z1)/2); G.add(fl); floorMeshes.push(fl);
  const cw=new THREE.MeshLambertMaterial({map:ctex(256,256,(g,w,h)=>{ g.fillStyle='#e9e1cf'; g.fillRect(0,0,w,h); noise(g,w,h,.05,23,800); g.fillStyle='#141a33'; g.fillRect(0,h-22,w,22); g.fillStyle='#d4a943'; g.fillRect(0,h-26,w,4); },true)});
  wallPiece(G,x1,z1,x0,z1,0,hc,cw,2.5);
  wallPiece(G,x0,z1,x0,z0,0,hc,cw,2.5);
  wallPiece(G,x1,z0,x1,z1,0,hc,cw,2.5);
  const ce=new THREE.Mesh(new THREE.PlaneGeometry(x1-x0,z1-z0),new THREE.MeshLambertMaterial({color:0xd8d4cc})); ce.rotation.x=Math.PI/2; ce.position.set((x0+x1)/2,hc,(z0+z1)/2); G.add(ce); overviewHidden.push(ce);
  const doors=ROOMS.map(R=>R.o.x);
  let xs=x0; const pieces=[];
  for(const dx of doors){ pieces.push([xs,dx-2.2]); xs=dx+2.2; }
  pieces.push([xs,x1]);
  for(const [a,b] of pieces){ overviewHidden.push(wallPiece(G,a,z0+0.01,b,z0+0.01,0,hc,cw,2.5)); }
  for(const dx of doors){ overviewHidden.push(wallPiece(G,dx-2.2,z0+0.01,dx+2.2,z0+0.01,3.2,hc,cw,2.5)); }
  for(let x=x0+3;x<x1;x+=5){ overviewHidden.push(box(G,1.6,0.05,0.25,M.lamp,x,hc-0.04,10)); }
}
