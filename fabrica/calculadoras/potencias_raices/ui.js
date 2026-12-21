(function(){
  var ids=['a','n'],voz=null,SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻'};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'potencia';}
  function config(m){CFG.campos.a=conf('a_'+m);CFG.campos.n=conf('n_'+m);}
  function sup(n){return String(n).replace('-','−').split('').map(function(c){return SUP[c]||(c==='−'?'⁻':c);}).join('');}
  function num(x){
    if(x===0)return '0';
    var ax=Math.abs(x);
    if(ax>=1e15||ax<1e-6){var t=x.toExponential(5).split('e'),m=Number(t[0]);return _formato({maximumFractionDigits:5}).format(m)+' × 10'+sup(parseInt(t[1],10));}
    return _formato({maximumSignificantDigits:10}).format(x);
  }
  function pot(a,k){var b=num(a);return (a<0||!Number.isInteger(a)?'('+b+')':b)+sup(k);}
  parametrosUrl([],['modo']);
  config(modo());ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function etiquetas(m){
    $('l-a').textContent=T(m==='potencia'?'base':'radicando');$('l-n').textContent=T(m==='potencia'?'exponente':'indice');
    $('s-a').setAttribute('aria-label',$('l-a').textContent);$('s-n').setAttribute('aria-label',$('l-n').textContent);
    $('a-n').textContent=T('ayuda_'+m);$('h-graf').textContent=T('graf_'+m);
  }
  function barras(filas){
    var W=640,H=14+filas.length*34,ml=96,mr=110,mx=Math.max.apply(null,filas.map(function(f){return Math.abs(f.v);}))||1,
        s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){
      var y=8+i*34,w=Math.max(2,(W-ml-mr)*Math.abs(f.v)/mx);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(f.etq)+'</text>';
      s+='<rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="22" rx="4"/>';
      s+='<text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+17)+'">'+escapar(num(f.v))+'</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;etiquetas(m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,n=+e.n,r=d.resultado,filas=[],i,k;
    $('f-3').classList.toggle('cx-oculto',m==='potencia');
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=num(r);
    if(m==='potencia'){
      $('r-nota').textContent=pot(a,n)+' = '+num(r);
      var fac=Math.abs(n)>=2&&Math.abs(n)<=8?Array(Math.abs(n)).fill(a<0?'('+num(a)+')':num(a)).join(' × '):'';
      $('e-1').textContent=T('res_expansion');
      $('r-1').textContent=n===0?T('exp_cero'):n===1?T('exp_uno'):n===-1?'1 / '+(a<0?'('+num(a)+')':num(a)):(fac?(n<0?'1 / ('+fac+')':fac):T('exp_muchos',{n:fmt(Math.abs(n),0)}));
      $('e-2').textContent=T('res_cientifica');
      if(r===0)$('r-2').textContent='0';
      else{var t=Math.abs(r).toExponential(5).split('e'),mm=Number(t[0]);$('r-2').textContent=(r<0?'−':'')+_formato({maximumFractionDigits:5}).format(mm)+' × 10'+sup(parseInt(t[1],10));}
      var paso=n>=0?1:-1,tope=Math.min(Math.abs(n),8);
      for(i=0;i<=tope;i++){k=i*paso;filas.push({etq:pot(a,k),v:Math.pow(a,k),clase:Math.pow(a,k)<0?'cx-b':(i===tope?'cx-a':'cx-b')});}
      $('r-voz').textContent='';
      clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_potencia',{a:num(a),n:fmt(n,0),r:num(r)});},700);
    }else{
      var rad=(n===2?'':sup(n))+'√'+num(a);
      $('r-nota').textContent=rad+' = '+num(r)+(d.raiz_entera?'':' ('+T('aprox')+')');
      $('e-1').textContent=T('res_exacta');$('r-1').textContent=T(d.raiz_entera?'si':'no');
      $('e-2').textContent=T('res_entre');$('r-2').textContent=d.raiz_entera?T('ninguno'):fmt(d.inferior,0)+' · '+fmt(d.superior,0);
      $('e-3').textContent=T('res_comprob');$('r-3').textContent=pot(r,n)+' ≈ '+num(d.comprobacion);
      var vi=Math.pow(d.inferior,n),vs=Math.pow(d.superior,n);
      if(!d.raiz_entera)filas.push({etq:pot(d.inferior,n),v:vi,clase:'cx-b'});
      filas.push({etq:T('b_radicando'),v:a,clase:'cx-a'});
      if(!d.raiz_entera)filas.push({etq:pot(d.superior,n),v:vs,clase:'cx-b'});
      clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_raiz',{a:num(a),n:fmt(n,0),r:num(r)});},700);
    }
    barras(filas);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',function(){
    var m=modo();config(m);$('c-a').value='';$('c-n').value='';ids.forEach(iniciarCampo);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
