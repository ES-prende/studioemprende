(function(){
/* Envío real de los formularios. La comprobación de seguridad se carga al tocar un formulario, para no frenar la página. */
var CLAVE='__SITEKEY__',cargando=false,listo=false,cola=[];
function listos(fn){
  if(listo)return fn();
  cola.push(fn); if(cargando)return; cargando=true;
  window.seTurnstile=function(){listo=true;cola.splice(0).forEach(function(x){x()})};
  var s=document.createElement('script');s.src='https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit&onload=seTurnstile';s.async=true;
  s.onerror=function(){cargando=false;cola=[];s.remove();document.querySelectorAll('form.fc').forEach(function(f){var c=f.querySelector('.fc-ts'),p=f.querySelector('.fc-fin');if(!c||!c.dataset.puesto)return;delete c.dataset.puesto;f.seEspera=false;if(f.seTexto)suelta(f);aviso(p,'No se ha podido cargar la comprobación de seguridad. Llámanos al 601 86 96 68 o escríbenos por WhatsApp.')})};
  document.head.appendChild(s);
}
function aviso(p,t){p.textContent=t;p.hidden=false}
function comprobacion(f){
  var c=f.querySelector('.fc-ts'); if(!c||c.dataset.puesto)return; c.dataset.puesto='1';
  listos(function(){f.seId=window.turnstile.render(c,{sitekey:CLAVE,language:'es',theme:'light',size:'flexible',
    callback:function(){if(f.seEspera){f.seEspera=false;enviar(f)}},
    'error-callback':function(){if(f.seEspera){f.seEspera=false;suelta(f);aviso(f.querySelector('.fc-fin'),'No hemos podido hacer la comprobación de seguridad. Inténtalo otra vez o llámanos al 601 86 96 68.')}}})});
}
function suelta(f){var b=f.querySelector('button[type=submit]');b.disabled=false;if(f.seTexto)b.textContent=f.seTexto}
function enviar(f){
  var fin=f.querySelector('.fc-fin');
  if(!f.hasAttribute('data-guia')){f.submit();return}
  fetch(f.action,{method:'POST',body:new FormData(f)}).then(function(r){return r.json()}).then(function(j){
    if(!j.ok)throw new Error(j.msg||'');
    f.querySelectorAll('label,button,.fc-ts').forEach(function(x){x.hidden=true;x.style.display='none'});
    fin.textContent='Aquí tienes tu guía. ';var a=document.createElement('a');a.href=j.url;a.target='_blank';a.rel='noopener';a.textContent='Abrir la guía';fin.appendChild(a);fin.hidden=false;a.focus();
    (window.dataLayer=window.dataLayer||[]).push({event:'guia_enviada'});
  }).catch(function(e){suelta(f);aviso(fin,e.message&&!/JSON|fetch|Load/i.test(e.message)?e.message:'No se ha podido enviar. Inténtalo de nuevo en un momento.');if(window.turnstile)turnstile.reset(f.seId)});
}
var q=new URLSearchParams(location.search);
document.querySelectorAll('form.fc').forEach(function(f){
  ['utm_source','utm_medium','utm_campaign','utm_content'].forEach(function(k){var v=q.get(k);if(v){var i=document.createElement('input');i.type='hidden';i.name=k;i.value=v.slice(0,100);f.appendChild(i)}});
  ['focusin','pointerdown'].forEach(function(e){f.addEventListener(e,function(){comprobacion(f)},{passive:true})});
  f.addEventListener('submit',function(e){
    e.preventDefault();comprobacion(f);
    var b=f.querySelector('button[type=submit]'),t=f.querySelector('[name="cf-turnstile-response"]');
    if(!b.disabled)f.seTexto=b.textContent;b.disabled=true;b.textContent='Enviando…';f.querySelector('.fc-fin').hidden=true;
    if(t&&t.value)enviar(f);else f.seEspera=true;
  });
});
/* Al volver atrás desde la página de gracias, el botón queda como estaba */
window.addEventListener('pageshow',function(e){if(e.persisted)document.querySelectorAll('form.fc').forEach(function(f){if(f.seTexto)suelta(f)})});
/* Ventana de la guía de ChatGPT */
document.querySelectorAll('[data-guia-abrir]').forEach(function(b){b.addEventListener('click',function(){
  var c=document.querySelector('#guia-f .cf-turnstile');if(!c||c.dataset.puesto)return;c.dataset.puesto='1';
  listos(function(){window.turnstile.render(c,{sitekey:CLAVE,language:'es',theme:'light'})});
})});
})();
