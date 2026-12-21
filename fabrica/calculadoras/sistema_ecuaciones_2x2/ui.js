(function(){
  var SIS=['a1','b1','c1','a2','b2','c2'],ECU=['a','b','c'],nums=SIS.concat(ECU),ids=['modo'].concat(nums),voz=null;
  parametrosUrl(['modo'],[]);
  if($('c-modo').value!=='ecuacion')$('c-modo').value='sistema';
  parametrosUrl(nums,[]);nums.forEach(iniciarCampo);nums.forEach(sincronizar);
  function n(x){return _formato({maximumFractionDigits:6}).format(x+0);}
  function fila(t,v){return '<li><span>'+escapar(t)+'</span><b>'+v+'</b></li>';}
  function par(v){return v<0?'('+n(v)+')':n(v);}
  function eq(a,b,c){return n(a)+'·x '+(b<0?'− '+n(-b):'+ '+n(b))+'·y = '+n(c);}
  function rectas(e,d){
    var W=360,H=260,x0=d.x===null?0:d.x,y0=d.y===null?0:d.y,r=Math.max(5,Math.abs(x0)*0.25,Math.abs(y0)*0.25);
    function X(x){return (x-x0+r*1.4)/(2.8*r)*W;}
    function Y(y){return H-(y-y0+r)/(2*r)*H;}
    var h='<svg viewBox="0 0 '+W+' '+H+'" style="overflow:hidden" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    if(X(0)>=0&&X(0)<=W)h+='<line class="cx-eje" x1="'+X(0)+'" x2="'+X(0)+'" y1="0" y2="'+H+'"/>';
    if(Y(0)>=0&&Y(0)<=H)h+='<line class="cx-eje" x1="0" x2="'+W+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/>';
    [[+e.a1,+e.b1,+e.c1,'cx-la'],[+e.a2,+e.b2,+e.c2,'cx-lb']].forEach(function(l){
      var a=l[0],b=l[1],c=l[2],x1,x2,y1,y2;
      if(b!==0){x1=x0-1.4*r;x2=x0+1.4*r;y1=(c-a*x1)/b;y2=(c-a*x2)/b;}
      else if(a!==0){x1=x2=c/a;y1=y0-r;y2=y0+r;}
      else return;
      h+='<line class="'+l[3]+'" x1="'+X(x1).toFixed(1)+'" y1="'+Y(y1).toFixed(1)+'" x2="'+X(x2).toFixed(1)+'" y2="'+Y(y2).toFixed(1)+'"/>';
    });
    if(d.x!==null)h+='<circle class="cx-a" cx="'+X(d.x)+'" cy="'+Y(d.y)+'" r="5"/>';
    $('g-rectas').innerHTML='<div class="cx-leyenda"><span><i style="background:var(--cx-acento)"></i>'+escapar(eq(+e.a1,+e.b1,+e.c1))+'</span><span><i style="background:var(--cx-suave)"></i>'+escapar(eq(+e.a2,+e.b2,+e.c2))+'</span></div>'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),m=e.modo,sis=m==='sistema';
    SIS.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',!sis);});
    ECU.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',sis);});
    $('b-graf').classList.toggle('cx-oculto',!sis);
    $('a-modo').textContent=T('ayuda_'+m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var p=d.tipo!=='unica'?T('r_'+d.tipo):(sis?'x = '+n(d.x)+' ; y = '+n(d.y):'x = '+n(d.x));
    $('r-etq').textContent=T('res_solucion');
    $('r-principal').textContent=p;
    $('r-principal').style.fontSize=(p.length>14?'1.7rem':'');
    $('r-nota').textContent=T('nota_'+m+'_'+d.tipo);
    var h='';
    if(sis){
      h+=fila(T('res_det'),n(d.det))+fila(T('res_detx'),n(d.det_x))+fila(T('res_dety'),n(d.det_y));
      if(d.x!==null)h+=fila(T('res_comprobar',{n:1}),par(+e.a1)+'·'+par(d.x)+' + '+par(+e.b1)+'·'+par(d.y)+' = '+n(+e.c1))+fila(T('res_comprobar',{n:2}),par(+e.a2)+'·'+par(d.x)+' + '+par(+e.b2)+'·'+par(d.y)+' = '+n(+e.c2));
      rectas(e,d);
    }else{
      h+=fila(T('res_paso'),n(+e.a)+'·x = '+n(d.det_x));
      if(d.x!==null)h+=fila(T('res_comprobar',{n:1}),par(+e.a)+'·'+par(d.x)+' + '+par(+e.b)+' = '+n(+e.c));
    }
    $('r-lista').innerHTML=h;
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:p});},700);
  }
  $('c-modo').addEventListener('change',pintar);
  nums.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
