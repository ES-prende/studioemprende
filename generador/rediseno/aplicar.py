"""Viste con el diseño nuevo todas las páginas ya construidas en web/ (lo llama construir.py al final).
Conserva de cada página su cabecera (título, descripción, canonical, datos para Google, medición) y cambia el cuerpo.
Si algo no cuadra, termina con error para que no se publique nada."""
import re,os,sys,glob,base64,shutil,copy,json,tempfile
from bs4 import BeautifulSoup as BS, NavigableString as NS
AQUI=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.abspath(sys.argv[1]); sys.path.insert(0,AQUI); sys.dont_write_bytecode=True
M=AQUI+'/maqueta/'; TMP=tempfile.mkdtemp(); D=TMP+'/prev/'; os.makedirs(D)
L='https://studioemprende.com'
src=open(AQUI+'/vestir.py').read(); CSS=re.search(r"CSS='''(.*?)'''",src,re.S).group(1)+'''
.cont .item h3,.item .h3{font-weight:500;font-size:25px;line-height:1.25;margin:0 0 8px}
.art .gl,.cont .gl{padding:0;list-style:none}.art .gl a{color:var(--tinta);text-decoration:none}.gl li::marker{content:""}
.item ul{padding-left:22px;font-size:19px}.item ul li{margin:0 0 8px}
.art dl{font-size:19px}.art form{display:none}.art svg,.item svg{max-width:100%;height:auto}
.art img,.item img,.art video{max-width:100%;height:auto;border-radius:10px}
.r-h .mut,.mut{color:var(--gris)}.corta + .corta{margin-top:24px}
.precio,.num,.cifra b{font-size:30px;color:var(--burdeos);font-family:var(--serif)}
.pil{display:flex;flex-wrap:wrap;gap:10px 24px;font-size:19px}
.mapa,.entero:has(.mapa){columns:auto;max-width:none}.mapa{columns:3 260px;column-gap:48px}.grupo{break-inside:avoid;margin:0 0 36px}.grupo a{display:block;padding:5px 0;font-size:16px;color:var(--tinta);text-decoration:none}.grupo a:hover{color:var(--burdeos)}.mapa-raiz{display:none}
.pie-mas{grid-column:1/-1}.pie .legal a{color:inherit}
.entero{max-width:820px}
.art .gl li{margin:0 0 30px}.art .gl b{font-size:21px}.art .gl span{font-size:17px;font-weight:400}
.lp-chips,.cifras{display:flex;flex-wrap:wrap;gap:8px 32px;list-style:none;padding:0;font-size:17px}.cifras{gap:32px 56px}.cifra b{display:block;font-size:48px;line-height:1.1}.entero:has(.gl,.cifras){max-width:980px}
.pil{margin:0 0 20px}
.vp{background:var(--tinta);color:var(--blanco);font:500 15px/1.4 var(--sans);padding:10px 24px;display:flex;flex-wrap:wrap;gap:6px 22px}.vp a{color:var(--blanco)}
.nolinea{border-top:0!important}
@media (max-width:900px){.mapa{columns:1}.f-ind{display:none}}
/* Opciones de distribución: el título va arriba y el contenido ocupa todo el ancho */
.lay{padding:80px 0}
.lay .bg{display:block}
.lay .fijo{position:static;max-width:820px;margin:0 0 36px}
.lay .art > p,.lay .art > ul:not(.gl),.lay .art > ol{max-width:820px}
.lay .art.prosa{columns:2;column-gap:64px}.lay .art.prosa > p{max-width:none;break-inside:avoid}
.lay .items + p,.lay .gl + p{margin-top:40px}.lay .art > p + .items,.lay .art > p + .gl{margin-top:40px}
.lay .gl,.lay .items{display:grid;margin:0;padding:0}
.lay .gl li,.lay .item{margin:0!important;min-width:0}
.lay .item > :last-child{margin-bottom:0}
.lay .item p,.lay .gl span{font-size:18px;font-weight:400;line-height:1.55;color:var(--gris);margin-top:0}
.lay .gl b,.lay .item h3{font-size:22px!important;line-height:1.25;margin:0 0 8px;transition:color .2s ease}
.lay .faq{columns:2;column-gap:64px}.lay .faq details{break-inside:avoid;margin:0;padding:0 0 28px}
/* 1 · Dos columnas */
.lay.v1 .gl,.lay.v1 .items{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 64px}
.lay.v1 .gl li,.lay.v1 .item{border-top:1px solid var(--linea);padding:26px 0 30px}
/* 2 · Filas */
.lay.v2 .gl,.lay.v2 .items{grid-template-columns:minmax(0,1fr);border-bottom:1px solid var(--linea)}
.lay.v2 .gl li,.lay.v2 .item{border-top:1px solid var(--linea)}
.lay.v2 .gl a,.lay.v2 .item{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:0 64px;padding:26px 0;align-items:start}
.lay.v2 .gl b,.lay.v2 .item > h3:first-child{margin:0;grid-column:1;grid-row:1 / span 8}
.lay.v2 .gl span,.lay.v2 .item > *{grid-column:2}
/* 3 · En columnas con líneas finas */
.lay.v3 .fijo{max-width:none;padding-bottom:28px;border-bottom:1px solid var(--burdeos);margin-bottom:40px}
.lay.v3 .gl,.lay.v3 .items{grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:44px 0}
.lay.v3 .gl li,.lay.v3 .item{padding:0 28px;border-left:1px solid var(--linea)}
.lay.v3 .gl b,.lay.v3 .item h3{font-size:20px!important}.lay.v3 .gl span,.lay.v3 .item p{font-size:17px}
/* 4 · Una destacada */
.lay.v4 .gl,.lay.v4 .items{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 72px;grid-auto-flow:row}
.lay.v4 .gl li,.lay.v4 .item{grid-column:2;padding:24px 0;border-top:1px solid var(--linea)}
.lay.v4 .gl li:first-child,.lay.v4 .item:first-child{grid-column:1;grid-row:1 / span 3;border-top:3px solid var(--burdeos);padding-top:28px;align-self:start}
.lay.v4 .gl li:nth-child(2),.lay.v4 .item:nth-child(2){border-top:3px solid var(--burdeos);padding-top:28px}
.lay.v4 .gl li:first-child b,.lay.v4 .item:first-child h3{font-size:38px!important;line-height:1.12;font-weight:700;margin-bottom:16px}
.lay.v4 .gl li:first-child span,.lay.v4 .item:first-child p{font-size:21px}
.lay.v4 .gl li:nth-child(n+5),.lay.v4 .item:nth-child(n+5){grid-column:auto}
.lay.v4 .gl li:only-child,.lay.v4 .item:only-child{grid-column:1 / -1}
.vp{align-items:center}.vp button{font:inherit;background:none;color:inherit;border:1px solid currentColor;border-radius:8px;padding:4px 12px;cursor:pointer}
.vp button[aria-pressed=true]{background:#FFFFFF;color:#1C1C1E}.vp button:focus-visible{outline:3px solid #B4495F;outline-offset:2px}
@media (max-width:900px){
.lay{padding:52px 0}.lay .fijo{margin-bottom:24px}.lay .art.prosa,.lay .faq{columns:1}
html .lay[class] .gl,html .lay[class] .items{grid-template-columns:minmax(0,1fr)}
html .lay[class] .gl li,html .lay[class] .item{grid-column:1;grid-row:auto}
.lay.v2 .gl a,.lay.v2 .item{grid-template-columns:minmax(0,1fr);padding:20px 0}.lay.v2 .gl b,.lay.v2 .item > h3:first-child{grid-row:auto;margin:0 0 6px}.lay.v2 .gl span,.lay.v2 .item > *{grid-column:1}
.lay.v3 .gl,.lay.v3 .items{gap:28px}.lay.v3 .gl li,.lay.v3 .item{padding:0 0 0 18px}
.lay.v4 .gl li:first-child b,.lay.v4 .item:first-child h3{font-size:28px!important}.lay.v4 .gl li:nth-child(2),.lay.v4 .item:nth-child(2){border-top:1px solid var(--linea)}
}
.lay.v1 .gl > li:last-child:nth-child(odd),.lay.v1 .items > .item:last-child:nth-child(odd),.lay.v1 .lineas > li:last-child:nth-child(odd){grid-column:1 / -1}
/* Las mismas opciones en las secciones de las páginas nuevas */
.neg.lay{--linea:rgba(255,255,255,.28)}
.neg.lay .item p,.neg.lay .fijo{color:var(--blanco)}.lay .item .sale{color:var(--burdeos);font-weight:500;margin-top:8px}.neg.lay .item .sale{color:var(--burdeos-claro)}
.lay .item .num{margin:0 0 6px}
.lay .cont > p{max-width:820px;margin-bottom:40px}
.lay .lineas{display:grid;margin:0;max-width:none!important}
.lay .lineas li{margin:0;font-size:22px;line-height:1.35;min-width:0}
.lay .dos{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 64px}
.lay .dos h3{margin:0 0 20px}.lay .dos .lineas{grid-template-columns:minmax(0,1fr)!important}
.lay .cont > h3{margin-top:56px;margin-bottom:20px}
.lay.v1 .lineas{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 64px}
.lay.v1 .lineas li,.lay.v2 .lineas li{border-top:1px solid var(--linea);padding:22px 0}
.lay.v2 .lineas{grid-template-columns:minmax(0,1fr);border-bottom:1px solid var(--linea)}
.lay.v2 .item > .ci{display:grid;grid-template-columns:56px minmax(0,1fr);align-items:baseline;grid-column:1;grid-row:1 / span 8}
.lay.v2 .ci .num{font-size:30px;margin:0}.lay.v2 .ci h3{margin:0}
.lay.v2 .pf-l{grid-template-columns:minmax(0,1fr);gap:0;border-bottom:1px solid var(--linea)}
.lay.v2 .pf-l li{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:0 64px;border-top:1px solid var(--linea);padding:22px 0}
.neg.lay.v3 .fijo{border-bottom-color:var(--linea)}
.lay.v3 .items,.lay.v3 .lineas{grid-template-columns:repeat(var(--n,3),minmax(0,1fr));gap:44px 0}
.lay.v3 .lineas li{padding:0 28px;border-left:1px solid var(--linea)}
.lay.v3 .dos .lineas{gap:16px}
.lay.v3 .pf-l{grid-template-columns:repeat(3,minmax(0,1fr))}
.lay.v4 .lineas{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 72px}
.lay.v4 .lineas li{border-top:3px solid var(--burdeos);padding:24px 0 36px;font-size:25px}
.lay.v4 .dos .lineas li{border-top:1px solid var(--linea);padding:16px 0;font-size:21px}
.neg.lay.v4 .item:first-child,.neg.lay.v4 .item:nth-child(2){border-top-color:var(--burdeos-claro)}
.lay.v1 .pf-l{gap:0 64px}.lay.v1 .pf-l > li{border-top:1px solid var(--linea);padding:22px 0}.lay.v1 .pf-l > li:last-child:nth-child(odd){grid-column:1 / -1}
/* Diseño elegido: filas siempre completas. Seis pistas: tres por fila y la última se reparte */
html .lay.v3 .gl,html .lay.v3 .items,html .lay.v3 .lineas,html .lay.v3 .pf-l{grid-template-columns:repeat(6,minmax(0,1fr));gap:44px 0}
html .lay.v3 .gl > *,html .lay.v3 .items > *,html .lay.v3 .lineas > *,html .lay.v3 .pf-l > *{grid-column:span 2;padding:0 28px;border-left:1px solid var(--linea)}
html .lay.v3 .completa > :last-child:nth-child(3n+1){grid-column:span 6}
html .lay.v3 .completa > :last-child:nth-child(3n+2),html .lay.v3 .completa > :nth-last-child(2):nth-child(3n+1){grid-column:span 3}
html .lay.v3 .cuatro{grid-template-columns:repeat(4,minmax(0,1fr))!important}html .lay.v3 .cuatro > *{grid-column:span 1!important}
html .lay.v3 .dos .lineas{grid-template-columns:minmax(0,1fr)!important;gap:16px}html .lay.v3 .dos .lineas > *{grid-column:1!important}
@media (max-width:1100px){html .lay.v3 .cuatro{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media (max-width:900px){html .lay.v3 .gl,html .lay.v3 .items,html .lay.v3 .lineas,html .lay.v3 .pf-l,html .lay.v3 .cuatro{grid-template-columns:minmax(0,1fr)!important;gap:26px}html .lay.v3 .gl > *,html .lay.v3 .items > *,html .lay.v3 .lineas > *,html .lay.v3 .pf-l > *,html .lay.v3 .cuatro > *{grid-column:1!important;padding:0 0 0 18px}}
@media (max-width:900px){
html .lay[class] .lineas,html .lay[class] .dos,html .lay[class] .pf-l{grid-template-columns:minmax(0,1fr)}
.lay .dos{gap:40px}.lay .lineas li,.lay.v4 .lineas li{font-size:19px;padding:16px 0}
.lay.v3 .lineas{gap:18px}.lay.v3 .lineas li{padding:0 0 0 18px}
.lay.v2 .item > .ci{grid-template-columns:44px minmax(0,1fr);grid-row:auto;margin-bottom:8px}
.lay.v2 .pf-l li{grid-template-columns:minmax(0,1fr)}
}

/* Sin negro: granate de los botones */
.neg.lay{background:var(--burdeos)}
html .capt-f,html .ad2 .ad2-d{background:radial-gradient(ellipse 60% 90% at 88% 8%,color-mix(in srgb,var(--burdeos-claro) 42%,transparent) 0%,transparent 62%),linear-gradient(135deg,var(--burdeos) 0%,var(--burdeos-osc) 100%)}
html .btn-b:hover,html .btn-n,html .menu-m[open] summary{background:var(--burdeos-osc);color:var(--blanco)}
/* Tarjetas: tj suaves, tjg granates, tjb blancas sobre granate */
:root{--rosa:#F7F0F2;--rosa-2:#F0E3E7;--rosa-num:#F3CBD4}
html .lay.tj.tj .gl,html .lay.tj.tj .items,html .lay.tj.tj .pf-l,html .lay.tjg.tjg .items{gap:24px}
html .lay.tj.tj .gl > li,html .lay.tj.tj .items > .item,html .lay.tj.tj .pf-l > li,html .lay.tjg.tjg .items > .item{border:0;border-radius:14px;padding:32px 30px;background:var(--rosa)}
html .lay.tj.tj .gl > li{padding:0;transition:background-color .2s ease}
html .lay.tj.tj .gl > li > a{display:block;height:100%;box-sizing:border-box;padding:30px 28px;border-radius:14px}
html .lay.tj.tj .gl > li:hover{background:var(--rosa-2)}
html .lay.tjg.tjg{background:var(--blanco);color:var(--tinta)}html .lay.tjg.tjg .fijo{color:var(--burdeos);border-bottom:0;padding-bottom:0;margin-bottom:36px}
html .lay.tj.tj .fijo{border-bottom:0;padding-bottom:0;margin-bottom:36px}
html .lay.tjg.tjg .items > .item{background:linear-gradient(150deg,var(--burdeos),var(--burdeos-osc))}
html .lay.tjg.tjg .item h3,html .lay.tjg.tjg .item p{color:var(--blanco)}html .lay.tjg.tjg .item .num{color:var(--rosa-num)}
html .lay.tjb.tjb .dos{gap:24px}html .lay.tjb.tjb .dos > div{background:var(--blanco);color:var(--tinta);border-radius:14px;padding:36px 34px}
html .lay.tjb.tjb .fijo{border-bottom:0;padding-bottom:0;margin-bottom:36px}
html .lay.tjb.tjb .dos h3{color:var(--burdeos)}html .lay.tjb.tjb .dos li{color:var(--tinta);border-left-color:var(--burdeos)}
html body .como .pasos > li{background:var(--rosa);border-radius:14px;border:0;padding:30px 28px}
@media (max-width:900px){html .lay.tj.tj .gl,html .lay.tj.tj .items,html .lay.tj.tj .pf-l,html .lay.tjg.tjg .items,html .lay.tjb.tjb .dos{gap:14px}html .lay.tj.tj .items > .item,html .lay.tj.tj .pf-l > li,html .lay.tjg.tjg .items > .item,html .lay.tjb.tjb .dos > div{padding:24px 22px}html .lay.tj.tj .gl > li > a{padding:22px 20px}}
html .lay.tjb.tjb .dos p{color:var(--tinta);margin:0;font-size:19px}
@media (max-width:900px){html body .como .pasos{gap:14px}html body .como .pasos > li{padding:22px 20px}}
/* Todas las tarjetas en burdeos liso */
:root{--tj-t:#FFFFFF;--rosa:var(--burdeos);--rosa-2:var(--burdeos-osc);--rosa-num:var(--tj-t)}
html .lay.tjg.tjg .items > .item,html .lay.tjb.tjb .dos > div{background:var(--burdeos)}
html .lay.tjb.tjb{background:var(--tj-t);color:var(--tinta)}html .lay.tjb.tjb .fijo{color:var(--burdeos)}html .lay.tjb.tjb .cont > p{color:var(--tinta)}
html .lay.tj.tj .gl > li *,html .lay.tj.tj .items > .item *,html .lay.tj.tj .pf-l > li *,html .lay.tjb.tjb .dos > div *,html body .como.como .pasos > li *,html body .como.como .pasos > li::before{color:var(--tj-t)}
html .lay.tjb.tjb .dos li{border-left-color:var(--tj-t)}
html .lay.tj.tj .gl > li > a:focus-visible{outline:2px solid var(--tj-t);outline-offset:-6px}
/* Antes y después: siempre al lado, filas a la misma altura, «Antes» en blanco */
html .ad2 .ad2-a{background:#FFFFFF;box-shadow:inset 0 0 0 2px var(--cb,#7A2638)}
html section.ad2,html .ad2{border-top:0;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:repeat(7,auto)}
html .ad2 > div{display:grid;grid-row:1 / -1;grid-template-rows:subgrid}
html .ad2 > div > div{display:grid;grid-row:1 / -1;grid-template-rows:subgrid;width:100%}
html .ad2 ul{display:grid;grid-row:2 / -1;grid-template-rows:subgrid}
html .ad2 li{min-height:0;padding:18px 0}
@media (max-width:900px){html .ad2 > div{padding:40px 28px}html .ad2 h2{font-size:40px}html .ad2 li,html .ad2 .ad2-d li{font-size:18px}}
@media (max-width:600px){html .ad2 > div{padding:32px 14px}html .ad2 > div.ad2-a{padding-left:20px}html .ad2 h2{font-size:clamp(22px,7.2vw,34px);margin:0 0 16px}html .ad2 li,html .ad2 .ad2-d li{font-size:16px;padding:12px 0;overflow-wrap:break-word}html .ad2 li span{font-size:14px}}
@media (prefers-reduced-motion:reduce){html .lay.tj.tj .gl > li{transition:none}}
'''
base=open(M+'guia-como-emprender-un-negocio.html').read()
css=re.search(r'<style>(.*?)</style>',base,re.S).group(1)+CSS
AVISO="document.querySelectorAll('form[data-captacion]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();f.querySelector('.fc-fin').hidden=false;});});"
def lee(n): return open(M+n).read().replace(AVISO,'')
assert AVISO in base; base=base.replace(AVISO,'')
js=re.search(r'<script>(.*?)</script>',base,re.S).group(1)
open(D+'nuevo.css','w').write(css); open(D+'nuevo.js','w').write(js)
imgs=[]
JSV=''
def im(m):
    b=m.group(0)
    if b not in imgs: imgs.append(b); t=re.match(r'data:image/([a-z]+)',b).group(1); open(f'{D}logo{len(imgs)}.{t}','wb').write(base64.b64decode(b.split(',',1)[1]))
    t=re.match(r'data:image/([a-z]+)',b).group(1); return f'/logo{imgs.index(b)+1}.{t}'
