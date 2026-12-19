(function(){
  var ids=['objetivo','capital_actual','aportacion_mensual','rentabilidad'];
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  var voz=null;
  function barras(tabla){
    var W=640,H=250,ml=52,mr=8,mt=10,mb=28,t=tabla.length,max=0;
    tabla.forEach(function(r){max=Math.max(max,r.capital,r.aportado);});
    var top=escala(max||1),paso=(W-ml-mr)/t,bw=Math.max(2,Math.min(34,paso*0.68)),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(t/8));
    tabla.forEach(function(r,k){
      var yb=Y(r.aportado),yt=Y(Math.max(r.capital,r.aportado)),x=(X(k)-bw/2).toFixed(1);
      h+='<rect class="cx-b" x="'+x+'" y="'+yb.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-yb).toFixed(1)+'" rx="1.5"/>';
      if(r.capital>r.aportado)h+='<rect class="cx-a" x="'+x+'" y="'+yt.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,yb-yt).toFixed(1)+'" rx="1.5"/>';
      else if(r.capital<r.aportado)h+='<rect class="cx-c" x="'+x+'" y="'+Y(r.capital).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="2"/>';
      if((k+1)%cada===0||k===t-1)h+='<text class="cx-txt" x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.anio+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    var leer=$('r-leer');leer.textContent='';
    interactivo($('g-cont'),W,t,X,function(i){var r=tabla[i];return {x:X(i),texto:T('leer',{a:r.anio,c:dinero(r.capital,0),p:dinero(r.aportado,0),i:dinero(r.capital-r.aportado,0)})};});
  }
  function duracion(a,m){
    var p=[];
    if(a>0)p.push(a+' '+(a===1?T('anio_s'):T('anio_p')));
    if(m>0||a===0)p.push(m+' '+(m===1?T('mes_s'):T('mes_p')));
    return p.join(' '+T('y')+' ');
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tiempo').textContent=d.ya_alcanzado?T('ya'):duracion(d.anios_completos,d.meses_sueltos);
    $('r-nota').textContent=d.ya_alcanzado?T('nota_alcanzado'):T('nota_cifra',{m:fmt(d.meses,0)});
    $('r-aportado').textContent=dinero(d.total_aportado,2);$('r-intereses').textContent=dinero(d.intereses,2);$('r-final').textContent=dinero(d.capital_final,2);
    barras(d.tabla);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+dinero(r.aportado,0)+'</td><td class="n">'+dinero(r.capital,0)+'</td><td class="n">'+dinero(r.capital-r.aportado,0)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=d.ya_alcanzado?T('nota_alcanzado'):T('voz',{t:duracion(d.anios_completos,d.meses_sueltos),i:dinero(d.intereses,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
