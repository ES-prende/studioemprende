"""Último paso: une la cabecera original de cada página con el cuerpo nuevo y lo escribe en web/.
Aquí vuelven el pie completo, el aviso de cookies, la medición, el WhatsApp flotante y los formularios que envían."""
import re,os,glob,json,hashlib,shutil,html
from bs4 import BeautifulSoup as BS
import portafolio, conoceme
AQUI=os.path.dirname(os.path.abspath(__file__)); BASE='/assets/rediseno/'
CSS='''
.saltar{position:absolute;left:-9999px}.saltar:focus{left:16px;top:16px;z-index:99;background:#FFFFFF;color:var(--burdeos);padding:10px 16px;border-radius:10px}
.pie-n{background:var(--burdeos);color:#FFFFFF;border-top:0;padding:64px 0 32px;font-size:16px;line-height:1.45}
.pie-n .w{display:block}
.pie-n .pie-marca{display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center;margin:0 0 44px}
.pie-n .pie-marca img{width:150px;height:auto}.pie-n .pie-marca p{margin:0;max-width:560px;font-size:18px}
.pie-n .pie-cols{display:grid;grid-template-columns:repeat(5,minmax(0,1fr)) minmax(0,1.32fr);gap:36px 26px}
.pie-n .pie-cols > div{min-width:0}.pie-n .pie-cols b{display:block;font-weight:600;font-size:17px;color:#F3CBD4;margin:0 0 10px}
.pie-n .pie-cols a{display:block;color:#FFFFFF;text-decoration:none;padding:5px 0;overflow-wrap:break-word}.pie-n .pie-cols a[href*="wa.me"],.pie-n .pie-cols a[href^="mailto"],.pie-n .pie-cols a[href^="tel"]{white-space:nowrap}.pie-n .pie-cols a:hover{color:#FFFFFF;text-decoration:underline}.pie-n .pie-cols span{color:#FFFFFF}
.pie-n .pie-base{display:flex;flex-wrap:wrap;gap:12px 32px;justify-content:space-between;border-top:1px solid rgba(255,255,255,.28);margin:44px 0 0;padding:24px 0 0;font-size:15px;color:#F3CBD4}.pie-n .pie-base a{color:inherit;display:inline-block;padding:4px 0}
.pie-n a:focus-visible{outline:3px solid #FFFFFF;outline-offset:3px}.cookies button:focus-visible,.cookies a:focus-visible,.wa-flot:focus-visible{outline:3px solid var(--burdeos-claro);outline-offset:3px}
.pie-n .pie-mas summary{list-style:none;cursor:pointer;color:#F3CBD4;font-weight:500;padding:5px 0;display:inline-flex;gap:8px;align-items:center}.pie-n .pie-mas summary::-webkit-details-marker{display:none}.pie-n .pie-mas summary::after{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .15s ease}.pie-n .pie-mas[open] summary::after{transform:translateY(2px) rotate(-135deg)}.pie-n .pie-mas[open] summary{margin-bottom:4px}.pie-n .pie-mas summary:focus-visible{outline:3px solid #FFFFFF;outline-offset:3px}
.gr{padding:72px 0 88px}.gr .gr-caja{display:flex;flex-direction:column;align-items:center;text-align:center;max-width:680px;margin:0 auto}
.gr h1{margin:26px 0 14px;color:var(--burdeos);overflow-wrap:break-word;min-width:0}.gr .lead{margin:0 0 10px;color:var(--gris)}.gr .gr-guino{color:var(--burdeos-claro);margin:0 0 30px}
.gr .gr-acc{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center;justify-content:center;margin:0}.gr .gr-acc a:not(.btn){color:var(--burdeos);font-weight:500}
.gr-planta{width:120px;height:173px;overflow:visible}
.gr-tallo{stroke-dasharray:80;animation:gr-crece 1.1s .3s ease-out both}.gr-rama{stroke-dasharray:14;animation:gr-crece .5s 1.2s ease-out both}
.gr-yema{transform-box:fill-box;transform-origin:center;animation:gr-pop .4s 1.5s cubic-bezier(.3,1.6,.5,1) both}
.gr-hoja1{transform-box:fill-box;transform-origin:0% 100%;animation:gr-pop .6s 1.6s cubic-bezier(.3,1.6,.5,1) both,gr-mece 3s 2.4s ease-in-out infinite}
.gr-hoja2{transform-box:fill-box;transform-origin:100% 100%;animation:gr-pop .6s 1.9s cubic-bezier(.3,1.6,.5,1) both}
.gr-gota{opacity:0;animation:gr-cae 1.6s 2.4s ease-in infinite}
@keyframes gr-crece{from{stroke-dashoffset:80}}@keyframes gr-pop{from{transform:scale(0)}}@keyframes gr-mece{50%{transform:rotate(-6deg)}}
@keyframes gr-cae{0%{opacity:0;transform:translateY(-10px)}20%,80%{opacity:1}100%{opacity:0;transform:translateY(40px)}}
@media (prefers-reduced-motion:reduce){.gr-planta *{animation:none!important}.gr-gota{display:none}}
.pie-banda{background:#FFFFFF;padding:56px 0}.pie-banda .w{display:flex;flex-wrap:wrap;gap:18px 44px;align-items:center}.pie-banda img{width:170px;height:auto}.pie-banda p{margin:0;max-width:640px;font-size:19px;line-height:1.5;color:var(--tinta)}
@media (max-width:900px){.pie-banda{padding:40px 0}.pie-banda p{font-size:17px}}
@media (max-width:1100px){.pie-n .pie-cols{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:900px){.pie-n{padding:48px 0 110px}.pie-n .pie-cols{grid-template-columns:repeat(2,minmax(0,1fr));gap:32px 20px}.pie-n .pie-cols > div:last-child{grid-column:1/-1}.pie-n .pie-cols a{padding:8px 0}}
.cookies[hidden],.cookies-opc[hidden],.cookies button[hidden]{display:none}
.cookies{position:fixed;left:24px;bottom:24px;z-index:60;width:440px;max-width:calc(100% - 48px);background:#FFFFFF;color:var(--tinta);border:1px solid var(--burdeos);border-radius:14px;padding:22px 24px;font-size:16px;line-height:1.45;box-shadow:0 18px 50px rgba(94,26,42,.22)}
.cookies p{margin:0 0 16px;font-size:16px}.cookies p a{color:var(--burdeos)}.cookies p b{display:block;font-size:19px;color:var(--burdeos)}
.cookies-opc{display:grid;gap:8px;margin:0 0 16px}.cookies-opc label{display:flex;gap:10px;align-items:center}.cookies-opc input{width:18px;height:18px;accent-color:#7A2638}
.cookies-btn{display:flex;flex-wrap:wrap;gap:10px}
html .cookies .cookies-btn button{font:500 16px/1.2 var(--sans);min-height:44px;margin:0;padding:10px 18px;border-radius:10px;border:1px solid var(--burdeos);background:#FFFFFF;color:var(--burdeos);cursor:pointer;flex:1 1 auto}
html .cookies .cookies-btn .btn-p{background:var(--burdeos);color:#FFFFFF}
@media (max-width:600px){.cookies{left:12px;right:12px;bottom:12px;width:auto;max-width:none;padding:18px}}
.wa-flot{position:fixed;right:24px;bottom:24px;z-index:40;width:58px;height:58px;border-radius:50%;background:var(--burdeos);color:#FFFFFF;display:grid;place-items:center;box-shadow:0 10px 28px rgba(94,26,42,.3)}
.wa-flot:hover{background:var(--burdeos-osc)}.wa-flot .wa-burbuja{display:none}.wa-flot .wa-icono{display:grid}
@media (max-width:900px){.wa-flot{display:none}}
.fc-trampa{position:absolute;left:-10000px;width:1px;height:1px;overflow:hidden}.fc-ts{grid-column:1/-1;min-width:0}.fc-ts:empty{display:none}
html .fc button[disabled]{opacity:.7;cursor:progress}
.guia-cta{border:2px solid var(--burdeos);border-radius:14px;padding:26px 28px;margin:36px 0;display:flex;flex-wrap:wrap;gap:18px 24px;align-items:center;justify-content:space-between}.guia-cta button{cursor:pointer}
'''