base=re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+',im,base)
base=re.sub(r'<style>.*?</style>','<link rel="stylesheet" href="/nuevo.css?s=22">',base,flags=re.S)
base=re.sub(r'<script>.*?</script>','<script src="/nuevo.js"></script>',base,flags=re.S)
NUEVAS=['inicio','monta-tu-negocio','crea-tu-agencia','ya-tengo-mi-app','ya-tengo-mi-software','partners','contacto']
def enl(h):
    for n in NUEVAS: h=h.replace(f'href="{n}.html',f'href="/{n}.html')
    h=h.replace('href="guias.html','href="/guias/').replace('href="guia-como-emprender-un-negocio.html','href="/guias/como-emprender-un-negocio')
    h=h.replace('href="https://studioemprende.com/privacidad.html"','href="/privacidad"')
    mas=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in (('/servicios/','Servicios'),('/blog/','Blog'),('/temas/','Temas'),('/sectores','Sectores'),('/casos/','Casos'),('/sobre-nosotros','Sobre nosotros'),('/mapa-web','Mapa web')))
    h=h.replace('<p class="legal">© 2026 Studio Emprende. Aviso legal, privacidad y cookies.</p>',f'<ul class="pie-mas">{mas}</ul><p class="legal">© 2026 Studio Emprende. <a href="/aviso-legal">Aviso legal</a>, <a href="/privacidad">privacidad</a> y <a href="/cookies">cookies</a>.</p>')
    assert 'pie-mas' in h
    i=h.index('<nav'); return h[:i]+JSV+h[i:]
