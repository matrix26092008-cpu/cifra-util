(function(){
  var ids=['numero','origen','destino'],voz=null;
  ids.forEach(function(k){if($('c-'+k).value===''||k!=='numero')$('c-'+k).value=conf(k).valor;});
  parametrosUrl(ids,[]);
  function grupos(s,n){var r='';while(s.length>n){r=' '+s.slice(-n)+r;s=s.slice(0,-n);}return s+r;}
  function ver(s,b){return b===2?grupos(s,4):b===10?fmt(+s,0):s;}
  function tabla(cab,filas){
    return '<div style="overflow-x:auto"><table><thead><tr>'+cab.map(function(c){return '<th scope="col">'+escapar(c)+'</th>';}).join('')+
      '</tr></thead><tbody>'+filas.map(function(f){return '<tr>'+f.map(function(c){return '<td class="num">'+escapar(c)+'</td>';}).join('')+'</tr>';}).join('')+'</tbody></table></div>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var o=d.origen,z=d.destino;
    $('r-etq').textContent=T('res',{b:T('b'+z)});
    $('r-principal').textContent=ver(d.resultado,z);
    $('r-nota').textContent=T('nota',{n:ver(d.entrada_normalizada,o),o:String(o),r:ver(d.resultado,z),d:String(z)});
    $('r-bin').textContent=grupos(d.binario,4);$('r-oct').textContent=d.octal;
    $('r-dec').textContent=fmt(d.decimal,0);$('r-hex').textContent=d.hexadecimal;
    $('g-suma').innerHTML=o===10?'':'<h3>'+escapar(T('paso_suma'))+'</h3>'+tabla([T('col_cifra'),T('col_potencia'),T('col_producto')],
      d.terminos.map(function(t){return [t.cifra+(t.valor>9?' = '+t.valor:''),o+'^'+t.exponente,t.valor+' × '+o+'^'+t.exponente+' = '+fmt(t.producto,0)];}))+
      '<p class="cx-ayuda">'+escapar(T('total',{n:fmt(d.decimal,0)}))+'</p>';
    $('g-div').innerHTML=z===10?'':'<h3>'+escapar(T('paso_div',{b:String(z)}))+'</h3>'+tabla([T('col_division'),T('col_cociente'),T('col_resto')],
      d.divisiones.map(function(v){return [fmt(v.dividendo,0)+' ÷ '+z,fmt(v.cociente,0),v.resto+(v.resto>9?' = '+v.cifra:'')];}))+
      '<p class="cx-ayuda">'+escapar(T('leer',{r:ver(d.resultado,z)}))+'</p>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:d.resultado,b:T('b'+z)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
