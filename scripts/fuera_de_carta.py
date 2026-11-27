#!/usr/bin/env python3
"""Actualiza el bloque Fuera de carta de public/index.html.
Uso: python3 scripts/fuera_de_carta.py FOTO.jpg AAAA-MM-DD "Plato 1 $ 18.000" "Plato 2" ...
     python3 scripts/fuera_de_carta.py --quitar
"""
import sys, re, html, os, glob
from datetime import date
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(R, "public", "index.html")
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()

def bloque(foto_rel, fecha, items):
    d = date.fromisoformat(fecha)
    filas = ""
    for l in items:
        m = re.match(r"^(.*?)[\s·\-–—]*\$\s*([\d.,]+)\s*$", l.strip())
        if m:
            filas += f'<div class="it"><span class="nm">{html.escape(m[1])}</span><span class="pr">$ {html.escape(m[2])}</span></div>'
        elif l.strip():
            filas += f'<div class="it"><span class="nm">{html.escape(l.strip())}</span></div>'
    img = f'<img src="{foto_rel}" alt="Platos fuera de carta">' if foto_rel else ""
    return (f'<section id="semana" class="fc" data-fecha="{fecha}"><div class="sec-head"><h2>Fuera de carta</h2>'
            f'<div class="sub">PLATOS DE LA SEMANA</div></div><div class="fecha">Semana del {d.day} de {MESES[d.month-1]}</div>'
            f'<div class="fc-items">{filas}</div>{img}</section>')

def main():
    s = open(IDX, encoding="utf-8").read()
    if sys.argv[1] == "--quitar":
        nuevo = ""
    else:
        foto, fecha, items = sys.argv[1], sys.argv[2], sys.argv[3:]
        foto_rel = ""
        if foto != "-":
            for f in glob.glob(os.path.join(R, "public", "fc", "*.jpg")): os.remove(f)
            im = Image.open(foto); im = im.convert("RGB"); im.thumbnail((1400, 1400))
            name = f"fc/semana-{fecha}.jpg"
            im.save(os.path.join(R, "public", name), "JPEG", quality=82, optimize=True)
            foto_rel = name
        nuevo = bloque(foto_rel, fecha, items)
    s = re.sub(r"<!--FC_START-->.*?<!--FC_END-->", "<!--FC_START-->" + nuevo + "<!--FC_END-->", s, flags=re.S)
    open(IDX, "w", encoding="utf-8").write(s)

main()
