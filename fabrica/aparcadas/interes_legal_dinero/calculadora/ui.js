(function(){
  var ids=['capital','desde','hasta'],voz=null;
  iniciarCampo('capital');
  if($('c-desde').value==='')$('c-desde').value=T('f_desde');
  if($('c-hasta').value==='')$('c-hasta').value=T('f_hasta');
  parametrosUrl(ids);sincronizar('capital');
  var anios=Object.keys(DATOS.tipos).map(Number).sort(function(a,b){return a-b;});
  function tramosAnios(){var out=[],ini=anios[0],prev=ini;for(var i=1;i<=anios.length;i++){if(i===anios.length||anios[i]!==prev+1){out.push(ini===prev?String(ini):ini+'–'+prev);ini=anios[i];}prev=anios[i];}return out.join(', ');}
  $('r-rango').textContent=T('rango',{a:tramosAnios()});
  function barras(d){
    var t=d.tramos,n=t.length,W=640,H=250,ml=52,mr=8,mt=10,mb=28,max=0;
    t.forEach(function(r){max=Math.max(max,r.intereses);});
    var top=escala(max||1),paso=(W-ml-mr)/n,bw=Math.max(8,Math.min(60,paso*0.6)),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    t.forEach(function(r,k){
      var yt=Y(r.intereses);
      h+='<rect class="cx-a" x="'+(X(k)-bw/2).toFixed(1)+'" y="'+yt.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-yt).toFixed(1)+'" rx="2"/>';
      h+='<text class="cx-txt" x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.anio+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    var leer=$('r-leer');leer.textContent='';
    interactivo($('g-cont'),W,n,X,function(i){var r=t[i];return {x:X(i),texto:T('leer',{a:r.anio,d:fmt(r.dias,0),t:pct(r.tipo,2),i:dinero(r.intereses,2)})};});
  }
  function pintar(){
    var e=leerCampos('c-',ids);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-intereses').textContent=dinero(d.intereses,2);
    $('r-nota').textContent=T('nota_cifra',{c:dinero(+e.capital,2)});
    $('r-total').textContent=dinero(d.total,2);
    $('r-dias').textContent=fmt(d.dias,0);
    barras(d);
    $('r-tabla').innerHTML=d.tramos.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+fmt(r.dias,0)+' / '+fmt(r.dias_anio,0)+'</td><td class="n">'+pct(r.tipo,2)+'</td><td class="n">'+dinero(r.intereses,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:dinero(d.intereses,2),d:fmt(d.dias,0)});},700);
  }
  ligarCampo('capital',pintar);ligarCampo('desde',pintar);ligarCampo('hasta',pintar);
  iniciarCopiar(ids);pintar();
})();
