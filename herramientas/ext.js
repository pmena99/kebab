// Saca de la app del Kebab los datos públicos para la web de aficionados.
// Uso: node ext.js D.json app.html > data.json   (D.json = volcado de la BD sin fotos)
const {chromium}=require('/opt/node22/lib/node_modules/playwright');const fs=require('fs');
(async()=>{const D=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.addInitScript(D=>{localStorage.setItem('mk.D',JSON.stringify(D));localStorage.setItem('mk.ui',JSON.stringify({tab:'games'}))},D);
await p.goto('file://'+process.argv[3]);await p.waitForTimeout(1200);
const out=await p.evaluate((D)=>{const PT={m1:1,m2:2,m3:3},RP={r1:1,r2:2,r3:3};const games=[],withLog=new Set(Object.keys(D.logs).map(k=>k.split('~')[0]));
 for(const [id,g] of Object.entries(D.games).sort((a,b)=>(a[1].date+a[1].time)<(b[1].date+b[1].time)?-1:1)){if(g.test||!g)continue;
  const o={id,j:+g.j||null,date:g.date,time:g.time||'',place:g.place||'',rival:g.rival,home:!!g.home};
  if(withLog.has(id)){const R=calc(id);if(R.q){o.us=R.us;o.them=R.them;o.ended=R.ended;o.qs=R.qs;
    o.tm={us:Object.values(R.tm).reduce((a,x)=>a+x.tm,0),them:Object.values(R.tm).reduce((a,x)=>a+x.rt,0)};
    o.box=R.squad.filter(p=>R.st[p]?.gp).map(p=>{const s=R.st[p];return{p,m1:s.m1,a1:s.m1+s.x1,m2:s.m2,a2:s.m2+s.x2,m3:s.m3,a3:s.m3+s.x3,rd:s.rd,ro:s.ro,as:s.as,st:s.st,bk:s.bk,to:s.to,pf:s.pf,fd:s.fd,sec:s.sec,pm:s.pm}});
    const T=R.log.filter(e=>/^[mx][23]$/.test(e.y)&&e.l);o.shots=T.map(e=>({p:e.p,y:e.y,l:e.l,q:e.q}));
    o.flow=R.log.filter(e=>(PT[e.y]||RP[e.y])).map(e=>[e.q,e.t,e.us,e.them]);}}
  if(o.us==null&&g.final){o.us=g.final.us;o.them=g.final.them;o.ended=true}
  games.push(o)}
 const players=Object.entries(D.players).filter(([k,v])=>v&&v.name&&v.name!=='Borrado').map(([k,v])=>({id:k,n:v.n,name:v.name,pos:v.pos||''}));
 return{team:'CB Macasta - Amigos del Kebab',short:'Kebab',updated:new Date().toISOString(),games,players,league:D.league,seasons:D.seasons}},D);
for(const g of out.games.filter(g=>g.shots?.length)){const q=await b.newPage();await q.addInitScript(([D,id])=>{localStorage.setItem('mk.D',JSON.stringify(D));localStorage.setItem('mk.ui',JSON.stringify({tab:'games',g:id,view:'box'}))},[D,g.id]);await q.goto('file://'+process.argv[3]);await q.waitForTimeout(800);
 const clean=h=>h.replace(/ data-[a-z]+="[^"]*"/g,'').replace(/ tabindex="[^"]*"/g,'');g.court=clean(await q.$eval('.cm svg',e=>e.outerHTML));g.courtP={};
 for(const pid of [...new Set(g.shots.map(s=>s.p))]){const bt=await q.$(`[data-a=shp][data-v="${pid}"]`);if(!bt)continue;await bt.click();await q.waitForTimeout(80);g.courtP[pid]=clean(await q.$eval('.cm svg',e=>e.outerHTML))}await q.close()}
fs.writeFileSync('data.json',JSON.stringify(out));console.error('games',out.games.length,'box',out.games.filter(g=>g.box).map(g=>g.id),'errs',errs);await b.close()})();
