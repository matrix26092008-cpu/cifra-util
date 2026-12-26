(function(){
  var ids=['lados','angulos'],voz=null,soloTri=T('solo_triangulo')==='1';
  parametrosUrl(ids,[]);
  if($('c-angulos').value==='')$('c-angulos').value=T('ejemplo_angulos');
  iniciarCampo('lados');sincronizar('lados');
  if(soloTri){$('c-lados').value=3;$('f-lados').classList.add('cx-oculto');}
  var punto=CFG.locale.indexOf('en')===0;
  function leer(t){
    var p=String(t).split(punto?/[\s;,°]+/:/[\s;°]+/).map(function(s){return s.replace(/,+$/,'');}).filter(function(s){return s!=='';});
    return p.map(function(s){return /^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s)?parseFloat(s.replace(',','.')):NaN;});
  }
  function g(x){return _formato({maximumFractionDigits:4}).format(x)+'°';}
  function figura(e,d,A){
    var n=+e.lados,W=300,H=210,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">',P=[],i;
    var trazo='fill="none" stroke="var(--cx-suave)" stroke-width="2"';
    if(n===3){
      /* triángulo con su forma: base de longitud 1 entre los vértices 1 y 2 */
      var a=A[0]*Math.PI/180,b=A[1]*Math.PI/180,l=Math.sin(b)/Math.sin(a+b);
      P=[[0,0],[1,0],[l*Math.cos(a),l*Math.sin(a)]];
      var xs=P.map(function(p){return p[0];}),x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),alto=Math.max(P[2][1],1e-9);
      var k=Math.min((W-80)/(x1-x0),(H-60)/alto),ox=(W-k*(x1-x0))/2,oy=(H+k*alto)/2;
      var Q=P.map(function(p){return [ox+(p[0]-x0)*k,oy-p[1]*k];});
      h+='<polygon '+trazo+' points="'+Q.map(function(q){return q[0].toFixed(1)+','+q[1].toFixed(1);}).join(' ')+'"/>';
      var txt=[g(A[0]),g(A[1]),g(d.angulo_falta)],pos=[[Q[0][0]-4,Q[0][1]+17,'end'],[Q[1][0]+4,Q[1][1]+17,'start'],[Q[2][0],Q[2][1]-8,'middle']];
      for(i=0;i<3;i++)h+='<text class="cx-txt-f" text-anchor="'+pos[i][2]+'" x="'+pos[i][0].toFixed(1)+'" y="'+pos[i][1].toFixed(1)+'"'+(i===2?' style="fill:var(--cx-acento)"':'')+'>'+txt[i]+'</text>';
      $('g-pie').textContent='';
    }else{
      for(i=0;i<n;i++){var t=-Math.PI/2+2*Math.PI*i/n;P.push([W/2+95*Math.cos(t),H/2+95*Math.sin(t)]);}
      h+='<polygon '+trazo+' points="'+P.map(function(q){return q[0].toFixed(1)+','+q[1].toFixed(1);}).join(' ')+'"/>';
      for(i=2;i<n-1;i++)h+='<line stroke="var(--cx-acento)" stroke-width="1.5" stroke-dasharray="4 3" x1="'+P[0][0].toFixed(1)+'" y1="'+P[0][1].toFixed(1)+'" x2="'+P[i][0].toFixed(1)+'" y2="'+P[i][1].toFixed(1)+'"/>';
      $('g-pie').textContent=T('pie_esquema',{t:d.triangulos,s:g(d.suma)});
    }
    $('g-figura').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.angulos=leer(e.angulos);
    var d=detalle(e);
    if(d.error){
      mostrarError(d.error);
      if(d.error==='cuantos')$('c-error').textContent=T('err_cuantos',{k:+e.lados-1,h:e.angulos.length});
      return;
    }
    mostrarError('');
    $('r-principal').textContent=g(d.angulo_falta);
    $('r-nota').textContent=g(d.suma)+' − ('+e.angulos.map(g).join(' + ')+') = '+g(d.angulo_falta);
    $('r-suma').textContent=g(d.suma);
    $('r-conocidos').textContent=g(d.suma_conocidos);
    $('r-exterior').textContent=d.exterior===null?T('sin_exterior'):g(d.exterior);
    figura(e,d,e.angulos);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-nota').textContent;},700);
  }
  ligarCampo('lados',pintar);$('c-angulos').addEventListener('input',pintar);
  iniciarCopiar(ids,[]);pintar();
})();
