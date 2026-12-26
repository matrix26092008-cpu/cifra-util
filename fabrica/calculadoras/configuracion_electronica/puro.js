/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/configuracion_electronica.py.
   Datos: NIST Atomic Spectra Database (ver. 5.12), columna «Ground Shells», DOI 10.18434/T4W30F. */
var SIMBOLOS=("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br "+
"Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er "+
"Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md "+
"No Lr Rf Db Sg Bh Hs").split(' ');
var NIST=("1s 1s2 1s2.2s 1s2.2s2 1s2.2s2.2p 1s2.2s2.2p2 1s2.2s2.2p3 1s2.2s2.2p4 1s2.2s2.2p5 1s2.2s2.2p6 "+
"[Ne].3s [Ne].3s2 [Ne].3s2.3p [Ne].3s2.3p2 [Ne].3s2.3p3 [Ne].3s2.3p4 [Ne].3s2.3p5 [Ne].3s2.3p6 "+
"[Ar].4s [Ar].4s2 [Ar].3d.4s2 [Ar].3d2.4s2 [Ar].3d3.4s2 [Ar].3d5.4s [Ar].3d5.4s2 [Ar].3d6.4s2 "+
"[Ar].3d7.4s2 [Ar].3d8.4s2 [Ar].3d10.4s [Ar].3d10.4s2 [Ar].3d10.4s2.4p [Ar].3d10.4s2.4p2 "+
"[Ar].3d10.4s2.4p3 [Ar].3d10.4s2.4p4 [Ar].3d10.4s2.4p5 [Ar].3d10.4s2.4p6 [Kr].5s [Kr].5s2 "+
"[Kr].4d.5s2 [Kr].4d2.5s2 [Kr].4d4.5s [Kr].4d5.5s [Kr].4d5.5s2 [Kr].4d7.5s [Kr].4d8.5s [Kr].4d10 "+
"[Kr].4d10.5s [Kr].4d10.5s2 [Cd].5p [Cd].5p2 [Cd].5p3 [Cd].5p4 [Cd].5p5 [Cd].5p6 [Xe].6s [Xe].6s2 "+
"[Xe].5d.6s2 [Xe].4f.5d.6s2 [Xe].4f3.6s2 [Xe].4f4.6s2 [Xe].4f5.6s2 [Xe].4f6.6s2 [Xe].4f7.6s2 "+
"[Xe].4f7.5d.6s2 [Xe].4f9.6s2 [Xe].4f10.6s2 [Xe].4f11.6s2 [Xe].4f12.6s2 [Xe].4f13.6s2 "+
"[Xe].4f14.6s2 [Xe].4f14.5d.6s2 [Xe].4f14.5d2.6s2 [Xe].4f14.5d3.6s2 [Xe].4f14.5d4.6s2 "+
"[Xe].4f14.5d5.6s2 [Xe].4f14.5d6.6s2 [Xe].4f14.5d7.6s2 [Xe].4f14.5d9.6s [Xe].4f14.5d10.6s "+
"[Xe].4f14.5d10.6s2 [Hg].6p [Hg].6p2 [Hg].6p3 [Hg].6p4 [Hg].6p5 [Hg].6p6 [Rn].7s [Rn].7s2 "+
"[Rn].6d.7s2 [Rn].6d2.7s2 [Rn].5f2.6d.7s2 [Rn].5f3.6d.7s2 [Rn].5f4.6d.7s2 [Rn].5f6.7s2 "+
"[Rn].5f7.7s2 [Rn].5f7.6d.7s2 [Rn].5f9.7s2 [Rn].5f10.7s2 [Rn].5f11.7s2 [Rn].5f12.7s2 "+
"[Rn].5f13.7s2 [Rn].5f14.7s2 [Rn].5f14.7s2.7p [Rn].5f14.6d2.7s2 [Rn].5f14.6d3.7s2 "+
"[Rn].5f14.6d4.7s2 [Rn].5f14.6d5.7s2 [Rn].5f14.6d6.7s2").split(' ');
var NUCLEOS={Ne:"1s2.2s2.2p6",Ar:"[Ne].3s2.3p6",Kr:"[Ar].3d10.4s2.4p6",Cd:"[Kr].4d10.5s2",Xe:"[Cd].5p6",Hg:"[Xe].4f14.5d10.6s2",Rn:"[Hg].6p6"};
var GASES=[[86,"Rn"],[54,"Xe"],[36,"Kr"],[18,"Ar"],[10,"Ne"],[2,"He"]];
var LETRAS="spdf";
function _expandir(texto,subs){
  texto.split('.').forEach(function(t){
    if(t.charAt(0)==='[')_expandir(NUCLEOS[t.slice(1,-1)],subs);
    else subs[t.slice(0,2)]=Number(t.slice(2)||1);
  });
  return subs;
}
function _orden(subs){return Object.keys(subs).sort(function(a,b){return (+a.charAt(0))-(+b.charAt(0))||LETRAS.indexOf(a.charAt(1))-LETRAS.indexOf(b.charAt(1));});}
function _madelung(z){
  var o=[],n,l,subs={},i,k;
  for(n=1;n<=7;n++)for(l=0;l<Math.min(n,4);l++)o.push([n,l]);
  o.sort(function(a,b){return (a[0]+a[1])-(b[0]+b[1])||a[0]-b[0];});
  for(i=0;i<o.length&&z>0;i++){k=Math.min(z,4*o[i][1]+2);subs[o[i][0]+LETRAS.charAt(o[i][1])]=k;z-=k;}
  return subs;
}
function _texto(subs,z){
  var nucleo=0,gas='',i;
  for(i=0;i<GASES.length;i++){if(GASES[i][0]<z){nucleo=GASES[i][0];gas=GASES[i][1];break;}}
  var dentro=_madelung(nucleo);
  var p=_orden(subs).filter(function(s){return !(s in dentro);}).map(function(s){return s+subs[s];});
  return (gas?['['+gas+']']:[]).concat(p).join(' ');
}
function detalle(e){
  var x=e.z;
  if(x===undefined||x===null||typeof x==='boolean'||String(x).trim()==='')return {error:'z'};
  var z=Number(x);
  if(!isFinite(z)||Math.floor(z)!==z||z<1||z>118)return {error:'z'};
  if(z>NIST.length)return {error:'sin_dato'};
  var subs=_expandir(NIST[z-1],{}),capas=[0,0,0,0,0,0,0],nc=0,total=0,i;
  Object.keys(subs).forEach(function(s){var n=+s.charAt(0);capas[n-1]+=subs[s];total+=subs[s];if(n>nc)nc=n;});
  var regla=_madelung(z),ks=Object.keys(subs);
  var igual=ks.length===Object.keys(regla).length&&ks.every(function(s){return regla[s]===subs[s];});
  var sal={resultado:capas[nc-1],z:z,simbolo:SIMBOLOS[z-1],electrones:total,n_capas:nc,externa:capas[nc-1],excepcion:igual?0:1,
    abreviada:_texto(subs,z),regla:_texto(regla,z),completa:_orden(subs).map(function(s){return s+subs[s];}).join(' '),capas:capas.slice(0,nc)};
  for(i=0;i<7;i++)sal['capa_'+(i+1)]=capas[i];
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
