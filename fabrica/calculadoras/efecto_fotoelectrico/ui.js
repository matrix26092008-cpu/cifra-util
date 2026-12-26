(function(){
  var ids=['l','f','w','f0','vs'],unis=['ul','uf','uw','met'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'l';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ver(k,si){$('f-'+k).classList.toggle('cx-oculto',!si);}
  function ajustar(){
    var m=modo(),met=$('c-met').value;
    ['l','ul'].forEach(function(k){ver(k,m==='l');});
    ['f','uf'].forEach(function(k){ver(k,m==='f');});
    ver('w',met==='w');ver('uw',met==='w');ver('f0',met==='f0');ver('vs',met==='v');
    sincronizar('l');sincronizar('f');
  }
  ajustar();
  function grafico(d){
    var W=320,H=170,x0=46,x1=308,y0=14,y1=134;
    var fm=Math.max(d.f_thz,d.f0_thz)*1.25,km=d.ev>0?Math.max((fm-d.f0_thz)/d.f0_thz*d.w,d.k):1,es=escala(km);
    function X(v){return x0+v/fm*(x1-x0);}
    function Y(v){return y1-v/es.tope*(y1-y0);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+=ejeY(W,H,x0,W-x1,y0,H-y1,es.tope,es.paso,Y);
    h+='<polyline class="cx-la" fill="none" points="'+X(0)+','+Y(0)+' '+X(d.f0_thz).toFixed(1)+','+Y(0)+' '+X(fm).toFixed(1)+','+Y((fm-d.f0_thz)/d.f0_thz*d.w).toFixed(1)+'"/>';
    h+='<circle class="cx-a" cx="'+X(d.f_thz).toFixed(1)+'" cy="'+Y(d.k).toFixed(1)+'" r="5"/>';
    h+='<text class="cx-txt" x="'+X(d.f0_thz).toFixed(1)+'" y="'+(y1+16)+'" text-anchor="middle">f₀</text>';
    h+='<text class="cx-txt" x="'+x1+'" y="'+(y1+30)+'" text-anchor="end">'+escapar(T('eje_f'))+'</text>';
    $('g-fe').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids.concat(unis));e.modo=modo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=d.emite?num(d.k)+' eV':T('no_emite');
    $('r-nota').textContent=d.emite?T('en_julios')+': '+num(d.kj)+' J':T('no_emite_nota');
    $('r-ev').textContent=num(d.ev)+' eV';
    $('r-w').textContent=num(d.w)+' eV';
    $('r-vs').textContent=d.emite?num(d.v_frenado)+' V':'—';
    $('r-f0').textContent=num(d.f0_thz)+' THz';
    $('r-l0').textContent=num(d.l0_nm)+' nm';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=d.emite?T('res')+': '+num(d.k)+' eV':T('no_emite_nota');},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,function(){ajustar();pintar();});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
