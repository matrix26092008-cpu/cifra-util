/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/masa_molar_compuesto.py.
   Pesos atómicos: CIAAW, «Abridged Standard Atomic Weights 2024». */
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
  var f=e.formula;
  if(typeof f!=='string')return {error:'formula'};
  f=f.replace(/[₀-₉]/g,function(c){return String(c.charCodeAt(0)-0x2080);}).split(' ').join('').replace(/[•*.]/g,'·');
  if(!f||f.length>80)return {error:'formula'};
  var cuenta={},orden=[],partes=f.split('·'),p;
  function suma(o,l,el,n){if(!o.hasOwnProperty(el)){o[el]=0;l.push(el);}o[el]+=n;}
  for(p=0;p<partes.length;p++){
    var s=partes[p],i=0;
    if(!s)return {error:'formula'};
    var num=function(){
      var m=/^[0-9]*/.exec(s.slice(i))[0];
      if(!m)return 1;
      if(m.charAt(0)==='0'||Number(m)>1000)return NaN;
      i+=m.length;return Number(m);
    };
    var mult=num(),pila=[{c:{},l:[],a:null}],n,t;
    if(isNaN(mult))return {error:'formula'};
    while(i<s.length){
      var c=s.charAt(i);
      if(c==='('||c==='['){pila.push({c:{},l:[],a:c});i++;}
      else if(c===')'||c===']'){
        var g=pila.pop();
        if(g.a!==(c===')'?'(':'[')||!g.l.length)return {error:'parentesis'};
        i++;n=num();if(isNaN(n))return {error:'formula'};
        t=pila[pila.length-1];
        g.l.forEach(function(el){suma(t.c,t.l,el,g.c[el]*n);});
      }else if(c>='A'&&c<='Z'){
        var j=i+1;if(j<s.length&&s.charAt(j)>='a'&&s.charAt(j)<='z')j++;
        var el=s.slice(i,j);
        if(SIN_PESO.indexOf(el)>=0)return {error:'sin_peso'};
        if(!PESOS.hasOwnProperty(el))return {error:'elemento'};
        i=j;n=num();if(isNaN(n))return {error:'formula'};
        t=pila[pila.length-1];suma(t.c,t.l,el,n);
      }else return {error:'formula'};
    }
    if(pila.length!==1)return {error:'parentesis'};
    if(!pila[0].l.length)return {error:'formula'};
    pila[0].l.forEach(function(el){suma(cuenta,orden,el,pila[0].c[el]*mult);});
  }
  var atomos=0,total=0;
  orden.forEach(function(el){atomos+=cuenta[el];total+=cuenta[el]*PESOS[el];});
  if(atomos>100000)return {error:'formula'};
  var sal={resultado:total,M:total,atomos:atomos,elementos:orden.length};
  sal.comp=orden.map(function(el){var m=cuenta[el]*PESOS[el];return {el:el,n:cuenta[el],peso:PESOS[el],masa:m,pct:m/total*100};});
  sal.comp.forEach(function(c){sal['pct_'+c.el]=c.pct;});
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
