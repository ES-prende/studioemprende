"""Primera tanda de páginas sin indexar: un bloque propio para decidir, sin packs y con enlaces desde páginas indexadas."""
import re
S='/servicios/';SG=S+'software-de-gestion/';G='/guias/';B='/blog/'
# página: (título del enlace, título del bloque, [(idea, explicación)], páginas indexadas que la enlazan)
T={
B+'departamento-tecnologico-externo':('Departamento tecnológico externo','Cuándo compensa tenerlo fuera de la empresa',[
 ('Compensa','Si tenéis varios programas y proveedores, y cada avería acaba en alguien que tiene otro trabajo.'),
 ('Todavía no','Si sois una o dos personas con un ordenador y un correo. Os basta con tener ordenadas las claves y las copias.'),
 ('Haz esta prueba','Pregunta quién tiene la clave del dominio y cuándo caduca. Si nadie responde en cinco minutos, empieza por ahí.')],
 [S+'departamento-tecnologico/',S+'departamento-tecnologico/documentacion-de-sistemas',B+'copias-de-seguridad-que-funcionan']),
B+'es-obligatorio-el-fichaje-digital':('¿Es obligatorio el fichaje digital?','Cómo saber si tu registro actual aguantaría una inspección',[
 ('Está completo','Cada persona tiene apuntada la hora de entrada y la de salida de cada día, no solo el total.'),
 ('Se puede enseñar','Encuentras los registros de cualquier mes sin buscar en varias carpetas.'),
 ('Se puede explicar','Cuando hay una corrección, se ve quién la hizo y por qué. Un papel rellenado a final de mes no lo permite.')],
 [S+'fichador/',SG+'fichador-y-registro-de-jornada',B+'app-de-control-horario-para-pequenas-empresas']),
B+'mvp-startup':('Cómo construir el MVP de tu startup','Qué dejar fuera de la primera versión',[
 ('Lo que puedes hacer a mano','Si con diez usuarios puedes enviar tú los avisos, no programes todavía el envío automático.'),
 ('Lo que nadie te ha pedido','Cada función debe responder a algo que te haya dicho un cliente, no a lo que tiene la competencia.'),
 ('Lo que no ayuda a decidir','Pregúntate qué vas a aprender con esa función. Si la respuesta es nada, puede esperar.')],
 [S+'startups-e-inversores/mvp-en-6-12-semanas',S+'startups-e-inversores/',G+'como-crear-una-startup']),
B+'primeros-pasos-autonomo-digital':('Primeros pasos digitales para un nuevo autónomo','Si esta semana solo tienes dos horas',[
 ('Primera media hora','Crea tu ficha de Google con el nombre, el teléfono y el horario correctos.'),
 ('Segunda media hora','Escribe en un papel qué haces, para quién y desde qué precio. Lo usarás en todas partes.'),
 ('La hora que queda','Elige dónde vas a guardar clientes y facturas, y mete los que ya tienes. Cuantos menos sean, menos cuesta.')],
 [S+'autonomos/',G+'como-emprender-un-negocio',G+'que-es-un-emprendedor']),
B+'whatsapp-para-no-perder-clientes':('Cómo usar WhatsApp para no perder clientes','Qué contestar tú y qué dejar que se conteste solo',[
 ('Que se conteste solo','Horarios, dirección, servicios, citas libres y recordatorios. Son preguntas con una única respuesta.'),
 ('Que lo prepare y tú lo revises','Presupuestos y cambios de última hora. La respuesta sale en borrador y tú la envías.'),
 ('Contéstalo siempre tú','Una queja, un retraso o una mala noticia. Ahí la persona necesita hablar con alguien.')],
 [B+'agente-de-ia-para-whatsapp',S+'whatsapp-ia/asistente-de-ia-para-whatsapp',S+'whatsapp-ia/citas-y-recordatorios-automaticos']),
G+'como-pedir-presupuesto-de-software-a-medida':('Cómo pedir presupuesto de software a medida','Tres frases que cambian la propuesta que recibes',[
 ('«Hoy lo hacemos así»','Describe el proceso real, con sus apaños. Evita que te presupuesten un proceso ideal que nadie sigue.'),
 ('«Esto no puede fallar»','Di qué os haría daño perder: una factura, una cita, un pedido. Ahí se concentrará el trabajo.'),
 ('«Esto puede esperar»','Separar lo urgente de lo deseable permite empezar por una parte pequeña y comprobar que funciona.')],
 [G+'desarrollo-de-software-a-medida',G+'software-a-medida',G+'software-a-medida-por-sectores']),
G+'que-es-un-software-de-gestion':('Qué es un software de gestión','Cómo probar un programa antes de decidirte',[
 ('Usa un caso tuyo','Pide que te enseñen cómo se hace un presupuesto de los tuyos, no el del ejemplo preparado.'),
 ('Siéntate con quien lo va a usar','Quien atiende el mostrador ve en un minuto lo que a ti se te escapa.'),
 ('Pide la salida','Pregunta cómo te llevarías tus datos si un día te vas. Si no hay una respuesta clara, sigue buscando.')],
 [G+'que-es-un-software',G+'tipos-de-software',SG]),
G+'software-a-medida-para-despachos':('Software a medida para despachos y asesorías','Por qué expediente empezar',[
 ('El que más se repite','Aunque sea sencillo, es el que más horas devuelve cuando deja de hacerse a mano.'),
 ('El que tiene plazos','Si un olvido sale caro, los avisos de vencimiento justifican el cambio por sí solos.'),
 ('No el más raro','El caso difícil que entra dos veces al año puede seguir como está. Adaptar el programa a él lo complica para todos.')],
 [G+'software-a-medida-por-sectores',S+'agentes-de-ia/revision-de-contratos-para-despachos',S+'agentes-de-ia/agente-documental-para-gestorias']),
'/normativas':('Normativas para empresas 2026-2027','Cómo usar esta página sin agobiarte',[
 ('Marca solo lo tuyo','Si no tienes trabajadores, olvida las normas de jornada. Si no vendes a otras empresas, mira con calma la factura electrónica.'),
 ('Pon la fecha en tu calendario','Apúntala con tres meses de margen. Los cambios de programa se complican cuando todo el mundo los pide a la vez.'),
 ('Confírmalo con tu asesoría','Aquí tienes el resumen y el enlace al texto oficial. Cómo te afecta a ti lo decide quien lleva tu caso.')],
 ['/temas/normativas-y-cumplimiento',B+'formacion-obligatoria-en-empresas',SG+'factura-electronica-b2b']),
S+'alojamientos-y-domotica/teleasistencia-para-mayores':('Teleasistencia domótica para mayores','Qué hablar en familia antes de instalarla',[
 ('Quién recibe el aviso','Elegid a dos personas y en qué orden. Si avisa a todos, cada uno pensará que va otro.'),
 ('Qué se hace al recibirlo','Llamar, pasar por casa o avisar a un vecino. Decididlo antes de necesitarlo.'),
 ('Qué quiere la persona mayor','Enseñadle qué ve el sistema y qué no. Si no está de acuerdo, acabará desenchufándolo.')],
 [S+'deluxe/villa-o-casa-inteligente-de-lujo',S+'alojamientos-y-domotica/hogar-inteligente-y-modo-vacaciones',B+'casa-inteligente-de-lujo']),
S+'automatizacion-y-datos/lectura-automatica-de-documentos-hacia-tu-programa':('Lectura automática de documentos','Cómo saber si te compensa',[
 ('Cuenta una semana','Apunta cuántos documentos tecleáis y cuántos minutos lleva cada uno. Esa cifra decide.'),
 ('Mira cuántos formatos hay','Cien albaranes de cinco proveedores son más fáciles de leer que veinte de veinte.'),
 ('Busca dónde duele un error','Si un número mal copiado acaba en un pedido equivocado, el ahorro no es solo de tiempo.')],
 [SG+'lectura-automatica-de-facturas-de-proveedores',S+'automatizacion-y-datos/',S+'automatizacion-y-datos/automatizacion-de-administracion-facturas-y-cobros']),
S+'erp-para-pymes/equipo-fichaje-y-turnos':('ERP con fichaje y turnos','¿Fichador suelto o dentro del ERP?',[
 ('Te basta un fichador','Si solo necesitas guardar las horas y entregarlas a la asesoría.'),
 ('Te conviene en el ERP','Si repartes a la gente entre obras, clientes o locales y quieres saber cuánto cuesta cada trabajo.'),
 ('Si dudas, empieza por el fichaje','Es la parte que obliga la ley. El coste por trabajo puede añadirse cuando el equipo ya tenga la costumbre.')],
 [S+'erp-para-pymes/',SG+'turnos-vacaciones-y-ausencias',S+'fichador/turnos-y-cuadrantes']),
SG+'facturacion-con-verifactu':('Programa de facturación con Verifactu','Qué preguntar a tu programa actual',[
 ('«¿Estará adaptado a tiempo?»','Pide la respuesta por escrito y con fecha. «Estamos en ello» no es una fecha.'),
 ('«¿Qué pasa con mis facturas anteriores?»','Asegúrate de que podrás consultarlas y descargarlas aunque cambies de programa.'),
 ('«¿Me costará más?»','Algunos cobran la adaptación aparte. Compáralo con el coste de cambiar antes de decidir.')],
 [S+'erp-para-pymes/facturacion-con-verifactu-y-factura-electronica-b2b',SG+'factura-electronica-b2b',SG+'presupuestos-que-pasan-a-pedido-y-factura']),
SG+'ficha-de-cliente-360':('Ficha de cliente 360°','Tres preguntas para saber si la necesitas',[
 ('¿Quién habló con este cliente la última vez?','Si hay que preguntar por la oficina, la información está en las cabezas y no en el programa.'),
 ('¿Nos debe algo?','Quien coge el teléfono debería saberlo antes de aceptar otro encargo.'),
 ('¿Qué le prometimos?','Si la respuesta está en el móvil de un comercial, se irá con él cuando se vaya.')],
 [SG,SG+'embudo-de-ventas-y-oportunidades',B+'crm-para-empresas-de-servicios']),
S+'webs/':('Diseño de páginas web con SEO','Qué web necesitas según cómo te llegan los clientes',[
 ('Te buscan en Google','Necesitas una página por cada servicio que ofreces, que responda a lo que la gente pregunta.'),
 ('Vienen recomendados','Te basta una web corta que confirme lo que les han contado: quién eres, qué haces y cómo llamarte.'),
 ('Les llevas tú con anuncios','Necesitas una página con una sola oferta y un solo botón, distinta de tu web general.')],
 [G+'como-crear-una-pagina-web',S+'webs/web-corporativa-con-seo',G+'fases-del-diseno-web',G+'cuanto-cuesta-una-pagina-web']),
S+'pequenas-empresas/':('Software y webs para pequeñas empresas','Qué puedes arreglar tú antes de llamarnos',[
 ('Apunta las llamadas perdidas','Una semana basta para saber si tu problema es que no te encuentran o que no llegas a contestar.'),
 ('Saca la lista de lo que te deben','Muchas veces el dinero que falta ya está facturado y nadie lo ha reclamado.'),
 ('Mide una tarea','Elige la que más pereza te da y cronométrala. Si ocupa más de dos horas a la semana, empieza por ella.')],
 [B+'software-todo-en-uno-para-pequenas-empresas',B+'como-empezar-a-usar-la-ia-en-tu-pequena-empresa',B+'pyme-ahorrar-horas']),
S+'whatsapp-ia/':('Agentes de IA para WhatsApp','Lo que tienes que tener claro antes de activarlo',[
 ('Qué preguntan de verdad','Lee tus últimas cincuenta conversaciones. Las cinco preguntas que se repiten son tu punto de partida.'),
 ('Cuándo tiene que avisarte','Decide qué palabras o situaciones pasan directamente a una persona.'),
 ('Quién revisa las respuestas','Durante las primeras semanas alguien debe leerlas y corregir lo que no suene a vosotros.')],
 [B+'agente-de-ia-para-whatsapp',S+'whatsapp-ia/asistente-de-ia-para-whatsapp',S+'whatsapp-ia/reactivacion-de-clientes-y-pacientes-inactivos']),
S+'presencia-digital/':('Presencia digital y crecimiento','Comprueba en cinco minutos cómo te ven',[
 ('Busca tu servicio, no tu nombre','Escribe lo que haces y tu ciudad en una ventana privada. Ese es el resultado que ve un cliente nuevo.'),
 ('Pregúntale a ChatGPT','Pídele que recomiende un negocio como el tuyo en tu zona y mira a quién nombra y por qué.'),
 ('Llama al teléfono de tu ficha','Comprueba que suena donde debe y que el horario es el real. Es el fallo más barato de arreglar.')],
 [S+'presencia-digital/seo-local-y-por-sectores',S+'presencia-digital/aparecer-en-chatgpt-y-gemini-geo',B+'como-aparecer-en-google-con-tu-pequena-empresa']),
S+'consultoria-y-ayudas/':('Consultoría de digitalización y ayudas','Cuándo no necesitas una consultoría',[
 ('Ya sabes qué falla','Si el problema es uno y está claro, pide directamente presupuesto para resolverlo.'),
 ('Buscas solo la subvención','Primero decide qué necesitas. Comprar algo porque está subvencionado suele acabar sin usarse.'),
 ('No hay quien lo aplique','Un informe sin una persona que lo ponga en marcha se queda en el cajón. Decide antes quién será.')],
 [S+'consultoria-y-ayudas/auditoria-de-ia-para-pymes',B+'kit-digital-ia',G+'ayudas-para-jovenes-emprendedores']),
S+'autonomos/automatizacion-del-dia-a-dia':('Automatizaciones para autónomos','Qué automatizar según tu forma de trabajar',[
 ('Trabajas en la calle','Empieza por los mensajes: que nadie se quede sin respuesta mientras conduces o estás con un cliente.'),
 ('Trabajas con cita','Empieza por los recordatorios. Una cita que no se pierde es dinero que ya tenías.'),
 ('Trabajas por proyectos','Empieza por los presupuestos y por avisar de los que nadie ha contestado.')],
 [S+'autonomos/',B+'tareas-que-puedes-automatizar',B+'crm-para-autonomos']),
S+'webs/tienda-online':('Tienda online','Haz esta cuenta antes de abrir la tienda',[
 ('Lo que te queda por pedido','Resta al precio el producto, el envío, la comisión del pago y el embalaje.'),
 ('Lo que cuesta traer un cliente','Si lo que te queda no paga el anuncio que lo trajo, necesitas que repita o que compre más cada vez.'),
 ('Las devoluciones','Decide quién las paga y dónde se revisan. En ropa y calzado pueden cambiar el resultado del mes.')],
 [G+'crear-pagina-web-para-vender',G+'como-iniciar-un-negocio-online',SG+'tpv']),
S+'webs/webs-para-startups':('Webs para startups','Qué tiene que entender quien llega en diez segundos',[
 ('Qué problema resuelves','En una frase y sin siglas. Si necesita una presentación para entenderse, todavía no está.'),
 ('Para quién es','Nombrar a tu cliente aleja a los curiosos y acerca a quien lo necesita.'),
 ('Qué puede hacer ahora','Probar, apuntarse o pedir una demostración. Uno solo, porque con tres botones no se pulsa ninguno.')],
 [G+'como-crear-una-startup',S+'startups-e-inversores/',S+'webs/landing-pages-para-campanas']),
S+'startups-e-inversores/cto-externalizado':('CTO externalizado','¿CTO externo, socio técnico o empleado?',[
 ('Externo','Si necesitas decidir bien ahora y todavía no hay trabajo técnico para una persona a jornada completa.'),
 ('Socio técnico','Si la tecnología es el producto y quieres a alguien que comparta el riesgo durante años.'),
 ('Empleado','Si ya tienes ingresos, un producto en marcha y trabajo diario que dirigir.')],
 [S+'startups-e-inversores/',S+'startups-e-inversores/due-diligence-tecnica',S+'startups-e-inversores/preparacion-de-due-diligence']),
'/precios':('Cuánto cuesta y de qué depende',None,None,
 [S+'autonomos/',G+'cuanto-cuesta-una-pagina-web',S+'erp-para-pymes/',S]),
}
TITULOS={'/precios':('Cuánto cuesta y de qué depende · Studio Emprende','De qué depende el precio de montar tu negocio, crear tu agencia o llevar tu app o tu software a producción, y cómo recibes la propuesta.'),
 B+'departamento-tecnologico-externo':('Departamento tecnológico externo: cuándo compensa',None)}
