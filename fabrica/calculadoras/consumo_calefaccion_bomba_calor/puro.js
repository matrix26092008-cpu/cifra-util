/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/consumo_calefaccion_bomba_calor.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var RDTO={aerotermia:[3.73,2.71],geotermia:[4.81,3.40],hidrotermia:[4.50,null]};
var EFF={caldera:0.89,resistencia:1.00,aerotermica:2.60,geotermia_suelo:3.20,geotermia_agua:3.60};
function detalle(e){
  var dc=num(e.demanda_calefaccion_kwh),da=(e.demanda_acs_kwh===''||e.demanda_acs_kwh===undefined||e.demanda_acs_kwh===null)?0:num(e.demanda_acs_kwh),rc,ra;
  if(!(dc>=0&&dc<=1e7))return {error:'demanda_calefaccion_kwh'};
  if(!(da>=0&&da<=1e7))return {error:'demanda_acs_kwh'};
  if(dc+da<=0)return {error:'demanda_calefaccion_kwh'};
  if(!EFF.hasOwnProperty(e.sistema_anterior))return {error:'sistema_anterior'};
  if(e.tecnologia==='propio'){
    var s=num(e.scop_propio);if(!(s>=1&&s<=10))return {error:'scop_propio'};rc=ra=s;
  }else if(RDTO.hasOwnProperty(e.tecnologia)){
    rc=RDTO[e.tecnologia][0];ra=RDTO[e.tecnologia][1];
    if(ra===null&&da>0)return {error:'demanda_acs_kwh'};
  }else return {error:'tecnologia'};
  var cc=dc/rc,ca=da>0?da/ra:0,b=cc+ca,ef=EFF[e.sistema_anterior],a=(dc+da)/ef;
  return {consumo_bomba:b,consumo_bomba_calefaccion:cc,consumo_bomba_acs:ca,consumo_anterior:a,ahorro_kwh:a-b,ahorro_pct:(a-b)/a*100,
    scop_calefaccion:rc,scop_acs:da>0?ra:null,eficiencia_anterior_pct:ef*100,demanda_total:dc+da};
}
function calcular(e){var d=detalle(e);return d.error?null:d.consumo_bomba;}
