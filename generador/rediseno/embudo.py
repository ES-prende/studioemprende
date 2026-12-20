"""Mejoras de conversión de las páginas principales (se aplica sobre la salida de web_final.py)."""
import re
P={ # opción, título del formulario, texto, botón corto, botón de las bandas, qué te llevas de la llamada, precio
'inicio':('', None, 'Te llamamos y te decimos por dónde empezar, sin compromiso.', 'Quiero que me llaméis','Quiero que me llaméis',
  ['Sabes por dónde empezar, según el punto en el que estás.','Sabes qué parte haces tú y en cuál te ayudamos.','Resuelves tus dudas antes de decidir nada.'],None),
'monta-tu-negocio':('negocio','Cuéntanos tu idea','Te llamamos y te decimos por dónde empezar, sin compromiso.','Quiero contar mi idea','Quiero contar mi idea',
  ['Sabes cuál es tu primer paso.','Sabes qué conviene resolver antes de darte de alta.','Sabes qué parte haces tú y en cuál te ayudamos.'],
  'Depende de si partes de una idea o ya tienes el negocio abierto, y de lo que necesites: clientes, marca, gestión o todo ello. Primero hablamos contigo y después recibes la propuesta por escrito. No pagas nada antes de aceptarla.'),
'crea-tu-agencia':('agencia','Reserva tu plaza','Te llamamos, te explicamos el programa y vemos si encaja contigo.','Quiero mi plaza','Quiero mi plaza',
  ['Sabes si el programa encaja contigo y con tu tiempo.','Conoces las fechas de la próxima convocatoria.','Ves cómo es la plataforma con la que vas a trabajar.'],
  'Depende de si quieres aprender a hacerlo tú o prefieres que llevemos nosotros la parte técnica. Te lo explicamos en la llamada y recibes la propuesta por escrito. No pagas nada antes de aceptarla.'),
'ya-tengo-mi-app':('app','Pide la revisión de tu app','Te llamamos y te decimos qué le falta para publicarla.','Quiero que la reviséis','Quiero que la reviséis',
  ['Sabes qué le falta a tu aplicación para publicarla.','Sabes qué es urgente y qué puede esperar.','Sabes si conviene llevarla a las tiendas o dejarla en la web.'],
  'Depende de lo que le falte: servidor, pagos, conexiones, seguridad o la publicación en las tiendas. Primero la revisamos y después recibes la propuesta por escrito. No pagas nada antes de aceptarla.'),
'ya-tengo-mi-software':('software','Pide la revisión de tu software','Te llamamos y te decimos qué le falta para venderlo.','Quiero que lo reviséis','Quiero que lo reviséis',
  ['Sabes qué le falta a tu programa para venderlo.','Sabes qué es urgente y qué puede esperar.','Sabes si está preparado para varias empresas a la vez.'],
  'Depende de lo que le falte: servidor, separación de datos, conexiones, permisos o copias. Primero lo revisamos y después recibes la propuesta por escrito. No pagas nada antes de aceptarla.'),
'partners':('partner','Hablemos de tu empresa','Te llamamos, conocemos tu actividad y te enseñamos la plataforma.','Quiero ser partner','Quiero ser partner',
  ['Ves la plataforma con un caso parecido a los de tus clientes.','Sabes qué forma de trabajar te conviene más.','Resuelves tus dudas sobre la marca y el soporte.'],None),
'contacto':('',None,None,None,'Quiero que me llaméis',
  ['Sabes por dónde empezar, según el punto en el que estás.','Sabes qué parte haces tú y en cuál te ayudamos.','Resuelves tus dudas antes de decidir nada.'],None)}
GUIA='/descargas/primeros-pasos-para-montar-tu-negocio.pdf'
CSS='''
/* Embudo */
.hero-2 .hero-g{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:72px;align-items:center}
.hero-2 .hero-g > *{min-width:0}
.hero-2 h1.mega{font-size:clamp(34px,4.9vw,66px)!important;line-height:1.04;overflow-wrap:break-word}
.hero-f h2{font-family:var(--sans);font-size:26px;font-weight:700;line-height:1.15;margin:0 0 4px;color:var(--burdeos);text-transform:none;letter-spacing:0}
.hero-f > p{margin:0 0 20px;color:var(--gris);font-size:17px}
.hero-f .fc{gap:14px}
.hero-f .fc-ok,.guia-d .fc-ok{align-items:center;min-height:32px}
.capt-l{font-size:20px;font-weight:500;margin:0 0 12px}
.capt-r{margin:0 0 28px;max-width:440px}
.guia-d{padding:88px 0;border-top:1px solid var(--linea,#E4DED8)}
.guia-g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:72px;align-items:center;border:2px solid var(--burdeos);border-radius:14px;padding:48px}
.guia-g > *{min-width:0}
html .guia-d h2{font-family:var(--sans);font-weight:700;font-size:36px;line-height:1.12;margin:0 0 14px;color:var(--burdeos);text-transform:none;letter-spacing:0}
.guia-d p{font-size:18px;margin:0 0 16px}.guia-d ul{margin:0;padding:0 0 0 22px;font-size:18px}.guia-d li{padding:0 0 8px}
.guia-d .fc-fin{font-size:17px}.guia-d .fc-fin a{color:var(--burdeos);font-weight:500}
@media (max-width:1100px){.hero-2 .hero-g{grid-template-columns:minmax(0,1fr) 340px;gap:40px}.guia-g{gap:40px;padding:36px}}
@media (max-width:900px){.hero-2 .hero-g,.guia-g{grid-template-columns:minmax(0,1fr);gap:32px}.guia-d{padding:56px 0}.guia-g{padding:28px 22px}html .guia-d h2{font-size:28px}}
'''
def campo(i,n,t,extra): return f'<label class="fc-c" for="{i}"><span>{t}</span><input id="{i}" name="{n}" {extra} required></label>'
def priv(i): return f'<label class="fc-ok" for="{i}"><input type="checkbox" id="{i}" name="privacidad" value="1" required><span>He leído y acepto la <a href="/privacidad">política de privacidad</a>.</span></label>'
FIN='<p class="fc-fin" role="status" hidden>Formulario completo. En esta vista previa todavía no se envía.</p>'
def corto(op,tit,txt,bot):
    return (f'<div class="hero-f"><h2>{tit}</h2><p>{txt}</p><form class="fc" data-captacion><input type="hidden" name="servicio" value="{op}">'
      +campo('h-nom','nombre','Nombre','autocomplete="name"')+campo('h-tel','telefono','Teléfono','type="tel" autocomplete="tel" inputmode="tel"')
      +priv('h-priv')+f'<button class="btn btn-p" type="submit">{bot}</button>{FIN}</form></div>')