PRECIOS='''<section class="page-hero"><div class="w"><nav aria-label="Migas de pan" class="migas"><a href="/">Inicio</a> / Precios</nav><h1>Cuánto cuesta y de qué depende</h1><p class="lead">No hay dos proyectos iguales, así que no publicamos una tarifa. Aquí tienes qué hace subir o bajar el precio y cómo recibes el tuyo por escrito.</p></div></section>
<section class="sec"><div class="w"><div class="cab"><h2>De qué depende en cada caso</h2></div><table><thead><tr><th>Qué quieres hacer</th><th>Qué influye en el precio</th><th>Qué lo abarata</th></tr></thead><tbody>
<tr><td><a href="/monta-tu-negocio">Montar tu negocio</a></td><td>Si partes de una idea o ya está abierto, y cuántas partes necesitas: clientes, marca o gestión</td><td>Tener comprobado que hay clientes para tu idea</td></tr>
<tr><td><a href="/crea-tu-agencia">Crear tu agencia</a></td><td>Si aprendes a hacerlo tú o dejas la parte técnica en nuestras manos</td><td>Dedicar tiempo cada semana y hacer tú las soluciones</td></tr>
<tr><td><a href="/ya-tengo-mi-app">Llevar tu app a producción</a></td><td>El servidor, los pagos, las conexiones y si se publica en las tiendas</td><td>Tener acceso al código y a las cuentas desde el primer día</td></tr>
<tr><td><a href="/ya-tengo-mi-software">Llevar tu software a producción</a></td><td>Cuántas empresas lo usarán y si sus datos ya están separados</td><td>Empezar con un cliente real y ampliar después</td></tr></tbody></table></div></section>
<section class="sec"><div class="w"><div class="cab"><h2>Cómo recibes tu propuesta</h2></div><div class="rejilla"><div class="tarjeta"><h3>1. Hablamos</h3><p>Nos cuentas qué tienes y qué quieres conseguir. La llamada es gratuita.</p></div><div class="tarjeta"><h3>2. Lo estudiamos</h3><p>Miramos qué necesitas ahora y qué puede esperar, para no presupuestar de más.</p></div><div class="tarjeta"><h3>3. Lo recibes por escrito</h3><p>Con lo que incluye, lo que no, las fechas y el precio. No pagas nada antes de aceptarlo.</p></div></div></div></section>
<section class="sec"><div class="w"><div class="cab"><h2>Qué preguntar a cualquiera que te dé un precio</h2></div><div class="rejilla"><div class="tarjeta"><h3>¿Qué no está incluido?</h3><p>El dominio, los anuncios o las licencias de otros programas suelen pagarse aparte.</p></div><div class="tarjeta"><h3>¿Qué pago cada mes?</h3><p>Pide que te separen el pago inicial de las cuotas, y qué pasa si dejas de pagarlas.</p></div><div class="tarjeta"><h3>¿De quién es lo que se hace?</h3><p>La web, el código y los datos. Pide que quede escrito antes de empezar.</p></div></div></div></section>
<section class="sec"><div class="w"><div class="cab"><h2>Preguntas frecuentes</h2></div><div class="faq">
<details open><summary>¿Por qué no ponéis precios en la web?</summary><p>Porque un precio sin saber qué necesitas sería un precio equivocado: caro para quien ya tiene parte hecha y corto para quien parte de cero.</p></details>
<details><summary>¿Cuesta algo pedir la propuesta?</summary><p>No. La llamada y la propuesta son gratuitas y no te comprometen a nada.</p></details>
<details><summary>¿Puedo empezar por una parte?</summary><p>Sí. Puedes empezar por lo que más falta te haga y ampliar cuando lo veas funcionar.</p></details>
<details><summary>¿Los precios llevan IVA?</summary><p>En la propuesta verás el importe sin impuestos y el total con IVA.</p></details></div></div></section>'''
PAR='Depende del trabajo que haya que hacer. Primero hablamos contigo y después recibes por escrito qué incluye y cuánto cuesta. No pagas nada antes de aceptarlo.'
def antes(u,S,BS):
    """Sobre la página original, antes de vestirla."""
    if u not in T: return
    m=S.main
    if u=='/precios': m.clear(); m.append(BS(PRECIOS,'html.parser'))
    if u in TITULOS: S.title.string=TITULOS[u][0]
    for p in m.select('p,h2'):
        t=re.sub(r'\s+([,.])',r'\1',re.sub(r'\s+',' ',p.get_text(' ',strip=True)))
        if t.startswith('Impulso Inicial, 990'): p.string=PAR
        elif t.startswith('De 2 a 3 semanas el Impulso Inicial'): p.string='Depende del trabajo y de que tengamos tu información. Recibes la fecha por escrito antes de empezar.'
        elif t.startswith('Depende del tipo. Como referencia, el pack'): p.string='Depende del tipo de web y de que tengamos tus textos y fotos. Te damos la fecha por escrito antes de empezar.'
        elif t=='Qué incluyen los packs y cuánto cuestan': p.string='De qué depende el precio'
        elif t.startswith('Los packs para pequeñas empresas parten'): p.string='Depende de cuántas funciones y usuarios necesites. La cifra se fija por escrito antes de empezar.'
        elif t.startswith('Un pack incluye la puesta en marcha'): p.string='El trabajo incluye la puesta en marcha de las herramientas elegidas, la carga de tus datos de partida, la formación de tu equipo y el soporte posterior con una persona que conoce tu negocio. Puedes empezar con lo que más te urge y añadir más adelante, sin cambiar de programa ni de proveedor.'
        elif t.startswith('El detalle de cada pack'): p.decompose()
        elif 'si te encaja un conjunto cerrado, los packs' in t: 
            p.string='En esos casos es mejor una plantilla bien hecha que tú completas.'
        elif 'Si lo tuyo encaja en un pack' in t: p.string='Empezamos con un diagnóstico gratuito: revisamos tus procesos y te proponemos por dónde empezar.'
        elif 'Por eso los packs incluyen un soporte mensual' in t: p.string=t.replace('Por eso los packs incluyen un soporte mensual','Por eso conviene contar con un soporte mensual')
        elif 'Qué incluye cada pack lo tienes en' in t:
            for x in list(p.children):
                if 'Qué incluye cada pack' in str(x): x.replace_with(str(x).split('Qué incluye cada pack')[0]); 
            for a in p.select('a[href^="/precios"]'):
                n=a.next_sibling; n and n.extract(); a.decompose()
