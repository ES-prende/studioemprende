# Páginas para quien busca vender o crear con IA (preguntas que la gente hace a ChatGPT, Gemini y Google). Mismo formato que GUIAS.
# REGLA del dueño (20/12/2026): no enseñar cómo se hace ni dar precios. Explicar el problema, el riesgo y por qué conviene contárnoslo, para que contraten.
def _x(u, t): return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (u, t)
def _tabla(cab, filas):
    return '<div class="tabla"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % ("".join("<th>%s</th>" % c for c in cab), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in f) for f in filas))
PUBLICADAS = "2026-12-20"

GUIAS3 = [
("como-vender-agentes-de-ia", "ia",
 "Vender agentes de IA a empresas: qué te falta para empezar",
 "Quieres vender agentes de IA a empresas y no consigues clientes. Qué buscan de verdad los negocios, qué frena a quien empieza y cómo te acompañamos.",
 "Vender agentes de IA a empresas sin empezar solo",
 "Para vender agentes de IA hace falta algo más que saber crearlos: una oferta clara, un tipo de empresa al que dirigirte, una demostración que se entienda y alguien que responda cuando algo falle. En Studio Emprende te acompañamos para montar tu agencia y, si lo prefieres, hacemos nosotros la parte técnica.",
 [("Lo que una empresa quiere comprar",
   "<p>El dueño de un taller no busca un agente de IA. Busca dejar de perder clientes mientras está debajo de un coche. Quien sabe explicarlo así tiene mucho ganado.</p>" +
   _tabla(["Lo que se suele ofrecer", "Lo que el cliente quiere"], [
     ["Un agente de voz con IA", "Que nadie se quede sin respuesta cuando llama"],
     ["Un chatbot conectado a la agenda", "Que sus clientes reserven aunque esté cerrado"],
     ["Una automatización de facturas", "Dejar de copiar facturas a mano"],
     ["Un flujo de seguimiento", "Que ningún presupuesto se quede sin respuesta"]])),
  ("Por qué cuesta tanto vender el primero",
   "<ul><li><b>Sabes usar las herramientas, pero no qué ofrecer.</b> Cada semana sale una nueva y nunca te sientes preparado.</li><li><b>Hablas de tecnología.</b> El dueño asiente, dice que se lo piensa y no vuelve a llamar.</li><li><b>Te bloqueas con la propuesta.</b> No sabes qué incluir ni hasta dónde comprometerte.</li><li><b>Te da miedo que falle.</b> Quien da la cara eres tú, y no tienes a quién preguntar.</li><li><b>Te preocupan los papeles.</b> Datos personales, contratos y responsabilidades.</li></ul>"),
  ("Lo que te juegas si improvisas",
   "<p>Un agente que responde mal lo sufre el cliente de tu cliente. Y hay obligaciones que conviene tener resueltas antes de vender: los " + _x("https://www.aepd.es/preguntas-frecuentes/2-tus-obligaciones-como-responsable-del-tratamiento/8-responsable-y-encargado-del-tratamiento", "datos personales necesitan un contrato") + " y quien habla con una IA " + _x("https://artificialintelligenceact.eu/article/50/", "debe saberlo, salvo que sea evidente") + ".</p><p>Con alguien al lado, llegas a la reunión sabiendo qué puedes prometer y qué no.</p>"),
  ("Cómo te acompañamos",
   "<ul><li><b>Sales con una oferta clara.</b> Sabes qué vendes, a quién y qué decir.</li><li><b>Tienes algo que enseñar.</b> Tu marca, tu web y un caso real para mostrar a tus clientes.</li><li><b>No dependes de saber programar.</b> Te damos la plataforma y te enseñamos a crear las soluciones.</li><li><b>Puedes aceptar proyectos grandes.</b> Si uno se te queda grande, lo desarrollamos nosotros y tu cliente trata siempre contigo.</li></ul>"
   '<p>Todo está en <a href="../crea-tu-agencia.html">Crea tu agencia</a>, un programa de 8 semanas. No garantizamos clientes: te enseñamos a conseguirlos.</p>'),
  ("¿Tienes clientes, pero no quién lo desarrolle?",
   '<p>Entonces no necesitas formarte. Tú consigues el cliente y nosotros hacemos la parte técnica. Puedes presentarnos al cliente y ganar una comisión, o venderlo con tu marca y decidir tu margen. Lo explicamos en el <a href="../partners.html">programa de partners</a>.</p>')],
 [("¿Se pueden vender agentes de IA sin saber programar?", "Sí. En Crea tu agencia te damos la plataforma para crearlos sin programar, y si lo prefieres nos dejas a nosotros la parte técnica."),
  ("¿Qué agentes de IA piden más las empresas pequeñas?", "Los que resuelven algo que el dueño ya nota cada día, como llamadas sin contestar, mensajes de WhatsApp sin responder o citas que se pierden."),
  ("¿Cómo consigo mi primer cliente de IA?", "Con una oferta concreta, un tipo de empresa al que dirigirte y una demostración que se entienda. Es lo que preparamos contigo en el programa, hasta que sales con tus primeras propuestas."),
  ("¿Qué pasa si el agente falla cuando ya lo he vendido?", "Si trabajas con nosotros no estás solo: nos lo cuentas y lo vemos contigo. Si el proyecto lo hemos desarrollado nosotros, nos ocupamos de la parte técnica."),
  ("¿Me garantizáis clientes?", "No, y conviene desconfiar de quien lo haga. Te enseñamos a conseguirlos y sales con un plan para hacerlo.")],
 ["agentes-de-ia", "formacion-ia", "whatsapp-ia"], ["que-puede-hacer-un-agente-de-ia", "agente-de-ia-para-whatsapp"], ["publicar-app-hecha-con-lovable", "crear-una-app-con-ia-sin-programar", "como-emprender-un-negocio"]),

("publicar-app-hecha-con-lovable", "ia",
 "App hecha con Lovable: publícala de forma segura",
 "¿Tienes una app hecha con Lovable u otra IA? Por qué conviene revisarla antes de abrirla a tus clientes y cómo la publicamos de forma segura.",
 "¿Tienes una app hecha con Lovable? Cuéntanosla antes de publicarla",
 "Una app hecha con Lovable puede funcionar bien contigo y fallar cuando entran clientes de verdad. Antes de publicarla hay que revisar quién ve cada dato, los pagos, las copias y la capacidad. Cuéntanos tu proyecto: lo revisamos, te decimos qué le falta y lo ponemos en marcha de forma segura, con la app siempre a tu nombre.",
 [("Que funcione en tu pantalla no significa que esté lista",
   "<p>Has tenido una idea, la has construido con IA y funciona. Eso ya es mucho. El problema llega después, cuando entran personas que no conoces, con sus datos y su dinero.</p><p>La propia Lovable avisa de que sus comprobaciones " + _x("https://docs.lovable.dev/features/security-view", "no pueden garantizar que la app sea segura") + " y recomienda que la revise un profesional si maneja datos sensibles.</p>"),
  ("Lo que puede pasar si la publicas sin revisar",
   _tabla(["Lo que no se ve", "Lo que te puede costar"], [
     ["Un cliente puede abrir los datos de otro", "Perder su confianza y tener un problema de protección de datos"],
     ["Un pago se queda a medias", "Ventas perdidas y reclamaciones"],
     ["No hay copias de seguridad", "Quedarte sin la información de tus clientes"],
     ["La app va lenta cuando entra gente", "Que se marchen justo el día del lanzamiento"],
     ["Arreglas una cosa y se estropea otra", "Semanas de cambios sin avanzar"],
     ["La tienda rechaza la app", "Retrasar un lanzamiento que ya habías anunciado"]])),
  ("¿Te suena alguna de estas frases?",
   "<ul><li>«La tengo casi terminada desde hace meses.»</li><li>«No sé si los datos de mis clientes están protegidos.»</li><li>«Cada vez que pido un cambio, se rompe algo.»</li><li>«Quiero cobrar con ella y me da miedo que falle.»</li><li>«Quiero verla en Google Play y en App Store.»</li></ul>"
   "<p>Si has dicho que sí a alguna, es el momento de contárnoslo. Cuanto antes la veamos, menos habrá que rehacer.</p>"),
  ("Qué ganas si la publicamos nosotros",
   "<ul><li><b>Tranquilidad.</b> Cada usuario ve solo lo que le corresponde y hay copias automáticas cada día.</li><li><b>Una app que puedes vender.</b> Con tu dominio y con los pagos, el correo y WhatsApp funcionando.</li><li><b>Tu app en las tiendas.</b> Si es para móvil, preparamos la publicación en Google Play y App Store.</li><li><b>Tiempo para tu negocio.</b> Tú te dedicas a tus clientes y nosotros al mantenimiento.</li><li><b>Todo a tu nombre.</b> La app y las cuentas son tuyas.</li></ul>"),
  ("No tienes que empezar de cero",
   "<p>Lo que has hecho sirve. Nos enseña exactamente qué quieres y, siempre que se puede, lo aprovechamos. Da igual si la has creado con Lovable o con otra herramienta de IA.</p>"),
  ("Qué pasa cuando nos lo cuentas",
   "<p>Te llamamos, nos enseñas la app y la revisamos. Después recibes por escrito qué le falta, qué conviene resolver primero y la propuesta para hacerlo. No pagas nada antes de aceptarla.</p>"
   '<p>Puedes ver el servicio completo en <a href="../ya-tengo-mi-app.html">Llevamos tu app a producción</a>.</p>')],
 [("¿Podéis publicar una app que he hecho yo con Lovable?", "Sí. La revisamos, resolvemos lo que le falte y la ponemos en marcha con tu dominio. Si es una app para móvil, también preparamos su publicación en Google Play y App Store."),
  ("¿Es segura una app hecha con Lovable?", "Depende de cómo haya quedado configurada. Lo más delicado es quién puede ver y cambiar cada dato. Por eso conviene que la revise un equipo técnico antes de abrirla a clientes."),
  ("¿Tendré que empezar de cero?", "En muchos casos no. Primero vemos qué se puede aprovechar y te lo decimos con claridad antes de que decidas nada."),
  ("¿La app seguirá siendo mía?", "Sí. La app, el dominio y las cuentas de las tiendas quedan a tu nombre."),
  ("¿Y si la he hecho con otra herramienta de IA?", "También podemos ayudarte. Cuéntanos con qué la has creado y en qué punto está, y te decimos qué necesita.")],
 ["apps-moviles", "migraciones-e-integraciones"], ["app-movil-para-mi-negocio", "mvp-startup"], ["crear-una-app-con-ia-sin-programar", "que-es-saas-software-como-servicio", "crear-pagina-web-con-ia"]),

("crear-una-app-con-ia-sin-programar", "ia",
 "Crear una app con IA sin saber programar: hasta dónde llegas",
 "¿Se puede crear una app con IA sin saber programar? Qué puedes esperar, dónde se atasca casi todo el mundo y cómo te ayudamos a terminarla y venderla.",
 "¿Se puede crear una app con IA sin saber programar?",
 "Sí, con IA puedes tener una primera versión de tu app sin saber programar, y sirve para enseñar tu idea. Otra cosa es que esté lista para cobrar y guardar datos de clientes: ahí hacen falta seguridad, pagos, copias y mantenimiento. En Studio Emprende te ayudamos desde la idea o desde donde te hayas quedado.",
 [("Lo que la IA te da y lo que no",
   _tabla(["Con la IA consigues", "Para tener clientes te falta"], [
     ["Ver tu idea en una pantalla", "Saber si alguien pagaría por ella"],
     ["Una primera versión que enseñar", "Que funcione igual con cien personas que con una"],
     ["Pantallas y botones", "Pagos, correos y conexiones que no fallen"],
     ["Avanzar rápido al principio", "Que un cambio no estropee lo anterior"],
     ["Guardar datos", "Que cada persona vea solo los suyos"]])),
  ("Dónde se atasca casi todo el mundo",
   "<p>El principio engaña, porque en una tarde tienes algo que parece una app. Luego llega la parte lenta:</p><ul><li>Pides un arreglo y aparece otro fallo.</li><li>No sabes si lo que ha hecho la IA es seguro.</li><li>Quieres cobrar y no te atreves a poner los pagos en marcha.</li><li>Pasan los meses y la idea sigue en tu ordenador.</li></ul>"
   "<p>No es culpa tuya. Terminar una app pide decisiones técnicas que la IA no toma por ti.</p>"),
  ("El error más caro: terminarla sin saber si la quieren",
   "<p>Muchas personas dedican meses a una app que nadie había pedido. Antes de hablar de tecnología, te ayudamos a ver a quién le resuelve un problema, qué necesita la primera versión y qué puede esperar. Así inviertes solo en lo que tiene sentido.</p>"),
  ("Cómo te ayudamos según donde estés",
   '<ul><li><b>Tienes una idea.</b> Te acompañamos para convertirla en un negocio: <a href="../monta-tu-negocio.html">Monta tu negocio</a>.</li><li><b>Ya tienes una app hecha con IA.</b> La revisamos y la publicamos de forma segura: <a href="publicar-app-hecha-con-lovable.html">apps hechas con Lovable</a>.</li><li><b>Quieres crear soluciones para otras empresas.</b> Te damos la plataforma y te enseñamos, aunque no sepas programar: <a href="../crea-tu-agencia.html">Crea tu agencia</a>.</li></ul>'),
  ("Cuéntanos tu idea, esté como esté",
   "<p>No hace falta que traigas nada terminado ni que sepas explicarlo con palabras técnicas. Cuéntanos qué quieres conseguir. Te llamamos, te decimos por dónde empezar y, si encaja, recibes la propuesta por escrito. No pagas nada antes de aceptarla.</p>")],
 [("¿Puedo crear una app con ChatGPT o Lovable y venderla?", "Puedes crear una primera versión. Antes de venderla conviene revisar la seguridad, los pagos, la protección de datos y las condiciones de la herramienta. Nosotros nos encargamos de esa revisión."),
  ("Tengo una idea para una app, ¿por dónde empiezo?", "Por comprobar que resuelve un problema real a alguien. Cuéntanosla y te ayudamos a decidir si merece la pena, qué debe tener la primera versión y qué puede esperar."),
  ("¿Cuánto se tarda en tener una app lista para clientes?", "Depende de lo que tenga que hacer y de lo que ya esté hecho. Cuando la revisamos, te damos un plan por escrito con lo que va primero."),
  ("He empezado una app con IA y no sé terminarla, ¿me podéis ayudar?", "Sí. Vemos qué se puede aprovechar, qué le falta y cómo ponerla en marcha para que la usen tus clientes."),
  ("¿Necesito saber programar para trabajar con vosotros?", "No. Tú nos explicas qué necesita tu negocio y nosotros nos ocupamos de la parte técnica.")],
 ["apps-moviles", "formacion-ia"], ["mvp-startup", "app-movil-para-mi-negocio"], ["publicar-app-hecha-con-lovable", "ideas-de-negocio-en-espana", "como-vender-agentes-de-ia"]),
]
