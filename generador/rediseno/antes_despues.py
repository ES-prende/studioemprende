# Versiones de la sección «Antes y después». filas = [(etiqueta, antes, después)]. Se usa en las páginas de app y de software.
import pathlib, re

APP = [("Dónde está", "En tu ordenador o en una herramienta de prueba", "En un servidor propio, con tu dominio"),
       ("Móvil", "Sin publicar en las tiendas", "Disponible en Google Play y App Store"),
       ("Conexiones", "Pagos y correo sin terminar de conectar", "Pagos, correo y WhatsApp funcionando"),
       ("Datos", "Sin copias de seguridad", "Copias automáticas cada día"),
       ("Usuarios", "Sin permisos diferenciados", "Permisos según cada usuario"),
       ("Capacidad", "Lenta con pocos usuarios", "Preparada para muchos usuarios")]

GR = "radial-gradient(ellipse 70% 90% at 8% 10%,var(--cb) 0%,transparent 60%),linear-gradient(135deg,var(--cbo) 0%,var(--cn) 60%,var(--cbo) 100%)"


def interruptor(filas):
    li = "".join(f'<li style="--i:{i}"><span class="ad-e">{e}</span><span class="ad-v"><span class="ad-a">{a}</span><span class="ad-d">{d}</span></span></li>' for i, (e, a, d) in enumerate(filas))
    return f'''<section class="ad1" data-ad1><div class="w"><div class="ad1-c"><h2>Antes y después</h2>
<div class="ad1-s" role="group" aria-label="Comparar"><button type="button" data-v="antes" aria-pressed="true">Ahora</button><button type="button" data-v="despues" aria-pressed="false">Después</button></div></div>
<ul>{li}</ul></div></section>'''


def mitades(filas):
    a = "".join(f"<li><span>{e}</span>{x}</li>" for e, x, _ in filas)
    d = "".join(f"<li><span>{e}</span>{x}</li>" for e, _, x in filas)
    return f'<section class="ad2"><div class="ad2-a"><div><h2>Antes</h2><ul>{a}</ul></div></div><div class="ad2-d"><div><h2>Después</h2><ul>{d}</ul></div></div></section>'


def linea(filas):
    li = "".join(f'<li><p class="ad-a"><span class="ad3-m">{e}</span>{a}</p><span class="ad3-p" aria-hidden="true"></span><div class="ad-d"><span>{e}</span>{d}</div></li>' for e, a, d in filas)
    return f'<section class="ad3" data-ad3><div class="w"><h2>Antes y después</h2><div class="ad3-c"><span>Ahora</span><span>Después</span></div><ol>{li}</ol></div></section>'


def puntos(filas):
    t = "".join(f'<button type="button" role="tab" id="adt{i}" aria-controls="adp{i}" aria-selected="{"true" if i == 0 else "false"}">{e}</button>' for i, (e, _, _) in enumerate(filas))
    p = "".join(f'<div class="ad4-p" role="tabpanel" id="adp{i}" aria-labelledby="adt{i}"><p class="ad-a"><span>Ahora</span>{a}</p><p class="ad-d"><span>Después</span>{d}</p></div>' for i, (_, a, d) in enumerate(filas))
    return f'<section class="ad4" data-ad4><div class="w ad4-g"><div><h2>Antes y después</h2><div class="ad4-t" role="tablist" aria-label="Antes y después" aria-orientation="vertical">{t}</div></div><div class="ad4-v">{p}</div></div></section>'


