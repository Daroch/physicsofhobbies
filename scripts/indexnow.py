#!/usr/bin/env python3
"""Avisa por IndexNow de los artículos que han cambiado en un push.

Lo lanza el job `deploy` de .github/workflows/deploy.yml, ya con la web
desplegada, pasándole los ficheros de src/content/blog/ que tocó el push.
IndexNow reparte el aviso entre los buscadores adheridos (Bing, Yandex, Seznam,
Naver…); del índice de Bing tiran a su vez DuckDuckGo, Ecosia, Copilot y la
búsqueda de ChatGPT. **Google no participa**: allí sigue mandando el sitemap.

La clave no es un secreto: IndexNow la verifica pidiendo
https://physicsofhobbies.com/<clave>.txt, que está en public/. Cambiarla es
generar otra, renombrar el fichero y actualizar CLAVE.

Solo se envían URLs que estén en el sitemap publicado. Así un fichero que no
genera página (un borrador con `_` delante, uno borrado, un nombre mal escrito)
no llega a enviarse, y si el sitemap no se puede leer no se envía nada.

Uso:
    python3 scripts/indexnow.py src/content/blog/2026-12-22-algo.md [...]
    python3 scripts/indexnow.py --dry-run src/content/blog/*.md
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import PurePosixPath

HOST = "physicsofhobbies.com"
SITIO = f"https://{HOST}"
CLAVE = "f7a68d3ff20671216158602ca734ad76"
ENDPOINT = "https://api.indexnow.org/indexnow"
SITEMAP = f"{SITIO}/sitemap-0.xml"
AGENTE = "physicsofhobbies-indexnow/1.0"
REINTENTOS = 5
ESPERA = 60  # segundos


def leer(url):
    peticion = urllib.request.Request(url, headers={"User-Agent": AGENTE})
    with urllib.request.urlopen(peticion, timeout=30) as respuesta:
        return respuesta.read().decode("utf-8")


def urls_del_sitemap():
    return set(re.findall(r"<loc>([^<]+)</loc>", leer(f"{SITEMAP}?t={int(time.time())}")))


def url_de(fichero):
    ruta = PurePosixPath(fichero)
    if ruta.suffix not in (".md", ".mdx") or ruta.name.startswith("_"):
        return None
    return f"{SITIO}/blog/{ruta.stem}/"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ficheros", nargs="*")
    parser.add_argument("--dry-run", action="store_true", help="enseña qué se enviaría, sin enviarlo")
    args = parser.parse_args()

    candidatas = sorted({u for u in map(url_de, args.ficheros) if u})
    if not candidatas:
        print("IndexNow: el push no toca ningún artículo, no hay nada que avisar.")
        return 0

    # Recién desplegado, la CDN de Pages puede seguir sirviendo el sitemap
    # anterior unos minutos: se reintenta antes de dar una URL por no publicada.
    for intento in range(REINTENTOS + 1):
        try:
            publicadas = urls_del_sitemap()
        except (urllib.error.URLError, TimeoutError) as error:
            print(f"IndexNow: no se pudo leer el sitemap ({error}); no se envía nada.")
            return 1
        if set(candidatas) <= publicadas or intento == REINTENTOS:
            break
        print(f"  el sitemap aún no las tiene todas; reintento en {ESPERA} s")
        time.sleep(ESPERA)

    urls = [u for u in candidatas if u in publicadas]
    for u in sorted(set(candidatas) - set(urls)):
        print(f"  fuera (no está en el sitemap): {u}")
    if not urls:
        print("IndexNow: ninguna URL candidata está publicada.")
        return 0
    # La portada lista los posts nuevos, así que también ha cambiado.
    urls.append(f"{SITIO}/")

    cuerpo = {"host": HOST, "key": CLAVE, "keyLocation": f"{SITIO}/{CLAVE}.txt", "urlList": urls}
    print("IndexNow:\n  " + "\n  ".join(urls))
    if args.dry_run:
        print("(--dry-run: no se envía)")
        return 0

    peticion = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(cuerpo).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": AGENTE},
        method="POST",
    )
    try:
        with urllib.request.urlopen(peticion, timeout=30) as respuesta:
            # 200: aceptado. 202: aceptado, la clave aún está pendiente de validar.
            print(f"IndexNow: HTTP {respuesta.status}")
            return 0
    except urllib.error.HTTPError as error:
        # 403: la clave no cuadra con el fichero publicado. 422: URLs de otro host.
        # 429: demasiadas peticiones.
        print(f"IndexNow: HTTP {error.code} {error.reason} {error.read().decode('utf-8', 'replace')[:300]}")
        return 1
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"IndexNow: sin respuesta ({error})")
        return 1


if __name__ == "__main__":
    sys.exit(main())
