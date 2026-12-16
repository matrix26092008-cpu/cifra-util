# ZETTA — Plan inicial (pendiente de tu OK)

Entrenador personal con IA convertido en videojuego competitivo: gimnasio + alimentación, rangos que cuestan años, monedas Z, tienda y ruleta diaria.

- Esquema completo de la base de datos: [`supabase/migrations/0001_init.sql`](supabase/migrations/0001_init.sql) (probado en Postgres 16: se aplica sin errores, las 29 tablas tienen RLS, la compra en la tienda descuenta bien y rechaza saldo insuficiente, y las monedas no se pueden cobrar dos veces).
- Variables de entorno: [`.env.example`](.env.example).
- Logo: [`public/brand/`](public/brand/). Z gótica de cuchillas, negra mate, con puntas largas y espinas, a partir de tu referencia. Es vectorial (SVG), así que se ve nítida a cualquier tamaño. Versiones: `zetta-z-cuchillo.svg` (acero mate con textura, para fondo negro), `zetta-z-negra.svg`, `zetta-z-blanca.svg` e icono de app.

---

## 1. Estructura de carpetas

```
zetta/
├─ app/
│  ├─ (publica)/               página de venta (/), /privacidad, /condiciones, /i/[codigo]
│  ├─ (auth)/                  /entrar, /auth/callback, /sesion-cerrada
│  ├─ (juego)/                 solo con sesión + suscripción activa
│  │  ├─ lobby/                Inicio: operador, insignia, barra de división, racha, JUGAR
│  │  ├─ misiones/             misión principal (entreno) y secundarias (proteína, kcal)
│  │  ├─ arsenal/              Recarga: foto del plato, qué comer, menú y lista de la compra
│  │  ├─ clasificacion/        amigos, duelos, liga semanal
│  │  ├─ perfil/               radar RPG, logros, temporadas, inventario
│  │  ├─ tienda/               avatares, fondos, marcos (monedas Z)
│  │  ├─ ruleta/               tirada diaria gratuita
│  │  ├─ checkin/              cámara en directo (getUserMedia)
│  │  ├─ progreso/             fotos de progreso (opcional, con consentimiento aparte)
│  │  └─ cuenta/               Mi cuenta: plan, portal de pago, invitaciones, privacidad
│  ├─ creacion-operador/       cuestionario en chat con la IA + muro de pago al final
│  └─ api/
│     ├─ coach/                chat con el entrenador (streaming)
│     ├─ plan/                 genera rutina + menú + lista de la compra
│     ├─ meals/analyze/        foto del plato → macros (JSON con esquema)
│     ├─ suggest/              qué comer con lo que falta del día
│     ├─ checkin/              recibe la foto, hora del servidor, hash, validación IA
│     ├─ progress/             fotos de progreso y valoración de mejora
│     ├─ shop/ · wheel/        compra y ruleta (aleatoriedad en el servidor)
│     ├─ webhooks/lemonsqueezy/
│     └─ cron/tick/            cierre de días por zona horaria
├─ components/
│  ├─ hud/                     marcos con esquinas cortadas, retícula, números grandes
│  ├─ rank/                    insignias SVG, barra de división, secuencias de subida/bajada
│  └─ fx/                      sonido (Web Audio), vibración, glitch, confeti seco
├─ lib/
│  ├─ game/                    LÓGICA PURA Y TESTEADA: rangos, rachas, días cumplidos, ascensos, ruleta, monedas
│  ├─ nutrition/               Mifflin-St Jeor, macros por día de entreno o descanso
│  ├─ ai/                      cliente Claude, prompts, esquemas zod, límites y registro de tokens
│  ├─ images/                  redimensionar a 1024 px, dHash, cifrado AES-GCM
│  ├─ billing/                 Lemon Squeezy: precios, checkout, firma del webhook, invitaciones
│  └─ supabase/                clientes (navegador, servidor, service role) y tipos generados
├─ middleware.ts               sesión, sesión única, suscripción activa
├─ supabase/migrations/
├─ public/ (brand, sonidos, manifest, iconos)
└─ tests/                      Vitest (lógica) + Playwright (flujos clave)
```

