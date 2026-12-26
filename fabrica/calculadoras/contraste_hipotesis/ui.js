(function(){
  var ids=['media','mu0','sigma','exitos','p0','n','alfa'],radios=['tipo','cola'],voz=null;
  radios.forEach(function(k){var v=conf(k).valor,r=v&&document.querySelector('input[name="'+k+'"][value="'+v+'"]');if(r)r.checked=true;});
  parametrosUrl(ids,radios);ids.forEach(iniciarCampo);
  function radio(k){var r=document.querySelector('input[name="'+k+'"]:checked');return r?r.value:'';}
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function prob(v){return v<1e-4?_formato({notation:'scientific',maximumSignificantDigits:3}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function grafico(d,cola){
    var W=320,H=170,base=140,lim=Math.max(4,Math.min(8,Math.abs(d.z)+0.5));
    function X(z){return 10+(z+lim)/(2*lim)*(W-20);}
    function Y(z){return base-110*Math.exp(-z*z/2);}
    function area(a,b){
      if(!(b>a))return '';
      var s='M'+X(a).toFixed(1)+' '+base,i,z;
      for(i=0;i<=60;i++){z=a+(b-a)*i/60;s+=' L'+X(z).toFixed(1)+' '+Y(z).toFixed(1);}
      return '<path class="cx-a" opacity="0.35" d="'+s+' L'+X(b).toFixed(1)+' '+base+' Z"/>';
    }
    var zc=Math.abs(d.z_critico),h,i,z,c='';
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{z:num(d.z),c:num(d.z_critico)}))+'">';
    if(cola==='bilateral')h+=area(-lim,-zc)+area(zc,lim);
    else if(cola==='derecha')h+=area(Math.max(-lim,d.z_critico),lim);
    else h+=area(-lim,Math.min(lim,d.z_critico));
    for(i=0;i<=160;i++){z=-lim+2*lim*i/160;c+=(i?' L':'M')+X(z).toFixed(1)+' '+Y(z).toFixed(1);}
    h+='<path fill="none" stroke="var(--cx-suave)" stroke-width="1.5" d="'+c+'"/>';
    h+='<line stroke="var(--cx-suave)" x1="10" x2="'+(W-10)+'" y1="'+base+'" y2="'+base+'"/>';
    var zv=Math.max(-lim,Math.min(lim,d.z));
    h+='<line class="cx-la" x1="'+X(zv).toFixed(1)+'" x2="'+X(zv).toFixed(1)+'" y1="20" y2="'+base+'"/>';
    h+='<text class="cx-txt-f" x="'+X(zv).toFixed(1)+'" y="14" text-anchor="'+(zv>lim/2?'end':(zv<-lim/2?'start':'middle'))+'">z = '+escapar(num(d.z))+'</text>';
    h+='<text class="cx-txt" x="'+X(0)+'" y="158" text-anchor="middle">0</text>';
    if(cola!=='derecha')h+='<text class="cx-txt" x="'+X(-zc).toFixed(1)+'" y="158" text-anchor="middle">'+escapar(num(-zc))+'</text>';
    if(cola!=='izquierda')h+='<text class="cx-txt" x="'+X(zc).toFixed(1)+'" y="158" text-anchor="middle">'+escapar(num(zc))+'</text>';
    $('g-z').innerHTML=h+'</svg>';
  }
  function pintar(){
    var tipo=radio('tipo')||'media',cola=radio('cola')||'bilateral',prop=tipo==='proporcion';
    ['media','mu0','sigma'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',prop);});
    ['exitos','p0'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',!prop);});
    var e=leerCampos('c-',ids);e.tipo=tipo;e.cola=cola;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent='z = '+num(d.z);
    $('r-nota').textContent=T(d.rechaza?'nota_rechaza':'nota_no',{p:prob(d.p_valor),a:num(+e.alfa)});
    $('r-aviso').textContent=d.aproximacion_ok?'':T('aviso_aprox');
    $('r-p').textContent=prob(d.p_valor);
    $('r-dec').textContent=T(d.rechaza?'rechazar':'no_rechazar');
    $('r-zc').textContent=(cola==='bilateral'?'±':'')+num(d.z_critico);
    $('r-est').textContent=num(d.estimacion);$('r-ee').textContent=num(d.error_estandar);
    grafico(d,cola);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-principal').textContent+'. '+$('r-nota').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"],input[name="cola"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
