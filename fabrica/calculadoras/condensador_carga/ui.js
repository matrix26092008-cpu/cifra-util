(function(){
  var ids=['c','q','v','c1','c2','c3','c4'],todos=ids.concat(['uc','uq','uk','n']),voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'cv';}
  ids.forEach(iniciarCampo);
  parametrosUrl(todos,['modo']);
  ids.forEach(sincronizar);
  if(!CFG.asociacion){
    ['serie','paralelo'].forEach(function(m){$('m-'+m).classList.add('cx-oculto');});
    if(modo()==='serie'||modo()==='paralelo')document.querySelector('input[name="modo"][value="cv"]').checked=true;
  }
  function num(x){var a=Math.abs(x);return _formato(a>=1e6||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  /* x en la unidad base (F, C, J): elige el prefijo */
  function si(x,u){
    var p=[[1,''],[1e-3,'m'],[1e-6,'µ'],[1e-9,'n'],[1e-12,'p']],i=0;
    while(i<p.length-1&&x<p[i][0]*(1-1e-9))i++;
    return num(x/p[i][0])+' '+p[i][1]+u;
  }
  function grafico(d){
    /* Recta Q = C·V; el área bajo ella hasta V es la energía */
    var x0=34,y0=150,x1=300,y1=30,mx=(x0+x1)/2,my=(y0+y1)/2;
    $('g-cond').innerHTML='<svg viewBox="0 0 320 180" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<polygon class="cx-a" opacity="0.18" points="'+x0+','+y0+' '+mx+','+my+' '+mx+','+y0+'"/>'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'"/><circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+14)+'">'+escapar(num(d.v)+' V · '+si(d.q_uc*1e-6,'C'))+'</text>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(y0-10)+'">'+escapar('E = '+si(d.e_mj*1e-3,'J'))+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+18)+'" text-anchor="end">V</text><text class="cx-txt" x="'+x0+'" y="'+(y1-10)+'">Q</text></svg>';
  }
  function pintar(){
    var m=modo(),multi=m==='serie'||m==='paralelo',e=leerCampos('c-',todos),n=+e.n;e.modo=m;
    if(multi)e.uc=e.uk;
    var ver={c:m==='cv'||m==='qc',q:m==='qv'||m==='qc',v:m!=='qc',n:multi,uk:multi};
    for(var i=1;i<=4;i++)ver['c'+i]=multi&&i<=n;
    for(var k in ver)$('f-'+k).classList.toggle('cx-oculto',!ver[k]);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var C=si(d.c_uf*1e-6,'F'),Q=si(d.q_uc*1e-6,'C'),V=num(d.v)+' V',E=si(d.e_mj*1e-3,'J');
    var etq=T(m==='cv'?'res_q':(m==='qv'?'res_c':(m==='qc'?'res_v':'res_eq'))),principal=m==='cv'?Q:(m==='qc'?V:C);
    $('r-etq').textContent=etq;
    $('r-principal').textContent=principal;
    $('r-nota').textContent=T('res_e')+': '+E;
    $('l-c').textContent=T(multi?'res_eq':'res_c');
    $('r-c').textContent=C;$('r-q').textContent=Q;$('r-v').textContent=V;$('r-e').textContent=E;
    var h='';
    if(multi)for(var j=1;j<=n;j++)h+='<li><span>'+escapar(T(m==='serie'?'en_serie':'en_paralelo',{n:j}))+'</span><b>'+escapar(m==='serie'?num(d['u'+j])+' V':si(d['q'+j+'_uc']*1e-6,'C'))+'</b></li>';
    $('r-lista').innerHTML=h;
    $('r-formula').textContent=T(m==='serie'?'formula_serie':(m==='paralelo'?'formula_paralelo':'formula'));
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+principal+'. '+T('res_e')+': '+E;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',['uc','uq','uk','n'],pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(todos,['modo']);pintar();
})();
