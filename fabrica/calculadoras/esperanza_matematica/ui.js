(function(){
  var ids=['x','p'],voz=null,ingles=String(CFG.locale).indexOf('en')===0;
  parametrosUrl(ids,[]);
  if($('c-x').value===''&&$('c-p').value===''){$('c-x').value='0; 1; 2; 3';$('c-p').value='1/8; 3/8; 3/8; 1/8';}
  /* En inglés la coma separa datos y el punto es el decimal; en los demás idiomas la coma (o el punto) es el decimal. */
  function leer(t){
    var q=String(t).split(ingles?/[\s;,]+/:/[\s;]+/).filter(function(s){return s!=='';}),out=[],i,m,v;
    var n='([-+−]?(?:\\d+(?:[.,]\\d*)?|[.,]\\d+))',re=new RegExp('^'+n+'(?:/'+n+')?$');
    function val(s){return parseFloat(s.replace(',','.').replace('−','-'));}
    for(i=0;i<q.length;i++){
      m=re.exec(q[i]);if(!m)return null;
      v=val(m[1]);if(m[2]!==undefined){if(val(m[2])===0)return null;v/=val(m[2]);}
      out.push(v);
    }
    return out;
  }
  function num(v){return _formato({maximumFractionDigits:6}).format(Math.abs(v)<1e-12?0:v);}
  function grafico(x,p,mu){
    var W=320,H=190,m=28,lo=Math.min.apply(null,x),hi=Math.max.apply(null,x),mx=Math.max.apply(null,p),i,h;
    var X=function(v){return hi>lo?m+(v-lo)/(hi-lo)*(W-2*m):W/2;};
    var ancho=Math.max(3,Math.min(18,(W-2*m)/x.length*0.6)),base=H-m;
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><line stroke="var(--cx-suave)" x1="8" x2="'+(W-8)+'" y1="'+base+'" y2="'+base+'"/>';
    for(i=0;i<x.length;i++){
      var alto=mx>0?(H-2*m)*p[i]/mx:0;
      h+='<rect class="cx-b" x="'+(X(x[i])-ancho/2).toFixed(1)+'" y="'+(base-alto).toFixed(1)+'" width="'+ancho.toFixed(1)+'" height="'+alto.toFixed(1)+'"><title>x = '+escapar(num(x[i]))+': '+escapar(num(p[i]))+'</title></rect>';
    }
    h+='<line class="cx-la" x1="'+X(mu).toFixed(1)+'" x2="'+X(mu).toFixed(1)+'" y1="'+(m-10)+'" y2="'+base+'"/>';
    h+='<text class="cx-txt-f" x="'+X(mu).toFixed(1)+'" y="12" text-anchor="middle">E(X) = '+escapar(num(mu))+'</text>';
    h+='<text class="cx-txt" x="'+X(lo).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+escapar(num(lo))+'</text>';
    if(hi>lo)h+='<text class="cx-txt" x="'+X(hi).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+escapar(num(hi))+'</text>';
    $('g-barras').innerHTML=h+'</svg>';
  }
  function tabla(x,p,d){
    var e='padding:.2rem .4rem;text-align:right',h='<table style="width:100%;border-collapse:collapse;font-size:.88rem"><thead><tr>',i;
    ['x','P(X = x)','x·p','(x − μ)²·p'].forEach(function(c){h+='<th scope="col" style="'+e+'">'+c+'</th>';});
    h+='</tr></thead><tbody>';
    for(i=0;i<x.length;i++)h+='<tr>'+[x[i],p[i],d.productos[i],d.terminos_varianza[i]].map(function(v){return '<td style="'+e+'">'+escapar(num(v))+'</td>';}).join('')+'</tr>';
    h+='</tbody><tfoot><tr><th scope="row" style="'+e+'">Σ</th>'+[d.suma_probabilidades,d.esperanza,d.varianza].map(function(v){return '<td style="'+e+';font-weight:700">'+escapar(num(v))+'</td>';}).join('')+'</tr></tfoot></table>';
    $('g-tabla').innerHTML=h;
  }
  function pintar(){
    var x=leer($('c-x').value),p=leer($('c-p').value);
    if(x===null||p===null){mostrarError('formato');return;}
    var d=detalle({valores:x,probabilidades:p});
    if(d.error){
      mostrarError(d.error);
      if(d.error==='suma')$('c-error').textContent=I18N.err.suma+' Σp = '+num(d.suma)+'.';
      return;
    }
    mostrarError('');
    $('r-principal').textContent=num(d.esperanza);
    $('r-var').textContent=num(d.varianza);$('r-dt').textContent=num(d.desviacion);
    $('r-x2').textContent=num(d.esperanza_cuadrado);$('r-suma').textContent=num(d.suma_probabilidades);
    grafico(x,p,d.esperanza);tabla(x,p,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.esperanza);},700);
  }
  ids.forEach(function(k){$('c-'+k).addEventListener('input',pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