base=enl(base)
def ruta(f):
    n=os.path.relpath(f,OUT).replace(os.sep,'/'); return '/'+(n[:-10] if n.endswith('index.html') else n[:-5])
R={ruta(f):f for f in glob.glob(OUT+'/**/*.html',recursive=True)}
NUEVAS_S=['/monta-tu-negocio','/crea-tu-agencia','/ya-tengo-mi-app','/ya-tengo-mi-software']
import tanda1
assert all(u in R for u in tanda1.T),[u for u in tanda1.T if u not in R]
SUST={'/':'/inicio.html','/partners':'/partners.html','/contacto':'/contacto.html',**{u:u+'.html' for u in NUEVAS_S}}
TIT={}
REDIR={'/monta-tu-negocio':'/monta-tu-negocio.html','/crea-tu-agencia':'/crea-tu-agencia.html','/ya-tengo-mi-app':'/ya-tengo-mi-app.html','/ya-tengo-mi-software':'/ya-tengo-mi-software.html','/servicios/autonomos/packs-con-precio-cerrado':'/precios','/servicios/agentes-de-ia/chatbot-para-tu-web-con-la-ia-empresarial':'/servicios/agentes-de-ia/chatbot-para-tu-web-con-pix'}
def destino(u):
    if re.match(r'/(autonomos|startups)',u): pass
    if re.search(r'app-movil|/apps-moviles|/app-',u): return 'app'
    if re.search(r'/guias/.*(software|erp|saas)|/servicios/(software|erp|migraciones|problemas|departamento|grandes|ciber|relevo|fichador)|/blog/.*(software|erp|excel|crm)',u): return 'software'
    if re.search(r'agente|formacion|whatsapp|pix|automatizacion|inteligencia|chatgpt|-ia|ia-',u): return 'agencia'
    return 'negocio'
