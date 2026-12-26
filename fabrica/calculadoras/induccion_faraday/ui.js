(function(){
  var ids=['n','b','b1','b2','a','a1','a2','f1','f2','ang','dt'],unis=['ubf','ub1','ub2','uaf','ua1','ua2','uf1','uf2','udt'],todos=ids.concat(unis),voz=null;
  var DE={b:['n','b1','b2','a','ang','dt'],a:['n','b','a1','a2','ang','dt'],f:['n','f1','f2','dt']};
  ids.forEach(iniciarCampo);
  parametrosUrl(todos,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){return document.querySelector('input[name="modo"]:checked').value;}
  function ver(id,si){$(id).classList.toggle('cx-oculto',!si);}
  /* Dos tramos: el flujo pasa de Φ1 a Φ2 en línea recta (arriba) y la fem media es constante (abajo) */
  function grafico(d){
    var W=320,H=230,x0=40,x1=280;
    function panel(y,v1,v2,et){
      var alto=64,max=Math.max(Math.abs(v1),Math.abs(v2)),cero=y+alto/2;
      function Y(v){return cero-(max?v/max:0)*(alto/2);}
      return '<text class="cx-txt" x="0" y="'+(y-10)+'">'+escapar(et)+'</text>'
        +'<line x1="'+x0+'" x2="'+x1+'" y1="'+cero+'" y2="'+cero+'" stroke="var(--cx-suave)" stroke-width="1"/>'
        +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(cero+4)+'" text-anchor="end">0</text>'
        +'<path class="cx-la" d="M'+x0+' '+Y(v1).toFixed(1)+'L'+x1+' '+Y(v2).toFixed(1)+'"/>';
    }
    return '<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +panel(26,d.phi1,d.phi2,T('eje_phi'))+panel(132,d.resultado,d.resultado,T('eje_fem'))
      +'<text class="cx-txt" x="'+x0+'" y="220" text-anchor="middle">0</text><text class="cx-txt" x="'+x1+'" y="220" text-anchor="middle">Δt</text></svg>';
  }
  function pintar(){
    var m=modo();
    ids.forEach(function(k){ver('f-'+k,DE[m].indexOf(k)>=0);});
    var e=leerCampos('c-',todos);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var s=T(d.resultado>0?'positiva':(d.resultado<0?'negativa':'nula'));
    $('r-principal').textContent=num(d.resultado)+' V';
    $('r-nota').textContent=s;
    ['phi1','phi2','dphi'].forEach(function(k){$('r-'+k).textContent=num(d[k])+' Wb';});
    $('r-ndphi').textContent=num(d.ndphi)+' Wb';
    $('g-far').innerHTML=grafico(d);
    $('r-formula').textContent=T(m==='f'?'formula_f':'formula');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.resultado)+' V. '+s;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(todos,['modo']);pintar();
})();
