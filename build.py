#!/usr/bin/env python3
"""Genera index.html (página completa para GitHub Pages) a partir de src/salgo.html.

src/salgo.html es la versión que se publica como Artifact en Claude: no lleva
<!doctype>, <html>, <head> ni <body> porque Claude los agrega al publicar.
Este script los agrega para que la página funcione en cualquier hosting.
Uso: python3 build.py
"""
from pathlib import Path

root = Path(__file__).parent
src = (root / "src" / "salgo.html").read_text(encoding="utf-8")
cut = src.index("<style>")
head_extra, body = src[:cut].strip(), src[cut:]

page = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{head_extra}
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px system-ui,-apple-system,sans-serif}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head>
<body>
{body}
</body>
</html>
"""
(root / "index.html").write_text(page, encoding="utf-8")
print("index.html generado")
