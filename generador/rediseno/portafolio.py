"""Portafolio: bloque con los proyectos en el inicio y en /casos/, y enlace en el menú de todas las páginas."""
import re
M='/assets/img/casos/'
CSS='''<style>
.pf-n{padding:104px 0}.pf-n .w > h2{margin-bottom:44px}
.pf-g{display:grid;grid-template-columns:minmax(0,1.62fr) minmax(0,1fr);gap:56px;align-items:center}
.pf-g + .pf-g{margin-top:88px}.pf-n a.pf-i{display:block;border-radius:14px;overflow:hidden;box-shadow:0 22px 60px rgba(94,26,42,.2);transition:transform .25s ease}
.pf-n a.pf-i:hover{transform:translateY(-4px)}.pf-n a:focus-visible{outline:3px solid var(--burdeos-claro);outline-offset:4px}
.pf-n img{display:block;width:100%;height:auto}
.pf-n h3{margin:0 0 14px;font:400 38px/1.1 var(--sans);text-transform:none!important;color:var(--burdeos)}
.pf-n p{margin:0 0 18px;font-size:19px;line-height:1.5;max-width:46ch}
.pf-n .pf-l{list-style:none;margin:0 0 28px;padding:0}.pf-n .pf-l li{padding:11px 0;border-bottom:1px solid #E6D3D7;font-size:18px}
.pf-b{display:flex;flex-wrap:wrap;gap:16px 24px;align-items:center}.pf-b a:not(.btn){color:var(--burdeos);padding:8px 0}
@media (max-width:900px){.pf-n{padding:64px 0}.pf-n .w > h2{margin-bottom:28px}.pf-g{grid-template-columns:minmax(0,1fr);gap:28px}.pf-n h3{font-size:30px}.pf-n p{font-size:18px}}
@media (max-width:600px){.pf-b .btn{width:100%;text-align:center}}
@media (prefers-reduced-motion:reduce){.pf-n a.pf-i{transition:none}.pf-n a.pf-i:hover{transform:none}}
</style>'''
# Para añadir un proyecto: copiar una ficha, poner delante la más reciente y guardar su imagen en casos_media/
# con dos tamaños: <imagen>.webp (1440x790) e <imagen>-r.webp (760x417). «pagina» es la página con toda la información.
PROYECTOS=[
 {'nombre':'ContrataLux','pagina':'/casos/contratalux','web':'https://contratalux.com/','imagen':'contratalux-web',
  'alt':'Portada de la web de ContrataLux, programa de gestión para asesorías energéticas',
  'texto':'Un programa de gestión para asesorías energéticas, creado desde cero y con todo lo necesario para salir a vender.',
  'hicimos':['Marca y logotipo','Web preparada para Google','Programa de gestión a medida','Redes sociales y correo profesional']},
]
def ficha(p):
    web=f'<a href="{p["web"]}" target="_blank" rel="noopener">Visitar su web</a>' if p.get('web') else ''
    return f'''<div class="pf-g"><a class="pf-i" href="{p['pagina']}"><img src="{M}{p['imagen']}.webp" srcset="{M}{p['imagen']}-r.webp 760w, {M}{p['imagen']}.webp 1440w" sizes="(max-width:900px) 92vw, 740px" alt="{p['alt']}" width="1440" height="790" loading="lazy" decoding="async"></a>
<div><h3>{p['nombre']}</h3><p>{p['texto']}</p>
<ul class="pf-l">{''.join(f'<li>{x}</li>' for x in p['hicimos'])}</ul>
<div class="pf-b"><a class="btn btn-p" href="{p['pagina']}">Ver el proyecto</a>{web}</div></div></div>
'''
def bloque(titulo):
    return f'<section class="s pf-n" id="portafolio"><div class="w"><h2>{titulo}</h2>\n'+''.join(map(ficha,PROYECTOS))+'</div></section>\n'
PARTNERS=r'<li><a[^>]*href="/partners"[^>]*>Partners</a></li>'
MENU='<style>.mnav > .btn{white-space:nowrap}@media (min-width:1241px){html body .mnav > ul{gap:13px}html body .mnav{gap:18px}}@media (min-width:1400px){html body .mnav > ul{gap:17px}}@media (min-width:1241px){html body .mnav > ul{gap:9px}html body .mnav{gap:12px}html body .mnav > ul a{font-size:14.5px}}</style>'
def aplicar(u,n):
    """Devuelve el cuerpo con el portafolio y los estilos que necesita esa página."""
    i=n.index('<nav class="mnav"'); j=n.index('</nav>',i); nav=n[i:j]
    act=' aria-current="page"' if u=='/casos/' else ''
    nav,k=re.subn(PARTNERS,lambda m:f'<li><a href="/casos/"{act}>Portafolio</a></li>'+m[0],nav); assert k==2,(u,k,nav[-900:])
    n=n[:i]+nav+n[j:]; est=MENU
    if u=='/':
        assert 'opiniones' not in n and n.count('<section class="guia-d"')==1
        n=n.replace('<section class="guia-d"',bloque('Portafolio')+'<section class="guia-d"'); est+=CSS
    if u=='/casos/':
        n,k=re.subn(r'<section class="bl[^"]*"><div class="w"><div class="cont art"><ul class="gl enl[^"]*"><li><a href="/casos/contratalux">.*?</section>',lambda _:bloque('Nuestros proyectos'),n,count=1,flags=re.S); assert k==1; est+=CSS+'<style>.pf-n{padding-top:24px}.pf-n .w > h2{font-size:34px;color:var(--burdeos)}</style>'
    return n,est
