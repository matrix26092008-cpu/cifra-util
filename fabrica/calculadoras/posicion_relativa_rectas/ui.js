(function(){
  var ids=['a1','b1','c1','a2','b2','c2'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function par(v){return v<0?'('+n(v)+')':n(v);}
  /* Entre coordenadas, «;» donde la coma es decimal */
  var sep=(1.5).toLocaleString(CFG.locale).indexOf(',')>=0?'; ':', ';
  function punto(x,y){return '('+n(x)+sep+n(y)+')';}
  function ecuacion(a,b,c){
    var s='';
    [[a,'x'],[b,'y'],[c,'']].forEach(function(t){
      var v=t[0];if(v===0)return;
      var m=Math.abs(v),txt=(m===1&&t[1])?'':n(m);
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+txt+t[1];
    });
    return s+' = 0';
  }
  function grafico(r1,r2,d,etq){
    var S=300,p=18;
    /* Pie de la perpendicular desde el origen a cada recta */
    function pie(r){var t=r[2]/(r[0]*r[0]+r[1]*r[1]);return [-r[0]*t,-r[1]*t];}
    var q1=pie(r1),q2=pie(r2),cx,cy,R;
    if(d.posicion===1){cx=d.x;cy=d.y;R=Math.max(Math.abs(d.x),Math.abs(d.y),1)*1.2;}
    else{cx=(q1[0]+q2[0])/2;cy=(q1[1]+q2[1])/2;R=Math.max(Math.abs(q1[0]-q2[0]),Math.abs(q1[1]-q2[1]))*1.5;if(!(R>0))R=Math.max(1,Math.abs(cx),Math.abs(cy))*1.2;}
    function X(v){return S/2+(v-cx)/R*(S/2-p);}
    function Y(v){return S/2-(v-cy)/R*(S/2-p);}
    function f(v){return v.toFixed(1);}
    function linea(x1,y1,x2,y2,estilo){return '<line clip-path="url(#rr-c)" x1="'+f(x1)+'" y1="'+f(y1)+'" x2="'+f(x2)+'" y2="'+f(y2)+'" '+estilo+'/>';}
    var h='<svg viewBox="0 0 '+S+' '+S+'" role="img" aria-label="'+escapar(etq)+'" style="max-width:340px"><defs><clipPath id="rr-c"><rect x="0" y="0" width="'+S+'" height="'+S+'"/></clipPath></defs>';
    var Ox=X(0),Oy=Y(0);
    if(Oy>0&&Oy<S)h+=linea(0,Oy,S,Oy,'class="cx-eje"')+'<text class="cx-txt" x="'+(S-10)+'" y="'+f(Oy-5)+'">x</text>';
    if(Ox>0&&Ox<S)h+=linea(Ox,0,Ox,S,'class="cx-eje"')+'<text class="cx-txt" x="'+f(Ox+5)+'" y="12">y</text>';
    function recta(r,q,estilo){
      var m=Math.sqrt(r[0]*r[0]+r[1]*r[1]),ux=-r[1]/m,uy=r[0]/m;
      var t=(cx-q[0])*ux+(cy-q[1])*uy,mx=q[0]+ux*t,my=q[1]+uy*t,L=4*R;
      return linea(X(mx-ux*L),Y(my-uy*L),X(mx+ux*L),Y(my+uy*L),estilo);
    }
    h+=recta(r1,q1,'stroke="var(--cx-acento)" stroke-width="'+(d.posicion===2?5:2.5)+'"');
    h+=recta(r2,q2,'stroke="var(--cx-suave)" stroke-width="2.5" stroke-dasharray="7 5"');
    if(d.posicion===1)h+='<circle cx="'+f(X(d.x))+'" cy="'+f(Y(d.y))+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(X(d.x)+9)+'" y="'+f(Y(d.y)+4)+'">P</text>';
    $('g-rr').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var r1=[+e.a1,+e.b1,+e.c1],r2=[+e.a2,+e.b2,+e.c2];
    var pos=T(d.posicion===1?'secantes':d.posicion===2?'coincidentes':'paralelas');
    var princ=d.posicion===1?punto(d.x,d.y):pos;
    $('r-etq').textContent=T(d.posicion===1?'res_punto':'res_posicion');
    $('r-principal').textContent=princ;
    var det='det = '+par(r1[0])+'·'+par(r2[1])+' − '+par(r2[0])+'·'+par(r1[1])+' = '+n(d.det);
    $('r-nota').textContent=pos+'. '+det;
    $('r-angulo').textContent=n(d.angulo)+'°';
    $('r-r1').textContent=ecuacion(r1[0],r1[1],r1[2]);
    $('r-r2').textContent=ecuacion(r2[0],r2[1],r2[2]);
    $('r-det').textContent=n(d.det);
    grafico(r1,r2,d,T('graf_aria',{pos:pos,a:n(d.angulo)}));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{pos:pos,p:princ,a:n(d.angulo)});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