CSS = """
[class^=ad] h2{font-family:var(--sans);font-weight:700;text-transform:uppercase;line-height:1.05;letter-spacing:-.5px;margin:0;font-size:52px;color:var(--cb)}
/* 1 interruptor */
.ad1{position:relative;isolation:isolate;padding:104px 0;transition:color .5s ease}
.ad1::before{content:"";position:absolute;inset:0;z-index:-1;background:GRAD;opacity:0;transition:opacity .6s ease}
.ad1.on{color:var(--cw)}.ad1.on::before{opacity:1}
.ad1 h2{transition:color .5s ease}.ad1.on h2{color:var(--cw)}
.ad1-c{display:flex;justify-content:space-between;align-items:center;gap:32px;flex-wrap:wrap;margin:0 0 48px}
.ad1-s{position:relative;display:grid;grid-template-columns:1fr 1fr;border:2px solid currentColor;border-radius:12px;padding:4px}
.ad1-s button{font:inherit;font-size:18px;font-weight:500;padding:12px 26px;border:0;border-radius:8px;background:transparent;color:inherit;cursor:pointer;transition:background-color .3s ease,color .3s ease}
.ad1-s button[aria-pressed=true]{background:var(--cn);color:var(--cw)}
.ad1.on .ad1-s button[aria-pressed=true]{background:var(--cw);color:var(--cb)}
.ad1-s button:focus-visible,.ad4-t button:focus-visible{outline:3px solid var(--cbc);outline-offset:3px}
.ad1 ul{list-style:none;margin:0;padding:0}
.ad1 li{display:grid;grid-template-columns:200px minmax(0,1fr);gap:32px;align-items:baseline;padding:18px 0;border-top:1px solid color-mix(in srgb,currentColor 22%,transparent)}
.ad1 .ad-e{font-size:18px;opacity:.75}
.ad1 .ad-v{display:grid;font-size:32px;font-weight:500;line-height:1.2}
.ad1 .ad-v > span{grid-area:1/1;transition:opacity .4s ease,transform .4s ease;transition-delay:calc(var(--i)*70ms)}
.ad1 .ad-d{opacity:0;transform:translateY(16px)}
.ad1.on .ad-d{opacity:1;transform:none}.ad1.on .ad-a{opacity:0;transform:translateY(-16px)}
/* 2 mitades */
.ad2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr)}
.ad2 > div{padding:88px 64px}
.ad2-a{background:var(--gr-claro);color:var(--gr-texto)}
.ad2-a > div{max-width:480px;margin-left:auto}
.ad2-d{background:GRAD;color:var(--cw)}
.ad2-d > div{max-width:600px}
.ad2 h2{font-size:76px;margin:0 0 36px}.ad2 .ad2-a h2{color:var(--gr-medio)}.ad2 .ad2-d h2{color:var(--cw)}
.ad2 ul{list-style:none;margin:0;padding:0}
.ad2 li{min-height:92px;padding:16px 0;border-top:1px solid color-mix(in srgb,currentColor 25%,transparent);font-size:19px;line-height:1.3}
.ad2-d li{font-size:23px;font-weight:500}
.ad2 li span{display:block;font-size:15px;font-weight:400;opacity:.8;margin:0 0 4px}
/* 3 línea */
.ad3{padding:104px 0}
.ad3 h2{text-align:center;margin:0 0 40px}
.ad3-c{display:grid;grid-template-columns:1fr 1fr;gap:112px;font-size:18px;font-weight:500;margin:0 0 12px}
.ad3-c span:first-child{text-align:right;color:var(--gr-texto)}.ad3-c span:last-child{color:var(--cb)}
.ad3 ol{list-style:none;margin:0;padding:0;position:relative}
.ad3 ol::before,.ad3 ol::after{content:"";position:absolute;left:50%;top:0;bottom:0;width:4px;margin-left:-2px;background:var(--gr-linea)}
.ad3 ol::after{background:var(--cb);transform:scaleY(var(--av,1));transform-origin:top}
.ad3 li{display:grid;grid-template-columns:minmax(0,1fr) 24px minmax(0,1fr);gap:44px;align-items:center;padding:22px 0;position:relative;z-index:1}
.ad3 .ad-a{margin:0;text-align:right;font-size:19px;color:var(--gr-texto)}
.ad3 .ad-d{font-size:27px;font-weight:500;line-height:1.2;color:var(--cb)}
.ad3 .ad-d span{display:block;font-size:16px;font-weight:400;color:var(--cn);margin:0 0 4px}
.ad3-m{display:none}
.ad3-p{width:24px;height:24px;border-radius:50%;background:var(--cb);border:4px solid var(--cb);transition:background-color .3s ease,border-color .3s ease}
.ad3 li .ad-d,.ad3 li .ad-a{transition:color .4s ease,opacity .4s ease}
.ad3.mov li:not(.ya) .ad3-p{background:var(--cw);border-color:var(--gr-linea)}
.ad3.mov li:not(.ya) .ad-d{color:var(--gr-medio);opacity:.55}
/* 4 punto por punto */
.ad4{padding:104px 0}
.ad4-g{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:80px;align-items:center}
.ad4-t{display:flex;flex-direction:column;align-items:flex-start;margin:36px 0 0}
.ad4-t button{position:relative;font:inherit;font-size:26px;font-weight:500;line-height:1.2;padding:10px 0;background:none;border:0;color:var(--gr-medio);cursor:pointer;transition:color .25s ease,transform .25s ease}
.ad4-t button:hover{color:var(--cn)}
.ad4-t button[aria-selected=true]{color:var(--cb);transform:translateX(20px)}
.ad4-t button::before{content:"";position:absolute;left:-20px;top:22px;width:10px;height:10px;border-radius:50%;background:var(--cb);transform:scale(0);transition:transform .25s ease}
.ad4-t button[aria-selected=true]::before{transform:scale(1)}
.ad4-v{display:grid}
.ad4-p{grid-area:1/1}
.ad4.js .ad4-p{opacity:0;visibility:hidden;transform:translateY(20px);transition:opacity .4s ease,transform .4s ease,visibility 0s .4s}
.ad4.js .ad4-p.ya{opacity:1;visibility:visible;transform:none;transition:opacity .4s ease,transform .4s ease}
.ad4:not(.js) .ad4-p{grid-area:auto;margin:0 0 40px}
.ad4-p p{margin:0}.ad4-p span{display:block;font-size:17px;font-weight:400;margin:0 0 8px}
.ad4-p .ad-a{font-size:24px;color:var(--gr-texto);margin:0 0 36px}
.ad4-p .ad-d{font-size:60px;font-weight:700;line-height:1.06;letter-spacing:-1px;color:var(--cb);text-wrap:balance}
.ad4-p .ad-d span{letter-spacing:0;color:var(--cn)}
@media (max-width:900px){
  [class^=ad] h2{font-size:34px}.ad1,.ad3,.ad4{padding:64px 0}
  .ad1-c{margin:0 0 28px}.ad1-s{width:100%}.ad1 li{grid-template-columns:minmax(0,1fr);gap:4px;padding:14px 0}.ad1 .ad-v{font-size:22px}.ad1 .ad-e{font-size:16px}
  .ad2{grid-template-columns:minmax(0,1fr)}.ad2 > div{padding:48px 24px}.ad2 > div > div{margin:0;max-width:none}.ad2 h2{font-size:44px;margin:0 0 20px}.ad2 li{min-height:0;padding:12px 0}.ad2-d li{font-size:20px}
  .ad3-c{display:none}.ad3 ol::before,.ad3 ol::after{left:12px}.ad3 li{grid-template-columns:24px minmax(0,1fr);gap:4px 20px}.ad3-p{grid-area:1/1/3/2}.ad3-m{display:block;font-weight:500;color:var(--cn)}.ad3 .ad-d span{display:none}.ad3 .ad-a{grid-area:1/2;text-align:left;font-size:16px}.ad3 .ad-d{grid-area:2/2;font-size:22px}
  .ad4-g{grid-template-columns:minmax(0,1fr);gap:32px}.ad4-t{flex-direction:row;flex-wrap:wrap;gap:4px 22px;margin:20px 0 0}.ad4-t button{font-size:19px;padding:8px 0}.ad4-t button::before{display:none}.ad4-t button[aria-selected=true]{transform:none;text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px}
  .ad4-p .ad-d{font-size:36px}.ad4-p .ad-a{font-size:20px;margin:0 0 20px}
}
@media (prefers-reduced-motion:reduce){[class^=ad],[class^=ad] *,.ad1::before{transition:none!important}}
""".replace("GRAD", GR)

