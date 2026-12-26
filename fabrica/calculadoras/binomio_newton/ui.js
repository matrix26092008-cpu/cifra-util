(function(){
  var ids=['a','b','n','k'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function num(v){var x=Math.abs(v);return x!==0&&(x>=1e13||x<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sup=['','','²','³','⁴','⁵','⁶','⁷','⁸','⁹','¹⁰'];
  function pol(c){
    var s='',g=c.length-1;
    c.forEach(function(v,i){
      if(v===0)return;
      var k=g-i,x=Math.abs(v),m=(x===1&&k>0)?'':num(x),p=k===0?'':'x'+sup[k];
      if(m&&p&&m.indexOf('E')>=0)m='('+m+')';
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+m+p;
    });
    return s||'0';
  }
  function exp(m){return String(m).split('').map(function(c){return '⁰¹²³⁴⁵⁶⁷⁸⁹'.charAt(+c);}).join('');}
  function par(v){return v<0?'(−'+num(-v)+')':num(v);}
  function triangulo(n,k){
    var dx=56,dy=26,W=Math.max(360,(n+1)*dx+8),H=(n+1)*dy+8,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var m=0;m<=n;m++){
      var f=filaBin(m);
      for(var i=0;i<=m;i++){
        var x=W/2+(i-m/2)*dx,y=20+m*dy,sel=m===n&&i===k;
        if(m===n)h+='<rect x="'+(x-25)+'" y="'+(y-16)+'" width="50" height="22" rx="5" style="fill:'+(sel?'var(--cx-acento)':'none')+';stroke:var(--cx-acento);stroke-width:1"/>';
        h+='<text class="cx-txt" x="'+x+'" y="'+y+'" text-anchor="middle"'+(sel?' style="fill:#fff;font-weight:700"':'')+'>'+f[i]+'</text>';
      }
    }
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,n=+e.n,k=+e.k,dp=pol(d.coeficientes);
    var base='('+(a===1?'':a===-1?'−':num(a))+'x'+(b<0?' − '+num(-b):' + '+num(b))+')';
    var expo=n===1?'':n===0?'⁰':sup[n];
    $('r-d').textContent=dp;
    $('r-nota').textContent=base+expo;
    $('r-etq-c').textContent=T('res_coef',{k:k});$('r-vc').textContent=num(d.coeficiente);
    $('r-calc').textContent=d.binomial+' × '+par(a)+exp(k)+' × '+par(b)+exp(n-k);
    $('r-suma').textContent=num(d.suma);
    $('r-fila').textContent=d.fila.join('  ');
    triangulo(n,k);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{d:dp,k:k,c:num(d.coeficiente)});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
