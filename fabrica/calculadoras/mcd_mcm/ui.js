(function(){
  var ids=['a','b'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function ent(x){return fmt(x,0);}
  function factores(n){
    var f=[],p=2,c;
    while(p*p<=n){c=0;while(n%p===0){n/=p;c++;}if(c)f.push(p+(c>1?'^'+c:''));p+=(p===2?1:2);}
    if(n>1)f.push(String(n));
    return f.length?f.join(' · '):'1';
  }
  function barras(d,a,b){
    var W=640,filas=[[T('b_a'),a,'cx-b'],[T('b_b'),b,'cx-b'],[T('b_m'),d.mcd,'cx-a']],H=20+filas.length*44,ml=90,mr=80,
        mx=Math.max(a,b,1),s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){var y=10+i*44,w=Math.max(3,(W-ml-mr)*f[1]/mx);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f[0])+'</text>';
      s+='<rect class="'+f[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/>';
      s+='<text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+escapar(ent(f[1]))+'</text>';});
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b;
    $('r-principal').textContent=ent(d.mcd);
    $('r-nota').textContent=T(d.coprimos?'nota_coprimos':'nota',{a:ent(a),b:ent(b),m:ent(d.mcd)});
    $('r-mcm').textContent=ent(d.mcm);
    $('e-fa').textContent=T('fact',{n:ent(a)});$('r-fa').textContent=factores(a);
    $('e-fb').textContent=T('fact',{n:ent(b)});$('r-fb').textContent=factores(b);
    barras(d,a,b);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:ent(d.mcd),n:ent(d.mcm)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