BAN={'negocio':('¿Quieres montar tu negocio? Te acompañamos paso a paso, desde la idea hasta los primeros clientes.','Monta tu negocio','/monta-tu-negocio.html'),
'agencia':('¿Quieres dedicarte a la IA? Aprende a montar tu propia agencia con nosotros.','Crea tu agencia','/crea-tu-agencia.html'),
'app':('¿Ya tienes tu app hecha? La preparamos para que la usen tus clientes.','Llevamos tu app a producción','/ya-tengo-mi-app.html'),
'software':('¿Ya tienes tu software hecho? Lo preparamos para que lo usen tus clientes.','Llevamos tu software a producción','/ya-tengo-mi-software.html')}
SUELTOS=set()
N=lambda s:re.sub(r'[\W_]+','',s)
NUEVAS_U={f'/{n}.html' for n in NUEVAS}
def ht(n): return ''.join(str(c) for c in n.children) if n else ''
def cl(n): return n.get('class') or [] if hasattr(n,'get') else []
def limpia(m,S):
    for x in m.select('[id=formulario]'): del x['id']
    for x in m.select('video[poster^="../"]'): x['poster']='/'+x['poster'].replace('../','')
    for x in m.select('section[id],.cab[id],.tarjeta[id],.w[id]'):
        if x['id']=='formulario': del x['id']; continue
        h=x.select_one('h2,h3') or x.select_one('.kicker')
        if h and not x.h1: sp=S.new_tag('span',id=x['id']); del x['id']; h.insert(0,sp)
    for a in m.select('[data-cfemail]'):
        b=bytes.fromhex(a['data-cfemail']); a.replace_with(''.join(chr(c^b[0]) for c in b[1:]))
    for a in m.select('a[href^="/cdn-cgi"]'): a['href']='mailto:'+a.get_text(strip=True)
    for x in m.select('script:not([type="application/ld+json"]),style,.guia-dlg,dialog'): x.decompose()
    for f in m.select('form'):
        a=S.new_tag('p'); a['class']='en-linea'; b=S.new_tag('a',href='#formulario'); b['class']='btn btn-p'; b.string='Solicitar información'; a.append(b); f.replace_with(a)
    for a in m.select('a[href]'):
        h=a['href'].replace(L,'') if a['href'].startswith(L) else a['href']
        p,_,q=h.partition('#')
        if p=='/contacto' and q: h='#formulario'
        elif p in SUST: h=SUST[p]
        elif p.startswith('/') and p not in R and p+'/' in R: h=p+'/'+_+q
        elif p in REDIR: h=REDIR[p]
        elif p.startswith('/') and p not in R and not os.path.exists(OUT+p): SUELTOS.add(p)
        a['href']=h
        for t in a.find_all(string=re.compile(r'\s*→\s*$')): t.replace_with(re.sub(r'\s*→\s*$','',t))
    for x in m.select('.rejilla,ul,ol'):
        if not x.get_text(strip=True): x.decompose()
    for x in m.select('.grupo'):
        if not x.select('a'): x.decompose()
    for x in m.select('.cab'):
        y=x.find_next_sibling()
        if (y is None or 'cab' in cl(y)) and not x.select('p:not(.kicker)') : x.decompose()
    for t in m.select('table'):
        if 'tabla-wrap' in cl(t.parent): t.parent['class']=['tb']
        else: t.wrap(S.new_tag('div',attrs={'class':'tb'}))
    for x in m.select('[style]'): del x['style']
