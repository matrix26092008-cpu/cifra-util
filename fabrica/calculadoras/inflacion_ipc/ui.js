(function(){
  var ids=['cantidad','desde','hasta'],MESES=T('meses').split(','),voz=null;
  var A0=+DATOS.primero.slice(0,4),A1=+DATOS.ultimo.slice(0,4),M1=+DATOS.ultimo.slice(5);
  iniciarCampo('cantidad');parametrosUrl(ids);sincronizar('cantidad');
  function mm(n){return (n<10?'0':'')+n;}
  function llenar(que){
    var sm=$('m-'+que),sa=$('a-'+que),h='';
    for(var m=1;m<=12;m++)h+='<option value="'+mm(m)+'">'+escapar(MESES[m-1])+'</option>';
    sm.innerHTML=h;h='';
    for(var a=A1;a>=A0;a--)h+='<option value="'+a+'">'+a+'</option>';
    sa.innerHTML=h;
  }
  function fijar(que,p){if(typeof p!=='string'||!/^\d{4}-\d{2}$/.test(p))return false;$('a-'+que).value=p.slice(0,4);$('m-'+que).value=p.slice(5);return $('a-'+que).value===p.slice(0,4);}
  function leerSel(que){var p=$('a-'+que).value+'-'+$('m-'+que).value;$('c-'+que).value=p;return p;}
  llenar('desde');llenar('hasta');
  var prev=(A1-5)+'-'+mm(M1);
  if(!fijar('hasta',$('c-hasta').value||DATOS.ultimo))fijar('hasta',DATOS.ultimo);
  if(!fijar('desde',$('c-desde').value||prev))fijar('desde',prev);
  $('r-rango').textContent=T('rango',{a:MESES[+DATOS.primero.slice(5)-1]+' '+A0,b:MESES[M1-1]+' '+A1});
  function linea(d){
    var pts=d.tabla,n=pts.length,W=640,H=250,ml=52,mr=14,mt=10,mb=28,max=0;
    pts.forEach(function(p){max=Math.max(max,p.valor);});
    var top=escala(max||1),X=function(i){return n===1?ml+(W-ml-mr)/2:ml+i/(n-1)*(W-ml-mr);},Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(n/8)),l='';
    pts.forEach(function(p,i){
      l+=(i?'L':'M')+X(i).toFixed(1)+' '+Y(p.valor).toFixed(1);
      if(i%cada===0||i===n-1)h+='<text class="cx-txt" x="'+X(i).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+p.periodo.slice(0,4)+'</text>';
    });
    h+='<path class="cx-la" d="'+l+'"/>';
    pts.forEach(function(p,i){h+='<circle class="cx-a" cx="'+X(i).toFixed(1)+'" cy="'+Y(p.valor).toFixed(1)+'" r="3.5"/>';});
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-linea').innerHTML=h;
    var leer=$('r-leer');leer.textContent='';
    interactivo($('g-cont'),W,n,X,function(i){var p=pts[i];return {x:X(i),texto:T('leer',{m:nombreMes(p.periodo),v:dinero(p.valor,2)})};});
  }
  function nombreMes(p){return MESES[+p.slice(5)-1]+' '+p.slice(0,4);}
  function pintar(){
    var e={cantidad:$('c-cantidad').value,desde:leerSel('desde'),hasta:leerSel('hasta')};
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-final').textContent=dinero(d.cantidad_actualizada,2);
    $('r-nota').textContent=T('nota_cifra',{c:dinero(+e.cantidad,2),d:nombreMes(e.desde),h:nombreMes(e.hasta)});
    $('r-var').textContent=pct(d.variacion_pct,2);
    $('r-dif').textContent=dinero(d.diferencia,2);
    $('r-ind').textContent=fmt(d.indice_desde,3)+' → '+fmt(d.indice_hasta,3);
    linea(d);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+escapar(nombreMes(r.periodo))+'</td><td class="n">'+fmt(r.indice,3)+'</td><td class="n">'+dinero(r.valor,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:dinero(d.cantidad_actualizada,2),v:pct(d.variacion_pct,2)});},700);
  }
  ligarCampo('cantidad',pintar);
  ['m-desde','a-desde','m-hasta','a-hasta'].forEach(function(k){$(k).addEventListener('change',pintar);});
  iniciarCopiar(ids);pintar();
})();
