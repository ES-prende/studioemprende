# Servicio «Llevamos tu software a producción»: página propia, portada, menú y pie. Lo llama generar_captacion.py al final.
import re

SLUG, NOMBRE = "ya-tengo-mi-software", "Llevamos tu software a producción"

PROBLEMAS = ["El programa funciona en tu ordenador y falta que otros puedan usarlo",
             "No sabes si soportará varias empresas o usuarios a la vez",
             "Los datos de un cliente podrían mezclarse con los de otro",
             "Faltan las conexiones con facturación, correo o WhatsApp",
             "No hay copias de seguridad",
             "Cada actualización obliga a parar el programa"]
PASOS = [("Revisión", "Sabes qué le falta a tu software y qué conviene resolver primero."),
         ("Planificación", "Inviertes primero en lo que más necesita tu software."),
         ("Puesta en producción", "Tus clientes entran desde el navegador, con tu propio dominio, sus usuarios y las conexiones en marcha."),
         ("Mantenimiento", "Te dedicas a tus clientes mientras nos ocupamos de las copias, las actualizaciones y el soporte.")]
ANTES = [("Dónde está", "En tu ordenador o en una herramienta de prueba", "En un servidor propio, con tu dominio"),
         ("Acceso", "Solo desde tu equipo", "Desde cualquier ordenador, con usuario y contraseña"),
         ("Conexiones", "Facturación y correo sin conectar", "Facturación, correo y WhatsApp funcionando"),
         ("Clientes", "Datos sin separar", "Cada empresa ve solo sus datos"),
         ("Datos", "Sin copias de seguridad", "Copias automáticas cada día"),
         ("Capacidad", "Lento con pocos usuarios", "Preparado para muchos usuarios")]
FAQ = [("He creado el software con una herramienta de IA. ¿Podéis prepararlo?", "Sí. Revisamos lo que ya tienes, aprovechamos lo que funciona y te decimos qué hay que corregir o rehacer antes de que lo usen tus clientes."),
       ("¿Podré venderlo a varias empresas?", "Sí. Lo preparamos para que cada empresa tenga sus propios usuarios y sus datos separados de los demás."),
       ("¿Hay que instalarlo en cada ordenador?", "Normalmente no. Lo habitual es que tus clientes entren desde el navegador, sin instalar nada. Si tu software necesita instalación, lo estudiamos en la revisión."),
       ("Mi software emite facturas. ¿Tengo que tener algo en cuenta?", "Sí. Los programas de facturación deben cumplir la normativa VeriFactu. En la revisión comprobamos si te afecta y qué hay que adaptar."),
       ("¿De quién es el software?", "Tuyo. El código y los datos siguen siendo tuyos, también después de ponerlo en producción."),
       ("¿Tendré costes mensuales?", "Sí. El servidor, el dominio y los servicios conectados tienen un coste periódico. Te lo detallamos en la propuesta antes de empezar.")]


def uno(patron, nuevo, h, que):
    h, n = re.subn(patron, lambda m: nuevo, h, count=1, flags=re.S)
    assert n == 1, f"software: no encuentro {que}"
    return h


def bl(titulo, cuerpo, cls=""):
    return f'<section class="bl {cls}"><div class="w bg"><h2 class="fijo">{titulo}</h2><div class="cont">{cuerpo}</div></div></section>'


def menu(slug, h):
    """Añade el servicio al menú, al menú de móvil y al pie, detrás del de la app."""
    nuevo = f'<li><a href="{SLUG}.html"{{}}>{NOMBRE}</a></li>'
    def f(m):
        app = m.group(0)
        if slug == SLUG and "aria-current" in app:
            return app.replace(' aria-current="page"', "") + nuevo.format(' aria-current="page"')
        return app + nuevo.format("")
    h, n = re.subn(r'<li><a href="ya-tengo-mi-app\.html"[^>]*>Llevamos tu app a producción</a></li>', f, h)
    assert n == 3, (slug, n)
    css = """
/* Con seis secciones, el menú pasa antes al desplegable */
.mnav > ul{gap:22px;white-space:nowrap}
@media (max-width:1240px){html body .mnav > ul{display:none}.menu-m{display:block}.mnav > .btn{margin-left:auto}}
"""
    i = h.rindex("</style>")
    return h[:i] + css + h[i:]


