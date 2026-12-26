(function(){
  var ids=['h','k','r','D','E','F'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'centro';}
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function n6(x){return _formato({maximumFractionDigits:6}).format(Math.abs(x)<5e-7?0:x);}
  function ver(){var m=modo();Array.prototype.forEach.call(document.querySelectorAll('[data-modo]'),function(n){n.classList.toggle('cx-oculto',n.getAttribute('data-modo')!==m);});}
  function binomio(v,c){return n6(c)===n6(0)?v+'²':'('+v+(c>0?' − ':' + ')+n6(Math.abs(c))+')²';}
  function termino(c,v){
    if(n6(c)===n6(0))return '';
    var a=n6(Math.abs(c));if(v&&a===n6(1))a='';
    return (c<0?' − ':' + ')+a+v;
  }
  function grafico(h,k,r){
    var W=320,H=300,R=1.35*r,m=34,esc=(Math.min(W,H)-2*m)/(2*R);
    function X(v){return W/2+(v-h)*esc;}
    function Y(v){return H/2-(v-k)*esc;}
    function f(v){return v.toFixed(1);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(Math.abs(Y(0)-H/2)<H/2-12)s+='<line class="cx-eje" x1="8" x2="'+(W-20)+'" y1="'+f(Y(0))+'" y2="'+f(Y(0))+'"/><text class="cx-txt" x="'+(W-14)+'" y="'+f(Y(0)+4)+'">x</text>';
    if(Math.abs(X(0)-W/2)<W/2-12)s+='<line class="cx-eje" y1="18" y2="'+(H-8)+'" x1="'+f(X(0))+'" x2="'+f(X(0))+'"/><text class="cx-txt" x="'+f(X(0)-3)+'" y="12">y</text>';
    s+='<circle cx="'+f(W/2)+'" cy="'+f(H/2)+'" r="'+f(r*esc)+'" fill="none" style="stroke:var(--cx-acento);stroke-width:2.5"/>';
    s+='<line x1="'+f(W/2)+'" y1="'+f(H/2)+'" x2="'+f(W/2+r*esc)+'" y2="'+f(H/2)+'" stroke="var(--cx-suave)" stroke-width="1.5"/>';
    s+='<circle cx="'+f(W/2)+'" cy="'+f(H/2)+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(W/2-12)+'" y="'+f(H/2-8)+'">C</text>';
    s+='<text class="cx-txt-f" x="'+f(W/2+r*esc/2)+'" y="'+f(H/2+16)+'" text-anchor="middle">r</text>';
    $('g-circ').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.modo=modo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var est=binomio('x',d.h)+' + '+binomio('y',d.k)+' = '+n6(d.r2);
    var gen='x² + y²'+termino(d.D,'x')+termino(d.E,'y')+termino(d.F,'')+' = 0';
    var centro='('+n6(d.h)+T('sep')+n6(d.k)+')';
    var inv=e.modo==='general';
    $('r-etq').textContent=T(inv?'res_etq_general':'res_etq_centro');
    $('r-principal').textContent=inv?est:gen;
    $('r-nota').textContent=inv?T('nota_general',{h:n6(d.h),k:n6(d.k),f:n6(d.F),r2:n6(d.r2),r:n6(d.r)}):T('nota_centro',{d:n6(d.D),e:n6(d.E),f:n6(d.F)});
    $('r-centro').textContent=centro;
    $('r-radio').textContent=n6(d.r);
    $('r-estandar').textContent=est;
    $('r-general').textContent=gen;
    grafico(d.h,d.k,d.r);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:centro,r:n6(d.r)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',function(){ver();pintar();});});
  ver();iniciarCopiar(ids,['modo']);pintar();
})();
