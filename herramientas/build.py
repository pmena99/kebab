# Construye la versión para aficionados de la app del Kebab (solo lectura, sin fotos).
# Uso: python3 build.py <app.html> <D.json> <league.json|-> <salida.html>
import json,sys,datetime
app,dj,lj,out=sys.argv[1:5]
s=open(app,encoding='utf8').read()
if s.startswith('<!doctype html><html><head><meta charset=utf8>'):
    s=s[s.index('<!DOCTYPE html>'):]
    if s.endswith('</body></html>\n</body></html>'): s=s[:-len('</body></html>')]
D=json.load(open(dj))
if lj!='-':
    L=json.load(open(lj)); D['league']={'tabla':L['tabla'],'partidos':L['partidos']}
pub={}
for c in ['players','games','logs','league','squads','staff','seasons']: pub[c]=D.get(c,{})
pub['games']={k:v for k,v in pub['games'].items() if v and not v.get('test')}
pub['logs']={k:v for k,v in pub['logs'].items() if v and v.get('g') in pub['games']}
pub['squads']={k:v for k,v in pub['squads'].items() if k in pub['games']}
for c in ['players','staff']:
    for v in pub[c].values():
        if v: v.pop('ph',None)
for c in ['train','notes','votes']: pub[c]={}
at=datetime.datetime.now(datetime.timezone.utc).isoformat()
BLOCK=('act addok addp adds addsok adj ask bk conv copok cyc dele delg delok delp delpok delsok delts deltsok edit edok edp eds edsok edt edtok ekt end ets etsok fk fkm gok gtab imp impok impv newg nextq nota notok off pass passc phx pl prevq reas reopen rfp riv rst rstok rtipo sel0 setp shr sit sitch sitno star start stc stf stfy subok subs test tipo tmo tog tr trd trdok tre trm trn trok trt trx ttab undo voto voc clk per mapa').split()
shim=('<script>window.__FAN={at:%s,b:%s};try{localStorage.setItem("mk.D",%s);localStorage.removeItem("mk.pend");'
      'const u=JSON.parse(localStorage.getItem("mk.ui")||"{}");if(u.view==="live")u.view="box";u.tt="";u.gt="liga";localStorage.setItem("mk.ui",JSON.stringify(u))}catch(e){}</script>\n'
      %(json.dumps(at),json.dumps({k:1 for k in BLOCK}),json.dumps(json.dumps(pub,ensure_ascii=False),ensure_ascii=False)))
NOHIDE=('pl','clk','per','eds')
css='<style>'+','.join('[data-a="%s"]'%k for k in BLOCK if k not in NOHIDE)+'{display:none!important}.pl,#clk,[data-a=per],[data-a=eds]{pointer-events:none}span.av{display:none!important}</style>\n'
i=s.index('<script>\n{\nconst BADGE=')
s=s[:i]+css+shim+s[i:]
def r(a,b):
    global s
    assert s.count(a)==1,a[:50]; s=s.replace(a,b)
FANAPP='let FAN=ls(' in s
if FANAPP:
    # la app ya trae modo espectador (FAN): solo forzarlo y poner el texto de estado de la web
    r("let FAN=ls('ed')!==1;","let FAN=true;")
    r("loaded?'Para ver los datos, inicia sesión en claude.ai':'Conectando…'","'Vista para aficionados · datos del '+new Date(window.__FAN.at).toLocaleString('es-ES',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})")
    r("<title>Estadísticas Amigos del Kebab</title>","<title>Amigos del Kebab · Estadísticas</title>")
else:
    r("if(b&&!b.disabled)X[b.dataset.a]?.(b.dataset.v,e,b)","if(b&&!b.disabled&&!window.__FAN.b[b.dataset.a])X[b.dataset.a]?.(b.dataset.v,e,b)")
    r("'Sin conexión con la nube: guardado en este móvil'","'Vista para aficionados · datos del '+new Date(window.__FAN.at).toLocaleString('es-ES',{day:'numeric',month:'long',hour:'2-digit',minute:'2-digit'})")
    r("<title>Estadísticas Amigos del Kebab</title>","<title>Amigos del Kebab · Estadísticas</title>")
    r("${marca(...nx)?.live?'Seguir anotando':'Comenzar partido'}","${marca(...nx)?.live?'Ver en juego':window.__FAN?'Ver previa':'Comenzar partido'}")
    r("function vSetup(g){","function vSetup(g){if(window.__FAN)return bar('live')+`<div class=\"in\"><h1>${esc(noms(g).join(' - '))}</h1><p class=\"mut\">${esc(fecha(g.date))}${g.time?', '+esc(g.time):''}${g.place?'. '+esc(g.place):''}</p><p>${g.j?'Jornada '+esc(g.j)+'. ':''}Partido por jugar. Cuando se juegue, aquí estarán el acta y las jugadas.</p><p class=\"row\">${nomL(g.rival)?`<button data-a=\"inf\" data-v=\"${esc(nomL(g.rival))}\">Informe del rival</button>`:''}<button data-a=\"cart\">Cartel de previa</button></p></div>`;")
    r("function vVoto(g,R){","function vVoto(g,R){if(window.__FAN)return'';")
    r("const vNotas=()=>{","const vNotas=()=>{if(window.__FAN)return'';")
open(out,'w',encoding='utf8').write(s)
print('ok',len(s),{k:len(v) for k,v in pub.items()})
