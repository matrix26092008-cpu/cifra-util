// Validación de la ruta que envía el contador de páginas vistas. Sin dependencias: se prueba con node.
// Solo se acepta una ruta de la propia web: empieza por «/», ≤ 200 caracteres, sin query ni hash y
// solo con caracteres de URL normales (letras, cifras, - . _ ~ % /). Cualquier otra cosa se ignora.
export const MAX_RUTA = 200;
const PERMITIDA = /^\/[A-Za-z0-9\-._~%/]*$/;

export function validarRuta(valor) {
  if (typeof valor !== "string" || valor.length === 0 || valor.length > MAX_RUTA) return null;
  if (!PERMITIDA.test(valor)) return null;
  if (valor.includes("//")) return null;
  if (valor.split("/").some((seg) => seg === ".." || seg === ".")) return null;
  return valor;
}

export function diaUTC(fecha = new Date()) {
  return fecha.toISOString().slice(0, 10);
}

export function diaLimite(dias, fecha = new Date()) {
  return diaUTC(new Date(fecha.getTime() - dias * 86400000));
}
