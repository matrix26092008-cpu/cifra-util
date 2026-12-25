(function(){
  var ids=['l','f'],unis=['ul','uf'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e7||a<1e-3?{notation:'scientific',maximumSignificantDigits:6}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'l';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ajustar(){
    var m=modo();
    ids.forEach(function(k){var no=k!==m;$('f-'+k).classList.toggle('cx-oculto',no);$('f-u'+k).classList.toggle('cx-oculto',no);sincronizar(k);});
  }
  ajustar();
  function grafico(d){
    var W=320,H=170,x0=46,x1=308,y0=14,y1=134,a=100,b=1000,i,l,pts=[];
    function X(v){return x0+(v-a)/(b-a)*(x1-x0);}
    function Y(v){return y1-v/13*(y1-y0);}
    for(i=0;i<=90;i++){l=a+(b-a)*i/90;pts.push(X(l).toFixed(1)+','+Y(H_PL*C_LUZ/(l*1e-9)/E_EL).toFixed(1));}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    [0,4,8,12].forEach(function(v){h+='<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+Y(v)+'" y2="'+Y(v)+'"/><text class="cx-txt" x="'+(x0-6)+'" y="'+(Y(v)+4)+'" text-anchor="end">'+v+' eV</text>';});
    [100,400,700,1000].forEach(function(v){h+='<text class="cx-txt" x="'+X(v)+'" y="'+(y1+16)+'" text-anchor="'+(v===1000?'end':'middle')+'">'+v+' nm</text>';});
    h+='<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>';
    if(d.l_nm>=a&&d.l_nm<=b)h+='<circle class="cx-a" cx="'+X(d.l_nm).toFixed(1)+'" cy="'+Y(d.ev).toFixed(1)+'" r="5"/>';
    else h+='<text class="cx-txt-f" x="'+((x0+x1)/2)+'" y="'+(y0+20)+'" text-anchor="middle">'+escapar(T('fuera'))+'</text>';
    $('g-foton').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids.concat(unis));e.modo=modo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.ev)+' eV';
    $('r-nota').textContent=T('e_j')+': '+num(d.j)+' J';
    $('r-j').textContent=num(d.j)+' J';
    $('r-f').textContent=num(d.f_thz)+' THz';
    $('r-l').textContent=num(d.l_nm)+' nm';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.ev)+' eV, '+num(d.j)+' J';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
