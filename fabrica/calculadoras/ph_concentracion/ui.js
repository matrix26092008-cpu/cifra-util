(function(){
  var ids=['h','ph','pkw'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'h';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var m=modo();
    $('f-h').classList.toggle('cx-oculto',m!=='h');
    $('f-ph').classList.toggle('cx-oculto',m!=='ph');
    ids.forEach(sincronizar);
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a&&(a>=1e6||a<1e-3)?{notation:'scientific',maximumSignificantDigits:4}:{maximumSignificantDigits:5}).format(x);}
  function p(x){return _formato({maximumFractionDigits:3}).format(Math.abs(x)<5e-4?0:x);}
  function mol(x){return num(x)+' mol/L';}
  function grafico(d,neutro){
    var W=320,H=92,x0=14,x1=W-14,X=function(v){return x0+(Math.max(0,Math.min(14,v))/14)*(x1-x0);},h='',i;
    for(i=0;i<=14;i+=2)h+='<line class="cx-eje" x1="'+X(i)+'" x2="'+X(i)+'" y1="46" y2="56"/><text class="cx-txt" x="'+X(i)+'" y="72" text-anchor="middle">'+i+'</text>';
    $('g-ph').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo')+': pH '+p(d.ph))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="50" y2="50"/>'+h
      +'<line class="cx-eje" x1="'+X(neutro)+'" x2="'+X(neutro)+'" y1="34" y2="56"/>'
      +'<circle class="cx-a" cx="'+X(d.ph)+'" cy="50" r="7"/>'
      +'<text class="cx-txt-f" x="'+Math.max(34,Math.min(W-34,X(d.ph)))+'" y="24" text-anchor="middle">'+escapar('pH '+p(d.ph))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="88">'+escapar(T('acida'))+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="88" text-anchor="end">'+escapar(T('basica'))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var neutro=Number(e.pkw)/2,clase=Math.abs(d.ph-neutro)<0.0075?'neutra':(d.ph<neutro?'acida':'basica');
    var etq=T(m==='h'?'d_ph':'d_h'),cifra=m==='h'?p(d.ph):mol(d.h);
    $('r-etq').textContent=etq;
    $('r-principal').textContent=cifra;
    $('r-nota').textContent=T('dis_'+clase);
    $('r-ph').textContent=p(d.ph);$('r-h').textContent=mol(d.h);$('r-poh').textContent=p(d.poh);$('r-oh').textContent=mol(d.oh);
    grafico(d,neutro);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+cifra+'. '+T('dis_'+clase);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
