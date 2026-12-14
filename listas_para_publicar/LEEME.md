# listas_para_publicar/

Aquí deja la fábrica las páginas aprobadas, una carpeta `listas_para_publicar/<slug>/` con `index.html`
(la página) y `ficha.json` (fuentes, control de calidad, huella sha256 y cómo se aprobó).

- Con `"aprobacion": "automatica"` en `fabrica/config.json`, entra aquí todo lo que supera el control de
  calidad, salvo que `data/aprobaciones.json` tenga una decisión tuya en contra (la tuya manda siempre).
  Con `"manual"`, solo entra lo que apruebas en el panel (`fabrica/index.html`).
- `scripts/construir.py` copia cada página a su ruta en `sitio/` (campo `ruta_publicacion`) y la enlaza
  desde la portada y el `sitemap.xml`. `scripts/publicar.py` la sube.
- Esta carpeta **sí se versiona**: es parte de la web publicada.
- Para retirar una página: borra su carpeta y vuelve a lanzar `scripts/publicar.py --sin-fabrica`.
