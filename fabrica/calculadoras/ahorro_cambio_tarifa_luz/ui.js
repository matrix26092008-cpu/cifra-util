(function(){
  var ids=['potencia','consumo_anual','precio_potencia_actual','precio_energia_actual','precio_potencia_nueva','precio_energia_nueva','penalizacion'];
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  var voz=null;
  function barras(d){
    var W=640,H=230,ml=52,mr=8,mt=10,mb=30,max=Math.max(d.coste_actual,d.coste_nuevo,1);
    var top=escala(max),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},bw=110,xs=[W*0.28,W*0.72];
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    [[d.potencia_actual,d.energia_actual,T('barra_actual')],[d.potencia_nueva,d.energia_nueva,T('barra_nueva')]].forEach(function(b,k){
      var x=(xs[k]-bw/2).toFixed(1),yp=Y(b[0]),ye=Y(b[0]+b[1]);
      h+='<rect class="cx-a" x="'+x+'" y="'+yp.toFixed(1)+'" width="'+bw+'" height="'+Math.max(0,Y(0)-yp).toFixed(1)+'" rx="1.5"/>';
      h+='<rect class="cx-b" x="'+x+'" y="'+ye.toFixed(1)+'" width="'+bw+'" height="'+Math.max(0,yp-ye).toFixed(1)+'" rx="1.5"/>';
      h+='<text class="cx-txt" x="'+xs[k].toFixed(1)+'" y="'+(H-10)+'" text-anchor="middle">'+escapar(b[2])+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;$('r-leer').textContent='';
    interactivo($('g-cont'),W,2,function(i){return xs[i];},function(i){
      var p=i?d.potencia_nueva:d.potencia_actual,e=i?d.energia_nueva:d.energia_actual;
      return {x:xs[i],texto:T('leer',{n:T(i?'barra_nueva':'barra_actual'),t:dinero(p+e,2),p:dinero(p,2),e:dinero(e,2)})};});
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-ahorro').textContent=dinero(d.ahorro_anual,2);
    $('r-nota').textContent=d.ahorro_anual>0?T('nota_ahorra',{p:fmt(d.ahorro_porcentaje,1)}):(d.ahorro_anual<0?T('nota_mas_cara',{p:fmt(-d.ahorro_porcentaje,1)}):T('nota_igual'));
    $('r-actual').textContent=dinero(d.coste_actual,2);$('r-nuevo').textContent=dinero(d.coste_nuevo,2);
    $('r-mensual').textContent=dinero(d.ahorro_mensual,2);$('r-neto').textContent=dinero(d.ahorro_primer_anio_neto,2);
    $('r-meses').textContent=d.meses_recuperar_penalizacion===null?T('no_se_recupera'):(d.meses_recuperar_penalizacion===0?T('sin_penalizacion'):fmt(d.meses_recuperar_penalizacion,1)+' '+T('uni_meses'));
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:dinero(d.ahorro_anual,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
