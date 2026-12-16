(function(){
  var ids=['capital_pendiente','anios_restantes','diferencial','mes_referencia','cuota_actual'],nums=['capital_pendiente','anios_restantes','diferencial','cuota_actual'],MESES=T('meses').split(','),voz=null;
  var A0=+DATOS.primero.slice(0,4),A1=+DATOS.ultimo.slice(0,4),M1=+DATOS.ultimo.slice(5);
  nums.forEach(iniciarCampo);parametrosUrl(ids);nums.forEach(sincronizar);
  function mm(n){return (n<10?'0':'')+n;}
  function nombreMes(p){return MESES[+p.slice(5)-1]+' '+p.slice(0,4);}
  var h='',a,m;
  for(m=1;m<=12;m++)h+='<option value="'+mm(m)+'">'+escapar(MESES[m-1])+'</option>';
  $('m-ref').innerHTML=h;h='';
  for(a=A1;a>=A0;a--)h+='<option value="'+a+'">'+a+'</option>';
  $('a-ref').innerHTML=h;
  function fijar(p){if(typeof p!=='string'||!/^\d{4}-\d{2}$/.test(p))return false;$('a-ref').value=p.slice(0,4);$('m-ref').value=p.slice(5);return $('a-ref').value===p.slice(0,4);}
  if(!fijar($('c-mes_referencia').value||DATOS.ultimo))fijar(DATOS.ultimo);
  $('r-rango').textContent=T('rango',{a:nombreMes(DATOS.primero),b:nombreMes(DATOS.ultimo)});
  function leerMes(){var p=$('a-ref').value+'-'+$('m-ref').value;$('c-mes_referencia').value=p;return p;}
  function idxMes(p){return (+p.slice(0,4))*12+(+p.slice(5))-1-((+DATOS.primero.slice(0,4))*12+(+DATOS.primero.slice(5))-1);}
  function linea(p){
    var k=idxMes(p),fin=Math.min(DATOS.v.length-1,k+12),ini=Math.max(0,fin-47),pts=[],i;
    for(i=ini;i<=fin;i++)pts.push({i:i,v:DATOS.v[i]});
    var n=pts.length,W=640,H=250,ml=44,mr=14,mt=12,mb=30,mn=0,mx=0;
    pts.forEach(function(q){mn=Math.min(mn,q.v);mx=Math.max(mx,q.v);});
    var top=escala(mx>0?mx:1),neg=mn<0?Math.floor(mn):0,lo=neg,tope=top.tope,paso=top.paso;
    var X=function(j){return ml+j/(n-1)*(W-ml-mr);},Y=function(v){return mt+(1-(v-lo)/(tope-lo))*(H-mt-mb);};
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',v;
    for(v=lo;v<=tope+1e-9;v+=paso)s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-8)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+fmt(v,paso<1?1:0)+'</text>';
    var l='',cada=Math.max(1,Math.ceil(n/6));
    pts.forEach(function(q,j){
      l+=(j?'L':'M')+X(j).toFixed(1)+' '+Y(q.v).toFixed(1);
      if(j%cada===0)s+='<text class="cx-txt" x="'+X(j).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+MESES[(ini+j+(+DATOS.primero.slice(5))-1)%12].slice(0,3)+' '+(A0+Math.floor((ini+j+(+DATOS.primero.slice(5))-1)/12))+'</text>';
    });
    s+='<path class="cx-la" d="'+l+'"/>';
    var jr=k-ini;
    if(jr>=0&&jr<n)s+='<circle class="cx-a" cx="'+X(jr).toFixed(1)+'" cy="'+Y(DATOS.v[k]).toFixed(1)+'" r="5"/>';
    s+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-linea').innerHTML=s;$('r-leer').textContent='';
    interactivo($('g-cont'),W,n,X,function(j){var q=pts[j],pp=A0+Math.floor((q.i+(+DATOS.primero.slice(5))-1)/12),mmn=(q.i+(+DATOS.primero.slice(5))-1)%12;return {x:X(j),texto:T('leer',{m:MESES[mmn]+' '+pp,v:fmt(q.v,3)+' %'})};});
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.mes_referencia=leerMes();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-cuota').innerHTML=dinero(d.nueva_cuota,2)+'<small>'+T('por_mes')+'</small>';
    $('r-nota').textContent=T('nota_cifra',{t:fmt(d.tipo,3),m:nombreMes(e.mes_referencia)});
    $('r-euribor').textContent=fmt(d.euribor,3)+' %';
    $('r-tipo').textContent=fmt(d.tipo,3)+' %';
    $('r-meses').textContent=fmt(d.meses,0);
    $('r-intereses').textContent=dinero(d.intereses_totales,0);
    $('r-menos').textContent=dinero(d.cuota_euribor_menos_1,2);
    $('r-mas').textContent=dinero(d.cuota_euribor_mas_1,2);
    var f=$('f-dif');
    if(d.cuota_actual!==undefined){f.classList.remove('cx-oculto');$('r-dif').textContent=(d.diferencia_mensual>=0?'+':'−')+dinero(Math.abs(d.diferencia_mensual),2)+T('por_mes');}
    else f.classList.add('cx-oculto');
    linea(e.mes_referencia);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.nueva_cuota,2),t:fmt(d.tipo,3)});},700);
  }
  nums.forEach(function(k){ligarCampo(k,pintar);});
  ['m-ref','a-ref'].forEach(function(k){$(k).addEventListener('change',pintar);});
  iniciarCopiar(ids);pintar();
})();