JS = """<script>
(function(){
  var quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-ad1]').forEach(function(s){
    var bs=s.querySelectorAll('button'),tocado=false;
    function pon(v){s.classList.toggle('on',v==='despues');bs.forEach(function(b){b.setAttribute('aria-pressed',String(b.dataset.v===v))});
      s.querySelectorAll('.ad-a').forEach(function(x){x.setAttribute('aria-hidden',String(v==='despues'))});s.querySelectorAll('.ad-d').forEach(function(x){x.setAttribute('aria-hidden',String(v!=='despues'))});}
    bs.forEach(function(b){b.addEventListener('click',function(){tocado=true;pon(b.dataset.v)})});pon('antes');
    if(!quieto&&'IntersectionObserver' in window){var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();setTimeout(function(){if(!tocado)pon('despues')},1800)}},{threshold:.25});o.observe(s);}
  });
  document.querySelectorAll('[data-ad3]').forEach(function(s){
    if(quieto)return;var ol=s.querySelector('ol'),ls=s.querySelectorAll('li');s.classList.add('mov');
    function mide(){var r=ol.getBoundingClientRect(),y=innerHeight*.62,p=Math.max(0,Math.min(1,(y-r.top)/r.height));ol.style.setProperty('--av',p);ls.forEach(function(l){var c=l.getBoundingClientRect();l.classList.toggle('ya',c.top+c.height/2<=y)})}
    addEventListener('scroll',mide,{passive:true});addEventListener('resize',mide);mide();
  });
  document.querySelectorAll('[data-ad4]').forEach(function(s){
    s.classList.add('js');var ts=[].slice.call(s.querySelectorAll('[role=tab]'));
    function ve(t){ts.forEach(function(x){var on=x===t;x.setAttribute('aria-selected',String(on));x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).classList.toggle('ya',on)})}
    ts.forEach(function(t,i){t.addEventListener('click',function(){ve(t)});t.addEventListener('mouseenter',function(){ve(t)});t.addEventListener('keydown',function(e){var d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();var n=ts[(i+d+ts.length)%ts.length];ve(n);n.focus()}})});ve(ts[0]);
  });
})();
</script>"""
TOKENS = ":root{--gr-claro:#F2F0F1;--gr-medio:#8A8588}\n"