def tarjeta(t,S):
    if t.name=='a':
        tx=t.select_one('h2,h3,b,strong'); ps=t.select('p')
        return 'li',f'<li><a href="{t["href"]}"><b>{ht(tx) if tx else t.get_text(" ")}</b>'+''.join(f'<span>{ht(p)}</span>' for p in ps if tx not in p.descendants)+'</a></li>'
    for k in t.select('.kicker,.etiqueta'):
        if not t.select_one('h2,h3'): k.name='h3'; k['class']=[]
    return 'div','<div class="item">'+ht(t)+'</div>'
def rejillas(n,S):
    for r in n.select('.rejilla'):
        ts=[t for t in r.find_all(recursive=False)]
        o='';ab=False
        for t in ts:
            k,h=tarjeta(t,S)
            if k=='li' and not ab: o+='<ul class="gl enl">'; ab=True
            if k!='li' and ab: o+='</ul>'; ab=False
            o+=h
        if ab: o+='</ul>'
        r.replace_with(BS(f'<div class="items">{o}</div>' if '<div class="item">' in o else o,'html.parser'))
def cls(c):
    b=BS(c,'html.parser'); k={x.name for x in b.find_all(recursive=False)}
    return 'prosa' if k<={'p'} and len(b.get_text())>420 else ''
