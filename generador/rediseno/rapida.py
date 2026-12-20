"""Aligera la web: fuentes e imágenes fuera del HTML, CSS sin reglas sobrantes, JS diferido e imágenes a su tamaño."""
import re,os,glob,base64,hashlib,shutil
AQUI=os.path.dirname(os.path.abspath(__file__)); EXTRA=''
FONT='''@font-face{font-family:'Jost';font-style:normal;font-weight:300 800;font-display:swap;src:url(/assets/fonts/jost.woff2) format('woff2')}
@font-face{font-family:'Marcellus';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/marcellus.woff2) format('woff2')}
@font-face{font-family:'Jost-r';src:local('Arial');size-adjust:94%;ascent-override:107%;descent-override:38%;line-gap-override:0%}
'''
TABLAS='''
main img{max-width:100%;height:auto}
@media (max-width:700px){.tb table.ap,.tb table.ap tbody,.tb table.ap tr,.tb table.ap td{display:block;width:auto;min-width:0}.tb table.ap thead,.tb table.ap tr.cab-t{display:none}
.tb table.ap tr{border:1px solid var(--burdeos);border-radius:12px;padding:16px 18px;margin:0 0 14px}.tb table.ap td{border:0;padding:0 0 12px}.tb table.ap td:last-child{padding:0}.tb table.ap td:before{content:attr(data-t);display:block;font-size:15px;font-weight:500;color:var(--burdeos)}}
'''
def tablas(h):
    """En móvil cada fila se lee como una ficha, con el nombre de su columna."""
    def t(m):
        x=m.group(0); fs=re.findall(r'<tr\b.*?</tr>',x,re.S)
        if len(fs)<2 or 'span=' in x or '<td' in fs[0]: return x
        cab=[re.sub(r'\s+',' ',re.sub('<[^>]+>','',c)).strip().replace('"','&quot;') for c in re.findall(r'<th\b[^>]*>(.*?)</th>',fs[0],re.S)]
        if any(len(re.findall(r'<td\b',f))!=len(cab) for f in fs[1:]): return x
        n=[-1]
        def td(m): n[0]+=1; return f'<td data-t="{cab[n[0]%len(cab)]}"'
        x=re.sub(r'<td\b',td,x); x=x.replace(fs[0],re.sub('<tr\\b','<tr class="cab-t"',fs[0],count=1),1)
        return re.sub(r'<table(?: class="([^"]*)")?',lambda m:f'<table class="{(m.group(1)+" ") if m.group(1) else ""}ap"',x,count=1)
    return re.sub(r'<table\b.*?</table>',t,h,flags=re.S)
def reglas(c):
    """Divide el CSS en (cabecera, cuerpo) respetando llaves anidadas y comillas."""
    o=[];i=0;n=len(c)
    while i<n:
        j=i
        while j<n and c[j] not in '{;': j+=1
        if j>=n: break
        if c[j]==';': o.append((c[i:j].strip(),None)); i=j+1; continue
        k=j+1;d=1;q=''
        while d and k<n:
            x=c[k]
            if q: q='' if x==q else q
            elif x in '"\'': q=x
            elif x=='{': d+=1
            elif x=='}': d-=1
            k+=1
        o.append((c[i:j].strip(),c[j+1:k-1])); i=k
    return o
def parte(s):
    o=[];d=0;a=''
    for x in s:
        if x in '([': d+=1
        if x in ')]': d-=1
        if x==',' and d==0: o.append(a); a=''
        else: a+=x
    return o+[a]
def purga(c,cls,ids,tags):
    def vale(s):
        t=re.sub(r':(?:not|has|is|where)\((?:[^()]|\([^()]*\))*\)','',s); t=re.sub(r'\[[^\]]*\]','',t)
        return all(x in cls for x in re.findall(r'\.(-?[A-Za-z_][\w-]*)',t)) and all(x in ids for x in re.findall(r'#([A-Za-z_][\w-]*)',t)) and all(x.lower() in tags for x in re.findall(r'(?:^|[\s>+~])([a-zA-Z][a-zA-Z0-9]*)',re.sub(r'::?[\w-]+(?:\([^)]*\))?','',t)))
    o=''
    for h,b in reglas(c):
        if b is None: continue
        if h.startswith('@font-face'): continue
        if h.startswith(('@media','@supports')):
            x=purga(b,cls,ids,tags); o+=f'{h}{{{x}}}' if x else ''
        elif h.startswith('@'): o+=f'{h}{{{b}}}'
        else:
            s=[x.strip() for x in parte(h) if vale(x)]
            if s and b.strip(): o+=','.join(s)+'{'+b+'}'
    return o
def mini(c):
    c=re.sub(r'/\*.*?\*/','',c,flags=re.S); c=re.sub(r'\s+',' ',c)
    c=re.sub(r'\s*([{};,>])\s*',r'\1',c); return c.replace(';}','}').strip()
def usados(h):
    h=re.sub(r'<(style|script)\b.*?</\1>','',h,flags=re.S)
    c={x for m in re.findall(r'class="([^"]*)"',h) for x in m.split()}|{'fuera'}
    return c,set(re.findall(r'\bid="([^"]+)"',h)),{x.lower() for x in re.findall(r'<([a-zA-Z][\w]*)',h)}|{'html','body'}