# Página de gracias: la semilla del logo brota (opción 1 elegida el 20/12/2026)
GRACIAS='''<section class="gr"><div class="w gr-caja">
<svg class="gr-planta" viewBox="0 0 90 130" aria-hidden="true"><circle cx="45" cy="108" r="14" fill="none" stroke="#7A2638" stroke-width="1.8"/><circle cx="45" cy="108" r="4.5" fill="#8A6A1F"/>
<path class="gr-tallo" d="M45 94V40" fill="none" stroke="#7A2638" stroke-width="1.8" stroke-linecap="round"/>
<path class="gr-rama" d="M45 70h10M45 58h7" fill="none" stroke="#7A2638" stroke-width="1.8" stroke-linecap="round"/>
<circle class="gr-yema" cx="57" cy="70" r="2.6" fill="#8A6A1F"/><circle class="gr-yema" cx="54" cy="58" r="2.6" fill="#8A6A1F"/>
<path class="gr-hoja1" d="M45 44c0-20 12-32 32-32 0 20-12 32-32 32z" fill="#8A6A1F"/>
<path class="gr-hoja2" d="M45 52c0-12-8-20-20-20 0 12 8 20 20 20z" fill="none" stroke="#7A2638" stroke-width="1.8"/>
<circle class="gr-gota" cx="22" cy="0" r="2.4" fill="#B4495F"/></svg>
<h1>¡Tu idea ya ha echado raíces!</h1>
<p class="lead">Hemos recibido tu mensaje. Te respondemos en menos de 24 horas laborables.</p>
<p class="gr-guino">Mientras tanto, nosotros la regamos.</p>
<p class="gr-acc"><a class="btn btn-p" href="{WA}" target="_blank" rel="noopener">Escribir por WhatsApp</a><a href="/">Volver al inicio</a></p>
</div></section>'''
NOFORM={'/gracias','/404'}
def limpio(h,SUST):
    for u,v in SUST.items(): h=h.replace(f'href="{v}"',f'href="{u}"').replace(f'href="{v}#',f'href="{u}#')
    return h
