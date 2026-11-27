# Casa Virgilio · Carta de vinos (QR)

Sitio público: https://cavavirgilio.lacasadevirgilio.workers.dev — Cloudflare Workers Builds despliega solo cada push a `main`.

## Fuera de carta semanal
Cuando Cristian manda una foto de los platos fuera de carta:
1. Leer la foto y transcribir platos y precios (si hay).
2. `python3 scripts/fuera_de_carta.py AAAA-MM-DD --plato "Nombre" "Descripción" FOTO [--precio "18.000"] --plato ...` (fecha = día de publicación, una foto por plato).
   Sin foto: `-` en lugar de FOTO. Para sacarlo: `--quitar`. Cada semana reemplaza a la anterior.
3. Commit y push a `main`. Se oculta solo a los 9 días.

## Carta de vinos
Datos en `public/index.html` (array `carta`, `NOTAS`, `FOTOS`). Precios por botella en ARS.