def aplicar(D):
    M=D+'medios/'; shutil.rmtree(M,ignore_errors=True); os.makedirs(M); hechos={}
    def fuera(m):
        t,b=m.group(1),base64.b64decode(m.group(2)); k=hashlib.sha1(b).hexdigest()[:10]
        if k not in hechos:
            e={'svg+xml':'svg','jpeg':'jpg'}.get(t,t); n=f'{k}.{e}'; open(M+n,'wb').write(b)
            if e in('webp','jpg','png') and len(b)>25000:
                # las versiones ligeras están guardadas en medios/ (hechas con cwebp -q 66 a 600 px)
                q=AQUI+'/medios/'+k+'-r.webp'
                if os.path.exists(q): shutil.copy(q,M); os.remove(M+n); n=k+'-r.webp'
            if e=='svg':
                s=b.decode(); s=re.sub(r'<!--.*?-->|<\?xml.*?\?>|<metadata.*?</metadata>','',s,flags=re.S); s=re.sub(r'(\d+\.\d\d)\d+',r'\1',s); s=re.sub(r'>\s+<','><',s); open(M+n,'w').write(s)
            hechos[k]='/medios/'+n
        return hechos[k]
    pag=[f for f in glob.glob(D+'**/*.html',recursive=True) if os.path.basename(f) not in('antes-despues.html','guias.html','guia-como-emprender-un-negocio.html') and not os.path.basename(f).startswith('real-')]
    nuevo=open(D+'nuevo.css').read()
    C=set();I=set();T=set();HT={}
    for f in pag:
        h=tablas(open(f).read())
        h=re.sub(r'<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*','',h)
        cs=''.join(re.findall(r'<style>(.*?)</style>',h,re.S)); h0=re.sub(r'<style>.*?</style>','<!--CSS-->',h,count=1,flags=re.S); h0=re.sub(r'<style>.*?</style>','',h0,flags=re.S)
        h0=re.sub(r'data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)',fuera,h0); cs=re.sub(r'data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)',fuera,cs)
        HT[f]=(h0,cs)
        if not cs: a,b,c=usados(h0); C|=a;I|=b;T|=c
    nuevo+=TABLAS
    comun=mini(FONT)+mini(purga(re.sub(r'/\*.*?\*/','',nuevo,flags=re.S),C,I,T)); comun=re.sub(r"'Jost',","'Jost','Jost-r',",comun+mini(EXTRA))
    k=hashlib.sha1(comun.encode()).hexdigest()[:8]
    for x in glob.glob(D+'web-*.css')+glob.glob(D+'web-*.js'): os.remove(x)
    open(D+f'web-{k}.css','w').write(comun); js={}
    def script(m):
        if not m.group(1).strip(): return m.group(0)
        s=re.sub(r'\n\s*','\n',m.group(1)).strip(); q=hashlib.sha1(s.encode()).hexdigest()[:8]; open(D+f'web-{q}.js','w').write(s); return f'<script src="/web-{q}.js" defer></script>'
    for f,(h,cs) in HT.items():
        if cs:
            a,b,c=usados(h); x=mini(FONT)+mini(purga(re.sub(r'/\*.*?\*/','',cs,flags=re.S),a,b,c)); x=re.sub(r"'Jost',","'Jost','Jost-r',",x+mini(EXTRA))
            h=h.replace('<!--CSS-->','<style>'+x+'</style>',1)
        h=re.sub(r'<link rel="stylesheet" href="/nuevo\.css[^"]*">',f'<link rel="stylesheet" href="/web-{k}.css">',h)
        h=re.sub(r'<script>(.*?)</script>',script,h,flags=re.S)
        h=re.sub(r'<script src="/nuevo\.js"></script>',lambda m:script(re.match(r'<script>(.*?)</script>','<script>'+open(D+'nuevo.js').read()+'</script>',re.S)),h)
        h=h.replace('<meta name="viewport"','<link rel="preload" href="/assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>\n<meta name="viewport"',1)
        n=[0]
        def img(m):
            t=m.group(0)
            logo='Studio Emprende' in t
            if logo and 'width=' not in t:
                al=int(re.search(r'height="(\d+)"',t).group(1)); t=t.replace('height=',f'width="{round(al*RAZ)}" height=',1)
            n[0]+=1
            if n[0]>1 and 'loading=' not in t: t=t.replace('<img','<img loading="lazy"',1)
            if 'decoding=' not in t: t=t.replace('<img','<img decoding="async"',1)
            return t
        h=re.sub(r'<img\b[^>]*>',img,h)
        h=re.sub(r'<video\b(?![^>]*preload=)','<video preload="none"',h)
        open(f,'w').write(h)
    print('RÁPIDA',len(pag),'páginas · CSS común',len(nuevo)//1024,'→',len(comun)//1024,'KB · inicio',os.path.getsize(D+'inicio.html')//1024,'KB')
import sys
def razon(D):
    h=open(D+'inicio.html').read(); b=base64.b64decode(re.search(r'class="logo"[^>]*><img src="data:image/svg\+xml;base64,([^"]+)"',h).group(1)).decode()
    v=re.search(r'viewBox="([^"]+)"',b).group(1).split(); return float(v[2])/float(v[3])
RAZ=1
def todo(D):
    global RAZ; RAZ=razon(D); print('logo',round(RAZ,2)); aplicar(D)
