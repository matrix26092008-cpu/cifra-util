/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/formula_empirica.py.
   Pesos atómicos: CIAAW, «Abridged Standard Atomic Weights 2024» (copiados de masa_molar_compuesto/puro.js). */
var PESOS={
"H": 1.0080, "He": 4.0026, "Li": 6.94, "Be": 9.0122, "B": 10.81, "C": 12.011, "N": 14.007, "O": 15.999, "F":
18.998, "Ne": 20.180, "Na": 22.990, "Mg": 24.305, "Al": 26.982, "Si": 28.085, "P": 30.974, "S": 32.06, "Cl":
35.45, "Ar": 39.95, "K": 39.098, "Ca": 40.078, "Sc": 44.956, "Ti": 47.867, "V": 50.942, "Cr": 51.996, "Mn":
54.938, "Fe": 55.845, "Co": 58.933, "Ni": 58.693, "Cu": 63.546, "Zn": 65.38, "Ga": 69.723, "Ge": 72.630, "As":
74.922, "Se": 78.971, "Br": 79.904, "Kr": 83.798, "Rb": 85.468, "Sr": 87.62, "Y": 88.906, "Zr": 91.222, "Nb":
92.906, "Mo": 95.95, "Ru": 101.07, "Rh": 102.91, "Pd": 106.42, "Ag": 107.87, "Cd": 112.41, "In": 114.82, "Sn":
118.71, "Sb": 121.76, "Te": 127.60, "I": 126.90, "Xe": 131.29, "Cs": 132.91, "Ba": 137.33, "La": 138.91, "Ce":
140.12, "Pr": 140.91, "Nd": 144.24, "Sm": 150.36, "Eu": 151.96, "Gd": 157.25, "Tb": 158.93, "Dy": 162.50,
"Ho": 164.93, "Er": 167.26, "Tm": 168.93, "Yb": 173.05, "Lu": 174.97, "Hf": 178.49, "Ta": 180.95, "W": 183.84,
"Re": 186.21, "Os": 190.23, "Ir": 192.22, "Pt": 195.08, "Au": 196.97, "Hg": 200.59, "Tl": 204.38, "Pb": 207.2,
"Bi": 208.98, "Th": 232.04, "Pa": 231.04, "U": 238.03};
var SIN_PESO=["Tc", "Pm", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm", "Md", "No",
"Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds", "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og"];
function detalle(e){
  var um=e.um===undefined?'pct':e.um,TOL=0.08,i,j;
  if(um!=='pct'&&um!=='g')return {error:'um'};
  function vacio(x){return x===undefined||x===null||(typeof x==='string'&&x.trim()==='');}
  function num(x){if(typeof x==='boolean'||vacio(x))return NaN;var v=Number(x);return isFinite(v)&&v>0&&v<=1e9?v:NaN;}
  var comp=[];
  for(i=1;i<=5;i++){
    var el=e['el'+i],v=e['v'+i];
    if(vacio(el)&&vacio(v))continue;
    if(vacio(el)||vacio(v))return {error:'incompleto'};
    el=String(el).trim();
    if(SIN_PESO.indexOf(el)>=0)return {error:'sin_peso'};
    if(!PESOS.hasOwnProperty(el))return {error:'elemento'};
    if(comp.some(function(c){return c.el===el;}))return {error:'repetido'};
    v=num(v);if(isNaN(v))return {error:'valor'};
    comp.push({el:el,v:v,peso:PESOS[el],mol:v/PESOS[el]});
  }
  if(comp.length<2)return {error:'pocos'};
  var suma=comp.reduce(function(s,c){return s+c.v;},0);
  if(um==='pct'&&!(suma>=99-1e-9&&suma<=101+1e-9))return {error:'suma'};
  var menor=Math.min.apply(null,comp.map(function(c){return c.mol;}));
  for(i=0;i<comp.length;i++){comp[i].razon=comp[i].mol/menor;if(comp[i].razon>1000)return {error:'proporcion'};}
  var k=0;
  for(j=1;j<=12&&!k;j++){if(comp.every(function(c){return Math.abs(c.razon*j-Math.floor(c.razon*j+0.5))<=TOL;}))k=j;}
  if(!k)return {error:'proporcion'};
  var me=0;
  comp.forEach(function(c){c.sub=Math.floor(c.razon*k+0.5);me+=c.sub*c.peso;});
  var n=0;
  if(!vacio(e.M)){
    var M=num(e.M);if(isNaN(M))return {error:'M'};
    var q=M/me;n=Math.floor(q+0.5);
    if(n<1||Math.abs(q-n)>0.1)return {error:'M'};
  }
  function texto(f){return comp.map(function(c){var s=c.sub*f;return c.el+(s>1?String(s).replace(/[0-9]/g,function(d){return String.fromCharCode(0x2080+Number(d));}):'');}).join('');}
  var sal={resultado:me,Me:me,k:k,suma:suma,n:n,comp:comp,empirica:texto(1),molecular:n?texto(n):''};
  comp.forEach(function(c){sal['sub_'+c.el]=c.sub;});
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
