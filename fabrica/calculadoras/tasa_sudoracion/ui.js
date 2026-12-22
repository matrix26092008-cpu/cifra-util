(function(){
  var ids=['peso_antes','peso_despues','liquido','orina','duracion'],voz=null,us=I18N.t.imperial==='si';
  /* Libras y onzas líquidas a kg y litros (NIST SP 811, apéndice B) */
  var KG=us?0.45359237:1,L=us?0.0295735295625:1;
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function si(){var e=leerCampos('c-',ids);
    [['peso_antes',KG],['peso_despues',KG],['liquido',L],['orina',L]].forEach(function(p){if(e[p[0]]!=='')e[p[0]]=Number(e[p[0]])*p[1];});return e;}
  function vol(x){return us?fmt(x/L,1)+' fl oz':fmt(x,2)+' L';}
  function barra(d){
    var W=640,H=92,ml=14,mr=14,mn=0,mx=4,X=function(v){return ml+(W-ml-mr)*(Math.max(mn,Math.min(mx,v))-mn)/(mx-mn);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [[0,2,0],[2,mx,1]].forEach(function(s){
      h+='<rect class="'+(s[2]===d.supera?'cx-a':'cx-b')+'" x="'+X(s[0]).toFixed(1)+'" y="30" width="'+(X(s[1])-X(s[0])-2).toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+((X(s[0])+X(s[1]))/2).toFixed(1)+'" y="72" text-anchor="middle">'+escapar(T('cat_'+s[2]))+'</text>';
    });
    h+='<text class="cx-txt" x="'+X(2).toFixed(1)+'" y="88" text-anchor="middle">2 %</text>';
    var m=X(d.perdida_pct);
    h+='<path class="cx-c" d="M'+(m-6).toFixed(1)+' 4 L'+(m+6).toFixed(1)+' 4 L'+m.toFixed(1)+' 16 Z"/><line class="cx-eje" x1="'+m.toFixed(1)+'" x2="'+m.toFixed(1)+'" y1="16" y2="54" style="stroke:currentColor"/>';
    $('g-sud').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(si());
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var t=vol(d.tasa)+'/h',n=T(d.supera?'nota_1':(d.perdida_pct<0?'nota_gana':'nota_0'));
    $('r-cifra').textContent=t;
    $('r-nota').textContent=n;
    $('r-sudor').textContent=vol(d.sudor);
    $('r-perdida').textContent=fmt(d.perdida_pct,1)+' %';
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:t,c:n});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
