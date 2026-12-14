# listas_para_publicar/

Aquí deja la fábrica las páginas que **tú has aprobado** en el panel (`fabrica/index.html`). Cada carpeta
es `listas_para_publicar/<slug>/` con `index.html` (la página) y `ficha.json` (fuentes, control de calidad,
huella sha256 y tu comentario de aprobación).

- **Nada de aquí está publicado.** Publicar lo haces tú: copia la carpeta a `sitio/<categoría>/<slug>/`
  (la ruta exacta figura en `ficha.json`, campo `ruta_publicacion`) y sube `sitio/`.
- Después de publicar, apunta la página en `data/publicadas.csv` (`slug,url,fecha_publicacion`).
- El contenido de esta carpeta no se versiona (ver `.gitignore`); solo este `LEEME.md`.
