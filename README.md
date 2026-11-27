# Carta de Vinos · Casa Virgilio

Sitio del QR: https://cavavirgilio.lacasadevirgilio.workers.dev
Cloudflare (Workers Builds) despliega automáticamente cada push a `main`.

- `public/index.html`: carta completa.
- Fuera de carta: bloque entre `<!--FC_START-->` y `<!--FC_END-->`, foto en `public/fc/`.
  El bloque es un `<section id="semana" data-fecha="AAAA-MM-DD">` y se oculta solo a los 9 días.
