/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/peso_gravedad_planetas.py.
   Gravedades (m/s²): NASA/NSSDC, Planetary Fact Sheet - Metric, actualizada el 13/11/2026, leída el 26/12/2026. */
var GRAVEDAD={mercurio:3.7,venus:8.9,tierra:9.8,luna:1.6,marte:3.7,jupiter:23.1,saturno:9.0,urano:8.7,neptuno:11.0};
function detalle(e){
  var c=e.cuerpo;
  if(!Object.prototype.hasOwnProperty.call(GRAVEDAD,c))return {error:'cuerpo'};
  if(e.m===''||e.m===null||e.m===undefined||typeof e.m==='boolean')return {error:'m'};
  var m=Number(e.m);
  if(!isFinite(m)||m<=0||m>1e12)return {error:'m'};
  var g=GRAVEDAD[c],gt=GRAVEDAD.tierra,p=m*g;
  return {resultado:p,p:p,g:g,m:m,p_tierra:m*gt,proporcion:g/gt,kg_balanza:p/gt};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
