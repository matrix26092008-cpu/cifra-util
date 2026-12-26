(function(){
  var ids=['a','b','c','x0','y0'],voz=null;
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
  function grafico(a,b,x0,y0,d,etq){
    var S=300,p=18;
    var cx=(x0+d.pie_x)/2,cy=(y0+d.pie_y)/2;
    var R=Math.max(Math.abs(x0-d.pie_x),Math.abs(y0-d.pie_y))*0.9;
    if(!(R>0))R=Math.max(1,Math.abs(x0),Math.abs(y0))*0.5;
    function X(v){return S/2+(v-cx)/R*(S/2-p);}
    function Y(v){return S/2-(v-cy)/R*(S/2-p);}
    function f(v){return v.toFixed(1);}
    function linea(x1,y1,x2,y2,estilo){return '<line clip-path="url(#pr-c)" x1="'+f(x1)+'" y1="'+f(y1)+'" x2="'+f(x2)+'" y2="'+f(y2)+'" '+estilo+'/>';}
    var h='<svg viewBox="0 0 '+S+' '+S+'" role="img" aria-label="'+escapar(etq)+'" style="max-width:340px"><defs><clipPath id="pr-c"><rect x="0" y="0" width="'+S+'" height="'+S+'"/></clipPath></defs>';
    var Ox=X(0),Oy=Y(0);
    if(Oy>0&&Oy<S)h+=linea(0,Oy,S,Oy,'class="cx-eje"')+'<text class="cx-txt" x="'+(S-10)+'" y="'+f(Oy-5)+'">x</text>';
    if(Ox>0&&Ox<S)h+=linea(Ox,0,Ox,S,'class="cx-eje"')+'<text class="cx-txt" x="'+f(Ox+5)+'" y="12">y</text>';
    var ux=-b/d.norma,uy=a/d.norma,L=4*R;
    h+=linea(X(d.pie_x-ux*L),Y(d.pie_y-uy*L),X(d.pie_x+ux*L),Y(d.pie_y+uy*L),'stroke="var(--cx-acento)" stroke-width="2.5"');
    var dx=X(x0)-X(d.pie_x),dy=Y(y0)-Y(d.pie_y),l=Math.sqrt(dx*dx+dy*dy);
    if(d.distancia>0&&l>0){
      h+=linea(X(d.pie_x),Y(d.pie_y),X(x0),Y(y0),'stroke="var(--cx-suave)" stroke-width="2" stroke-dasharray="6 4"');
      var vx=dx/l*11,vy=dy/l*11,wx=ux*11,wy=-uy*11;
      h+='<path fill="none" stroke="var(--cx-suave)" stroke-width="1.5" d="M'+f(X(d.pie_x)+vx)+' '+f(Y(d.pie_y)+vy)+'l'+f(wx)+' '+f(wy)+'l'+f(-vx)+' '+f(-vy)+'"/>';
    }
    [[x0,y0,'P'],[d.pie_x,d.pie_y,'H']].forEach(function(q){
      h+='<circle cx="'+f(X(q[0]))+'" cy="'+f(Y(q[1]))+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(X(q[0])+7)+'" y="'+f(Y(q[1])-7)+'">'+q[2]+'</text>';
    });
    $('g-pr').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,x0=+e.x0,y0=+e.y0;
    $('r-principal').textContent=n(d.distancia);
    $('r-nota').textContent='d = |'+par(a)+'·'+par(x0)+' + '+par(b)+'·'+par(y0)+' + '+par(c)+'| / √('+par(a)+'² + '+par(b)+'²) = '+n(Math.abs(d.valor))+' / '+n(d.norma)+' = '+n(d.distancia);
    $('r-pie').textContent='H = '+punto(d.pie_x,d.pie_y);
    $('r-recta').textContent=ecuacion(a,b,c);
    $('r-valor').textContent=n(d.valor);
    grafico(a,b,x0,y0,d,T('graf_aria',{p:punto(x0,y0),h:punto(d.pie_x,d.pie_y),d:n(d.distancia)}));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{d:n(d.distancia),h:punto(d.pie_x,d.pie_y)});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
