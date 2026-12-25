(function(){
  var ids=['datos'],voz=null,EJ='1; 3; 6; 7; 10; 12; 14; 15; 22; 40',ingles=String(CFG.locale).indexOf('en')===0;
  var def=conf('metodo').valor;
  if(def){var r0=document.querySelector('input[name="metodo"][value="'+def+'"]');if(r0)r0.checked=true;}
  parametrosUrl(ids,['metodo']);
  if($('c-datos').value==='')$('c-datos').value=EJ;
  /* En inglés la coma separa datos y el punto es el decimal; en los demás idiomas la coma (o el punto) es el decimal. */
  function leer(t){
    var p=String(t).split(ingles?/[\s;,]+/:/[\s;]+/).filter(function(s){return s!=='';}),out=[],i,s;
    for(i=0;i<p.length;i++){
      s=p[i];if(!/^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s))return null;
      out.push(parseFloat(s.replace(',','.')));
    }
    return out;
  }
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function metodo(){var r=document.querySelector('input[name="metodo"]:checked');return r?r.value:'cdf';}
  function caja(D,d){
    var W=640,H=120,ml=30,mr=30,span=d.maximo-d.minimo,h,X=function(v){return span>0?ml+(v-d.minimo)/span*(W-ml-mr):W/2;};
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<line class="cx-eje" x1="'+X(d.minimo).toFixed(1)+'" x2="'+X(d.q1).toFixed(1)+'" y1="44" y2="44"/><line class="cx-eje" x1="'+X(d.q3).toFixed(1)+'" x2="'+X(d.maximo).toFixed(1)+'" y1="44" y2="44"/>';
    h+='<rect class="cx-b" opacity="0.35" x="'+X(d.q1).toFixed(1)+'" y="20" width="'+Math.max(1,X(d.q3)-X(d.q1)).toFixed(1)+'" height="48"/>';
    [d.minimo,d.maximo].forEach(function(v){h+='<line class="cx-eje" x1="'+X(v).toFixed(1)+'" x2="'+X(v).toFixed(1)+'" y1="32" y2="56"/>';});
    h+='<line class="cx-la" x1="'+X(d.mediana).toFixed(1)+'" x2="'+X(d.mediana).toFixed(1)+'" y1="20" y2="68"/>';
    D.forEach(function(v){h+='<circle class="cx-c" cx="'+X(v).toFixed(1)+'" cy="88" r="4"/>';});
    h+='<text class="cx-txt-f" x="'+ml+'" y="112">'+escapar(num(d.minimo))+'</text><text class="cx-txt-f" x="'+(W-mr)+'" y="112" text-anchor="end">'+escapar(num(d.maximo))+'</text>';
    $('g-caja').innerHTML=h+'</svg>';
  }
  function pintar(){
    var D=leer($('c-datos').value);
    if(D===null){mostrarError('formato');return;}
    var m=metodo(),d=detalle({datos:D,metodo:m});
    if(d.error){mostrarError(D.length>500?'demasiados':'datos');return;}
    mostrarError('');
    $('r-principal').textContent=num(d.ric);
    $('r-nota').textContent=T('nota',{q3:num(d.q3),q1:num(d.q1),r:num(d.ric)});
    $('r-q1').textContent=num(d.q1);$('r-med').textContent=num(d.mediana);$('r-q3').textContent=num(d.q3);
    $('r-min').textContent=num(d.minimo);$('r-max').textContent=num(d.maximo);$('r-n').textContent=fmt(d.n,0);
    $('r-metodo').textContent=T('expl_'+m);
    caja(D,d);
    var v=D.slice().sort(function(a,b){return a-b;});
    $('r-orden').textContent=v.slice(0,40).map(num).join(ingles?', ':'; ')+(v.length>40?' …':'');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{q1:num(d.q1),m:num(d.mediana),q3:num(d.q3),r:num(d.ric)});},700);
  }
  $('c-datos').addEventListener('input',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="metodo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['metodo']);pintar();
})();
