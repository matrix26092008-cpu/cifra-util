(function(){
  var ids=['favorables_a','posibles_a','favorables_b','posibles_b'],EJ=[2,6,1,2],voz=null;
  parametrosUrl(ids,['que']);
  ids.forEach(function(k,i){if($('c-'+k).value==='')$('c-'+k).value=EJ[i];});
  function por(x){return _formato({style:'percent',maximumFractionDigits:4}).format(x/100);}
  function mcd(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
  function fraccion(k,n){if(!(n<=1e15))return '';var g=mcd(k,n)||1;return fmt(k/g,0)+'/'+fmt(n/g,0);}
  function que(){var r=document.querySelector('input[name="que"]:checked');return r?r.value:'union';}
  function area(e,q){
    var W=640,H=320,x=8,y=8,w=624,h=304,a=e.favorables_a/e.posibles_a,b=e.favorables_b/e.posibles_b,s;
    function caja(px,py,pw,ph,cl,op){return '<rect class="'+cl+'" style="opacity:'+op+'" x="'+px.toFixed(1)+'" y="'+py.toFixed(1)+'" width="'+Math.max(0,pw).toFixed(1)+'" height="'+Math.max(0,ph).toFixed(1)+'"/>';}
    var wa=w*a,hb=h*b,u=q==='union';
    s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+=caja(x,y,wa,hb,'cx-a',1);
    s+=caja(x,y+hb,wa,h-hb,'cx-a',u?0.55:0.2);
    s+=caja(x+wa,y,w-wa,hb,'cx-a',u?0.3:0.1);
    s+='<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="none" stroke="currentColor" opacity="0.4"/>';
    s+='<line class="cx-eje" x1="'+(x+wa).toFixed(1)+'" x2="'+(x+wa).toFixed(1)+'" y1="'+y+'" y2="'+(y+h)+'"/>';
    s+='<line class="cx-eje" x1="'+x+'" x2="'+(x+w)+'" y1="'+(y+hb).toFixed(1)+'" y2="'+(y+hb).toFixed(1)+'"/>';
    $('g-area').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e={que:que()};
    ids.forEach(function(k){var v=$('c-'+k).value;e[k]=v===''?NaN:Number(v);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(e.que==='union'?'res_principal_u':'res_principal_i');
    $('r-principal').textContent=por(d.resultado);
    var total=e.posibles_a*e.posibles_b,ambos=e.favorables_a*e.favorables_b;
    var k=e.que==='union'?e.favorables_a*e.posibles_b+e.favorables_b*e.posibles_a-ambos:ambos;
    $('r-nota').textContent=T(e.que==='union'?'nota_u':'nota_i',{a:por(d.p_a),b:por(d.p_b),i:por(d.p_interseccion),f:fraccion(k,total)});
    ['p_a','p_b','p_no_a','p_no_b','p_interseccion','p_union','p_solo_a','p_solo_b','p_ninguno','p_exactamente_uno'].forEach(function(c){$('r-'+c).textContent=por(d[c]);});
    area(e,e.que);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{u:por(d.p_union),i:por(d.p_interseccion)});},700);
  }
  escuchar('c-',ids,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="que"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['que']);pintar();
})();
