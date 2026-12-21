(function(){
  var ids=['modo','a','b','c','A','B','C'],nums=ids.slice(1),voz=null;
  var USA={lados:['a','b','c'],lal:['a','b','C'],ala:['a','A','B'],lla:['a','b','A'],rect_hip:['c','A'],rect_cat:['a','A'],rect_catetos:['a','b']};
  parametrosUrl(['modo'],[]);
  if(!USA[$('c-modo').value])$('c-modo').value='lados';
  parametrosUrl(nums,[]);nums.forEach(iniciarCampo);nums.forEach(sincronizar);
  function n(x){return _formato({maximumFractionDigits:4}).format(x);}
  function g(x){return n(x)+'°';}
  function fila(t,v){return '<li><span>'+escapar(t)+'</span><b>'+v+'</b></li>';}
  function dibujo(d){
    var R=Math.PI/180,px=d.b*Math.cos(d.A*R),py=d.b*Math.sin(d.A*R),xs=[0,d.c,px],mn=Math.min.apply(null,xs),mx=Math.max.apply(null,xs);
    var W=360,H=240,m=28,k=Math.min((W-2*m)/(mx-mn),(H-2*m)/py),ox=(W-(mx-mn)*k)/2-mn*k,oy=(H+py*k)/2;
    var P=[[ox,oy],[ox+d.c*k,oy],[ox+px*k,oy-py*k]],cx=(P[0][0]+P[1][0]+P[2][0])/3,cy=(P[0][1]+P[1][1]+P[2][1])/3;
    function txt(x,y,s,cl){var dx=x-cx,dy=y-cy,l=Math.sqrt(dx*dx+dy*dy)||1;return '<text class="'+cl+'" x="'+(x+dx/l*13).toFixed(1)+'" y="'+(y+dy/l*13+4).toFixed(1)+'" text-anchor="middle">'+escapar(s)+'</text>';}
    function medio(i,j){return [(P[i][0]+P[j][0])/2,(P[i][1]+P[j][1])/2];}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><polygon class="cx-la" points="'+P.map(function(p){return p[0].toFixed(1)+','+p[1].toFixed(1);}).join(' ')+'"/>';
    ['A','B','C'].forEach(function(v,i){h+=txt(P[i][0],P[i][1],T('ang_'+v),'cx-txt-f');});
    [['a',1,2],['b',0,2],['c',0,1]].forEach(function(l){var p=medio(l[1],l[2]);h+=txt(p[0],p[1],l[0],'cx-txt');});
    $('g-tri').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),m=e.modo;
    nums.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',USA[m].indexOf(k)<0);});
    $('a-modo').textContent=T('ayuda_'+m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T('res_area');
    $('r-principal').textContent=n(d.area);
    $('r-nota').textContent=d.n_soluciones===2?T('nota_dos'):T('nota_una');
    var h='';
    ['a','b','c'].forEach(function(k){h+=fila(T('res_lado',{l:k}),n(d[k]));});
    ['A','B','C'].forEach(function(k){h+=fila(T('res_angulo',{l:T('ang_'+k)}),g(d[k]));});
    h+=fila(T('res_perimetro'),n(d.perimetro));
    if(d.n_soluciones===2){
      h+=fila(T('res_segunda'),'');
      h+=fila(T('res_lado',{l:'c'}),n(d.c2))+fila(T('res_angulo',{l:T('ang_B')}),g(d.B2))+fila(T('res_angulo',{l:T('ang_C')}),g(d.C2))+fila(T('res_area'),n(d.area2))+fila(T('res_perimetro'),n(d.perimetro2));
    }
    $('r-lista').innerHTML=h;
    dibujo(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:n(d.area)});},700);
  }
  $('c-modo').addEventListener('change',pintar);
  nums.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
