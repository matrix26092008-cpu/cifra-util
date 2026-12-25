(function(){
  var ids=['c','m','M','v','c1','v1','c2','v2'],unis=['uv'],MODOS=['c','m','dc','dv'],voz=null;
  var VE={c:['m','M','v'],m:['c','M','v'],dc:['c1','v1','v2'],dv:['c1','c2','v2']};
  var SALE={c:['mol_L','g_L','n'],m:['m','n','g_L'],dc:['c2','n','factor'],dv:['v1','n','factor']};
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:MODOS[0];}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  /* La dilución solo se ofrece donde el currículo citado la nombra (CFG.dilucion). */
  if(!CFG.dilucion){
    ['dc','dv'].forEach(function(k){$('l-'+k).classList.add('cx-oculto');});
    if(modo().charAt(0)==='d')document.querySelector('input[name="modo"][value="c"]').checked=true;
  }
  function ajustar(){var m=modo();ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',VE[m].indexOf(k)<0);sincronizar(k);});}
  ajustar();
  function u(){var s=$('c-uv');return s.options[s.selectedIndex].text;}
  function con(k,x){
    var un={mol_L:T('u_mol'),g_L:T('u_g'),m:'g',n:'mol',c2:T('u_mol'),v1:u(),factor:''}[k];
    return (k==='factor'?'× ':'')+num(x)+(un?' '+un:'');
  }
  function grafico(m,d){
    var W=320,H=200,x0=40,y0=166,alto=120,b;
    var e=leerCampos('c-',ids);
    $('g-con').parentNode.classList.toggle('cx-oculto',m.charAt(0)!=='d');
    if(m.charAt(0)==='d'){var c1=Number(e.c1);b=[['C₁',c1,num(c1)+' '+T('u_mol'),'cx-a'],['C₂',d.c2,num(d.c2)+' '+T('u_mol'),'cx-a']];}
    else return;
    var max=Math.max(b[0][1],b[1][1]),h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+(W-20)+'" y1="'+y0+'" y2="'+y0+'"/>';
    b.forEach(function(f,i){
      var a=alto*f[1]/max,x=x0+30+i*130;
      h+='<rect class="'+f[3]+'" x="'+x+'" y="'+(y0-a).toFixed(1)+'" width="70" height="'+a.toFixed(1)+'"/>'
        +'<text class="cx-txt-f" x="'+(x+35)+'" y="'+(y0-a-7).toFixed(1)+'" text-anchor="middle">'+escapar(f[2])+'</text>'
        +'<text class="cx-txt" x="'+(x+35)+'" y="'+(y0+18)+'" text-anchor="middle">'+escapar(f[0])+'</text>';
    });
    $('g-con').innerHTML=h+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids.concat(unis));e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal={c:'mol_L',m:'m',dc:'c2',dv:'v1'}[m];
    $('r-etq').textContent=T('r_'+principal);
    $('r-principal').textContent=con(principal,d[principal]);
    $('r-nota').textContent=T('nota_'+m);
    ['mol_L','g_L','m','n','c2','v1','factor'].forEach(function(k){
      var ve=SALE[m].indexOf(k)>=0;$('li-'+k).classList.toggle('cx-oculto',!ve);
      if(ve)$('r-'+k).textContent=con(k,d[k]);
    });
    $('r-formula').textContent=T(m.charAt(0)==='d'?'formula_dil':'formula');
    grafico(m,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('r_'+principal)+': '+con(principal,d[principal])+'.';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
