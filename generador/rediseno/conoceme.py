"""Conóceme: la historia de Sandra Delgado. Cuerpo completo de /conoceme y su enlace en el menú."""
import re
F='/assets/img/conoceme/'
LINKEDIN='https://www.linkedin.com/in/sandra-inteligencia-sevilla'

CUERPO=f'''<section class="cm-h"><div class="w cm-hg">
<figure class="cm-foto"><img src="{F}sandra-delgado.webp" srcset="{F}sandra-delgado-r.webp 480w, {F}sandra-delgado.webp 900w" sizes="(max-width:900px) 86vw, 440px" alt="Sandra Delgado, fundadora de Studio Emprende, en un encuentro de tecnología y emprendimiento en Sevilla" width="900" height="1200" fetchpriority="high" decoding="async"></figure>
<div class="cm-txt">
<p class="cm-nom">Soy Sandra Delgado</p>
<h1>Emprender no es <span>un camino de rosas</span></h1>
<p class="cm-lead">Lo sé porque lo he recorrido. Hoy ayudo a quien empieza a ahorrarse los meses que yo perdí buscando cómo hacerlo.</p>
<ul class="cm-roles"><li><b>CEO</b> de Inteligencia Sevilla</li><li><b>Product Manager</b> en ForgeNEX</li></ul>
<p class="cm-acc"><a class="btn btn-p" href="#formulario">Cuéntame tu idea</a><a href="{LINKEDIN}" target="_blank" rel="noopener">Sígueme en LinkedIn</a></p>
</div></div></section>

<section class="cm-s"><div class="w cm-col">
<h2>Mi historia</h2>
<p class="cm-ini">Cuando empecé tenía una idea y muchas ganas. Me faltaba casi todo lo demás: saber qué herramienta usar, cuánto cobrar, cómo conseguir el primer cliente y a quién preguntar cuando algo se rompía.</p>
<p>Hice lo que hace casi todo el mundo. Compré cursos que prometían resultados rápidos y probé una herramienta detrás de otra, cada una con su cuota mensual. Pagué meses de desarrollo sin saber si lo que me entregaban era seguro o si aguantaría el día que entraran clientes de verdad.</p>
<p>Hubo muchas noches de darle vueltas a la cabeza. ¿Este precio es demasiado alto? ¿Me estoy quedando corta? ¿Elijo este programa o el otro? Cada decisión parecía pequeña y entre todas me tenían parada.</p>
<p>Tardé meses en tener la base de mi negocio funcionando. Por el camino aprendí que el problema casi nunca es la idea. Lo que agota es tomar sola tantas decisiones sin saber cuál es la buena.</p>
</div></section>

<section class="cm-s cm-suena"><div class="w">
<h2>¿Te suena alguna?</h2>
<ol class="cm-lista">
<li><b>01</b><p>Tienes diez pestañas abiertas comparando programas y sigues sin saber cuál elegir.</p></li>
<li><b>02</b><p>Pones un precio y a los dos días piensas que te has quedado corta, o que te has pasado.</p></li>
<li><b>03</b><p>Compraste un curso que lo iba a resolver todo y sigues en el mismo punto.</p></li>
<li><b>04</b><p>Has pagado una web o una app y no sabes si está bien hecha ni si es segura.</p></li>
</ol>
<p class="cm-pie">A mí me pasaron todas. Por eso sé lo que se siente.</p>
</div></section>

<section class="cm-frase"><div class="w"><p>Lo que a mí me costó meses, a ti te puede costar días.</p></div></section>

<section class="cm-s"><div class="w cm-dos">
<div><h2>Lo que he aprendido</h2>
<p>No existen los cursos milagrosos. Para empezar no necesitas mil herramientas ni meses de desarrollo sin ninguna garantía de seguridad.</p>
<p>Necesitas a alguien que ya haya pasado por ahí, que te diga qué hace falta de verdad y que te ayude a montarlo bien desde el principio.</p></div>
<div><h2>Lo que hago ahora</h2>
<p>Dirijo Inteligencia Sevilla y soy product manager de ForgeNEX, donde creamos programas de gestión y ERP personalizados a medida: clientes, ventas, agenda, facturación, automatizaciones y asistentes de IA, adaptados a la operativa de cada empresa. Dos negocios del mismo sector, incluso del mismo nicho, nunca trabajan igual, y su programa tampoco debería serlo.</p>
<p>Todo lo que a mí me costó meses lo he convertido en un método y en herramientas que funcionan juntas. Con Studio Emprende tienes en días la base de tu negocio: tu marca, tu web, tu programa de gestión adaptado a cómo trabajas y un precio calculado con números. Te enseño a hacerlo o lo montamos por ti, y sales a buscar tus primeros clientes con todo preparado.</p>
<p class="cm-acc"><a class="btn btn-p" href="/monta-tu-negocio">Ver cómo monto tu negocio</a></p></div>
</div></section>
'''

