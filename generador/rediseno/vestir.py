# Vista previa temporal: contenido real de la web con el diseño nuevo. No escribe en el proyecto.
import re,os
from bs4 import BeautifulSoup as BS
M='/Users/Oficina/Desktop/studioemprendeweb/.claude/worktrees/proyecto-marca-personal-756b33/propuestas-diseno/sitio-captacion/'
base=open(M+'guia-como-emprender-un-negocio.html').read()
LOCAL={'/guias/que-es-un-software':'real-guia.html','/blog/formacion-en-ia-desde-cero':'real-blog.html',
'/servicios/software-de-gestion/fichador-y-registro-de-jornada':'real-servicio.html','/guias/':'real-guias.html','/':'inicio.html','/partners':'partners.html','/contacto':'contacto.html'}
CSS='''
/* Páginas ya indexadas con el diseño nuevo */
.r-h h1{font-weight:700;font-size:60px;line-height:1.06;letter-spacing:-1px;max-width:980px;margin:0 0 24px;color:var(--burdeos)}
.r-h .lead{font-size:21px;max-width:760px;margin:0 0 20px}
.r-h .firma{font-size:15px;color:var(--gris);margin:0}
.r-h .acc{margin:28px 0 0;display:flex;flex-wrap:wrap;gap:12px 28px;align-items:center}
.r-h .acc a:not(.btn){color:var(--burdeos);font-weight:500}
.r-h.hero{padding:72px 0 64px}
.art a,.item a,.lead a{color:var(--burdeos);text-underline-offset:3px}
.art .btn{color:var(--blanco)}
.art > h2:first-child{margin-top:0}
.art h3{font-size:22px;margin:32px 0 8px}
.art ul{padding-left:22px;font-size:19px;margin:0 0 20px}.art li{margin:0 0 10px}.art li::marker{color:var(--burdeos)}
.art .faq p{margin-top:12px}
.art img.portada{display:block;width:100%;height:auto;border-radius:10px;margin:0 0 40px}
.tb{overflow-x:auto;margin:8px 0 32px}.tb table{border-collapse:collapse;width:100%;min-width:560px;font-size:17px}
.tb th{text-align:left;font-weight:500;color:var(--burdeos);padding:0 20px 12px 0;border-bottom:1px solid var(--tinta)}
.tb td{vertical-align:top;padding:16px 20px 16px 0;border-bottom:1px solid var(--linea)}
.fijo{text-transform:none}.bl .fijo{font-size:38px;line-height:1.12;overflow-wrap:break-word;hyphens:manual}
.bl .fijo .indice-f{margin-top:24px}
.dato{font-size:26px;margin:0 0 8px}
.dato + p{margin:0}
.enl b{font-size:21px!important}
@media (max-width:900px){.f-ind{display:none}.r-h h1{font-size:36px}.r-h .lead{font-size:18px}.r-h.hero{padding:40px 0}.bl .fijo{font-size:29px}.art p,.art ul,.art ol{font-size:18px}}
'''
def arregla(n):
    for a in n.select('a[href]'):
        h=a['href']
        if h.startswith('/contacto#'): a['href']='#formulario'
        elif h in LOCAL: a['href']=LOCAL[h]
        elif h.startswith('/'): a['href']='https://studioemprende.com'+h
    for s in n.select('source[srcset]'): s.decompose()
    for i in n.select('img'):
        i['src']='https://studioemprende.com'+i['src']; i.attrs.pop('srcset',None)
    for t in n.select('table'):
        if 'tabla-wrap' in (t.parent.get('class') or []): t.parent['class']='tb'
        else: t.wrap(S.new_tag('div',attrs={'class':'tb'}))
    for x in n.select('[style]'): del x['style']
def ht(n): return ''.join(str(c) for c in n.children)
def lista(rej): # tarjetas -> lista sin cuadros
    o=''
    for t in rej.select('.tarjeta'):
        if t.name=='a': o+=f'<li><a href="{t["href"]}"><b>{ht(t.h3)}</b><span>{ht(t.p)}</span></a></li>'
    return f'<ul class="gl enl">{o}</ul>'
def sec(tit,cont,tag='h2'): return f'<section class="bl"><div class="w bg"><{tag} class="fijo">{tit}</{tag}><div class="cont">{cont}</div></div></section>'
def banda(txt,btn,op,pag,pagt):
    return f'<section class="llamada"><div class="w"><p>{txt}</p><span class="acc"><a class="btn btn-p" href="{pag}">{btn}</a></span></div></section>'
def cab(m,op):
    h=m.select_one('.page-hero'); mig=h.select_one('.migas'); l=h.select_one('.lead'); f=h.select_one('.firma'); b=h.select_one('.botones')
    o=f'<section class="hero r-h"><div class="w"><p class="miga">{ht(mig)}</p><h1>{ht(h.h1)}</h1><p class="lead">{ht(l)}</p>'
    k=h.select_one('.kicker')
    if k and f: o+=f'<p class="firma">{ht(k)}</p>'
    if f: o+=f'<p class="firma">{ht(f)}</p>'
    if b:
        a=b.select('a'); o+=f'<p class="acc"><a class="btn btn-p" href="#formulario" data-op="{op}">{ht(a[0])}</a><a href="{a[1]["href"]}">{ht(a[1])}</a></p>'
    return o+'</div></section>'