def sec(t,c): 
    if not BS(c,'html.parser').get_text(strip=True) and '<img' not in c and '<video' not in c and '<svg' not in c and not t: return ''
    if not t: return f'<section class="bl lay nolinea"><div class="w"><div class="cont art {cls(c)}">{c}</div></div></section>'
    return f'<section class="bl lay"><div class="w bg"><h2 class="fijo">{t}</h2><div class="cont"><div class="art {cls(c)}">{c}</div></div></div></section>'
def generica(W,S):
    """Parte un bloque en secciones: título a la izquierda, contenido a la derecha."""
    o=''
    for t in W.select('.respuesta,.resumen'):
        if t.parent is W and len(W.find_all(recursive=False))==1:
            k=t.select_one('.kicker,b'); kt=ht(k); k.extract(); return sec(kt,ht(t))
    sue=[r for r in W.select('.rejilla') if not W.select_one('h2,.cab')]
    if sue and all(t.select_one('.kicker') and not t.select_one('h3') and t.name!='a' for t in sue[0].find_all(recursive=False)):
        for t in sue[0].find_all(recursive=False): k=t.select_one('.kicker'); kt=ht(k); k.extract(); o+=sec(kt,ht(t))
        sue[0].extract(); return o+(generica(W,S) if W.get_text(strip=True) else '')
    rejillas(W,S)
    for q in W.select('.texto-largo'): q.unwrap()
    for q in W.find_all(class_='tarjeta',recursive=False):
        if q.name=='a': k,h=tarjeta(q,S); q.replace_with(BS('<ul class="gl enl">'+h+'</ul>','html.parser'))
        else: q.unwrap()
    for q in W.select('.pildoras'): q['class']=['pil']
    for q in W.select('.botones'): q['class']=['acc']
    bl=[['','']]
    for x in list(W.children):
        if isinstance(x,NS):
            if x.strip(): bl[-1][1]+=str(x)
            continue
        if 'cab' in cl(x):
            h=x.select_one('h2') or x.select_one('.kicker'); t=ht(h); h.extract() if h else None
            for k in x.select('.kicker'): k.extract()
            bl.append([t,ht(x)])
        elif x.name=='h2': bl.append([ht(x),''])
        elif 'kicker' in cl(x):
            sig=x.find_next_sibling()
            if not(sig and (sig.name=='h2' or 'cab' in cl(sig))): bl.append([ht(x),''])
        elif x.name=='div' and x.find('h2',recursive=False) and 'item' not in cl(x): 
            h=x.find('h2',recursive=False); t=ht(h); h.extract()
            for k in x.find_all(class_='kicker',recursive=False): k.extract()
            bl.append([t,ht(x)])
        else: bl[-1][1]+=str(x)
    return ''.join(sec(t,c) for t,c in bl)
def hero(h,op):
    k=h.select_one('.kicker'); g=h.select_one('.migas'); b=h.select_one('.botones'); t=h.h1; W=h.select_one('.w')
    for x in (k,g,b,t): x and x.extract()
    f=h.select_one('.firma'); o=f'<section class="hero r-h"><div class="w">'
    if g: o+=f'<p class="miga">{ht(g)}</p>'
    o+=f'<h1>{ht(t)}</h1>'
    if k and f: f.insert_before(BS(f'<p class="firma">{ht(k)}</p>','html.parser'))
    o+=ht(W)
    if b:
        a=b.select('a'); o+='<p class="acc">'+''.join(f'<a class="btn btn-p" href="{x["href"]}">{ht(x)}</a>' if i==0 else f'<a href="{x["href"]}">{ht(x)}</a>' for i,x in enumerate(a))+'</p>'
    return o+'</div></section>'
def articulo(a,S,cta):
    rejillas(a,S); corta=''
    s=a.select_one('.resumen,.respuesta')
    if s:
        t=s.select_one('b,.kicker'); tt=ht(t); t.extract(); corta=f'<div class="corta"><p class="t">{tt}</p>{ht(s)}</div>'; s.decompose()
    for s in a.select('.resumen,.respuesta'): s['class']=['corta']
    for x in a.select('.indice'): x.decompose()
    for x in a.select('.ampliacion'): x.unwrap()
    hs=a.select('h2')
    for i,h in enumerate(hs):
        if not h.get('id'): h['id']=f'p{i}'
    ind=''.join(f'<li><a href="#{h["id"]}">{h.get_text()}</a></li>' for h in hs)
    c=BS(f'<p class="en-linea"><a class="btn btn-p" href="#formulario">{cta}</a></p>','html.parser')
    hs[2].insert_before(c) if len(hs)>2 else a.append(c)
    p=a.select_one('img.portada')
    if p and corta:
        q=p.find_parent('picture') or p; q.insert_after(BS(corta,'html.parser')); corta=''
    return f'<section class="bl"><div class="w bg"><div class="fijo f-ind">En esta página<ol class="indice-f">{ind}</ol></div><div class="cont">{corta}<div class="art">{ht(a)}</div></div></div></section>'
