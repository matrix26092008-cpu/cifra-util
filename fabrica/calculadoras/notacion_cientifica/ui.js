(function(){
  var ids=['valor','mantisa','exponente'],voz=null,SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'};
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'a_cientifica';}
  function sup(n){return (n<0?'⁻':'')+String(Math.abs(n)).split('').map(function(c){return SUP[c];}).join('');}
  var SEP=fmt(1.1,1).charAt(1);
  function entero(s){return _formato({useGrouping:true,maximumFractionDigits:0}).format(BigInt(s));}
  function plano(d){
    var dig=d.digitos,k=d.exponente,sg=d.valor<0?'−':'',ent,fra='';
    if(k>=0){if(dig.length-1<=k){ent=dig+new Array(k-(dig.length-1)+1).join('0');}else{ent=dig.slice(0,k+1);fra=dig.slice(k+1);}}
    else{ent='0';fra=new Array(-k).join('0')+dig;}
    return sg+entero(ent)+(fra?SEP+fra:'');
  }
  function mant(d){return (d.valor<0?'−':'')+d.digitos.charAt(0)+(d.digitos.length>1?SEP+d.digitos.slice(1):'');}
  function regla(d){
    var W=640,H=92,ml=30,mr=30,k=d.exponente,dec=[k-1,k,k+1,k+2],ancho=W-ml-mr,
        X=function(l){return ml+ancho*(l-(k-1))/3;},lv=Math.log(Math.abs(d.valor))/Math.LN10,xv=X(lv),
        s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="56" y2="56"/>';
    dec.forEach(function(e){var x=X(e);s+='<line class="cx-eje" x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="50" y2="62"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="80" text-anchor="middle">10'+sup(e)+'</text>';});
    s+='<line class="cx-lb" x1="'+xv.toFixed(1)+'" x2="'+xv.toFixed(1)+'" y1="26" y2="56"/><circle class="cx-a" cx="'+xv.toFixed(1)+'" cy="56" r="6"/>';
    s+='<text class="cx-txt-f" x="'+Math.min(W-mr-40,Math.max(ml+40,xv)).toFixed(1)+'" y="18" text-anchor="middle">'+escapar(mant(d)+' × 10'+sup(k))+'</text>';
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    Array.prototype.forEach.call(document.querySelectorAll('[data-modos]'),function(el){el.classList.toggle('cx-oculto',el.getAttribute('data-modos').split(' ').indexOf(m)<0);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var c=mant(d)+' × 10'+sup(d.exponente),p=plano(d);
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=m==='a_cientifica'?c:p;
    $('r-nota').textContent=p+' = '+c;
    $('r-decimal').textContent=p;$('r-mantisa').textContent=mant(d);$('r-exponente').textContent=fmt(d.exponente,0);$('r-cifras').textContent=fmt(d.cifras,0);
    regla(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:p,m:mant(d),k:fmt(d.exponente,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
