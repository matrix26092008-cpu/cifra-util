(function(){
  var ids=['p'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  /* En los idiomas con punto decimal, la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
  var sup=['','','²','³','⁴'];
  function ent(v){return (v<0?'−':'')+Math.abs(v);}
  function frac(f){return ent(f[0])+(f[1]===1?'':'/'+f[1]);}
  function pol(c){
    var s='',g=c.length-1;
    c.forEach(function(v,i){
      if(v===0)return;
      var k=g-i,a=Math.abs(v),m=(a===1&&k>0)?'':String(a),x=k===0?'':'x'+sup[k];
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+m+x;
    });
    return s||'0';
  }
  function factorizado(d){
    var s=d.contenido===1?'':d.contenido===-1?'−':ent(d.contenido);
    var esX=function(f){return f[0].length===2&&f[0][0]===1&&f[0][1]===0;};
    d.factores.filter(esX).concat(d.factores.filter(function(f){return !esX(f);})).forEach(function(f){
      var x=esX(f)?'x':'('+pol(f[0])+')';
      s+=x+sup[f[1]];
    });
    return s;
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles)e.p=e.p.replace(/,/g,' ');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var raices=d.raices.length?'x = '+d.raices.map(frac).join('; '):T('ninguna'),fact=factorizado(d);
    $('r-raices').textContent=raices;
    $('r-fact').textContent=fact;
    var notas=[];
    d.factores.forEach(function(f){
      if(f[1]>1&&f[0].length===2)notas.push(T('multiple',{x:frac([-f[0][1],f[0][0]]),m:f[1]}));
    });
    d.factores.forEach(function(f){
      var c=f[0];
      if(c.length===3){
        var disc=c[1]*c[1]-4*c[0]*c[2];
        if(disc<0)notas.push(T('sin_reales',{f:pol(c)}));
        else{
          var r=[(-c[1]-Math.sqrt(disc))/(2*c[0]),(-c[1]+Math.sqrt(disc))/(2*c[0])];
          notas.push(T('irracionales',{f:pol(c),r:r.map(function(v){return 'x ≈ '+_formato({maximumFractionDigits:4}).format(v);}).join('; ')}));
        }
      }else if(c.length>3)notas.push(T('irreducible',{f:pol(c)}));
    });
    $('r-nota').textContent=notas.join(' ');
    $('r-p').textContent=pol(d.coeficientes);
    $('r-n').textContent=String(d.n_racionales);
    var cand=d.candidatas.slice(0,40).map(frac).join('; ');
    $('r-cand').textContent=d.candidatas.length?cand+(d.candidatas.length>40?'; …':''):'—';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{r:raices,f:fact});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