def lado(x):
    h=x.select_one('h3,h2'); t=ht(h) if h else 'Relacionado'; h and h.extract()
    for a in x.select('a'):
        if a['href']=='#formulario': a.extract(); continue
        a['class']=[]
    return sec(t,ht(x)) if x.get_text(strip=True) else ''
def convierte(m,S,op):
    o='';n=0
    hijos=[]
    for e in m.find_all(recursive=False):
        hijos+=e.find_all(recursive=False) if e.name=='div' and set(cl(e))&{'lp','ini'} else [e]
    for e in hijos:
        c=cl(e)
        if e.name=='script': o+=str(e); continue
        if 'cta' in c: continue
        if e.select_one('h1'): o+=hero(e,op); continue
        n+=1
        for W in (e.find_all(class_='w',recursive=False) or [e]):
            art=W.select_one('article.articulo'); asi=W.find('aside',class_='lateral-aside')
            if asi: asi.extract()
            if art: o+=articulo(art,S,'Solicitar información')
            elif W.select_one('.lateral-main'): o+=generica(W.select_one('.lateral-main'),S)
            else: o+=generica(W,S)
            if asi: o+=lado(asi)
        if n==2 or (n==1 and e.select_one('article')): t,b,u=BAN[op]; o+=f'<section class="llamada"><div class="w"><p>{t}</p><a class="btn btn-p" href="{u}">{b}</a></div></section>'
    return o
def guarda(u,h):
    d=D+u.strip('/'); os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(h)
N=lambda s:re.sub(r'[\W_]+','',s)
falta={}
for u,f in sorted(R.items()):
    if u in SUST: continue
    r=open(f).read(); S=BS(r,'html.parser'); tanda1.antes(u,S,BS); import sin_packs; sin_packs.aplicar(S,BS); m=S.main; TIT[u]=m.h1.get_text()
    orig=copy.copy(m)
    cta=m.select_one('.cta h2'); cta=ht(cta) if cta else 'Cuéntanos qué necesitas'
    mg=m.select_one('.migas'); nom=mg.get_text().split(' / ')[-1].strip() if mg else TIT[u]
    op=destino(u); limpia(m,S); cuerpo=convierte(m,S,op)
    h=base.replace('<title>Cómo emprender un negocio</title>',f'<title>{S.title.get_text()}</title>')
    a,z=h.index('<main>')+6,h.index('<section class="capt-f"'); h=h[:a]+cuerpo+h[z:]
    h=h.replace('<h2>Te ayudamos a montarlo</h2>',f'<h2>{cta}</h2>').replace('Cuéntanos tu idea de negocio (opcional)','Cuéntanos qué necesitas (opcional)').replace(' selected>','>')
    h=h.replace(f'<option value="{op}">',f'<option value="{op}" selected>') if not u.startswith('/servicios/') else h.replace('<option value="negocio">',f'<option value="servicio" selected>{nom}</option><option value="negocio">',1)
    guarda(u,h)
    for x in orig.select('.cta,.kicker,.etiqueta,.num,script,style,form,dialog,.guia-dlg,.indice'): x.decompose()
    B=N(BS(h,'html.parser').main.get_text()); fl=[t for t in (N(e.get_text().replace('→','')) for e in orig.select('h1,h2,h3,p,li,td,th,summary,dt,dd')) if t and t not in B]
    if fl: falta[u]=fl
# páginas nuevas
AMP={'monta-tu-negocio':['/guias/como-emprender-un-negocio','/guias/ideas-de-negocio-en-espana','/guias/ayudas-para-jovenes-emprendedores','/guias/como-registrar-una-empresa-en-espana'],
'crea-tu-agencia':['/guias/como-vender-agentes-de-ia','/montar-agencia-de-ia','/vender-programas-de-gestion-con-ia','/blog/formacion-en-ia-desde-cero','/servicios/formacion-ia/'],
'ya-tengo-mi-app':['/guias/publicar-app-hecha-con-lovable','/guias/crear-una-app-con-ia-sin-programar','/blog/app-movil-para-mi-negocio','/servicios/apps-moviles/','/guias/que-es-saas-software-como-servicio'],
'ya-tengo-mi-software':['/guias/que-es-un-software','/guias/desarrollo-de-software-a-medida','/guias/tipos-de-software','/servicios/migraciones-e-integraciones/']}
def nuevas_sec(h):
    def f(m):
        t=m.group(0)
        if 'w bg' not in t: return t
        S=BS(t,'html.parser'); x=S.section; x['class']=[c for c in x['class'] if c]+['lay']; c=x.select_one('.cont')
        it=c.find_all('div',class_='item',recursive=False)
        if it:
            g=S.new_tag('div'); g['class']=['items']; g['style']='--n:%d'%(len(it) if len(it)<5 else 3); it[0].insert_before(g)
            for i in it:
                g.append(i.extract()); u=i.select_one('.num')
                if u:
                    k=S.new_tag('div'); k['class']=['ci']; u.insert_before(k); h3=i.h3; k.append(u.extract()); k.append(h3.extract())
        for u in c.select('ul.lineas'):
            n=len(u.select('li')); u['style']='--n:%d'%(n if n<5 else 3)
        if 'neg' in x['class'] and not it and not c.select('ul'):
            for p in c.find_all('p',recursive=False):
                if not p.get_text(strip=True) and not p.find(True): p.decompose()
            H=c.find_all('h3',recursive=False)
            if len(H)==2:
                d=S.new_tag('div'); d['class']=['dos']; H[0].insert_before(d)
                for a in H:
                    q=S.new_tag('div'); sig=[y for y in a.find_next_siblings()]; gr=[]
                    for y in sig:
                        if y.name!='p': break
                        gr.append(y)
                    q.append(a.extract()); [q.append(y.extract()) for y in gr]; d.append(q)
        hs=c.find_all('h3',recursive=False); us=c.find_all('ul',class_='lineas',recursive=False)
        if len(hs)==2 and len(us)==2 and 'neg' in x['class']:
            d=S.new_tag('div'); d['class']=['dos']; hs[0].insert_before(d)
            for a,b in zip(hs,us):
                q=S.new_tag('div'); q.append(a.extract()); q.append(b.extract()); d.append(q)
        return str(S)
    return re.sub(r'<section class="bl[^"]*"[^>]*>.*?</section>',f,h,flags=re.S)