def despues(D):
    """Sobre la página ya vestida: bloque propio y enlaces de entrada."""
    for u,(nom,tit,it,_) in T.items():
        if not tit: continue
        f=D+u.strip('/')+'/index.html'; h=open(f).read()
        sec=f'<section class="bl lay"><div class="w bg"><h2 class="fijo">{tit}</h2><div class="cont"><div class="art"><div class="items">'+''.join(f'<div class="item"><h3>{a}</h3><p>{b}</p></div>' for a,b in it)+'</div></div></div></div></section>'
        fin=h.index('<section class="capt-f"'); i=None
        for m in re.finditer(r'<section class="bl lay[^"]*">(?:(?!</section>).)*?<h2 class="fijo">(?:Preguntas frecuentes|Lo que nos preguntan|Lo que suele preguntarse|Diagnóstico y ayudas)',h[:fin],re.S): i=m.start(); break
        if i is None:
            c=[m.end() for m in re.finditer('</section>',h[:fin])]; i=c[1]
            if 'indice-f' not in h:
                k=re.compile(r'<section class="bl lay[^"]*"><div class="w bg"><h2 class="fijo">').search(h,i,fin); i=k.start() if k else i
        open(f,'w').write(h[:i]+sec+h[i:])
    por={}
    for u,(nom,_,_,hs) in T.items():
        for x in hs: por.setdefault(x,[]).append((u,nom))
    n=0
    for host,ls in por.items():
        f=D+host.strip('/')+'/index.html'; h=open(f).read(); cont=h[h.index('<h1'):h.index('id="formulario"')]
        ls=[(u,t) for u,t in ls if not re.search('href="'+re.escape(u)+r'/?["#?]',cont)]
        if not ls: continue
        li=''.join(f'<li><a href="{u}"><b>{t}</b></a></li>' for u,t in ls); n+=len(ls)
        k=[m for m in re.finditer(r'<h2 class="fijo">(?:También te puede interesar|Para saber más)</h2><div class="cont"><ul class="gl enl">.*?(?=</ul>)',h,re.S)]
        if k: h=h[:k[-1].end()]+li+h[k[-1].end():]
        else:
            s=f'<section class="bl lay"><div class="w bg"><h2 class="fijo">También te puede interesar</h2><div class="cont"><ul class="gl enl">{li}</ul></div></div></section>'
            i=h.index('<section class="capt-f"'); h=h[:i]+s+h[i:]
        open(f,'w').write(h)
    print('TANDA 1:',len(T),'páginas,',n,'enlaces nuevos')
