(function(){
  var ids=['capital_inicial','aportacion_mensual','rentabilidad','anios'];
  function escala(max){var paso=Math.pow(10,Math.floor(Math.log(max/4)/Math.LN10)),m=[1,2,2.5,5,10];for(var i=0;i<m.length;i++){if(max/(paso*m[i])<=5){paso*=m[i];break;}}return {paso:paso,tope:Math.ceil(max/paso)*paso};}
  function grafico(tabla){
    var W=760,H=300,ml=70,mr=16,mt=16,mb=30,t=tabla.length,max=0,min=0;
    tabla.forEach(function(r){max=Math.max(max,r.capital,r.aportado);min=Math.min(min,r.capital,r.aportado);});
    var s=escala(max||1),X=function(k){return ml+(t===1?0:k*(W-ml-mr)/(t-1));},Y=function(v){return mt+(1-(v-min)/(s.tope-min))*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Capital acumulado y total aportado por año, en euros">';
    for(var v=0;v<=s.tope+1e-9;v+=s.paso){h+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'" stroke="var(--rejilla)"/><text x="'+(ml-8)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end" font-size="11" fill="var(--texto-3)">'+fmt(v,0)+'</text>';}
    var cada=Math.max(1,Math.ceil(t/8));
    tabla.forEach(function(r,k){if((k+1)%cada===0||k===t-1)h+='<text x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle" font-size="11" fill="var(--texto-3)">'+r.anio+'</text>';});
    [['capital','var(--serie-1)'],['aportado','var(--serie-2)']].forEach(function(p){
      var d='';tabla.forEach(function(r,k){d+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(r[p[0]]).toFixed(1);});
      h+='<path d="'+d+'" fill="none" stroke="'+p[1]+'" stroke-width="2.5" stroke-linejoin="round"/>';
      var u=tabla[t-1];h+='<circle cx="'+X(t-1).toFixed(1)+'" cy="'+Y(u[p[0]]).toFixed(1)+'" r="4" fill="'+p[1]+'"/>';
    });
    return h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-final').textContent=eur(d.capital_final,2);
    $('r-aportado').textContent=eur(d.total_aportado,2);
    $('r-intereses').textContent=eur(d.intereses,2);
    $('r-grafico').innerHTML=grafico(d.tabla);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+eur(r.aportado,2)+'</td><td class="n">'+eur(r.capital,2)+'</td><td class="n">'+eur(r.capital-r.aportado,2)+'</td></tr>';}).join('');
  }
  escuchar('c-',ids,pintar);pintar();
})();