OPC={'negocio':'Montar mi negocio','agencia':'Crear mi agencia','app':'Publicar mi aplicación','software':'Publicar mi software','formacion':'Formarme','revision':'Revisar mi empresa','partner':'Colaborar como partner','otra':'Otra consulta'}
def formulario(m):
    f=m.group(0); guia='data-guia' in f
    f=re.sub(r'<form class="(fc[^"]*)" data-captacion( data-guia)?>',lambda x:f'<form class="{x[1]}" data-captacion{x[2] or ""} method="post" action="/enviar.php">'
      +('<input type="hidden" name="tipo" value="guia-negocio">' if guia else '')
      +'<div class="fc-trampa" aria-hidden="true"><label>No rellenar<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label><label>Web<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>',f)
    f=re.sub(r'<input type="checkbox" id="([\w-]+)"(?: name="privacidad" value="1")? required>',r'<input type="checkbox" id="\1" name="privacidad" value="1" required>',f)
    f=re.sub(r'<option value="servicio" selected>(.*?)</option>',r'<option value="\1" selected>\1</option>',f)
    f=re.sub(r'<p class="fc-fin"[^>]*>.*?</p>','<p class="fc-fin" role="status" hidden></p>',f)
    f=f.replace('<button class="btn btn-p" type="submit">','<div class="fc-ts"></div><button class="btn btn-p" type="submit">',1)
    f=re.sub(r'(<input[^>]*name="nombre")',r'\1 maxlength="80"',f); f=re.sub(r'(<input[^>]*name="email")',r'\1 maxlength="120"',f); f=re.sub(r'(<input[^>]*name="telefono")',r'\1 maxlength="20" pattern="[+0-9 \\(\\)\\-]{9,20}" title="Escribe un teléfono de al menos 9 cifras"',f); f=f.replace('<textarea ','<textarea maxlength="2000" ')
    for t in ('action="/enviar.php"','_honey','fc-ts','name="privacidad"','name="nombre"','name="telefono"'): assert t in f,(t,f[:300])
    return f
