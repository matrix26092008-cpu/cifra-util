/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/irpf_asalariado.py (sobre irpf_cuota_integra.py). */
/* Datos: data/impuestos_irpf_escala.json (Manual práctico de Renta 2025 de la AEAT; Ley 35/2006, BOE-A-2006-20764).
   esc: [base desde, cuota, tipo %]; min: c contribuyente, m65/m75 aumentos por edad, d descendientes 1.º-4.º y sig., m3 menor de 3 años. */
var IRPF={"esc":{"estatal":[[0,0,9.5],[12450,1182.75,12],[20200,2112.75,15],[35200,4362.75,18.5],[60000,8950.75,22.5],[300000,62950.75,24.5]],"andalucia":[[0,0,9.5],[13000,1235,12],[21100,2207,15],[35200,4322,18.5],[60000,8910,22.5]],"aragon":[[0,0,9.5],[13072.5,1241.89,12],[21210,2218.39,15],[36960,4580.89,18.5],[52500,7455.79,20.5],[60000,8993.29,23],[80000,13593.29,24],[90000,15993.29,25],[130000,25993.29,25.5]],"asturias":[[0,0,9],[12450,1120.5,12],[17707.2,1751.36,14],[33007.2,3893.36,19.2],[53407.2,7810.16,21.5],[70000,11377.62,22.5],[90000,15877.62,25],[175000,37127.62,26]],"baleares":[[0,0,9],[10000,900,11.25],[18000,1800,14.25],[30000,3510,17.5],[48000,6660,19],[70000,10840,21.75],[90000,15190,22.75],[120000,22015,23.75],[175000,35077.5,24.75]],"canarias":[[0,0,9],[13748,1237.32,11.5],[19422,1889.83,14],[35924,4200.11,18.5],[57566,8203.88,23.5],[93268,16593.85,25],[123745,24213.1,26]],"cantabria":[[0,0,8.5],[13000,1105,11],[21000,1985,14.5],[35200,4044,18],[60000,8508,22.5],[90000,15258,24.5]],"castilla_la_mancha":[[0,0,9.5],[12450,1182.75,12],[20200,2112.75,15],[35200,4362.75,18.5],[60000,8950.75,22.5]],"castilla_y_leon":[[0,0,9],[12450,1120.5,12],[20200,2050.5,14],[35200,4150.5,18.5],[53407.2,7518.83,21.5]],"cataluna":[[0,0,9.5],[12500,1187.5,12.5],[22000,2375,16],[33000,4135,19],[53000,7935,21.5],[90000,15890,23.5],[120000,22940,24.5],[175000,36415,25.5]],"extremadura":[[0,0,8],[12450,996,10],[20200,1771,16],[24200,2411,17.5],[35200,4336,21],[60000,9544,23.5],[80200,14291,24],[99200,18851,24.5],[120200,23996,25]],"galicia":[[0,0,9],[12985.35,1168.68,11.65],[21068.6,2110.38,14.9],[35200,4215.96,18.4],[60000,8779.16,22.5]],"madrid":[[0,0,8.5],[13362.22,1135.79,10.7],[19004.63,1739.53,12.8],[35425.68,3841.42,17.4],[57320.4,7651.1,20.5]],"murcia":[[0,0,9.5],[12450,1182.75,11.2],[20200,2050.75,13.3],[34000,3886.15,17.9],[60000,8540.15,22.5]],"la_rioja":[[0,0,8],[12450,996,10.6],[20200,1817.5,13.6],[35200,3857.5,17.8],[40000,4711.9,18.3],[50000,6541.9,19],[60000,8441.9,24.5],[120000,23141.9,27]],"valenciana":[[0,0,9],[12000,1080,12],[22000,2280,15],[32000,3780,17.5],[42000,5530,20],[52000,7530,22.5],[62000,9780,25],[72000,12280,26.5],[100000,19700,27.5],[150000,33450,28.5],[200000,47700,29.5]],"ceuta_melilla":[[0,0,9.5],[12450,1182.75,12],[20200,2112.75,15],[35200,4362.75,18.5],[60000,8950.75,22.5]]},"min":{"estatal":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"andalucia":{"c":5790,"c65":5790,"m65":1200,"m75":1460,"d":[2510,2820,4170,4700],"m3":2920},"aragon":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"asturias":{"c":6105,"c65":6105,"m65":1265,"m75":1540,"d":[2640,2970,4400,4950],"m3":3080},"baleares":{"c":5550,"c65":6105,"m65":1265,"m75":1540,"d":[2400,2970,4400,4950],"m3":2800},"canarias":{"c":5606,"c65":5606,"m65":1162,"m75":1414,"d":[2424,2727,4040,4545],"m3":2828},"cantabria":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"castilla_la_mancha":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"castilla_y_leon":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"cataluna":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"extremadura":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"galicia":{"c":5789,"c65":5789,"m65":1199,"m75":1460,"d":[2503,2816,4172,4694],"m3":2920},"madrid":{"c":5956.65,"c65":5956.65,"m65":1234.26,"m75":1502.58,"d":[2575.85,2897.83,4400,4950],"m3":3005.16},"murcia":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"la_rioja":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800},"valenciana":{"c":6105,"c65":6105,"m65":1265,"m75":1540,"d":[2640,2970,4400,4950],"m3":3080},"ceuta_melilla":{"c":5550,"c65":5550,"m65":1150,"m75":1400,"d":[2400,2700,4000,4500],"m3":2800}},"nombres":{"andalucia":"Andalucía","aragon":"Aragón","asturias":"Principado de Asturias","baleares":"Illes Balears","canarias":"Canarias","cantabria":"Cantabria","castilla_la_mancha":"Castilla-La Mancha","castilla_y_leon":"Castilla y León","cataluna":"Cataluña","extremadura":"Extremadura","galicia":"Galicia","madrid":"Comunidad de Madrid","murcia":"Región de Murcia","la_rioja":"La Rioja","valenciana":"Comunitat Valenciana","ceuta_melilla":"Ceuta y Melilla"},"a20":[14852,7302,17673.52,1.75,2364.34,1.14,19747.5],"otros":2000};
function r2(x){return Math.round(x*100)/100;}
function r2py(x){var n=Math.floor(x*100);if(x*8===Math.floor(x*8)&&x*100-n===0.5)return (n%2?n+1:n)/100;return Number(x.toFixed(2));} /* como round(x, 2) de Python en irpf_cuota_integra.py */
function escalaIrpf(amb,base){if(base<=0)return 0;var t=IRPF.esc[amb],f=t[0];for(var i=0;i<t.length;i++)if(t[i][0]<=base)f=t[i];return r2py(f[1]+(base-f[0])*f[2]/100);}
/* Arts. 57, 58 y 61.1.ª Ley IRPF (y su equivalente autonómico): mínimo del contribuyente y por descendientes */
function minimoIrpf(parte,ccaa,edad,hijos,menores3,comp){
  var m=IRPF.min[parte==='estatal'?'estatal':ccaa],tot=m.c;
  if(edad>65){tot=m.c65+m.m65;if(edad>75)tot+=m.m75;}
  var fam=0;for(var i=0;i<hijos;i++)fam+=m.d[Math.min(i,3)];
  fam+=m.m3*Math.max(0,Math.min(menores3,hijos));
  if(comp)fam/=2;
  return r2py(tot+fam);
}
function entIrpf(v,lo,hi){if(v===''||v===null||v===undefined)return null;var f=Number(v);if(!isFinite(f)||f!==Math.floor(f)||f<lo||f>hi)return null;return f;}
function siNo(v){return v===true||v==='true'||v===1||v==='1'||v==='si';}
/* Arts. 19.2 a) y f) y 20 Ley IRPF: base liquidable general con solo rendimientos del trabajo */
function baseTrabajo(bruto,cot){
  var a=IRPF.a20,np=Math.max(0,bruto-cot),otros=Math.min(IRPF.otros,np),red;
  if(np<=a[0])red=a[1];else if(np<=a[2])red=a[1]-a[3]*(np-a[0]);else if(np<a[6])red=a[4]-a[5]*(np-a[2]);else red=0;
  return r2py(Math.max(0,np-otros-Math.max(0,red)));
}
/* Arts. 56.2, 63.1.2.º y 74: cuota = escala(base) − escala(parte de la base que es mínimo) */
function cuotaIrpf(amb,base,min){return Math.max(0,escalaIrpf(amb,base)-escalaIrpf(amb,Math.min(min,base)));}
function detalle(e){
  var b=e.bruto;if(b===''||b===null||b===undefined)return {error:'bruto'};b=Number(b);if(!isFinite(b)||b<0||b>1000000)return {error:'bruto'};
  var c=e.cotizaciones;c=(c===''||c===null||c===undefined)?NaN:Number(c);if(!isFinite(c)||c<0||c>b)return {error:'cotizaciones'};
  if(!IRPF.esc[e.ccaa]||e.ccaa==='estatal')return {error:'ccaa'};
  var edad=e.edad===undefined?30:entIrpf(e.edad,16,120);if(edad===null)return {error:'edad'};
  var h=e.hijos===undefined?0:entIrpf(e.hijos,0,15);if(h===null)return {error:'hijos'};
  var m3=(e.menores3===undefined||e.menores3==='')?0:entIrpf(e.menores3,0,h);if(m3===null)return {error:'menores3'};
  var comp=siNo(e.hijos_compartidos);
  var base=baseTrabajo(b,c),me=minimoIrpf('estatal',e.ccaa,edad,h,m3,comp),ma=minimoIrpf('autonomica',e.ccaa,edad,h,m3,comp);
  var ce=r2py(cuotaIrpf("estatal",base,me)),ca=r2py(cuotaIrpf(e.ccaa,base,ma)),tot=r2(ce+ca);
  return {base_liquidable:base,minimo_estatal:me,minimo_autonomico:ma,cuota_estatal:ce,cuota_autonomica:ca,cuota_total:tot,
    tipo_medio:b?r2(tot/b*100):0,neto_anual:r2(b-c-tot),neto_mensual_12:r2((b-c-tot)/12)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota_total;}
