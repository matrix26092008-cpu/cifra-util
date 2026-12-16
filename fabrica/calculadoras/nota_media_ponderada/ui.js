(function(){
  var k,NF=6,voz=null,ids=['peso_examen','objetivo'],EJN=['6','7','','','',''],EJP=['30','30','','','',''];
  var fs='';for(var i=1;i<=NF;i++){fs+='<div class="cx-fila2"><div class="cx-campo"><label for="c-nota'+i+'">'+escapar(T('nota_n',{n:i}))+'</label><div class="cx-entrada"><input id="c-nota'+i+'" type="number" inputmode="decimal" min="0" max="10" step="any"></div></div>'
    +'<div class="cx-campo"><label for="c-peso'+i+'">'+escapar(T('peso_n',{n:i}))+'</label><div class="cx-entrada"><input id="c-peso'+i+'" type="number" inputmode="decimal" min="0" step="any"></div></div></div>';}
  $('b-filas').innerHTML=fs;
  var todos=ids.slice();for(i=1;i<=NF;i++){todos.push('nota'+i);todos.push('peso'+i);}
  iniciarCampo('objetivo');iniciarCampo('peso_examen');
  for(i=1;i<=NF;i++){$('c-nota'+i).value=EJN[i-1];$('c-peso'+i).value=EJP[i-1];}
  parametrosUrl(todos,['modo']);sincronizar('objetivo');
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'necesaria';}
  function lee(x){return x===''?NaN:Number(x);}
  function barras(N,P,d,m){
    var W=640,fila=30,ml=130,mr=70,n=N.length,H=(n+1)*fila+10,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',k,w,y;
    for(k=0;k<n;k++){y=k*fila+6;w=(W-ml-mr)*N[k]/10;
      s+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+escapar(T('nota_n',{n:k+1}))+' ('+fmt(P[k],P[k]%1?1:0)+')</text><rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+15)+'">'+fmt(N[k],2)+'</text>';}
    y=n*fila+6;w=(W-ml-mr)*d.media/10;
    s+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+escapar(T('media'))+'</text><rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+15)+'">'+fmt(d.media,2)+'</text>';
    $('g-notas').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),N=[],P=[],k,a,b;
    $('b-examen').classList.toggle('cx-oculto',m!=='necesaria');
    for(k=1;k<=NF;k++){a=$('c-nota'+k).value;b=$('c-peso'+k).value;
      if(a===''&&b==='')continue;
      if(a===''||b===''){mostrarError('fila');return;}
      N.push(lee(a));P.push(lee(b));}
    var d=detalle({modo:m,notas:N,pesos:P,peso_examen:lee($('c-peso_examen').value),objetivo:lee($('c-objetivo').value)});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-media').textContent=fmt(d.media,2)+' / 10';
    $('r-pesos').textContent=fmt(d.suma_pesos,2);
    if(m==='media'){
      $('e-principal').textContent=T('res_media');
      $('r-principal').innerHTML=fmt(d.media,2)+'<small>/ 10</small>';
      $('r-nota').textContent=T('nota_media',{n:N.length});
    }else{
      $('e-principal').textContent=T('res_necesaria');
      $('r-principal').innerHTML=fmt(d.necesaria,2)+'<small>/ 10</small>';
      $('r-nota').textContent=d.ya_conseguido?T('nota_ya'):(d.alcanzable?T('nota_ok',{o:fmt(d.objetivo,2)}):T('nota_imposible',{x:fmt(d.necesaria_bruta,2)}));
    }
    barras(N,P,d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=m==='media'?T('voz_media',{v:fmt(d.media,2)}):T('voz_necesaria',{v:fmt(d.necesaria,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  for(k=1;k<=NF;k++){$('c-nota'+k).addEventListener('input',pintar);$('c-peso'+k).addEventListener('input',pintar);}
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(todos,['modo']);pintar();
})();