if __name__ == "__main__":
    base = pathlib.Path(__file__).parent
    h = (base / "sitio-captacion/ya-tengo-mi-app.html").read_text()
    ops = [("Interruptor", "Un botón cambia toda la sección de «Ahora» a «Después». Cambia sola la primera vez que llegas a ella.", interruptor),
           ("Mitad y mitad", "Media pantalla apagada y media en burdeos, enfrentadas.", mitades),
           ("Línea que avanza", "La línea burdeos se va rellenando a medida que bajas.", linea),
           ("Punto por punto", "Pasas por cada tema y el resultado aparece en grande.", puntos)]
    cuerpo = "".join(f'<div class="cab-o"><div class="w"><p class="cab-n">Opción {i}</p><p class="cab-t">{t}</p><p>{d}</p></div></div>{f(APP)}' for i, (t, d, f) in enumerate(ops, 1))
    cab = ".cab-o{border-top:1px solid var(--gr-linea);padding:56px 0 32px}.cab-o p{margin:0;color:var(--gr-texto);font-size:17px}.cab-o .cab-n{color:var(--cb);font-weight:500}.cab-o .cab-t{font-size:30px;font-weight:500;color:var(--cn)}body{padding:0!important}"
    i = h.rindex("</style>"); h = h[:i] + TOKENS + CSS + cab + h[i:]
    h = re.sub(r"<title>.*?</title>", "<title>Antes y después: opciones</title>", h, count=1)
    c = h.index("<body"); c = h.index(">", c) + 1
    (base / "opciones").mkdir(exist_ok=True)
    (base / "opciones/antes-despues.html").write_text(h[:c] + "<main>" + cuerpo + "</main>" + JS + "</body></html>")
    print("opciones escritas")