## 2. Base de datos (resumen; la SQL completa está en la migración)

| Bloque | Tablas |
|---|---|
| Configuración | `game_config`: tabla de días por división, márgenes, comodines, límites de IA, premios en monedas y gajos de la ruleta. Todo se cambia sin tocar código |
| Operador | `profiles` (clase, objetivo, promesa semanal, días de la semana, consentimientos, sesión activa, código de invitación) |
| Entrenador y plan | `coach_messages`, `weekly_plans` (rutina, menú y lista de la compra en JSON validado), `daily_targets`, `exercise_logs`, `weight_logs` |
| Recarga | `meals` (guarda también la estimación original de la IA para comparar) |
| Verificación | `checkins` (hora del servidor, hash perceptual, veredicto IA; solo uno válido por día), `wildcards`, `day_results` |
| Rango | `rank_state`, `rank_events` (cada subida o bajada queda en cola hasta que su animación se ha visto) |
| Social | `achievements`, `user_achievements`, `seasons`, `user_seasons`, `friendships`, `duels`, función `friends_leaderboard` (solo apodo, rango y avatar, nunca fotos) |
| Progreso físico | `progress_reviews` (rutas a fotos cifradas, nivel de mejora, bonus, aviso de salud) |
| Pagos | `subscriptions`, `webhook_events` (idempotencia por hash del cuerpo), `referrals` (un premio por amigo y sin autoinvitación, garantizado por la propia base de datos) |
| Costes | `ai_usage` (tokens por usuario, tipo y día) |
| Economía | `wallets` (el saldo nunca puede ser negativo), `coin_transactions` (cada premio se cobra una sola vez), `shop_items`, `inventory`, `daily_spins` (una tirada al día) |

Seguridad: el navegador solo puede **leer** lo suyo. Solo puede escribir directamente comidas, peso, series y mensajes al entrenador. Rango, racha, monedas, check-ins y suscripción los escribe únicamente el servidor. La compra en la tienda es una función atómica que comprueba rango, saldo y si ya tienes el objeto.

## 3. Lo que has añadido: subidas y bajadas muy visuales + monedas, tienda y ruleta

**Subida o bajada de rango, como en un juego competitivo**
- El servidor deja cada cambio en `rank_events`. La próxima vez que abras la app se reproduce la secuencia a pantalla completa, aunque haya pasado de noche.
- Subida: la barra se llena y sale «+1 DÍA CUMPLIDO». Si cambias de división, la insignia se rompe en un glitch rojo y aparece la nueva. Si cambias de rango, hay cuenta atrás, impacto, la insignia nueva gira en 3D y vibra el móvil.
- Bajada: la pantalla parpadea en rojo, la insignia se agrieta y cae, y el contador baja número a número («−12 DÍAS») hasta tu nueva división: «RACHA PERDIDA — Has caído a Oro 2. Recupéralo.»
- Sonidos: los genero con Web Audio en el propio código (arpegio que sube con un golpe grave para subir; tono que cae con ruido distorsionado para bajar; un «tic» por cada punto que se suma o se resta). Así no hay archivos con licencia, se pueden desactivar, respetan el modo silencio y, con prefers-reduced-motion, se muestra una versión sin movimiento.

**Monedas Z**
- Se ganan jugando: día cumplido +20, cada misión secundaria +5, subida de división +50, subida de rango +200, logro +100, duelo ganado +75 y amigo que se suscribe +300. Todas las cifras están en `game_config`.
- **Propuesta: no se venden con dinero real.** En España hay una ley en marcha sobre las cajas de botín, y una ruleta con monedas de pago se parecería al juego de azar. Además, que solo se ganen entrenando refuerza el principio de «premiamos la constancia».

**Ruleta diaria**: una tirada gratis al día (de 5 a 250 monedas, con probabilidades configurables). El resultado lo decide el servidor antes de la animación, así que no se puede trucar desde el navegador. No hay tiradas extra de pago.

