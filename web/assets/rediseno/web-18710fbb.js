document.addEventListener('DOMContentLoaded',function(){
var p=document.querySelector('.gc-pista');if(!p)return;
var a=document.querySelector('.gc-ant'),s=document.querySelector('.gc-sig');
function paso(){var t=p.querySelector('.gc-t');return t?t.getBoundingClientRect().width+24:300;}
function estado(){a.disabled=p.scrollLeft<=4;s.disabled=p.scrollLeft+p.clientWidth>=p.scrollWidth-4;}
a.addEventListener('click',function(){p.scrollBy({left:-paso(),behavior:'smooth'});});
s.addEventListener('click',function(){p.scrollBy({left:paso(),behavior:'smooth'});});
p.addEventListener('scroll',estado,{passive:true});window.addEventListener('resize',estado);estado();
});