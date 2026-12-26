(function(){
  var ids=['q','r','u','d'],unis=['uq','ur','uu','ud'],todos=ids.concat(unis),voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(todos,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function E(x){return num(x)+' V/m';}
  function Vo(x){return num(x)+' V';}
  function modo(){return document.querySelector('input[name="modo"]:checked').value;}
  function ver(id,si){$(id).classList.toggle('cx-oculto',!si);}
  function curva(X,Y,f){var p='';for(var i=0;i<=50;i++){var m=0.5+i*0.05;p+=(i?'L':'M')+X(m).toFixed(1)+' '+Y(f(m)).toFixed(1);}return p;}
  function graficoP(d){
    var W=320,H=190,ml=14,mr=14,mt=22,mb=26;
    function X(m){return ml+(m-0.5)/2.5*(W-ml-mr);}
    function Y(v){return H-mb-v/4*(H-mt-mb);}
    var marcas='';[[0.5,'r/2'],[1,'r'],[2,'2r'],[3,'3r']].forEach(function(q){marcas+='<text class="cx-txt" x="'+X(q[0]).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+q[1]+'</text>';});
    return '<div class="cx-leyenda"><span><i style="background:var(--cx-acento)"></i>'+escapar(T('leyenda_e'))+'</span><span><i style="background:var(--cx-suave)"></i>'+escapar(T('leyenda_v'))+'</span></div>'
      +'<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/>'
      +'<path class="cx-lb" d="'+curva(X,Y,function(m){return 1/m;})+'"/>'
      +'<path class="cx-la" d="'+curva(X,Y,function(m){return 1/(m*m);})+'"/><circle class="cx-a" cx="'+X(1)+'" cy="'+Y(1)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(X(1)+9)+'" y="'+(Y(1)-8)+'">'+escapar(E(d.resultado))+'</text>'+marcas+'</svg>';
  }
  function graficoU(d){
    var W=320,H=190,x1=62,x2=258,y1=22,y2=148,izq=d.v>=0,h='';
    for(var i=0;i<4;i++){
      var y=y1+18+i*30,a=x1+14,b=x2-14;
      h+='<line x1="'+a+'" x2="'+b+'" y1="'+y+'" y2="'+y+'" stroke="var(--cx-acento)" stroke-width="2"/>';
      if(d.v!==0){var p=izq?b:a,s=izq?-9:9;h+='<path d="M'+(p+s)+' '+(y-5)+'L'+p+' '+y+'L'+(p+s)+' '+(y+5)+'" fill="none" stroke="var(--cx-acento)" stroke-width="2"/>';}
    }
    return '<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_u'))+'">'
      +'<rect x="'+x1+'" y="'+y1+'" width="8" height="'+(y2-y1)+'" fill="none" stroke="var(--cx-suave)" stroke-width="2"/>'
      +'<rect x="'+(x2-8)+'" y="'+y1+'" width="8" height="'+(y2-y1)+'" fill="none" stroke="var(--cx-suave)" stroke-width="2"/>'
      +h
      +'<text class="cx-txt-f" x="'+(x1-10)+'" y="'+((y1+y2)/2+4)+'" text-anchor="end">'+(d.v>0?'+':(d.v<0?'−':''))+'</text>'
      +'<text class="cx-txt-f" x="'+(x2+10)+'" y="'+((y1+y2)/2+4)+'">'+(d.v>0?'−':(d.v<0?'+':''))+'</text>'
      +'<path d="M'+x1+' 162V172M'+x1+' 167H'+x2+'M'+x2+' 162V172" fill="none" stroke="var(--cx-suave)" stroke-width="1.5"/>'
      +'<text class="cx-txt" x="160" y="185" text-anchor="middle">d</text></svg>';
  }
  function pintar(){
    var m=modo(),p=m==='p';
    ['q','r'].forEach(function(k){ver('f-'+k,p);});['u','d'].forEach(function(k){ver('f-'+k,!p);});
    var e=leerCampos('c-',todos);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var s=p?T(d.signo>0?'sale':(d.signo<0?'entra':'nulo')):T(d.v===0?'nulo_u':'uniforme');
    $('r-principal').textContent=E(d.resultado);
    $('r-nota').textContent=s;
    ver('l-v',p);ver('l-k',p);
    if(p){$('r-v').textContent=Vo(d.v);$('r-k').textContent=num(d.k)+' N·m²/C²';}
    $('t-doble').textContent=T(p?'doble_p':'doble_u');
    $('r-doble').textContent=E(d.resultado/(p?4:2));
    $('t-graf').textContent=T(p?'graf_titulo':'graf_u');
    $('g-cam').innerHTML=p?graficoP(d):graficoU(d);
    $('r-formula').textContent=T(p?'formula':'formula_u');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+E(d.resultado)+'. '+s;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(todos,['modo']);pintar();
})();
