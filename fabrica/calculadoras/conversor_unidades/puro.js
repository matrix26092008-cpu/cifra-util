/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/conversor_unidades.py */
function vacioCu(x){return x===''||x===null||x===undefined;}
var LB_KG=0.45359237,GAL_L=3.785411784;
var UNIDADES={
  longitud:{mm:0.001,cm:0.01,m:1,km:1000,'in':0.0254,ft:0.3048,yd:0.9144,mi:1609.344},
  masa:{mg:1e-6,g:0.001,kg:1,t:1000,oz:LB_KG/16,lb:LB_KG},
  volumen:{mL:0.001,L:1,m3:1000,floz:GAL_L/128,qt:GAL_L/4,gal:GAL_L},
  temperatura:{C:1,K:1,F:1}
};
function detalle(e){
  var mag=e.magnitud;
  if(!Object.prototype.hasOwnProperty.call(UNIDADES,mag))return {error:'magnitud'};
  var tabla=UNIDADES[mag];
  if(!Object.prototype.hasOwnProperty.call(tabla,e.de))return {error:'de'};
  if(!Object.prototype.hasOwnProperty.call(tabla,e.a))return {error:'a'};
  var v=vacioCu(e.valor)||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!isFinite(v)||Math.abs(v)>1e15)return {error:'valor'};
  var todas={},u;
  if(mag==='temperatura'){
    var k=e.de==='K'?v:(e.de==='C'?v+273.15:(v-32)/1.8+273.15);
    if(k<0)return {error:'valor'};
    todas={K:k,C:k-273.15,F:(k-273.15)*1.8+32};
  }else{
    if(v<0)return {error:'valor'};
    var base=v*tabla[e.de];
    for(u in tabla)todas[u]=base/tabla[u];
  }
  return {resultado:todas[e.a],todas:todas};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
