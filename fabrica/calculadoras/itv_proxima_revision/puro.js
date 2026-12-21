/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/itv_proxima_revision.py */
var TIPOS={turismo:[[0,null],[4,24],[10,12]],furgoneta:[[0,null],[2,24],[6,12],[10,6]],ciclomotor:[[0,null],[3,24]],moto:[[0,null],[4,24]],
  caravana:[[0,null],[6,24]],taxi:[[0,12],[5,6]],autoescuela:[[0,null],[2,12],[5,6]]};
function pad(n){return (n<10?'0':'')+n;}
function iso(d){return d.y+'-'+pad(d.m)+'-'+pad(d.d);}
function diasMes(y,m){return new Date(Date.UTC(y,m,0)).getUTCDate();}
function sumarMeses(d,n){var t=d.y*12+d.m-1+n,y=Math.floor(t/12),m=t-y*12+1;return {y:y,m:m,d:Math.min(d.d,diasMes(y,m))};}
function cmp(a,b){return (a.y-b.y)||(a.m-b.m)||(a.d-b.d);}
function dias(d){return Date.UTC(d.y,d.m-1,d.d)/86400000;}
function fecha(s){
  if(s===''||s===null||s===undefined)return null;
  var r=/^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s));if(!r)return false;
  var y=+r[1],m=+r[2],d=+r[3];
  if(m<1||m>12||d<1||d>diasMes(y,m)||y<1950||y>2100)return false;
  return {y:y,m:m,d:d};
}
function detalle(e){
  if(!TIPOS.hasOwnProperty(e.tipo))return {error:'tipo'};
  var m=fecha(e.fecha_matriculacion);if(!m)return {error:'fecha_matriculacion'};
  var u=fecha(e.fecha_ultima_itv);if(u===false)return {error:'fecha_ultima_itv'};
  var v=fecha(e.vencimiento_anterior);if(v===false)return {error:'vencimiento_anterior'};
  var b=TIPOS[e.tipo];
  if(u===null){
    var meses=b[0][1]!==null?b[0][1]:12*b[1][0],p=sumarMeses(m,meses);
    return {proxima:iso(p),meses:meses,base:iso(m),regla_30_dias:0,frecuencia_meses:b[0][1]!==null?b[0][1]:b[1][1],primera:1,edad_anios:0};
  }
  if(cmp(u,m)<0)return {error:'fecha_ultima_itv'};
  var base=u,regla=0;
  if(v!==null&&dias(v)-30<=dias(u)&&dias(u)<=dias(v)){base=v;regla=1;}
  var frec=b[0][1];
  for(var i=0;i<b.length;i++){if(cmp(base,sumarMeses(m,12*b[i][0]))>=0)frec=b[i][1];}
  if(frec===null)return {error:'fecha_ultima_itv'};
  var pr=sumarMeses(base,frec);
  var edad=base.y-m.y-((base.m<m.m||(base.m===m.m&&base.d<m.d))?1:0);
  return {proxima:iso(pr),meses:frec,base:iso(base),regla_30_dias:regla,frecuencia_meses:frec,primera:0,edad_anios:edad};
}
function calcular(e){var d=detalle(e);return d.error?null:d.meses;}
