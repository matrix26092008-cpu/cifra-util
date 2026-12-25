(function(){
  var ids=['f','s','rho','h','g'],voz=null;
  function marcado(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo','uni']);
  function ajustar(){
    var m=marcado('modo');
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',(m==='sup')!==(k==='f'||k==='s'));sincronizar(k);});
    $('f-uni').classList.toggle('cx-oculto',m!=='sup');
    $('u-s').textContent=marcado('uni')==='cm2'?'cm²':'m²';
    $('g-tit').textContent=T(m==='sup'?'graf_titulo':'graf_hid');
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(e,d){
    var W=320,H=200,p=34,x0=p,x1=W-p,y0=H-p,y1=p,sup=e.modo==='sup',linea='',px,py,xmax,texto,i;
    if(sup){
      var s=Number(e.s),u=e.uni==='cm2'?'cm²':'m²';xmax=4*s;
      for(i=0;i<=30;i++){var k=0.5+3.5*i/30;linea+=(i?' L':'M')+(x0+(x1-x0)*k/4).toFixed(1)+' '+(y0-(y0-y1)*0.5/k).toFixed(1);}
      px=x0+(x1-x0)/4;py=(y0+y1)/2;texto=num(s)+' '+u+' · '+num(d.p)+' Pa';
    }else{
      var h=Number(e.h);xmax=2*h;linea='M'+x0+' '+y0+' L'+x1+' '+y1;
      px=(x0+x1)/2;py=(y0+y1)/2;texto=num(h)+' m · '+num(d.p)+' Pa';
    }
    $('g-pr').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T(sup?'graf_titulo':'graf_hid'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<path class="cx-la" fill="none" style="fill:none" d="'+linea+'"/>'
      +'<circle class="cx-a" cx="'+px+'" cy="'+py+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(px+10)+'" y="'+(sup?py-6:py+16)+'">'+escapar(texto)+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(num(xmax)+' '+(sup?(e.uni==='cm2'?'cm²':'m²'):'m'))+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.modo=marcado('modo');e.uni=marcado('uni');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.p)+' Pa';
    $('r-nota').textContent=T(e.modo==='sup'?'nota_sup':'nota_hid');
    $('r-pa').textContent=num(d.p)+' Pa';$('r-kpa').textContent=num(d.kpa)+' kPa';$('r-bar').textContent=num(d.bar)+' bar';
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.p)+' Pa';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  function rangoS(){var r=$('s-s'),c=conf('s'),k=marcado('uni')==='cm2'?10000:1;r.max=c.rmax*k;r.step=c.paso_rango*(k===1?1:1000);r.value=$('c-s').value;pintarRango(r);}
  rangoS();
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="uni"]'),function(r){r.addEventListener('change',function(){
    var v=Number($('c-s').value);if(v>0)$('c-s').value=Number((r.value==='cm2'?v*10000:v/10000).toPrecision(12));
    ajustar();rangoS();pintar();});});
  iniciarCopiar(ids,['modo','uni']);pintar();
})();