def guia():
    return ('<section class="guia-d" id="guia"><div class="w"><div class="guia-g"><div><h2>Los primeros pasos para montar tu negocio</h2>'
      '<p>Una guía gratuita para empezar hoy, aunque todavía no lo tengas decidido.</p><ul><li>Comprueba si tu idea tiene clientes.</li><li>Calcula cuánto dinero necesitas para arrancar.</li><li>Organiza tus primeros 90 días.</li></ul></div>'
      '<form class="fc" data-captacion data-guia>'+campo('g-nom','nombre','Nombre','autocomplete="name"')+campo('g-tel','telefono','Teléfono','type="tel" autocomplete="tel" inputmode="tel"')+campo('g-mail','email','Correo','type="email" autocomplete="email"')+priv('g-priv')
      +f'<button class="btn btn-p" type="submit">Quiero la guía</button><p class="fc-fin" role="status" hidden>En esta vista previa todavía no se envía el correo. <a href="{GUIA}" target="_blank" rel="noopener">Abrir la guía</a></p></form></div></div></section>')
def uno(p,r,h,fl=re.S):
    h,n=re.subn(p,lambda m:r(m) if callable(r) else r,h,count=1,flags=fl); assert n==1,p[:70]; return h
def aplicar(D):
    for s,(op,tit,txt,bot,ban,lleva,precio) in P.items():
        f=D+s+'.html'; h=open(f).read()
        if op:
            h=uno(r'<section class="hero"><div class="w">(<h1.*?</h1><p class="sub">.*?</p>)<a class="btn[^>]*>.*?</a></div></section>',
              lambda m:f'<section class="hero hero-2"><div class="w hero-g"><div>{m.group(1)}</div>{corto(op,tit,txt,bot)}</div></section>',h)
        h=re.sub(r'(<section class="llamada">(?:(?!</section>).)*?<a class="btn[^>]*>).*?</a>',lambda m:m.group(1)+ban+'</a>',h,flags=re.S)
        h=uno(r'<ol class="capt-p">.*?</ol>','<p class="capt-l">Qué te llevas de la llamada</p><ul class="capt-p">'+''.join(f'<li>{x}</li>' for x in lleva)+'</ul><p class="capt-r">Después recibes una propuesta por escrito y decides con calma.</p>',h)
        i=h.index('class="capt-f"'); g=h[i:]
        g=uno(r'(<button class="btn btn-p" type="submit">).*?</button>',lambda m:m.group(1)+ban+'</button>',g); h=h[:i]+g
        h=re.sub(r'<input type="checkbox" id="(h|f)-priv" required>',r'<input type="checkbox" id="\1-priv" name="privacidad" value="1" required>',h)
        if precio:
            j=h.index('<div class="faq'); k=h.index('</div>',j)
            # entre paréntesis del acordeón: se añade al final de la lista de preguntas
            assert '¿Cuánto cuesta?' not in h[j:k],s
            h=h[:k]+f'<details><summary>¿Cuánto cuesta?</summary><p>{precio}</p></details>'+h[k:]
        if s=='inicio':
            h=uno(r'<section class="s opiniones">.*?</section>',guia(),h)
            h=uno(r'(<div class="hero-f"><h2>).*?</p>',lambda m:m.group(1)+f'¿Hablamos de tu proyecto?</h2><p>{txt}</p>',h)
            h=uno(r'(<summary>¿Cuánto cuesta\?</summary><p>).*?</p>',lambda m:m.group(1)+'Depende de lo que quieras montar, de tu punto de partida y de la parte que prefieras dejar en nuestras manos. Primero hablamos contigo y después recibes la propuesta por escrito. No pagas nada antes de aceptarla.</p>',h)
        if s=='monta-tu-negocio':
            i=h.rindex('<section',0,h.index('>Para saber más<')); h=h[:i]+guia()+h[i:]
        i=h.rindex('</style>'); h=h[:i]+CSS+h[i:]
        open(f,'w').write(h)
    print('EMBUDO',len(P))