def portada(h):
    h = uno(r'(<article class="k k3">.*?</article>)', re.search(r'<article class="k k3">.*?</article>', h, re.S).group(0) +
            f'\n<article class="k k4"><span class="n">04</span><h3>{NOMBRE}</h3><p>Convertimos el programa que has desarrollado en un software que las empresas usen cada día y que tú puedas vender: seguro, estable y preparado para crecer.</p><div class="k-a"><a class="btn btn-p" href="#formulario" data-op="software">Solicitar información</a><a href="{SLUG}.html">Ver el servicio</a></div></article>', h, "fila de la app")
    app = re.search(r'<section class="s app">.*?</section>', h, re.S).group(0)
    soft = ('<section class="s app app-i"><div class="w doscol">\n<div class="intro">\n<h2>Llevamos tu software <span>a producción</span></h2>\n'
            '<p>Nos ocupamos del servidor, la seguridad y las actualizaciones para que puedas dedicarte a vender tu software a más empresas.</p>'
            f'<div class="dos-b"><a class="btn btn-p" href="#formulario" data-op="software">Solicitar revisión</a><a href="{SLUG}.html">Ver el servicio</a></div>\n</div>\n'
            '<ul class="lista">\n<li>Acceso desde el navegador, con tu propio dominio</li>\n<li>Usuarios y datos separados para cada empresa</li>\n<li>Conexiones con facturación, correo y WhatsApp</li>\n'
            '<li>Permisos, copias de seguridad y actualizaciones</li>\n<li>Capacidad para aumentar el número de clientes</li>\n</ul>\n</div></section>')
    h = h.replace(app, app + "\n\n" + soft, 1)
    # la cinta
    h, n = re.subn(r'<span>Llevamos tu app a producción</span>(<img[^>]*>)', lambda m: m.group(0) + f"<span>{NOMBRE}</span>" + m.group(1), h)
    assert n == 2, n
    css = """
@media (min-width:761px){
  .vh .k:nth-child(4){margin-left:12%}
  .vh .app-i .intro{text-align:left}
  .vh .app-i .doscol > .intro{order:1}.vh .app-i .doscol > .lista{order:2}
  .vh .app-i .dos-b{justify-content:flex-start}
  /* el zigzag sigue alternando después de la sección nueva */
  .vh .opiniones h2{text-align:right}.vh .opiniones .hueco{margin-left:auto}
  .vh .faq h2{text-align:left}.vh .faq details{margin-left:0}
}
"""
    i = h.rindex("</style>")
    return h[:i] + css + h[i:]


def pagina(app):
    """La página nueva sale de la de la app: mismo diseño y orden, otro contenido."""
    form = re.search(r'<section class="capt-f".*?</section>', app, re.S).group(0)
    form = form.replace(' value="app" selected', ' value="app"').replace('value="software"', 'value="software" selected')
    form = form.replace("¿Qué hace tu aplicación y con qué la desarrollaste? (opcional)", "¿Qué hace tu software y con qué lo desarrollaste? (opcional)")
    assert 'value="software" selected' in form and "tu software" in form
    main = ('<main>\n<section class="hero"><div class="w"><h1 class="mega">Llevamos tu software <span class="bur">a producción</span></h1>'
            '<p class="sub">Convertimos el programa que has desarrollado en un software que las empresas usen cada día y que tú puedas vender, con los datos protegidos y preparado para crecer.</p>'
            '<a class="btn btn-p" href="#formulario">Solicitar revisión</a></div></section>'
            + bl("Problemas habituales", '<ul class="lineas">' + "".join(f"<li>{x}</li>" for x in PROBLEMAS) + "</ul>")
            + '<section class="llamada"><div class="w"><p>¿Reconoces alguno de estos problemas? Revisamos tu software.</p><a class="btn btn-p" href="#formulario" data-op="software">Solicitar revisión</a></div></section>'
            + bl("Cómo trabajamos", "".join(f'<div class="item"><span class="num">{i}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(PASOS, 1)), "neg")
            + bl("Antes y después", '<div class="par cab-par"><span></span><span>Ahora</span><span>Después</span></div>' + "".join(f'<div class="par"><b>{a}</b><span class="antes">{b}</span><span class="despues">{c}</span></div>' for a, b, c in ANTES))
            + bl("Preguntas frecuentes", '<div class="faq">' + "".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{r}</p></details>" for i, (q, r) in enumerate(FAQ)) + "</div>")
            + form + "\n</main>")
    h = uno(r"<main>.*?</main>", main, app, "contenido")
    h = uno(r"<title>.*?</title>", f"<title>{NOMBRE}</title>", h, "título")
    h = uno(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Preparamos tu software o programa de gestión para que lo usen empresas: servidor propio, usuarios, conexiones y seguridad.">', h, "descripción")
    return h
