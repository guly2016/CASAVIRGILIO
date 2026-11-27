#!/usr/bin/env python3
"""Actualiza el bloque Fuera de carta de public/index.html.

Uso:
  python3 scripts/fuera_de_carta.py AAAA-MM-DD --plato "Nombre" "Descripción" FOTO [--precio "18.000"] [--plato ...]
  (FOTO puede ser "-" si el plato no tiene foto; descripción puede ser "")
  python3 scripts/fuera_de_carta.py --quitar
"""
import sys, re, html, os, glob
from datetime import date
from PIL import Image, ImageOps
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(R, "public", "index.html")
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

def parse(args):
    fecha = args[0]; platos = []; i = 1
    while i < len(args):
        if args[i] == "--plato":
            platos.append({"nombre": args[i+1], "desc": args[i+2], "foto": args[i+3], "precio": ""}); i += 4
        elif args[i] == "--precio":
            platos[-1]["precio"] = args[i+1]; i += 2
        else:
            sys.exit(f"Argumento inesperado: {args[i]}")
    return fecha, platos

def main():
    s = open(IDX, encoding="utf-8").read()
    for f in glob.glob(os.path.join(R, "public", "fc", "*.jpg")): os.remove(f)
    if sys.argv[1] == "--quitar":
        nuevo = ""
    else:
        fecha, platos = parse(sys.argv[1:])
        d = date.fromisoformat(fecha)
        cuerpo = ""
        for n, p in enumerate(platos, 1):
            img = ""
            if p["foto"] != "-":
                im = ImageOps.exif_transpose(Image.open(p["foto"])).convert("RGB"); im.thumbnail((1400, 1400))
                name = f"fc/{fecha}-{n}.jpg"
                im.save(os.path.join(R, "public", name), "JPEG", quality=82, optimize=True)
                img = f'<img src="{name}" alt="{html.escape(p["nombre"])}">'
            pr = f'<span class="pr">$ {html.escape(p["precio"])}</span>' if p["precio"] else ""
            ds = f'<div class="ds">{html.escape(p["desc"])}</div>' if p["desc"] else ""
            cuerpo += f'<div class="pl"><div class="it"><span class="nm">{html.escape(p["nombre"])}</span>{pr}</div>{ds}{img}</div>'
        nuevo = (f'<section id="semana" class="fc" data-fecha="{fecha}"><div class="sec-head"><h2>Fuera de carta</h2>'
                 f'<div class="sub">PLATOS DE LA SEMANA</div></div><div class="fecha">Semana del {d.day} de {MESES[d.month-1]}</div>'
                 f'<div class="fc-items">{cuerpo}</div></section>')
    s = re.sub(r"<!--FC_START-->.*?<!--FC_END-->", "<!--FC_START-->" + nuevo + "<!--FC_END-->", s, flags=re.S)
    open(IDX, "w", encoding="utf-8").write(s)

main()