def texto(n): return re.sub(r'\s+([,.;:])',r'\1',re.sub(r'\s+',' ',n.get_text(' ',strip=True))).strip()
def datos(head,cuerpo,u):
    """Las preguntas frecuentes que lee Google tienen que ser las mismas que se ven en la página."""
    S=BS(cuerpo,'html.parser'); fs=[]
    for d in S.select('details'):
        s=d.summary
        if {'menu-m','pie-mas'} & set(d.get('class') or []) or not s: continue
        q=texto(s); s.extract(); a=texto(d)
        if q and a and q not in [x[0] for x in fs]: fs.append((q,a))
    def f(m):
        d=json.loads(m.group(1)); g=d['@graph']; faq=[x for x in g if x.get('@type')=='FAQPage']
        if faq and fs: faq[0]['mainEntity']=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in fs]
        elif faq:
            d['@graph']=[x for x in g if x is not faq[0]]
            for x in d['@graph']:
                if isinstance(x.get('hasPart'),dict) and x['hasPart'].get('@id')==faq[0]['@id']: del x['hasPart']
        return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False).replace('</','<\\/')+'</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>',f,head,flags=re.S)
PROHIBIDO=['class="vp"','todavía no se envía','vista previa todavía','inicio.html','Jordan','Impulso Inicial','pack Llave en Mano','Llave en Mano:','3.690','Arma tu pack','40 € la hora','40 €/hora','precios y packs','/Users/','localhost','data:image/']
def todo(D,OUT,R,SUST,TITULOS,falta,SUELTOS):
    F=OUT+BASE; os.makedirs(F); err=[]
    clave=open(AQUI+'/../turnstile.txt').read().strip(); js=open(AQUI+'/formulario.js').read().replace('__SITEKEY__',clave)
    js=re.sub(r'\n\s*','\n',re.sub(r'/\*.*?\*/','',js,flags=re.S)).strip(); fj=f'formulario-{hashlib.sha1(js.encode()).hexdigest()[:8]}.js'; open(F+fj,'w').write(js)
    for x in glob.glob(D+'web-*')+glob.glob(D+'medios/*'): shutil.copy(x,F)
    for u,f in sorted(R.items()):
        o=open(f,encoding='utf-8').read(); i=o.index('</head>'); head,cola=o[:i],o[i:]
        h=open(D+(SUST[u] if u in SUST else u.strip('/')+'/index.html').lstrip('/'),encoding='utf-8').read() if u!='/' else open(D+'inicio.html',encoding='utf-8').read()
        # cuerpo nuevo
        if '<body' in h: j=h.index('<body'); cab=h[:j]; k=h.index('>',j)+1; body=h[j:k]; n=h[k:h.rindex('</body>')]
        else: j=h.index('</style>')+8; cab=h[:j]; body='<body class="p-inicio">'; n=h[j:].replace('</html>','')
        est=''.join(re.findall(r'<link rel="stylesheet"[^>]*>|<style>.*?</style>',cab,re.S)); assert est,u
        n=limpio(n,SUST); t2=re.search(r'<title>(.*?)</title>',h,re.S).group(1)
        if u in TITULOS and u!='/precios':
            t1=re.search(r'<title>(.*?)</title>',head).group(1); head=head.replace(t1,t2)
        head=re.sub(r'<link rel="stylesheet"[^>]*>','',head); head=re.sub(r'<link rel="preload" href="/assets/fonts/marcellus[^>]*>','',head)
        if u in('/casos/','/casos/contratalux'): est+='<link rel="stylesheet" href="/assets/css/casos.css"><style>:root{--ocre:#70303D;--borde:#E6D3D7}.cont:has(> .cifra){display:flex;flex-wrap:wrap;gap:28px 64px;max-width:none}.cifra{max-width:220px}.cr-icono{margin-top:20px}.cr-ruta + p{margin-top:24px}</style>'
        n,mas=portafolio.aplicar(u,n); est+=mas
        # piezas de la página original
        def pieza(p,q=cola):
            m=re.search(p,q,re.S); assert m,(u,p); return m.group(0)
        gtm=pieza(r'<!-- Google Tag Manager \(noscript\).*?End Google Tag Manager \(noscript\) -->'); saltar='<a class="saltar" href="#contenido">Saltar al contenido</a>'
        pie=pieza(r'<footer class="pie">.*?</footer>').replace('class="pie"','class="pie-n"',1).replace('width="200" height="56"','width="200" height="56" loading="lazy"')
        coo=pieza(r'<div class="cookies" id="cookies".*?</div>\s*</div>\s*<script>.*?</script>'); wa=pieza(r'<a class="wa-flot".*?</a>'); url=re.search(r'href="([^"]+)"',wa).group(1)
        assert 'data-abrir-cookies' in pie and 'se_consent' in coo
        _m=re.search(r'<div class="pie-marca">(.*?)</div>',pie,re.S); assert _m,u
        _p=re.search(r'<p>.*?</p>',_m.group(1),re.S).group(0)
        _banda='<div class="pie-banda"><div class="w">'+_p+'</div></div>\n'
        pie=pie.replace(_m.group(0),_m.group(0).replace(_p,''),1)
        n,k=re.subn(r'<footer class="pie">.*?</footer>',lambda _:_banda+pie,n,flags=re.S); assert k==1,u
        n=re.sub(r'href="https://wa\.me/34601869668"',lambda _:f'href="{url}" target="_blank" rel="noopener"',n)
        n=re.sub(r'<form class="fc[^"]*" data-captacion.*?</form>',formulario,n,flags=re.S)
        if u=='/': n=n.replace('<header class="heroM"','<header id="contenido" class="heroM"',1)
        else: n=n.replace('<main>','<main id="contenido">',1)
        assert 'id="contenido"' in n,u
        n,mas=conoceme.aplicar(u,n); est+=mas
        if u in NOFORM: n=re.sub(r'<section class="capt-f".*?</section>|<section class="llamada">.*?</section>|<div class="barra-m">.*?</div>','',n,flags=re.S).replace('href="#formulario"','href="/contacto"')
        if u=='/gracias':
            n,k=re.subn(r'<section class="hero r-h">.*?</section>',lambda _:GRACIAS.replace('{WA}',url),n,count=1,flags=re.S); assert k==1
        if u=='/contacto': n=n.replace('<section class="capt-f" id="formulario">','<section class="capt-f" id="formulario"><span id="diagnostico"></span>',1)
        extra=''
        if 'id="guia-dlg"' in cola:   # ventana de la guía de ChatGPT, tal como estaba y con los colores de la marca
            st=pieza(r'<style>\s*\.guia-cta.*?</style>'); st=re.sub(r'\.guia-cta[^{]*\{[^}]*\}','',st)
            for a,b in (('#E6CF96','#F3CBD4'),('201,169,97','180,73,95'),('#C9A961','#B4495F')): st=st.replace(a,b)
            dl=pieza(r'<dialog.*?</dialog>'); sc=next(x for x in re.findall(r'<script>.*?</script>',cola,re.S) if 'guia-dlg' in x).replace('turnstile.reset()',"turnstile.reset(document.querySelector('#guia-f .cf-turnstile'))")
            extra=st+dl+sc; assert 'data-guia-abrir' in n
        if 'cr-ruta' in n: extra+='<script src="/assets/js/casos.js" defer></script>'
        if 'class="fc' in n or extra: extra+=f'<script src="{BASE}{fj}" defer></script>'
        n=re.sub(r'"/(web-[0-9a-f]{8}\.(?:js|css))"',rf'"{BASE}\1"',n); est=re.sub(r'"/(web-[0-9a-f]{8}\.css)"',rf'"{BASE}\1"',est)
        sc0=''.join(re.findall(r'<script src="/web-[^>]*></script>',cab)); sc0=sc0.replace('"/web-',f'"{BASE}web-')
        n=n.replace('/medios/',BASE); est=est.replace('/medios/',BASE)
        r=datos(head,n,u)+est+sc0+'\n</head>\n'+body+'\n'+gtm+'\n'+saltar+n.strip()+'\n'+coo+wa+extra+'\n</body>\n</html>\n'
        # comprobaciones: si falta algo, no se publica
        for x in ('GTM-52BRGTG9','analytics.ahrefs.com','<title>','name="description"','name="robots"','id="cookies"','/aviso-legal','</main>'):
            if x not in r: err.append((u,'falta '+x))
        if 'rel="canonical"' in o and 'rel="canonical"' not in r: err.append((u,'canonical'))
        if 'Negocio en Marcha' in r: err.append((u,'sobra el pack Negocio en Marcha'))
        for x in PROHIBIDO:
            if x.lower() in r.lower(): k=r.lower().index(x.lower()); err.append((u,'sobra '+x,r[max(0,k-110):k+70]))
        if len(re.findall(r'<h1\b',r))!=1: err.append((u,'h1',len(re.findall(r'<h1\b',r))))
        ids=re.findall(r'\sid="([^"]+)"',re.sub(r'<(script|svg)\b.*?</\1>','',r,flags=re.S)); dup={x for x in ids if ids.count(x)>1}
        if dup: err.append((u,'id repetido',sorted(dup)[:4]))
        open(f,'w',encoding='utf-8').write(r)
    # enlaces
    P={u:set(re.findall(r'\s(?:id|name)="([^"]+)"',open(f,encoding='utf-8').read())) for u,f in R.items()}; n=0; rotos={}
    for u,f in R.items():
        t=re.sub(r'<script\b.*?</script>','',open(f,encoding='utf-8').read(),flags=re.S)
        for a in re.findall(r'\s(?:href|src|poster|action)="([^"]*)"',t):
            a=html.unescape(a); n+=1
            if a.startswith('https://studioemprende.com'): a=a[26:] or '/'
            if re.match(r'(https?:|mailto:|tel:|javascript:)',a) or a=='#': continue
            p,_,q=a.partition('#'); p=p.split('?')[0]; p=p or u
            if p in P:
                if q and q not in P[p]: rotos.setdefault(a if a[0]=='/' else u+a,[]).append(u)
            elif not (p.startswith('/') and os.path.isfile(OUT+p)): rotos.setdefault(a,[]).append(u)
    if rotos: err.append(('ENLACES ROTOS',{k:(len(v),v[0]) for k,v in list(rotos.items())[:40]}))
    print('DISEÑO:',len(R),'páginas ·',n,'enlaces · con texto por revisar:',len(falta))
    json.dump(falta,open(os.environ.get('RED_FALTA',os.devnull),'w'),ensure_ascii=False,indent=1)
    if SUELTOS: err.append(('SUELTOS',sorted(SUELTOS)))
    if err:
        print('ERRORES',len(err)); [print('  ',e) for e in err[:int(os.environ.get('RED_MAX','60'))]]; raise SystemExit(1)
