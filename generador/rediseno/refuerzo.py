import re
S='/servicios/';SG=S+'software-de-gestion/';G='/guias/';B='/blog/'
R=[
(B+'cuanto-cuesta-un-crm-para-autonomos','Cuánto cuesta un CRM para autónomos',[B+'crm-para-autonomos',G+'erp-vs-crm',B+'crm-para-empresas-de-servicios',S+'autonomos/',SG+'embudo-de-ventas-y-oportunidades']),
('/sectores','Soluciones por sectores',[G+'software-a-medida-por-sectores',S+'presencia-digital/seo-local-y-por-sectores',S+'formacion-ia/ia-para-autonomos-por-profesion',G+'tipos-de-software']),
(S+'agentes-de-ia/asistente-interno-de-procedimientos','Asistente interno de procedimientos',[S+'formacion-ia/formacion-de-empleados-en-un-programa-nuevo',S+'software-especializado/plataforma-de-formacion-interna-lms',S+'pix/asistente-empresarial',S+'departamento-tecnologico/documentacion-de-sistemas']),
(S+'agentes-de-ia/cobros-e-impagos','Agente de cobros e impagos',[B+'como-reducir-impagos',SG+'remesas-y-domiciliaciones',S+'automatizacion-y-datos/automatizacion-de-administracion-facturas-y-cobros',S+'erp-para-pymes/contabilidad-o-conexion-con-tu-asesoria']),
(S+'agentes-de-ia/venta-adicional-en-pedidos-y-reservas','Venta adicional en pedidos y reservas',[B+'agente-de-ia-para-whatsapp',G+'software-tpv-para-hosteleria',S+'apps-moviles/app-para-clientes-reservas-pedidos-fidelizacion-y-avisos',SG+'tpv']),
(S+'ciberseguridad-y-sistemas/renovacion-de-equipos-y-fin-de-windows-10','Renovación de equipos y fin de Windows 10',[B+'copias-de-seguridad-que-funcionan',S+'departamento-tecnologico/',S+'departamento-tecnologico/documentacion-de-sistemas',G+'diferencia-entre-hardware-y-software']),
(S+'departamento-tecnologico/documentacion-de-sistemas','Documentación de sistemas',[S+'ciberseguridad-y-sistemas/renovacion-de-equipos-y-fin-de-windows-10',S+'startups-e-inversores/due-diligence-tecnica',B+'copias-de-seguridad-que-funcionan',S+'migraciones-e-integraciones/']),
(S+'formacion-ia/ia-para-duenos-de-negocios-de-toda-la-vida','IA para dueños de negocios de toda la vida',[B+'como-empezar-a-usar-la-ia-en-tu-pequena-empresa',B+'formacion-en-ia-desde-cero',B+'relevo-generacional-preparar-mi-negocio',S+'formacion-ia/ia-para-autonomos-por-profesion']),
(S+'presencia-digital/captacion-automatizada-de-clientes-b2b','Captación automatizada de clientes B2B',[SG+'captacion-de-leads-desde-web-whatsapp-y-anuncios',SG+'embudo-de-ventas-y-oportunidades',S+'webs/landing-pages-para-campanas',S+'presencia-digital/seo-local-y-por-sectores']),
(SG+'canal-de-denuncias-ley-2-2023','Canal de denuncias (Ley 2/2023)',[B+'formacion-obligatoria-en-empresas',B+'formacion-ia-obligatoria-ai-act',S+'grandes-empresas/',SG+'fichador-y-registro-de-jornada']),
(S+'software-especializado/contratos-y-firma-automatizados','Contratos y firma automatizados',[SG+'contratos-con-firma-online',S+'agentes-de-ia/revision-de-contratos-para-despachos',S+'agentes-de-ia/presupuestos-automaticos',G+'software-a-medida-para-inmobiliarias']),
('/vender-programas-de-gestion-con-ia','Vender programas de gestión con IA',['/montar-agencia-de-ia',G+'ideas-de-negocio-en-espana',G+'que-es-saas-software-como-servicio',G+'herramientas-para-emprendedores']),
]
def h1(D,u):
    return re.sub(r'\s+',' ',re.sub('<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',open(D+u.strip('/')+'/index.html').read(),re.S).group(1))).strip()
def aplicar(D):
    por={}
    for u,t,hs in R:
        for h in hs: por.setdefault(h,[]).append((u,t))
    n=0
    for host,ls in por.items():
        f=D+host.strip('/')+'/index.html'; h=open(f).read()
        cont=h[h.index('<h1'):h.index('id="formulario"')]
        ls=[(u,t) for u,t in ls if not re.search('href="'+re.escape(u)+'/?["#?]',cont)]
        if not ls: print('ya enlaza',host); continue
        li=''.join(f'<li><a href="{u}"><b>{t}</b></a></li>' for u,t in ls)
        tit="Para saber más" if "También te puede interesar" in h else "También te puede interesar"
        sec=f'<section class="bl lay"><div class="w bg"><h2 class="fijo">{tit}</h2><div class="cont"><ul class="gl enl">{li}</ul></div></div></section>'
        i=h.rindex('<section',0,h.index('id="formulario"')); j=h.rfind('<section',0,i)
        if j>0 and h[j:].startswith('<section class="llamada"'): i=j
        open(f,'w').write(h[:i]+sec+h[i:]); n+=len(ls)
    print('REFUERZO',n)
