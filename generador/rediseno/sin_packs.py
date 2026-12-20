"""Quita los packs y sus precios antiguos de todas las páginas. Cambia solo esas frases."""
import re
PRE='Depende del trabajo que haya que hacer. Primero hablamos contigo y después recibes por escrito qué incluye y cuánto cuesta. No pagas nada antes de aceptarlo.'
PLA='Depende del trabajo y de que tengamos tu información. Recibes la fecha por escrito antes de empezar.'
# (cómo empieza o qué contiene el texto, qué se busca en el HTML, qué se pone)
F=[
('Cada pieza se contrata por separado o dentro de un pack',r'Cada pieza se contrata.*','Cada pieza se contrata por separado. Eliges solo lo que te hace falta.'),
('lo que incluye un pack completo',r'lo que incluye un <a[^>]*>pack completo</a>','lo que incluye un proyecto completo'),
('Nuestros packs para empezar están pensados',r'\s*Nuestros\s*<a[^>]*>packs para empezar</a>\s*están pensados justo para eso\.',''),
('tienes el pack de inicio para autónomos',r'tienes el <a[^>]*>pack de inicio para autónomos</a> con lo básico ya montado','tienes el <a href="/servicios/autonomos/kit-de-arranque-web-google-business-y-facturacion">kit de arranque para autónomos</a> con lo básico ya montado'),
('Trabajamos con packs cerrados',r'.*','El precio depende de lo que necesites, y te lo damos por escrito antes de empezar. Así sabes desde el principio lo que pagas.'),
('Nuestros packs con precio cerrado parten',r'.*','Te contamos qué influye en el importe en la página <a href="/precios">cuánto cuesta y de qué depende</a>.'),
('compara con los packs para empezar',r', y si necesitas más que el kit, compara con los <a[^>]*>packs para empezar</a>',''),
('facturación, en packs con precio cerrado',r', en packs con precio cerrado',''),
('consulta los precios y packs o pide',r'consulta los <a[^>]*>precios y packs</a> o pide','pide'),
('Nuestros packs de software parten',r'Nuestros (?:<a[^>]*>)?packs de software.*?página de <a[^>]*>[^<]*</a>\s*\.','Te contamos qué influye en el precio en la página <a href="/precios">cuánto cuesta y de qué depende</a>.'),
('El resto de servicios con precio publicado',r'\s*El resto de servicios con precio publicado se recoge.*',''),
('Los precios de los packs y del soporte',r'Los precios de los packs y del soporte mensual están publicados en la página de <a[^>]*>precios y packs</a>, y la','Te contamos qué influye en el precio en la página <a href="/precios">cuánto cuesta y de qué depende</a>. La'),
('Puedes revisar los packs y lo que incluye cada uno',r'.*','Te contamos qué influye en el precio en la página <a href="/precios">cuánto cuesta y de qué depende</a>.'),
('Como referencia, los packs para pymes parten',r'.*','La cuota depende de los módulos, los usuarios y los servicios que necesites. Lo importante es que el importe queda fijado por escrito y sabes qué cubre antes de firmar.'),
('Puedes ver qué incluye cada pack en',r'.*','Te contamos qué influye en el precio en la página <a href="/precios">cuánto cuesta y de qué depende</a>.'),
('Impulso Inicial, 990',r'.*',PRE),('De 2 a 3 semanas el Impulso Inicial',r'.*',PLA),
]
# precio por hora de las sesiones individuales
HORA=[(r'Como referencia, nuestra (<a[^>]*>)?sesión de IA 1 a 1(</a>)? cuesta desde 40 € la hora, y la formación para equipos se presupuesta según personas y horas\.',r'Nuestra \1sesión de IA 1 a 1\2 y la formación para equipos se presupuestan según las horas, los contenidos y las personas.'),
(r'cuestan más; la nuestra individual es desde 40 € la hora\.','cuestan más, porque se adaptan a ti.'),
(r'\s*Las sesiones individuales parten desde 40 € la hora\.',''),
(r'Sesiones individuales (<b[^>]*>)desde 40 € la hora(</b>)\. Los cursos para equipos se presupuestan según personas, horas y contenidos\.','Depende de si es una sesión individual o un curso para tu equipo, de las horas y de los contenidos. Recibes el precio por escrito antes de empezar.'),
(r'\s*Desde 40 € la hora \(sin IVA\)\.',''),
(r'La sesión individual cuesta desde 40 € la hora \(sin IVA\)\.','La sesión individual se presupuesta según las horas que necesites.'),
(r'La sesión cuesta desde 40 € la hora, sin IVA, como figura en esta página, y se reserva por WhatsApp\.','La sesión se reserva por WhatsApp.'),
(r'Las siguientes siguen la misma tarifa, desde 40 € la hora\.','Las siguientes siguen la misma tarifa.'),
(r' desde 40 € la hora \(sin IVA\)\.','.')]
def aplicar(S,BS):
    m=S.main
    for p in m.select('p,li,summary'):
        if p.find(['p','li']) or not re.search(r'40\s*€\s*la\s*hora',p.get_text()): continue
        n=re.sub(r'\s+',' ',''.join(map(str,p.contents)))
        for x,y in HORA: n=re.sub(x,y,n)
        assert '40 €' not in n,n
        p.clear(); p.append(BS(n,'html.parser'))
    for p in m.select('p,li,summary'):
        t=re.sub(r'\s+([,.])',r'\1',re.sub(r'\s+',' ',p.get_text(' ',strip=True)))
        if p.name=='li' and re.match(r'Con una idea clara de lo que quieres y un presupuesto que no puede moverse',t): p.decompose(); continue
        if p.name=='li' and t=='Packs con precio cerrado': p.decompose(); continue
        for k,a,b in F:
            if k in t and not p.find('p'):
                h=re.sub(r'\s+',' ',''.join(map(str,p.contents))); n,c=re.subn(a,lambda _:b,h,count=1,flags=re.S); assert c,(k,h[:300])
                p.clear(); p.append(BS(n,'html.parser')); break
    for x in m.select('.tarjeta > b'):
        if x.get_text(strip=True)=='Desde 40 €': x.parent.decompose()
    for p in m.select('.tarjeta p'):
        if 'pack de inicio' in p.get_text(): p.parent.decompose()
    for a in m.select('a[href^="/precios"]'):
        t=a.get_text(' ',strip=True)
        if re.search('pack',t,re.I): a.string='Cuánto cuesta y de qué depende'
    for p in m.find_all(string=re.compile('o si quiere crecer con un presupuesto cerrado')):
        p.replace_with(p.replace(', si ya tiene clientes y le falta tiempo o si quiere crecer con un presupuesto cerrado',' o si ya tiene clientes y le falta tiempo'))
