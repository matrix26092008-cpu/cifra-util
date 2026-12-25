(function(){
  var ids=['a','b','c','d'],voz=null;
  parametrosUrl(ids,['op']);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function op(){var r=document.querySelector('input[name="op"]:checked');return r?r.value:'forma';}
  function n6(v){return _formato({maximumSignificantDigits:6}).format(Math.abs(v)<1e-12?0:v);}
  function binomica(x,y){
    var re=n6(x).replace('-','−');
    if(y===0)return re;
    var i=Math.abs(y)===1?'i':n6(Math.abs(y))+'i';
    if(x===0)return (y<0?'−':'')+i;
    return re+(y<0?' − ':' + ')+i;
  }
  function grafico(vec){
    var W=300,H=300,cx=150,cy=150,R=118,max=0;
    vec.forEach(function(v){max=Math.max(max,Math.abs(v.x),Math.abs(v.y));});
    if(!(max>0))max=1;
    function X(t){return cx+t/max*R;}
    function Y(t){return cy-t/max*R;}
    var h='<svg viewBox="0 0 '+W+' '+H+'" style="max-width:360px" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<line class="cx-eje" x1="10" x2="290" y1="'+cy+'" y2="'+cy+'"/><line class="cx-eje" x1="'+cx+'" x2="'+cx+'" y1="10" y2="290"/>';
    h+='<text class="cx-txt" x="290" y="'+(cy-6)+'" text-anchor="end">Re</text><text class="cx-txt" x="'+(cx+6)+'" y="18">Im</text>';
    h+='<text class="cx-txt" x="'+X(max)+'" y="'+(cy+16)+'" text-anchor="middle">'+escapar(corto(max))+'</text>';
    vec.forEach(function(v){
      var color=v.res?'var(--cx-acento)':'var(--cx-tinta)';
      h+='<line x1="'+cx+'" y1="'+cy+'" x2="'+X(v.x).toFixed(1)+'" y2="'+Y(v.y).toFixed(1)+'" style="stroke:'+color+';stroke-width:'+(v.res?3:1.5)+(v.res?'':';stroke-dasharray:4 3')+'"/>';
      h+='<circle cx="'+X(v.x).toFixed(1)+'" cy="'+Y(v.y).toFixed(1)+'" r="'+(v.res?4.5:3.5)+'" style="fill:'+color+'"/>';
      h+='<text class="cx-txt" x="'+(X(v.x)+(v.x<0?-7:7)).toFixed(1)+'" y="'+(Y(v.y)+(v.y<0?14:-6)).toFixed(1)+'" text-anchor="'+(v.x<0?'end':'start')+'">'+v.n+'</text>';
    });
    $('g-cx').innerHTML=h+'</svg>';
  }
  function pintar(){
    var m=op(),dos=m!=='forma';
    $('bl-c').classList.toggle('cx-oculto',!dos);$('bl-d').classList.toggle('cx-oculto',!dos);
    var e=leerCampos('c-',ids);e.op=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var z=binomica(d.re,d.im),mod=n6(d.modulo),cero=d.arg_grados===null;
    $('r-principal').textContent=z;
    $('r-mod').textContent=mod;
    var g=cero?'':n6(d.arg_grados)+'°',r=cero?'':n6(d.arg_rad)+' rad';
    $('r-arg').textContent=cero?T('sin_arg'):g+' = '+r;
    $('r-trig').textContent=cero?'0':mod+' · (cos '+g+' + i sin '+g+')';
    $('r-nota').textContent=cero?T('nota_cero'):T('nota',{m:mod,g:g});
    var vec=[];
    if(dos){vec.push({x:+e.a,y:+e.b,n:'z₁'},{x:+e.c,y:+e.d,n:'z₂'});}
    vec.push({x:d.re,y:d.im,n:dos?'z':'z₁',res:true});
    grafico(vec);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=z+'. '+$('r-nota').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="op"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['op']);pintar();
})();
