/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/palanca_momento_fuerza.py. */
function numPl(x,max,positivo){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=0&&v<=max&&(!positivo||v>0)?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['m','f2','d2'].indexOf(modo)<0)return {error:'modo'};
  var fa=numPl(e.f1,1e9,false);if(isNaN(fa))return {error:'f1'};
  var da=numPl(e.d1,1e6,false);if(isNaN(da))return {error:'d1'};
  var momento=fa*da,fb=null,db=null;
  if(modo==='f2'){
    db=numPl(e.d2,1e6,true);if(isNaN(db))return {error:'d2'};
    fb=momento/db;
  }else if(modo==='d2'){
    fb=numPl(e.f2,1e9,true);if(isNaN(fb))return {error:'f2'};
    db=momento/fb;
  }
  return {resultado:{m:momento,f2:fb,d2:db}[modo],momento:momento,f1:fa,d1:da,f2:fb,d2:db};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
