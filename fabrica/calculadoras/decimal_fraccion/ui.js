(function(){
  var ids=['valor','num','den'],voz=null,SEP=T('sep');
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'decimal';}
  parametrosUrl([],['modo']);
  ['num','den'].forEach(iniciarCampo);$('c-valor').value=conf('valor').valor||'';
  parametrosUrl(ids,['modo']);['num','den'].forEach(sincronizar);
  function loc(s){return s.replace('.',SEP);}
  function frac(n,d){return fmt(n,0)+'/'+fmt(d,0);}
  function visibilidad(m){$('b-valor').classList.toggle('cx-oculto',m!=='decimal');$('b-frac').classList.toggle('cx-oculto',m!=='fraccion');}
  /* barras de partes iguales: una por unidad entera (hasta 4) y una última con la parte fraccionaria */
  function partes(d){
    var W=640,den=d.den,cuenta=Math.min(d.entero+(d.resto>0?1:0),4),ml=8,L=W-16,h=14+Math.max(cuenta,1)*34,s='<svg viewBox="0 0 '+W+' '+h+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',i,k,y,llenas,x;
    if(cuenta===0)cuenta=1;
    for(i=0;i<cuenta;i++){
      y=8+i*34;
      llenas=(i<d.entero)?den:d.resto;
      if(den<=24){
        for(k=0;k<den;k++){x=ml+L*k/den;s+='<rect class="'+(k<llenas?'cx-a':'cx-b')+'" x="'+(x+1).toFixed(1)+'" y="'+y+'" width="'+Math.max(1,L/den-2).toFixed(1)+'" height="22" rx="3"/>';}
      }else{
        s+='<rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+L+'" height="22" rx="4"/>';
        if(llenas>0)s+='<rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+(L*llenas/den).toFixed(1)+'" height="22" rx="4"/>';
      }
    }
    if(d.entero>4)s+='<text class="cx-txt" x="'+ml+'" y="'+(h-2)+'">'+escapar(T('mas_barras',{n:fmt(d.entero,0)}))+'</text>';
    $('g-partes').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;visibilidad(m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var sg=d.negativo?'−':'',fr=sg+frac(d.num<0?-d.num:d.num,d.den),dec=loc(d.decimal).replace('-','−'),
        mixto=(d.entero>0&&d.resto>0)?sg+fmt(d.entero,0)+' '+frac(d.resto,d.den):T('no_mixto');
    $('r-etq').textContent=T(m==='decimal'?'res_fraccion':'res_decimal');
    $('r-principal').textContent=m==='decimal'?(d.den===1?sg+fmt(d.entero,0):fr):dec;
    $('r-nota').textContent=m==='decimal'?(String(e.valor).trim()+' = '+(d.den===1?sg+fmt(d.entero,0):fr)):(sg+frac(Math.abs(+e.num),+e.den)+' = '+dec);
    $('r-1').textContent=d.den===1?sg+fmt(d.entero,0):fr;
    $('r-2').textContent=mixto;
    $('r-3').textContent=dec;
    $('r-4').textContent=d.periodico?T('periodico',{n:fmt(d.long_periodo,0)}):T('exacto');
    $('r-5').textContent=d.mcd>1?fmt(d.mcd,0):T('ya_irred');
    partes(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=m==='decimal'?T('voz_decimal',{v:String(e.valor).trim(),r:d.den===1?sg+fmt(d.entero,0):fr}):T('voz_fraccion',{f:frac(Math.abs(+e.num),+e.den),r:dec});},700);
  }
  ['valor','num','den'].forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