def articulo(m,op,cta):
    a=m.select_one('article'); s=a.select_one('.resumen,.respuesta'); t=s.select_one('b,.kicker'); ps=[p for p in s.select('p') if p is not t]
    corta=f'<div class="corta"><p class="t">{ht(t)}</p>'+''.join(f'<p>{ht(p)}</p>' for p in ps)+'</div>'; s.decompose()
    i=a.select_one('.indice'); 
    if i: i.decompose()
    amp=a.select_one('.ampliacion')
    if amp: amp.unwrap()
    hs=a.select('h2')
    for k,h in enumerate(hs):
        if not h.get('id'): h['id']=f'p{k}'
    ind=''.join(f'<li><a href="#{h["id"]}">{h.get_text()}</a></li>' for h in hs)
    hs[2].insert_before(BS(f'<p class="en-linea"><a class="btn btn-p" href="#formulario" data-op="{op}">{cta}</a></p>','html.parser'))
    return f'<section class="bl"><div class="w bg"><div class="fijo f-ind">En esta página<ol class="indice-f">{ind}</ol></div><div class="cont">{corta if not a.select_one("img.portada") else ""}<div class="art">{ht(a).replace("</picture>","</picture>"+corta,1) if a.select_one("img.portada") else ht(a)}</div></div></div></section>'
def ayudas(m):
    o=''
    for a in m.select('.lateral-aside a'):
        if a['href']!='#formulario': o+=f'<li><a href="{a["href"]}"><b>{ht(a)}</b></a></li>'
    return o
def monta(nom,m,cuerpo,tit,desc,op,ph):
    h=base.replace('<title>Cómo emprender un negocio</title>',f'<title>{tit}</title>')
    i=h.rindex('</style>'); h=h[:i]+CSS+h[i:]
    c=BS(re.search(r'<section class="cta">.*?</section>',m0,re.S).group(0),'html.parser')
    a,z=h.index('<main>')+6,h.index('<section class="capt-f"')
    h=h[:a]+cuerpo+h[z:]
    h=h.replace('<h2>Te ayudamos a montarlo</h2>',f'<h2>{ht(c.h2)}</h2>')
    h=h.replace('<option value="negocio" selected>','<option value="negocio">').replace(f'<option value="{op}">',f'<option value="{op}" selected>')
    h=h.replace('Cuéntanos tu idea de negocio (opcional)',ph).replace('href="guias.html"','href="real-guias.html"')
    for d in ('prev/',): open(d+nom,'w').write(h)
def carga(f):
    global S,m0
    r=open(f'reales/{f}.html').read(); m0=r; S=BS(r,'html.parser'); m=S.main; arregla(m); return m,S.title.get_text()
def rel(m):
    o=''
    for s in m.select('.sec-suave'):
        for r in s.select('.rejilla'):
            if r.select('a.tarjeta'): o+=lista(r)
    return o
