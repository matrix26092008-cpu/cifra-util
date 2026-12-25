(function(){
  var ids=['r1','r2','r3','r4','r5','r6'],voz=null;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['conexion','n']);
  function ajustar(){var n=+radio('n');ids.forEach(function(k,j){$('f-'+k).classList.toggle('cx-oculto',j>=n);sincronizar(k);});}
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(x){return num(x)+' Ω';}
  function caja(x,y,t){return '<rect x="'+x+'" y="'+y+'" width="34" height="14" fill="none" class="cx-la"/><text class="cx-txt" x="'+(x+17)+'" y="'+(y-4)+'" text-anchor="middle">'+t+'</text>';}
  function cable(x1,y1,x2,y2){return '<line class="cx-eje" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'"/>';}
  function esquema(tipo,n){
    var W=320,h='',j,H;
    if(tipo==='serie'){
      H=60;var paso=300/n;
      for(j=0;j<n;j++){var x=10+j*paso+(paso-34)/2;h+=cable(10+j*paso,35,x,35)+caja(x,28,'R'+(j+1))+cable(x+34,35,10+(j+1)*paso,35);}
    }else{
      H=20+n*30;
      h+=cable(70,27,70,27+(n-1)*30)+cable(250,27,250,27+(n-1)*30)+cable(10,H/2,70,H/2)+cable(250,H/2,310,H/2);
      for(j=0;j<n;j++){var y=27+j*30;h+=cable(70,y,143,y)+caja(143,y-7,'R'+(j+1))+cable(177,y,250,y);}
    }
    $('g-res').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_'+tipo))+'">'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.conexion=radio('conexion');e.n=radio('n');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var k=e.conexion,otra=k==='serie'?'paralelo':'serie';
    $('r-etq').textContent=T('res_'+k);
    $('r-principal').textContent=con(d.resultado);
    $('r-nota').textContent=T('res_'+otra)+': '+con(d[otra]);
    $('r-serie').textContent=con(d.serie);
    $('r-paralelo').textContent=con(d.paralelo);
    esquema(k,d.n);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+k)+': '+con(d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="conexion"],input[name="n"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['conexion','n']);pintar();
})();