for n in NUEVAS:
    h=nuevas_sec(enl(lee(n+'.html')))
    if n=='inicio': h=h.replace('>Qué es un software de gestión','>Qué es un software')
    i=h.rindex('</style>'); h=h[:i]+CSS[CSS.index('/* Opciones de distribución'):]+h[i:]
    if n in AMP:
        assert all(x in TIT for x in AMP[n]),n
        l=''.join(f'<li><a href="{x}"><b>{TIT[x]}</b></a></li>' for x in AMP[n]); i=h.rindex('<section class="capt-f"')
        h=h[:i]+f'<section class="bl lay"><div class="w bg"><h2 class="fijo">Para saber más</h2><div class="cont"><ul class="gl">{l}</ul></div></div></section>'+h[i:]
    open(D+n+'.html','w').write(h)
    if n=='inicio':
        for t,d in (('Qué es un emprendedor','que-es-un-emprendedor'),('Cómo registrar','como-registrar-una-empresa-en-espana'),('Ayudas para','ayudas-para-jovenes-emprendedores'),('Ideas de negocio','ideas-de-negocio-en-espana'),('Qué es un software','que-es-un-software')):
            c=h.index('>'+t); j=h.rindex('href="/guias/como-emprender-un-negocio"',0,c); h=h[:j]+f'href="/guias/{d}"'+h[j+len('href="/guias/como-emprender-un-negocio"'):]
        open(D+n+'.html','w').write(h)
        # cada guía del carrusel, a su página real
        s=BS(h,'html.parser'); print('carrusel:',[(a['href'],a.get_text(' ',strip=True)[:70]) for a in s.select('a[href^="/guias/"]')])
import antes_despues as AD, software as SW
for n,f in (('ya-tengo-mi-app',AD.APP),('ya-tengo-mi-software',SW.ANTES)):
    h=open(D+n+'.html').read()
    h,k=re.subn(r'<section class="bl[^"]*"><div class="w bg"><h2 class="fijo">Antes y después</h2>.*?</section>',lambda m:AD.mitades(f),h,flags=re.S); assert k==1
    i=h.rindex('</style>'); h=h[:i]+AD.TOKENS+AD.CSS+h[i:]; open(D+n+'.html','w').write(h)
import refuerzo; refuerzo.aplicar(D)
tanda1.despues(D)
import embudo; embudo.aplicar(D)
import objetivos; objetivos.aplicar(D)
cuenta={}
for f in glob.glob(D+'**/*.html',recursive=True):
    h=open(f).read()
    if ' lay' not in h: continue
    def marca(m):
        S=BS(m.group(0),'html.parser')
        for g in S.select('.lay .gl,.lay .items,.lay .lineas,.lay .pf-l'):
            c=len(g.find_all(recursive=False)); g['class']=[x for x in g['class'] if x not in('cuatro','completa')]+['cuatro' if c==4 else 'completa']
        x=S.section; L=[len(g.find_all(recursive=False)) for g in S.select('.lay .gl,.lay .items,.lay .lineas,.lay .pf-l')]
        # 3 (columnas) si las filas de tres quedan llenas; 1 (dos columnas) en el resto
        v='v3' if not L or x.select_one('.dos') or L[0]%3==0 else 'v1'
        x['class']=[c for c in x['class'] if c not in('v1','v3')]+[v]; cuenta[v]=cuenta.get(v,0)+1
        return str(S)
    h=re.sub(r'<section class="bl[^"]*\blay\b[^"]*"[^>]*>.*?</section>',marca,h,flags=re.S)
    # tarjetas: una o dos secciones por página
    nueva=os.path.basename(f) in [n+'.html' for n in NUEVAS]
    secs=list(re.finditer(r'<section class="(bl[^"]*\blay\b[^"]*)"[^>]*>.*?</section>',h,flags=re.S)); pon={}
    for m in secs:
        t=m.group(0); c=m.group(1)
        if 'neg' in c.split(): pon[m.start(1)]=(c,'tjg' if 'class="items' in t else 'tjb' if 'class="dos"' in t else '')
        elif nueva and re.search('>(Qué vas a conseguir|Servicios que ofrecerás|Qué podrás implantar)<',t): pon[m.start(1)]=(c,'tj')
    if not nueva:
        g=[m for m in secs if re.search(r'<ul class="gl',m.group(0)) and m.group(0).count('<b>') in (2,3,4,5,6)]
        if g: pon[g[-1].start(1)]=(g[-1].group(1),'tj')
    for p in sorted(pon,reverse=True):
        c,e=pon[p]; h=h[:p]+c+(' '+e if e else '')+h[p+len(c):]
        if e: cuenta[e]=cuenta.get(e,0)+1
    open(f,'w').write(h)
import rapida, final; rapida.EXTRA=final.CSS; rapida.todo(D)
import final; final.todo(D,OUT,R,SUST,tanda1.TITULOS,falta,SUELTOS)
shutil.rmtree(TMP)
