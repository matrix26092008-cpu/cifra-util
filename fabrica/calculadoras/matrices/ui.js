(function(){
  var ids=[],i,j,voz=null;
  for(i=1;i<=3;i++)for(j=1;j<=3;j++)ids.push('a'+i+j);
  parametrosUrl(ids,['n']);ids.forEach(iniciarCampo);
  function orden(){var r=document.querySelector('input[name="n"]:checked');return r?+r.value:3;}
  function num(v){return v!==0&&Math.abs(v)<1e-6?_formato({notation:'scientific',maximumSignificantDigits:4}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  function rejilla(n){
    $('m-rejilla').style.gridTemplateColumns='repeat('+n+',minmax(0,1fr))';
    ids.forEach(function(k){$('c-'+k).style.display=(+k[1]>n||+k[2]>n)?'none':'';});
  }
  function pintar(){
    var n=orden();rejilla(n);
    var e=leerCampos('c-',ids);e.n=n;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.det);
    $('r-nota').textContent=T(d.invertible?'nota_si':'nota_no');
    var h='';
    if(d.invertible){
      h='<table class="num" style="margin:0 auto;border-left:2px solid currentColor;border-right:2px solid currentColor;border-collapse:collapse">';
      for(var f=1;f<=n;f++){h+='<tr>';for(var c=1;c<=n;c++)h+='<td style="padding:4px 10px;text-align:right">'+escapar(num(d['i'+f+c]))+'</td>';h+='</tr>';}
      h+='</table>';
    }else h='<p>'+escapar(T('sin_inversa'))+'</p>';
    $('r-inv').innerHTML=h;
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.det)+'. '+T(d.invertible?'nota_si':'nota_no');},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="n"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['n']);pintar();
})();
