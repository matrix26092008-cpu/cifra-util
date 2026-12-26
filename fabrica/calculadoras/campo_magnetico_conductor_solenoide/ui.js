(function(){
  var nums=['i','d','radio','espiras','largo','mur'],sels=['modo'],voz=null;
  var usa={h:['d'],e:['radio','espiras'],s:['espiras','largo','mur']};
  function num(x){
    var a=Math.abs(x);
    if(a!==0&&(a<1e-3||a>=1e7))return _formato({notation:'scientific',maximumSignificantDigits:4}).format(x);
    return _formato({maximumSignificantDigits:4}).format(x);
  }
  function unidad(uT){return uT<1000?[1,'µT']:uT<1e6?[1e-3,'mT']:[1e-6,'T'];}
  nums.forEach(iniciarCampo);
  parametrosUrl(nums.concat(sels));
  nums.forEach(sincronizar);
  function ajustar(){
    var m=$('c-modo').value;
    ['d','radio','espiras','largo','mur'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',usa[m].indexOf(k)<0);});
  }
  /* Curva de B: hilo, frente a la distancia; espira, sobre su eje; solenoide, frente a la corriente. */
  function grafico(e,d){
    var W=320,H=190,ml=46,mr=12,mt=12,mb=34,m=e.modo,x0,x1,xs,fx;
    if(m==='h'){xs=Number(e.d);x0=xs/2;x1=xs*4;fx=function(x){return d.B_uT*xs/x;};}
    else if(m==='e'){var R=Number(e.radio);xs=0;x0=0;x1=3*R;fx=function(x){return d.B_uT*Math.pow(R*R/(R*R+x*x),1.5);};}
    else{xs=Number(e.i);x0=0;x1=2*xs;fx=function(x){return d.B_uT*x/xs;};}
    var u=unidad(fx(m==='h'?x0:m==='e'?0:x1)),es=escala(fx(m==='s'?x1:x0)*u[0]);
    function X(x){return ml+(x-x0)/(x1-x0)*(W-ml-mr);}
    function Y(v){return H-mb-v/es.tope*(H-mt-mb);}
    var p='';for(var k=0;k<=80;k++){var x=x0+(x1-x0)*k/80;p+=(k?'L':'M')+X(x).toFixed(1)+' '+Y(fx(x)*u[0]).toFixed(1);}
    var tit=T('graf_'+m);$('g-tit').textContent=tit;
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(tit)+'">';
    h+=ejeY(W,H,ml,mr,mt,mb,es.tope,es.paso,Y);
    h+='<path class="cx-la" d="'+p+'"/><circle class="cx-a" cx="'+X(xs).toFixed(1)+'" cy="'+Y(fx(xs)*u[0]).toFixed(1)+'" r="5"/>';
    [x0,xs||x1/3,x1].forEach(function(x){h+='<text class="cx-txt" x="'+X(x).toFixed(1)+'" y="'+(H-mb+14)+'" text-anchor="middle">'+escapar(num(x))+'</text>';});
    h+='<text class="cx-txt" x="'+((ml+W-mr)/2)+'" y="'+(H-4)+'" text-anchor="middle">'+escapar(T('eje_'+m))+'</text>';
    h+='<text class="cx-txt" x="2" y="10">'+u[1]+'</text>';
    $('g-b').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',nums.concat(sels));
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var u=unidad(d.B_uT),txt=num(d.B_uT*u[0])+' '+u[1];
    $('r-principal').textContent=txt;
    $('r-nota').textContent=T('nota_'+e.modo);
    $('r-bt').textContent=num(d.B_T)+' T';
    $('r-bmt').textContent=num(d.B_mT)+' mT';
    $('f-n').classList.toggle('cx-oculto',e.modo!=='s');
    if(e.modo==='s')$('r-n').textContent=num(d.n)+' '+T('uni_n');
    $('r-formula').textContent=T('formula_'+e.modo);
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+txt;},700);
  }
  ajustar();
  nums.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',sels,function(){ajustar();pintar();});
  iniciarCopiar(nums.concat(sels));pintar();
})();
