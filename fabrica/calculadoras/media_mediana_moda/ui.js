(function(){
  var ids=['datos'],voz=null,EJ='5; 5; 6; 8; 8; 10; 100';
  parametrosUrl(ids,[]);
  if($('c-datos').value==='')$('c-datos').value=EJ;
  /* Separadores: espacios, saltos de línea y punto y coma. Decimales con coma o punto. */
  function leer(t){
    var p=String(t).split(/[\s;]+/).filter(function(s){return s!=='';}),out=[],i,s;
    for(i=0;i<p.length;i++){
      s=p[i];if(!/^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s))return null;
      out.push(parseFloat(s.replace(',','.')));
    }
    return out;
  }
  function lista(v){return v.map(function(x){return fmt(x,Math.abs(x%1)>0?2:0);}).join(' · ');}
  function puntos(D,d){
    var W=640,ml=28,mr=28,R=7,lo=d.minimo,hi=d.maximo,span=hi-lo,cuenta={},y,s;
    var tope=Math.min(d.frecuencia_moda,8),base=tope*(2*R+1)+22;
    var X=function(v){return span>0?ml+(v-lo)/span*(W-ml-mr):W/2;};
    s='<svg viewBox="0 0 '+W+' '+(base+30)+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+base+'" y2="'+base+'"/>';
    D.slice().sort(function(a,b){return a-b;}).forEach(function(v){
      var kx=String(v);cuenta[kx]=(cuenta[kx]||0)+1;
      y=base-R-(Math.min(cuenta[kx],8)-1)*(2*R+1);
      s+='<circle class="cx-c" cx="'+X(v).toFixed(1)+'" cy="'+y+'" r="'+R+'"/>';
    });
    var xm=X(d.media),xd=X(d.mediana);
    s+='<line class="cx-lb" x1="'+xm.toFixed(1)+'" x2="'+xm.toFixed(1)+'" y1="6" y2="'+base+'"/>';
    s+='<line class="cx-la" x1="'+xd.toFixed(1)+'" x2="'+xd.toFixed(1)+'" y1="6" y2="'+base+'"/>';
    s+='<text class="cx-txt-f" x="'+ml+'" y="'+(base+20)+'" text-anchor="start">'+fmt(lo,Math.abs(lo%1)>0?2:0)+'</text>';
    if(span>0)s+='<text class="cx-txt-f" x="'+(W-mr)+'" y="'+(base+20)+'" text-anchor="end">'+fmt(hi,Math.abs(hi%1)>0?2:0)+'</text>';
    $('g-puntos').innerHTML=s+'</svg>';
  }
  function pintar(){
    var D=leer($('c-datos').value);
    if(D===null){mostrarError('formato');return;}
    var d=detalle({datos:D});
    if(d.error){mostrarError(D.length>500?'demasiados':'datos');return;}
    mostrarError('');
    $('r-media').textContent=fmt(d.media,2);
    $('r-nota').textContent=T('nota_media',{n:d.n,s:fmt(d.suma,2)});
    $('r-mediana').textContent=fmt(d.mediana,2);
    $('e-moda').textContent=T(d.modas.length>1?'res_modas':'res_moda');
    $('r-moda').textContent=d.sin_repetidos?T('sin_moda'):(lista(d.modas)+' ('+T('veces',{f:d.frecuencia_moda})+')');
    $('r-n').textContent=fmt(d.n,0);
    $('r-rango').textContent=fmt(d.minimo,2)+' – '+fmt(d.maximo,2);
    puntos(D,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:fmt(d.media,2),b:fmt(d.mediana,2)});},700);
  }
  $('c-datos').addEventListener('input',pintar);
  iniciarCopiar(ids,[]);pintar();
})();
