(function(){
  var ids=['k','vel','a','b','m','n','a1','v1','a2','v2'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e6||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'v';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  /* Donde el currículo citado solo nombra la ley de orden 1 (CFG.solo1): v = k·[A], sin determinación de órdenes. */
  if(CFG.solo1){
    $('l-orden').classList.add('cx-oculto');
    if(modo()==='orden')document.querySelector('input[name="modo"][value="v"]').checked=true;
    $('c-m').value=1;$('c-n').value=0;
  }
  function ajustar(){
    var m=modo(),n=Number($('c-n').value);
    var ve={k:m==='v',vel:m==='k',a:m!=='orden',b:m!=='orden'&&n!==0,a1:m==='orden',v1:m==='orden',a2:m==='orden',v2:m==='orden'};
    for(var k in ve){$('f-'+k).classList.toggle('cx-oculto',!ve[k]);}
    $('f-ordenes').classList.toggle('cx-oculto',m==='orden'||!!CFG.solo1);
    ids.forEach(sincronizar);
  }
  ajustar();
  function uk(p){return T('u_k'+p);}
  function grafico(e,d){
    var W=360,H=200,x0=34,y0=170,L=300,A=140,mm=Number(e.m),nn=Number(e.n),a=Number(e.a),b=nn?Number(e.b):1;
    var amax=2*a,vmax=d.k*Math.pow(amax,mm)*Math.pow(b,nn),path='',i,x,v;
    for(i=0;i<=40;i++){x=amax*i/40;v=d.k*Math.pow(x,mm)*Math.pow(b,nn);path+=(i?'L':'M')+(x0+L*i/40).toFixed(1)+' '+(y0-A*v/vmax).toFixed(1);}
    var px=x0+L/2,py=y0-A*d.vel/vmax;
    $('g-vel').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+(x0+L)+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y0+'" y2="20"/>'
      +'<path class="cx-la" d="'+path+'"/><circle class="cx-a" cx="'+px+'" cy="'+py.toFixed(1)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(px+(mm?8:0))+'" y="'+(py+(mm?14:-10)).toFixed(1)+'">'+escapar(num(d.vel))+'</text>'
      +'<text class="cx-txt" x="'+px+'" y="'+(y0+16)+'" text-anchor="middle">'+escapar(num(a))+'</text>'
      +'<text class="cx-txt" x="'+(x0+L)+'" y="'+(y0+28)+'" text-anchor="end">'+escapar(T('eje_x'))+'</text>'
      +'<text class="cx-txt" x="'+(x0+6)+'" y="16">'+escapar(T('eje_y'))+'</text></svg>';
  }
  function fila(i,etq,val){$('t-r'+i).textContent=etq;$('r-r'+i).textContent=val;}
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var etq=T('r_'+m),txt,nota;
    if(m==='orden'){
      txt=num(Math.abs(d.orden)<1e-9?0:d.orden);nota=T('nota_orden');
      fila(1,T('r_rc'),'× '+num(d.rc));fila(2,T('r_rv'),'× '+num(d.rv));
    }else{
      txt=m==='v'?num(d.vel)+' '+T('u_v'):num(d.k)+' '+uk(d.total);
      nota=T(CFG.solo1?'nota_1':'nota_ley');
      fila(1,m==='v'?T('r_k'):T('r_v'),m==='v'?num(d.k)+' '+uk(d.total):num(d.vel)+' '+T('u_v'));
      fila(2,T('r_total'),String(d.total));
    }
    $('r-etq').textContent=etq;$('r-principal').textContent=txt;$('r-nota').textContent=nota;
    $('r-formula').textContent=T(m==='orden'?'formula_orden':'formula');
    $('c-graf').classList.toggle('cx-oculto',m==='orden');
    if(m!=='orden')grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+txt+'.';},700);
  }
  ids.forEach(function(k){ligarCampo(k,function(){if(k==='n')ajustar();pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