**Tienda**: avatares de operador, fondos del Lobby, marcos de insignia y títulos, con rarezas (común, raro, épico y legendario). Algunos solo se pueden comprar a partir de cierto rango (por ejemplo, desde Oro), para que sirvan de presumir. Las ilustraciones serán SVG propias con el mismo estilo.

## 4. Decisiones técnicas que conviene que conozcas

1. **Proceso diario a las 00:05 de cada usuario.** El plan gratuito de Vercel solo permite un cron al día. Por eso lo lanza Supabase (`pg_cron`) cada 15 minutos contra `/api/cron/tick`, y cierra los días de los usuarios para los que ya son más de las 00:05. Es idempotente: si se ejecuta dos veces, no castiga dos veces.
2. **Sesión única.** Al entrar desde un dispositivo nuevo se guarda el `session_id` del token y se cierran las demás sesiones. El middleware compara ese identificador en cada petición y, si no coincide, muestra «Tu cuenta se ha abierto en otro dispositivo».
3. **Premio de invitación (un mes gratis).** Lemon Squeezy no tiene «saldo a favor». Propuesta: al amigo se le aplica un código de descuento del 100 % en el primer mes al pagar, y al que invita se le da un mes de servicio gratis con la pausa en modo «free» de Lemon Squeezy, que no cobra y no corta el acceso. Lo compruebo contra su API en la fase (j) antes de darlo por bueno.
4. **IA.** Uso Claude Haiku 5.5 para las fotos (plato, check-in y desnudez) y Claude Sonnet 5.5 para las rutinas, los menús y el chat, siempre desde el servidor con salida estructurada y validada con zod. Con Sonnet 5.5 activo la alternativa automática del servidor si la IA rechaza una petición, para que el usuario no se quede sin respuesta.
5. **Fotos.** Se suben siempre a través del servidor, que las reduce a 1024 px, calcula el hash y les pone la hora. Las de progreso se cifran además con AES-GCM antes de guardarlas en el bucket privado y solo se muestran con URLs firmadas de 60 segundos.
6. **Interpretaciones del enunciado** (dímelo si alguna no es así):
   - La penalización de nutrición desde Platino se aplica en los días prometidos que verificaste con foto pero en los que fallaste las calorías o la proteína. Los días de descanso no restan.
   - Un día prometido con foto pero sin cumplir la nutrición no rompe la racha; simplemente no cuenta como día cumplido.
   - La app es para mayores de 18 años, no solo la parte de las fotos de progreso: tu público es de 18 a 35 y la app trata datos de salud.

## 5. Fases

(a) Autenticación, sistema visual (Lobby, navegación, sonido, vibración, glitch, logo) y creación de operador con la IA → (b) plan semanal de entreno y comida → (c) objetivos y panel → (d) foto del plato → (e) qué comer → (f) check-in en directo, rangos, rachas, **secuencias de subida y bajada** y clasificación → **(f2) monedas Z, tienda y ruleta** → (g) fotos de progreso → (h) pagos y webhooks → (i) sesión única → (j) invitaciones → (k) página de venta y páginas legales → (l) PWA y despliegue en Vercel.

Pruebas automáticas (Vitest): macros, días cumplidos, rachas, bajadas, ascensos (incluida la vuelta al 75 % si falla la semana de ascenso), suelo en Hierro 4, comodín, tope de 6 días por semana, webhooks (firma e idempotencia), invitaciones, ruleta (reparto de probabilidades) y tienda.

## 6. Lo que necesito que decidas

1. **¿Dónde vive el código?** Este repositorio es *Cifra Útil*, que es otro proyecto. Recomiendo un repositorio nuevo, `zetta`, para desplegarlo limpio en Vercel. Mientras decides, el plan está en la carpeta `zetta/`.
2. **Días prometidos.** ¿El usuario elige días concretos (por ejemplo, L-X-V-S) o solo un número por semana? Recomiendo días concretos: así la regla de «a las 23:59 se rompe la racha» queda clara. Se podrían cambiar una vez al mes, junto con el número.
3. **¿Monedas solo ganadas jugando** (recomendado) o también de pago?
4. **Logo:** decidido (Z gótica de cuchillas, negra mate).