# 1 guía
m,t=carga('guias_que-es-un-software'); c=cab(m,'software')+articulo(m,'software','Consultar mi proyecto de software')
c+=banda('¿Ya tienes tu software hecho? Lo preparamos para que lo usen tus clientes.','Lleva tu software a producción','software','ya-tengo-mi-software.html','')
c+=sec(m.select_one('.lateral-aside h3').get_text(),f'<ul class="gl enl">{ayudas(m)}</ul>')+sec('Guías relacionadas',rel(m)); monta('real-guia.html',m,c,t,'','software','Cuéntanos qué necesitas (opcional)')
# 2 blog
m,t=carga('blog_formacion-en-ia-desde-cero'); c=cab(m,'agencia')+articulo(m,'agencia','Solicitar información sobre formación')
c+=banda('¿Quieres dedicarte a la IA? Aprende a montar tu propia agencia con nosotros.','Crea tu agencia','agencia','crea-tu-agencia.html','')
c+=sec(m.aside.h3.get_text(),'<div class="art"><p>'+ht(m.aside.p)+'</p><p><a href="'+m.aside.a['href']+'">'+ht(m.aside.a)+'</a></p></div>')+sec('Otros artículos',rel(m)); monta('real-blog.html',m,c,t,'','agencia','Cuéntanos qué necesitas (opcional)')
# 3 servicio
m,t=carga('servicios_software-de-gestion_fichador-y-registro-de-jornada'); c=cab(m,'otra')
n=0
for s in m.find_all('section',recursive=False)[1:]:
    if 'cta' in s['class']: continue
    if s.select_one('.respuesta'):
        r=s.select_one('.respuesta'); p=r.select('p'); c+=sec(ht(p[0]),f'<div class="art"><p style="font-size:22px">{ht(p[1])}</p></div>'); continue
    if s.select_one('.texto-largo'):
        T=s.select_one('.texto-largo'); b=[]
        for x in T.find_all(recursive=False):
            if x.name=='h2': b.append([ht(x),''])
            else: b[-1][1]+=str(x)
        for q,w in b: c+=sec(q,f'<div class="art">{w}</div>')
        continue
    if s.select_one('aside'):
        c+=sec('Preguntas frecuentes',str(s.select_one('.faq')))
        c+=sec(ht(s.aside.h3),'<ul class="gl enl">'+''.join(f'<li><a href="{a["href"]}"><b>{ht(a)}</b></a></li>' for a in s.aside.select('li a'))+'</ul>'); continue
    W=s.select_one('.w'); h=W.h2; cont=''; tt=''
    if h: tt=ht(h); h.extract()
    for k in W.select('.cab'): k.decompose()
    rj=W.select_one('.rejilla')
    if rj and not tt:   # precio y plazo
        for t2 in rj.select('.tarjeta'):
            k=ht(t2.select_one('.kicker')); p=t2.select('p')[1]; a=t2.a; a.extract(); c+=sec(k,f'<div class="art"><p>{ht(p)}</p><p><a href="{a["href"]}">{ht(a).replace(" →","")}</a></p></div>')
        continue
    if rj:
        it=''.join(f'<div class="item"><h3>{ht(x.h3)}</h3><p>{ht(x.p)}</p></div>' for x in rj.select('.tarjeta')); rj.extract()
        cont='<div class="art">'+ht(W)+'</div>'+it
    elif not tt:        # precio en una línea
        sp=W.select('.tarjeta > span'); a=W.a
        tt=ht(sp[0]); cont=f'<div class="art"><p class="dato">{ht(sp[1])}</p><p><a href="{a["href"]}">{ht(a).replace(" →","")}</a></p></div>'
    else:
        tj=W.select_one('.tarjeta')
        if tj:
            k=tj.select_one('.kicker'); 
            if k: k.extract()
            tj.unwrap()
        cont='<div class="art">'+ht(W)+'</div>'
    c+=sec(tt,cont); n+=1
    if n==3: c+=banda('¿Quieres verlo funcionando en tu empresa? Te llamamos y lo vemos contigo.','Solicitar información','otra','#formulario','')
monta('real-servicio.html',m,c,t,'','otra','Cuéntanos qué necesitas (opcional)')
# 4 listado
m,t=carga('guias_'); h=m.select_one('.page-hero'); c=f'<section class="hero r-h"><div class="w"><p class="miga">{ht(h.select_one(".migas"))}</p><h1>{ht(h.h1)}</h1><p class="lead">{ht(h.select_one(".lead"))}</p></div></section>'
ss=m.find_all('section',recursive=False)
it=''.join(f'<div class="item"><h3>{ht(x.h3)}</h3><p>{ht(x.p)}</p></div>' for x in ss[1].select('.tarjeta')); c+=sec(ht(ss[1].h2),it+f'<div class="art"><p>{ht(ss[1].select(".w > p")[-1])}</p></div>')
for k,x in enumerate(ss[2].select('.cab')):
    c+=sec(ht(x.select_one('.kicker')),lista(x.find_next_sibling(class_='rejilla')))
    if k==1: c+=banda('¿Prefieres hacerlo acompañado? Te ayudamos a montar tu negocio paso a paso.','Monta tu negocio','negocio','monta-tu-negocio.html','')
monta('real-guias.html',m,c,t,'','negocio','Cuéntanos tu idea de negocio (opcional)')
# comprobación: ninguna palabra del contenido real se pierde
P={'real-guia.html':'guias_que-es-un-software','real-blog.html':'blog_formacion-en-ia-desde-cero','real-servicio.html':'servicios_software-de-gestion_fichador-y-registro-de-jornada','real-guias.html':'guias_'}
for n,f in P.items():
    a=BS(open(f'reales/{f}.html').read(),'html.parser').main; b=BS(open('prev/'+n).read(),'html.parser').main
    N=lambda s:re.sub(r'\W+',' ',s).strip()
    B=N(b.get_text(' ')); falta=[x for x in (N(e.get_text(' ')) for e in a.select('h1,h2,h3,p,li,td,th,summary')) if x and x not in B]
    print(n,len(B.split()),'palabras; textos que faltan:',sorted(set(falta)))
B='<div style="background:#1C1C1E;color:#FFFFFF;font:500 15px/1.4 Jost,sans-serif;padding:10px 24px;display:flex;flex-wrap:wrap;gap:6px 22px"><span>Vista previa</span>%s</div>'
E=[('inicio.html','Inicio nuevo'),('real-guias.html','Lista de guías'),('real-guia.html','Una guía'),('real-blog.html','Un artículo'),('real-servicio.html','Un servicio')]
for n,_ in E:
    h=open('prev/'+n).read()
    if 'Vista previa</span>' in h: continue
    l=''.join(f'<a style="color:#FFFFFF;{"text-decoration:none;opacity:.7" if u==n else ""}" href="{u}">{t}</a>' for u,t in E)
    i=h.index('<nav'); open('prev/'+n,'w').write(h[:i]+B%l+h[i:])
