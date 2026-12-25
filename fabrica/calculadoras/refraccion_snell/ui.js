(function(){
  var ids=['n1','n2','ang'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){return _formato({maximumFractionDigits:2}).format(x);}
  function gr(x){return num(x)+'°';}
  function grafico(d){
    var W=320,H=240,cx=W/2,cy=H/2,L=100;
    function punta(a,sx,sy){var r=a*Math.PI/180;return [(cx+sx*L*Math.sin(r)).toFixed(1),(cy+sy*L*Math.cos(r)).toFixed(1)];}
    function linea(cl,p){return '<line class="'+cl+'" x1="'+cx+'" y1="'+cy+'" x2="'+p[0]+'" y2="'+p[1]+'"/>';}
    var sal=d.total?punta(d.ang,1,-1):punta(d.theta2,1,1);
    $('g-snell').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<rect class="cx-b" x="0" y="'+cy+'" width="'+W+'" height="'+cy+'" style="opacity:.15"/>'
      +'<line class="cx-eje" x1="0" x2="'+W+'" y1="'+cy+'" y2="'+cy+'"/><line class="cx-lb" x1="'+cx+'" x2="'+cx+'" y1="10" y2="'+(H-10)+'" style="stroke-width:1"/>'
      +linea('cx-la',punta(d.ang,-1,-1))+linea('cx-la',sal)
      +'<circle class="cx-a" cx="'+cx+'" cy="'+cy+'" r="4"/>'
      +'<text class="cx-txt-f" x="6" y="18">n₁ = '+escapar(num(d.n1))+'</text>'
      +'<text class="cx-txt-f" x="6" y="'+(H-8)+'">n₂ = '+escapar(num(d.n2))+'</text>'
      +'<text class="cx-txt" x="'+(W-6)+'" y="18" text-anchor="end">'+escapar(T('s1')+' = '+gr(d.ang))+'</text>'
      +'<text class="cx-txt" x="'+(W-6)+'" y="'+(H-8)+'" text-anchor="end">'+escapar(d.total?T('total'):T('s2')+' = '+gr(d.theta2))+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var princ=d.total?T('total'):gr(d.theta2);
    var nota=d.total?T('nota_total',{a:gr(d.ang)}):T('nota_refr');
    $('r-principal').textContent=princ;
    $('r-nota').textContent=nota;
    $('r-theta2').textContent=d.total?T('sin_rayo'):gr(d.theta2);
    $('r-critico').textContent=d.critico===null?T('sin_critico'):gr(d.critico);
    $('r-desv').textContent=d.total?'—':gr(d.desviacion);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+princ+'. '+nota;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
