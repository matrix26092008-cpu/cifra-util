(function(){
  var ids=['n1','d1','n2','d2'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['operacion']);ids.forEach(sincronizar);
  function op(){var r=document.querySelector('input[name="operacion"]:checked');return r?r.value:'simplificar';}
  function ent(x){return fmt(x,0);}
  function fr(n,d){return d===1?ent(n):ent(n)+'/'+ent(d);}
  function dec(x){return _formato({maximumFractionDigits:6}).format(x);}
  function barras(filas){
    var W=640,H=34+filas.length*44,ml=130,mr=90,vals=filas.map(function(f){return f.v;}),
        lo=Math.min.apply(null,vals.concat([0])),hi=Math.max.apply(null,vals.concat([1])),rango=(hi-lo)||1,
        X=function(v){return ml+(W-ml-mr)*(v-lo)/rango;},x0=X(0),x1=X(1),
        s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line class="cx-eje" x1="'+x0.toFixed(1)+'" x2="'+x0.toFixed(1)+'" y1="4" y2="'+(H-22)+'"/>';
    s+='<line class="cx-lb" x1="'+x1.toFixed(1)+'" x2="'+x1.toFixed(1)+'" y1="4" y2="'+(H-22)+'"/>';
    s+='<text class="cx-txt" x="'+x0.toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">0</text>';
    s+='<text class="cx-txt" x="'+x1.toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">1</text>';
    filas.forEach(function(f,i){
      var y=10+i*44,xa=X(f.v),xi=Math.min(x0,xa),w=Math.max(2,Math.abs(xa-x0));
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text>';
      s+='<rect class="'+(f.clase||'cx-a')+'" x="'+xi.toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/>';
      s+='<text class="cx-txt-f" x="'+(W-8)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.txt)+'</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=op(),e=leerCampos('c-',ids);e.operacion=m;
    Array.prototype.forEach.call(document.querySelectorAll('[data-modos]'),function(el){el.classList.toggle('cx-oculto',el.getAttribute('data-modos').split(' ').indexOf(m)<0);});
    var s=m==='simplificar';
    $('l-n1').textContent=T(s?'num':'num1');$('l-d1').textContent=T(s?'den':'den1');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var r=fr(d.numerador,d.denominador),a=fr(+e.n1,+e.d1),b=s?'':fr(+e.n2,+e.d2);
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=r;
    $('r-nota').textContent=T('nota_'+m,{a:a,b:b,m:ent(d.mcd),r:r});
    $('r-decimal').textContent=dec(d.decimal);
    $('r-mixto').textContent=(d.es_entero||d.resto===0||Math.abs(d.numerador)<d.denominador)?T('sin_mixto'):((d.numerador<0?'−':'')+ent(Math.abs(d.entero))+' '+ent(d.resto)+'/'+ent(d.denominador));
    $('r-mcd').textContent=ent(d.mcd);
    $('r-sin').textContent=fr(d.sin_simplificar_num,d.sin_simplificar_den);
    var f=[];
    f.push({etq:T(s?'b_orig':'b_f1'),v:(+e.n1)/(+e.d1),txt:a,clase:'cx-b'});
    if(!s)f.push({etq:T('b_f2'),v:(+e.n2)/(+e.d2),txt:b,clase:'cx-b'});
    f.push({etq:T(s?'b_simp':'b_res'),v:d.decimal,txt:r});
    barras(f);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:r});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="operacion"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['operacion']);pintar();
})();
