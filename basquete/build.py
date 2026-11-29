"""Gera a versão instalável (PWA) do Caderno de Quadra a partir de app.html.

app.html é a página publicada no Claude (sem <head>). Este script embrulha
o mesmo conteúdo num documento completo, com manifesto, ícones e service
worker, para rodar no GitHub Pages e ser adicionado à Tela de Início.

Uso: python3 basquete/build.py
"""
import hashlib
import pathlib

AQUI = pathlib.Path(__file__).resolve().parent
corpo = (AQUI / "app.html").read_text(encoding="utf-8")
versao = hashlib.sha1(corpo.encode("utf-8")).hexdigest()[:10]

HEAD = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Quadra">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#D9551B">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
<style>:root{{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px/1.4 system-ui,-apple-system,sans-serif}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head>
<body>
"""

FOOT = """
<script>
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(function(){});
</script>
</body>
</html>
"""

(AQUI / "index.html").write_text(HEAD + corpo + FOOT, encoding="utf-8")

SW = f"""// Gerado por build.py. Guarda o app para funcionar sem internet na quadra.
const CACHE = "quadra-{versao}";
const ARQS = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARQS)).then(() => self.skipWaiting())); }});
self.addEventListener("activate", e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET") return;
  if (/\\.mp4($|\\?)/.test(e.request.url)) return;  // vídeos: deixa o Safari buscar direto (pedidos parciais)
  e.respondWith(fetch(e.request).then(r => {{
    if (r.ok && (new URL(e.request.url).origin === location.origin || e.request.url.includes("fonts.g"))) {{
      const c = r.clone(); caches.open(CACHE).then(k => k.put(e.request, c));
    }}
    return r;
  }}).catch(() => caches.match(e.request).then(r => r || caches.match("index.html"))));
}});
"""
(AQUI / "sw.js").write_text(SW, encoding="utf-8")
print("index.html e sw.js gerados, versão", versao)
