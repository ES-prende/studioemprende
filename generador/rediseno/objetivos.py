"""Textos de inicio y «Monta tu negocio» adaptados a todos los objetivos: estudiar la idea o la empresa, formar y montar por el cliente."""
import re
PASOS=[('Estudiamos tu caso','Analizamos tu idea o tu empresa y te decimos qué necesitas y por dónde empezar.'),
('Eliges cómo hacerlo','Te enseñamos a hacerlo, lo montamos por ti o nos repartimos el trabajo.'),
('Lo ponemos en marcha','Empiezas con todo preparado y nos tienes a tu lado para resolver dudas y mejorar.')]
OPC='<option value="formacion">Formarme</option><option value="revision">Revisar mi empresa</option>'
INI=[
('Te ayudamos a crear tu empresa, conseguir clientes y ahorrar tiempo con software e inteligencia artificial.','Te ayudamos a crear tu empresa y a conseguir clientes. Te enseñamos a hacerlo o lo montamos por ti.',1),
('Te ayudamos desde la idea: haz que','Estudiamos tu idea y la montamos contigo o por ti. Haz que',1),
('<span>Formación</span>','<span>Estudiamos tu idea</span>',2),('<span>Acompañamiento</span>','<span>Te enseñamos a hacerlo</span>',2),('<span>Desarrollo técnico</span>','<span>Lo montamos por ti</span>',2),
('<details><summary>¿Es online o presencial?</summary><p>Las sesiones son online y en directo, con acompañamiento entre sesiones.</p></details>',
'<details><summary>¿Tengo que formarme o lo podéis hacer vosotros?</summary><p>Como prefieras. Te enseñamos a hacerlo, lo montamos nosotros o nos repartimos el trabajo. Lo decides después de que estudiemos tu caso.</p></details>\n<details><summary>¿Y si ya tengo una empresa?</summary><p>También te ayudamos. Revisamos cómo funciona, vemos qué le falta y te proponemos por dónde empezar.</p></details>\n<details><summary>¿La formación es online o presencial?</summary><p>Es online y en directo, con acompañamiento entre sesiones.</p></details>',1)]
BLOQUE='<section class="bl lay v3"><div class="w bg"><h2 class="fijo">Cómo te ayudamos</h2><div class="cont"><div class="items" style="--n:3">'+''.join(f'<div class="item"><h3>{a}</h3><p>{b}</p></div>' for a,b in [
('Estudiamos tu idea','Vemos si tiene clientes, qué necesita para funcionar y qué puede esperar.'),
('Te enseñamos a montarla','Avanzas en tu propio negocio en cada sesión y aprendes a llevarlo tú.'),
('La montamos por ti','Nos ocupamos de la marca, la web y la gestión, y recibes tu negocio llave en mano, listo para empezar.')])+'</div></div></div></section>'
MON=[
('Te ayudamos desde la idea: haz que','Tu negocio llave en mano. Estudiamos tu idea y la montamos contigo o por ti. Haz que',1),
('Autónomos que quieren tener su negocio controlado','Autónomos y empresas que quieren tener su negocio controlado',1),
('<li>Aprendes en sesiones prácticas</li>','<li>Eliges qué quieres aprender y qué nos dejas a nosotros</li>',1),
('<li>Te guiamos desde la idea</li>','<li>Estudiamos tu idea y te decimos qué necesita</li>',1),
('Empezamos por lo que más falta te haga: conseguir clientes o poner orden en tu negocio.','Revisamos cómo funciona, vemos qué le falta y empezamos por lo más urgente: conseguir clientes o poner orden.',1)]
def aplicar(D):
    for n,L in (('inicio',INI),('monta-tu-negocio',MON)):
        h=open(f'{D}{n}.html').read()
        for a,b,c in L: assert h.count(a)==c,(n,h.count(a),a); h=h.replace(a,b)
        if n=='inicio':
            h,k=re.subn(r'(<ol class="pasos">).*?(</ol>)',lambda m:m[1]+''.join(f'\n<li><b>{a}</b><p>{b}</p></li>' for a,b in PASOS)+'\n'+m[2],h,flags=re.S); assert k==1
        else:
            m=re.search(r'<section class="bl lay[^"]*"><div class="w bg"><h2 class="fijo">Te acompañamos desde la idea',h); assert m; h=h[:m.start()]+BLOQUE+h[m.start():]
        open(f'{D}{n}.html','w').write(h)
    import glob
    k=0
    for f in glob.glob(D+'*.html'):
        h=open(f).read(); b='<option value="partner">'
        if b in h and 'value="formacion"' not in h: h=h.replace(b,OPC+b); open(f,'w').write(h); k+=1
    print('OBJETIVOS: opciones añadidas en',k,'páginas')
