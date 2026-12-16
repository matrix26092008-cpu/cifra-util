// Cifra Útil: Worker mínimo que sirve sitio/ como assets y cuenta páginas vistas de forma anónima.
//
//   POST /_c                  cuerpo = ruta de la página; suma +1 a (día UTC, ruta); responde 204
//   GET  /_estadisticas.json  {generado, dias:{"AAAA-MM-DD":{"/ruta/":n}}, paises:{"AAAA-MM-DD":{"ES":{"/ruta/":n}}}}
//                             de los últimos 400 días
//
// Solo se guarda (día, ruta, n) y (día, país, ruta, n). El país es el código de 2 letras que da Cloudflare
// (request.cf.country); no se guarda IP, user-agent, cookies, referer ni identificadores.
// El resto de peticiones (las páginas) las sirve Cloudflare directamente desde los assets: el Worker
// solo se ejecuta para las dos rutas de arriba (assets.run_worker_first en wrangler.jsonc).
import { DurableObject } from "cloudflare:workers";
import { validarRuta, diaUTC, diaLimite } from "./ruta.js";

const DIAS_HISTORIAL = 400;
const MAX_RUTAS_POR_DIA = 5000; // tope de filas nuevas por día: evita que alguien llene el almacenamiento
const MAX_CUERPO = 512;
const VERIFICACION_GOOGLE = "google876b08a227a2f15e.html";

export class Contador extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(
      "CREATE TABLE IF NOT EXISTS visitas (dia TEXT NOT NULL, ruta TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (dia, ruta)) WITHOUT ROWID"
    );
    this.sql.exec(
      "CREATE TABLE IF NOT EXISTS paises (dia TEXT NOT NULL, pais TEXT NOT NULL, ruta TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (dia, pais, ruta)) WITHOUT ROWID"
    );
    this.ultimaPoda = "";
  }

  sumar(dia, ruta, pais) {
    const existe = this.sql.exec("SELECT 1 FROM visitas WHERE dia = ? AND ruta = ?", dia, ruta).toArray().length > 0;
    if (!existe) {
      const [{ c }] = this.sql.exec("SELECT COUNT(*) AS c FROM visitas WHERE dia = ?", dia).toArray();
      if (c >= MAX_RUTAS_POR_DIA) return false;
    }
    this.sql.exec(
      "INSERT INTO visitas (dia, ruta, n) VALUES (?, ?, 1) ON CONFLICT (dia, ruta) DO UPDATE SET n = n + 1",
      dia,
      ruta
    );
    if (pais) {
      this.sql.exec(
        "INSERT INTO paises (dia, pais, ruta, n) VALUES (?, ?, ?, 1) ON CONFLICT (dia, pais, ruta) DO UPDATE SET n = n + 1",
        dia,
        pais,
        ruta
      );
    }
    if (this.ultimaPoda !== dia) {
      this.ultimaPoda = dia;
      this.sql.exec("DELETE FROM visitas WHERE dia < ?", diaLimite(DIAS_HISTORIAL + 5));
      this.sql.exec("DELETE FROM paises WHERE dia < ?", diaLimite(DIAS_HISTORIAL + 5));
    }
    return true;
  }

  estadisticas() {
    const desde = diaLimite(DIAS_HISTORIAL);
    const dias = {};
    for (const f of this.sql.exec("SELECT dia, ruta, n FROM visitas WHERE dia >= ? ORDER BY dia, ruta", desde)) {
      (dias[f.dia] ||= {})[f.ruta] = f.n;
    }
    const paises = {};
    for (const f of this.sql.exec("SELECT dia, pais, ruta, n FROM paises WHERE dia >= ? ORDER BY dia, pais, ruta", desde)) {
      ((paises[f.dia] ||= {})[f.pais] ||= {})[f.ruta] = f.n;
    }
    return { generado: new Date().toISOString(), dias, paises };
  }
}

const SIN_CONTENIDO = () => new Response(null, { status: 204, headers: { "Cache-Control": "no-store" } });

async function esPaginaReal(env, request, ruta) {
  // Solo cuentan rutas que existen como página HTML en la web (así no se puede inflar con rutas inventadas).
  try {
    const r = await env.ASSETS.fetch(new Request(new URL(ruta, request.url), { method: "GET" }));
    return r.status === 200 && (r.headers.get("Content-Type") || "").includes("text/html");
  } catch {
    return false;
  }
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const stub = () => env.CONTADOR.get(env.CONTADOR.idFromName("global"));

    // Verificación de Google Search Console (método «Archivo HTML»): se sirve aquí, con 200 y sin redirección,
    // porque los assets redirigirían /x.html a /x (html_handling auto-trailing-slash).
    if (url.pathname === "/" + VERIFICACION_GOOGLE) {
      return new Response("google-site-verification: " + VERIFICACION_GOOGLE, {
        headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
      });
    }

    if (url.pathname === "/_c") {
      if (request.method !== "POST") return new Response("Método no permitido", { status: 405, headers: { Allow: "POST" } });
      const largo = Number(request.headers.get("Content-Length") || 0);
      if (largo > MAX_CUERPO) return SIN_CONTENIDO();
      let ruta = null;
      try {
        ruta = validarRuta((await request.text()).slice(0, MAX_CUERPO));
      } catch {
        ruta = null;
      }
      if (ruta && (await esPaginaReal(env, request, ruta))) {
        const pais = /^[A-Z][A-Z0-9]$/.test(request.cf?.country || "") ? request.cf.country : "XX";
        ctx.waitUntil(stub().sumar(diaUTC(), ruta, pais));
      }
      return SIN_CONTENIDO();
    }

    if (url.pathname === "/_estadisticas.json") {
      if (request.method !== "GET" && request.method !== "HEAD") {
        return new Response("Método no permitido", { status: 405, headers: { Allow: "GET, HEAD" } });
      }
      const datos = await stub().estadisticas();
      return new Response(request.method === "HEAD" ? null : JSON.stringify(datos), {
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "public, max-age=60",
          "X-Content-Type-Options": "nosniff",
        },
      });
    }

    return env.ASSETS.fetch(request);
  },
};
