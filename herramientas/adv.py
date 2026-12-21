# Posesiones, eficiencia por 100, cuatro factores, on/off y botones de fallo/rebote del rival (21-dic). Aplicar sobre el HTML del Kebab sin envoltorio.
import sys
src,dst=sys.argv[1:3]; s=open(src,encoding='utf8').read()
def r(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
# 1. tipos de jugada del rival
r("rf:'Falta del rival',","rf:'Falta del rival',rx:'Fallo del rival',rr:'Rebote of. del rival',")
r("if((e.y[0]==='r'&&RP[e.y]||e.y==='rf'||e.y==='rt')||e.y==='tm')return b;","if((e.y[0]==='r'&&RP[e.y]||e.y==='rf'||e.y==='rt'||e.y==='rx'||e.y==='rr')||e.y==='tm')return b;")
r("const PT={m1:1,m2:2,m3:3},RP={r1:1,r2:2,r3:3};","const PT={m1:1,m2:2,m3:3},RP={r1:1,r2:2,r3:3},PW={m2:1,x2:1,m3:1,x3:1,m1:.44,x1:.44,ro:-1,to:1};")
# 2. calc: posesiones y puntos con cada jugador en pista
r("hc:{B:0,C:0,BD:0},on:{},off:{},lu:{}};","hc:{B:0,C:0,BD:0},on:{},off:{},lu:{},tc:{},pos:0,op:{},ou:{},ot:{}};")
r("R.lu[[...R.five].sort().join('|')]??={sec:0,us:0,them:0};","R.lu[[...R.five].sort().join('|')]??={sec:0,us:0,them:0,pos:0};")
r("if(e.y==='pf')f.us++;if(e.y==='rf')f.them++;","if(e.y==='pf')f.us++;if(e.y==='rf')f.them++;R.tc[e.y]=(R.tc[e.y]||0)+1;const w=PW[e.y]||0;if(w&&R.five.length){R.pos+=w;for(const p of R.five)R.op[p]=(R.op[p]||0)+w;LU().pos+=w}if(u||r)for(const p of R.five){R.ou[p]=(R.ou[p]||0)+u;R.ot[p]=(R.ot[p]||0)+r}")
# 3. botones del rival
r('<button data-a="tmo" data-v="rt" aria-label="Tiempo muerto del rival">TM</button></div></div></div>`}',
  '<button data-a="tmo" data-v="rt" aria-label="Tiempo muerto del rival">TM</button></div><div class="rs3"><button data-a="riv" data-v="rx" aria-label="Tiro fallado del rival">Fallo</button><button data-a="riv" data-v="rr" aria-label="Rebote ofensivo del rival">Rebote of.</button></div></div></div>`}')
r('.rs1,.rs2{display:grid;','.rs3{grid-column:1/-1}.rs3 button{min-height:34px;font-size:15px}.rs1,.rs2,.rs3{display:grid;')
s=s.replace('.rs1,.rs2{grid-auto-flow:row}','.rs1,.rs2,.rs3{grid-auto-flow:row}')
s=s.replace('.rs1,.rs2{grid-auto-flow:column}.rv .rs1 button+button,.rv .rs2 button+button','.rs1,.rs2,.rs3{grid-auto-flow:column}.rv .rs1 button+button,.rv .rs2 button+button,.rv .rs3 button+button')
# 4. vistas
HELP=r'''
const f1=v=>isFinite(v)?String(Math.round(v*10)/10).replace('.',','):'-',p0=v=>isFinite(v)?Math.round(100*v)+'%':'-',sg=v=>isFinite(v)?(v>0?'+':'')+f1(v):'-';
function efi(Rs){const t={pos:0,us:0,them:0,rx:0,rr:0,r1:0,r2:0,r3:0,n:Rs.length},S=Z();for(const R of Rs){t.pos+=R.pos;t.us+=R.us;t.them+=R.them;for(const k of['rx','rr','r1','r2','r3'])t[k]+=R.tc[k]||0;for(const p in R.st)for(const k in S)S[k]+=R.st[p][k]||0}
 const fga=S.m2+S.x2+S.m3+S.x3,rfga=t.r2+t.r3+t.rx,rk=t.rx>0;
 return{...t,S,o:100*t.us/t.pos,d:100*t.them/t.pos,ff:[['Acierto (eFG%)',p0((S.m2+1.5*S.m3)/fga),rk?p0((t.r2+1.5*t.r3)/rfga):'-','Tiros de campo, con el triple valiendo 1,5'],['Pérdidas por posesión',p0(S.to/t.pos),p0(S.st/t.pos),'Del rival solo cuentan nuestros robos'],['Rebote ofensivo',p0(S.ro/(S.x2+S.x3)),t.rr||rk?p0(t.rr/(t.rr+S.rd)):'-','Fallos propios que se recuperan'],['Tiros libres por tiro',p0(S.m1/fga),rk?p0(t.r1/rfga):'-','Tiros libres anotados por cada tiro de campo']],rk}}
function vEfi(Rs,tit,nm){const e=efi(Rs);if(e.pos<10)return'';return`<h2>${tit}</h2><div class="kf"><div><b>${Math.round(e.pos/(e.n||1))}</b>posesiones${e.n>1?' por partido':''}</div><div><b>${f1(e.o)}</b>puntos por 100</div><div><b>${f1(e.d)}</b>encajados por 100</div><div><b>${sg(e.o-e.d)}</b>neto por 100</div></div>
 <h3 style="margin-top:16px">Cuatro factores</h3><div class="scroll"><table style="max-width:560px"><thead><tr><th style="text-align:left">Factor</th><th>${esc(nm[0])}</th><th>${esc(nm[1])}</th></tr></thead><tbody>${e.ff.map(([a,b,c,x])=>`<tr><td style="text-align:left">${a}<br><small class="mut">${x}</small></td><td><b>${b}</b></td><td>${c}</td></tr>`).join('')}</tbody></table></div><p class="mut">Posesiones estimadas: tiros de campo + 0,44 × tiros libres − rebotes ofensivos + pérdidas.${e.rk?'':' Para tener los datos del rival, anota sus «Fallo» y «Rebote of.» en el panel del rival.'}</p>`}
function vOnOff(Rs){const P0=Rs.reduce((a,R)=>a+R.pos,0),U=Rs.reduce((a,R)=>a+R.us,0),T=Rs.reduce((a,R)=>a+R.them,0),M={};for(const R of Rs)for(const p in R.op){const m=M[p]??={pos:0,us:0,them:0,sec:0,gp:0};m.pos+=R.op[p];m.us+=R.ou[p]||0;m.them+=R.ot[p]||0;m.sec+=R.st[p]?.sec||0;m.gp++}
 const L=Object.entries(M).filter(([,m])=>m.pos>=25).map(([p,m])=>{const on=100*(m.us-m.them)/m.pos,op=P0-m.pos,off=op>=15?100*((U-m.us)-(T-m.them))/op:NaN;return{p,m,on,off,df:on-off}}).sort((a,b)=>b.on-a.on);if(!L.length)return'';
 return`<h2>Con cada jugador en pista</h2><p class="mut">Diferencia de puntos por cada 100 posesiones con el jugador en pista y en el banquillo. Mínimo 25 posesiones en pista.</p><div class="scroll"><table style="max-width:620px"><thead><tr><th style="text-align:left">Jugador</th><th>Min</th><th>Pos.</th><th>Pts/100</th><th>Enc./100</th><th>En pista</th><th>En banquillo</th></tr></thead><tbody>${L.map(({p,m,on,off})=>`<tr><td style="text-align:left">${esc(P(p).n)} ${esc(P(p).name)}</td><td>${Math.round(m.sec/60)}</td><td>${Math.round(m.pos)}</td><td>${f1(100*m.us/m.pos)}</td><td>${f1(100*m.them/m.pos)}</td><td><b>${sg(on)}</b></td><td>${sg(off)}</td></tr>`).join('')}</tbody></table></div>`}
'''
r("const VAL='<p class=\"mut\">Val:","%HELP%const VAL='<p class=\"mut\">Val:")
s=s.replace('%HELP%',HELP.strip('\n')+'\n')
# quintetos con posesiones
r("const a=L[k]??={sec:0,us:0,them:0},b=R.lu[k];a.sec+=b.sec;a.us+=b.us;a.them+=b.them}","const a=L[k]??={sec:0,us:0,them:0,pos:0},b=R.lu[k];a.sec+=b.sec;a.us+=b.us;a.them+=b.them;a.pos+=b.pos||0}")
r("<small>${x.sec?mmss(x.sec)+' juntos, ':''}${x.us}-${x.them}</small>","<small>${x.sec?mmss(x.sec)+' juntos, ':''}${x.us}-${x.them}${x.pos>=10?`, ${Math.round(x.pos)} posesiones, ${sg(100*(x.us-x.them)/x.pos)} por 100`:''}</small>")
# en el acta del partido: tras «Por cuartos»
r("<td><b>${R[k]}</b></td></tr>`).join('')}</tbody></table></div>\n","<td><b>${R[k]}</b></td></tr>`).join('')}</tbody></table></div>\n${vEfi([R],'Eficiencia',['Kebab',g.rival])}\n")
# temporada
for v in ('ellos','ellas'):
    a="${vQuint(E,240,'Al menos 4 minutos juntos en la temporada. Diferencia de puntos con %s en pista.')}"%v
    if a in s: s=s.replace(a,a+"${vEfi(E,'Eficiencia de la temporada',['Kebab','Rivales'])}${vOnOff(E)}"); break
else: raise SystemExit('vQuint season not found')
open(dst,'w',encoding='utf8').write(s); print('ok')
