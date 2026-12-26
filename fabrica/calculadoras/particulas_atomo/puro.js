/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/particulas_atomo.py.
   Símbolos (Z hasta 108): NIST ASD, DOI 10.18434/T4W30F. */
var SIMBOLOS=("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br "+
"Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er "+
"Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md "+
"No Lr Rf Db Sg Bh Hs").split(' ');
function detalle(e){
  function vacio(x){return x===undefined||x===null||(typeof x==='string'&&x.trim()==='');}
  function entero(x,min,max){if(vacio(x)||typeof x==='boolean')return NaN;var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&v>=min&&v<=max?v:NaN;}
  var z=entero(e.z,1,118);if(isNaN(z))return {error:'z'};
  var a=entero(e.a,z,300);if(isNaN(a))return {error:'a'};
  var q=vacio(e.q)?0:entero(e.q,-10,z);if(isNaN(q))return {error:'q'};
  return {resultado:a-z,protones:z,neutrones:a-z,electrones:z-q,carga:q+0,masico:a,nucleones:a,simbolo:z<=SIMBOLOS.length?SIMBOLOS[z-1]:''};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
