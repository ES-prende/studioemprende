(function(){
var sec=document.getElementById('formulario'),barra=document.querySelector('.barra-m');
document.querySelectorAll('a[href="#formulario"]').forEach(function(a){a.addEventListener('click',function(e){
var s=sec.querySelector('select');if(a.dataset.op)s.value=a.dataset.op;var m=sec.querySelector('[name=modalidad]');if(m&&a.dataset.mod)m.value=a.dataset.mod;var pf=sec.querySelector('[name=perfil]');if(pf&&a.dataset.perfil)pf.value=a.dataset.perfil;
if(window.innerWidth<=900){e.preventDefault();sec.querySelector('form').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});}
setTimeout(function(){var c=s.value?sec.querySelector('[name=nombre]'):s;c.focus({preventScroll:true});},600);
});});
if('IntersectionObserver' in window&&barra){var v=new Set();var o=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?v.add(e.target):v.delete(e.target)});barra.classList.toggle('fuera',v.size>0);},{threshold:.15});document.querySelectorAll('form[data-captacion]').forEach(function(f){o.observe(f)});}
})();