CSS='''<style>
.cm-h{padding:72px 0 88px}
.cm-hg{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:72px;align-items:center}
.cm-foto{margin:0;position:relative}
.cm-foto::before{content:"";position:absolute;inset:28px -28px -28px 28px;border:2px solid var(--burdeos);border-radius:22px}
.cm-foto img{position:relative;display:block;width:100%;height:auto;border-radius:22px;box-shadow:0 26px 60px rgba(94,26,42,.22)}
.cm-nom{margin:0 0 14px;font-size:20px;font-weight:500;color:var(--burdeos)}
.cm-h h1{margin:0 0 24px;color:var(--tinta);font-size:clamp(40px,5vw,70px);line-height:1.02;font-weight:700;text-transform:uppercase;overflow-wrap:break-word;min-width:0}.cm-h h1 span{color:var(--burdeos)}
.cm-lead{font-size:21px;line-height:1.55;color:var(--gris);margin:0 0 28px;max-width:34em}
.cm-roles{list-style:none;padding:0;margin:0 0 32px;display:flex;flex-wrap:wrap;gap:12px}
.cm-roles li{border:1.5px solid var(--burdeos);border-radius:999px;padding:10px 20px;font-size:17px;color:var(--tinta)}
.cm-roles b{color:var(--burdeos);font-weight:600}
.cm-acc{display:flex;flex-wrap:wrap;gap:16px 26px;align-items:center;margin:0}
.cm-acc a:not(.btn){color:var(--burdeos);font-weight:500;padding:8px 0}
.cm-s{padding:88px 0;border-top:1px solid #E6D3D7}
.cm-col{max-width:760px}
.cm-s h2{margin:0 0 32px;font-size:clamp(30px,3.4vw,46px);line-height:1.05;font-weight:700;text-transform:uppercase;color:var(--burdeos)}
.cm-s p{font-size:19px;line-height:1.7;margin:0 0 20px}
.cm-ini{font-size:23px!important;line-height:1.55!important;color:var(--burdeos)}
.cm-lista{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 56px}
.cm-lista li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:start}
.cm-lista b{font-size:54px;line-height:1;font-weight:700;color:var(--burdeos-claro)}
.cm-lista p{margin:6px 0 0;font-size:20px;line-height:1.5}
.cm-pie{margin:48px 0 0!important;font-size:21px!important;font-weight:500;color:var(--burdeos)}
.cm-frase{background:var(--burdeos);color:#FFFFFF;padding:88px 0;text-align:center}
.cm-frase p{margin:0 auto;max-width:18em;font-size:clamp(30px,4.4vw,52px);line-height:1.15;font-weight:600}
.cm-dos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:72px}
.cm-dos .cm-acc{margin-top:28px}
.cm-h a:focus-visible,.cm-s a:focus-visible{outline:3px solid var(--burdeos-claro);outline-offset:3px}
@media (max-width:900px){
.cm-h{padding:40px 0 64px}.cm-hg{grid-template-columns:minmax(0,1fr);gap:48px}
.cm-foto{max-width:400px;width:86%;margin:0 auto}.cm-foto::before{inset:18px -18px -18px 18px}
.cm-lead{font-size:19px}.cm-s{padding:64px 0}.cm-lista{grid-template-columns:minmax(0,1fr);gap:28px}.cm-lista b{font-size:42px}
.cm-dos{grid-template-columns:minmax(0,1fr);gap:48px}.cm-frase{padding:64px 0}}
@media (max-width:600px){.cm-acc .btn{width:100%;text-align:center}}
</style>'''

PORTAFOLIO=r'<li><a[^>]*href="/casos/"[^>]*>Portafolio</a></li>'
def aplicar(u,n):
    """Añade «Conóceme» al menú de todas las páginas y monta el cuerpo de /conoceme."""
    i=n.index('<nav class="mnav"'); j=n.index('</nav>',i); nav=n[i:j]
    act=' aria-current="page"' if u=='/conoceme' else ''
    nav,k=re.subn(PORTAFOLIO,lambda m:m[0]+f'<li><a href="/conoceme"{act}>Conóceme</a></li>',nav); assert k==2,(u,k)
    n=n[:i]+nav+n[j:]; est=''
    if u=='/conoceme':
        a=n.index('<main id="contenido">')+len('<main id="contenido">'); b=n.find('<section class="capt-f"',a)
        assert b>0,u; n=n[:a]+CUERPO+n[b:]; est=CSS
    return n,est
