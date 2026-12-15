/* Ayudas de interfaz comunes a las calculadoras (sin red, sin cookies). */
function $(id){return document.getElementById(id);}
function fmt(x,d){return Number(x).toLocaleString('es-ES',{minimumFractionDigits:d,maximumFractionDigits:d});}
function eur(x,d){return fmt(x,d===undefined?2:d)+' €';}
function leerCampos(prefijo,ids){var e={};ids.forEach(function(k){var el=$(prefijo+k);if(el)e[k]=el.value;});return e;}
function escuchar(prefijo,ids,fn){ids.forEach(function(k){var el=$(prefijo+k);if(el){el.addEventListener('input',fn);el.addEventListener('change',fn);}});}
function mostrarError(msg){var er=$('c-error'),rs=$('c-res');if(msg){er.textContent=msg;er.style.display='';rs.style.display='none';}else{er.style.display='none';rs.style.display='';}}
function escapar(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
