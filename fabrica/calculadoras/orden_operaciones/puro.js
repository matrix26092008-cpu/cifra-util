/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/orden_operaciones.py.
   Analizador propio (no se usa eval ni Function). Orden: paréntesis (del más interior, de izquierda a derecha);
   potencias (en cadena, de derecha a izquierda); el signo menos se aplica después de la potencia (−3^2 = −9);
   productos y divisiones de izquierda a derecha; sumas y restas de izquierda a derecha. */
var OPS_ALT={'+':'+','-':'-','−':'-','–':'-','*':'*','×':'*','·':'*','x':'*','X':'*','/':'/','÷':'/',':':'/','^':'^'};
function trocear(s){
  if(typeof s!=='string'||s.length>120)return {error:'expr'};
  s=s.replace(/²/g,'^2').replace(/³/g,'^3');
  var t=[],pila=[],espera=true,i=0,c,m,cierre={')':'(',']':'[','}':'{'};
  while(i<s.length){
    c=s.charAt(i);
    if(/\s/.test(c)){i++;continue;}
    m=/^(\d+([.,]\d+)?|[.,]\d+)/.exec(s.slice(i));
    if(m){
      if(!espera)return {error:'expr'};
      var v=Number(m[0].replace(',','.'));
      if(!(v<=1e12))return {error:'grande'};
      t.push(v);espera=false;i+=m[0].length;continue;
    }
    if(c==='('||c==='['||c==='{'){
      if(!espera)return {error:'implicito'};
      pila.push(c);t.push('(');i++;continue;
    }
    if(cierre[c]){
      if(espera)return {error:'expr'};
      if(pila.pop()!==cierre[c])return {error:'par'};
      t.push(')');i++;continue;
    }
    if(Object.prototype.hasOwnProperty.call(OPS_ALT,c)){
      var op=OPS_ALT[c];
      if(espera){
        if(op==='-')t.push('neg');else if(op!=='+')return {error:'expr'};
      }else{t.push(op);espera=true;}
      i++;continue;
    }
    return {error:'expr'};
  }
  if(pila.length)return {error:'par'};
  if(espera)return {error:'expr'};
  return {tokens:t};
}
/* Quita los paréntesis que rodean un solo número y aplica los signos menos que ya se pueden aplicar. */
function limpiar(t){
  var i,cambio=true;
  while(cambio){
    cambio=false;
    for(i=0;i<t.length;i++){
      if(t[i]==='('&&typeof t[i+1]==='number'&&t[i+2]===')'){t.splice(i,3,t[i+1]);cambio=true;break;}
      if(t[i]==='neg'&&typeof t[i+1]==='number'&&t[i+2]!=='^'){t.splice(i,2,t[i+1]===0?0:-t[i+1]);cambio=true;break;}
    }
  }
  return t;
}
function operar(a,op,b){
  var r;
  if(op==='+')r=a+b;else if(op==='-')r=a-b;else if(op==='*')r=a*b;
  else if(op==='/'){if(b===0)return {error:'div'};r=a/b;}
  else{
    if(a===0&&b<0)return {error:'div'};
    if((a===0&&b===0)||(a<0&&b!==Math.floor(b)))return {error:'pot'};
    r=Math.pow(a,b);
  }
  if(!(Math.abs(r)<=1e15))return {error:'grande'};
  return {r:r===0?0:r};
}
/* Posición del operador que toca dentro del tramo [a,b) sin paréntesis. */
function siguiente(t,a,b){
  var i,j;
  for(i=a;i<b;i++)if(t[i]==='^'){
    j=i;
    for(;;){var k=j+1;while(t[k]==='neg')k++;if(t[k+1]==='^'&&k+1<b)j=k+1;else return j;}
  }
  for(i=a;i<b;i++)if(t[i]==='*'||t[i]==='/')return i;
  for(i=a;i<b;i++)if(t[i]==='+'||t[i]==='-')return i;
  return -1;
}
function detalle(e){
  var q=trocear(e.expr);if(q.error)return {error:q.error};
  var t=q.tokens,original=t.slice(),lista=[],i,a,b,p,o;
  limpiar(t);
  while(t.length>1){
    a=0;b=t.length;
    i=t.indexOf(')');
    if(i>=0){b=i;a=t.lastIndexOf('(',i)+1;}
    p=siguiente(t,a,b);
    if(p<0||typeof t[p-1]!=='number'||typeof t[p+1]!=='number')return {error:'expr'};
    o=operar(t[p-1],t[p],t[p+1]);if(o.error)return {error:o.error};
    var paso={a:t[p-1],op:t[p],b:t[p+1],r:o.r,parentesis:i>=0};
    t.splice(p-1,3,o.r);limpiar(t);
    paso.queda=t.slice();lista.push(paso);
  }
  if(typeof t[0]!=='number')return {error:'expr'};
  return {resultado:t[0],pasos:lista.length,original:original,lista:lista};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
