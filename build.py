#!/usr/bin/env python3
"""Genera index.html (página completa para GitHub Pages) a partir de src/salgo.html.

src/salgo.html es la versión que se publica como Artifact en Claude: no lleva
<!doctype>, <html>, <head> ni <body> porque Claude los agrega al publicar.
Este script los agrega para que la página funcione en cualquier hosting,
y genera sw.js (modo sin internet) a partir de src/sw.js.
Uso: python3 build.py
"""
import hashlib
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
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px system-ui,-apple-system,sans-serif}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head>
<body>
{body}
<script>if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost'))addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{{}}));</script>
</body>
</html>
"""
(root / "index.html").write_text(page, encoding="utf-8")

# Modo sin internet: la versión cambia cuando cambia algo de la página.
parts = [page, (root / "privacidad.html").read_text(encoding="utf-8"),
         (root / "manifest.webmanifest").read_text(encoding="utf-8")]
version = hashlib.sha256("".join(parts).encode()).hexdigest()[:10]
sw = (root / "src" / "sw.js").read_text(encoding="utf-8").replace("__VERSION__", version)
(root / "sw.js").write_text(sw, encoding="utf-8")
print("index.html y sw.js generados (versión " + version + ")")
