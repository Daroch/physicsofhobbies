#!/usr/bin/env python3
"""Informe mensual de Search Console: qué tocar el mes que viene.

Responde a dos preguntas, que son las dos palancas que tiene el sitio sin
gastar dinero:

1. **Títulos que no convierten.** Páginas que Google ya enseña en la primera
   página y que casi nadie pincha. Ahí el problema no es el posicionamiento,
   es lo que se ve en el resultado: título y `description`.
2. **Demanda sin página propia.** Búsquedas por las que el sitio sale, pero
   tarde (posición > 15). Suele ser señal de que ninguna página responde a esa
   intención y otra le hace de suplente. Son candidatas a post nuevo o a elegir
   el próximo producto de Physics v3.

Consulta la API directamente (no los CSV de gsc_pull.py), con dimensiones sin
fecha, para que la posición venga ponderada por impresiones desde el origen.
Las cifras son de datos consolidados (`FINAL`), que GSC cierra con 2-3 días de
retraso.

Uso:
    venv/bin/python scripts/informe_mensual.py                  # escribe el .md
    venv/bin/python scripts/informe_mensual.py --telegram       # y manda el resumen
    venv/bin/python scripts/informe_mensual.py --stdout         # solo por pantalla

`--telegram` lee TELEGRAM_TOKEN y TELEGRAM_CHAT_ID del entorno. En el Oracle
los pone el servicio `informe-gsc` desde /etc/aviso-reinicio.env (mismo bot,
@ThotReportsBot).
"""
import argparse
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gsc_pull import RAIZ, abrir_sesion, consultar  # noqa: E402

try:
    from dotenv import load_dotenv
except ImportError:  # en el servidor no hace falta: el entorno lo da systemd
    load_dotenv = None

SITIO_URL = "https://physicsofhobbies.com"
DESTINO = RAIZ / "notas" / "stats" / "informes"
VACIAS = {
    "de", "del", "la", "las", "el", "los", "un", "una", "y", "o", "a", "en", "para",
    "por", "con", "que", "se", "como", "cómo", "es", "mejor", "lo", "al",
}


# ── utilidades ─────────────────────────────────────────────────────────────────

def corta(url):
    ruta = url.replace(SITIO_URL, "") or "/"
    m = re.match(r"^/blog/\d{4}-\d{2}-\d{2}-(.+)/$", ruta)
    return m.group(1) if m else ruta


def clave_de_grupo(consulta):
    """Agrupa variantes de una misma búsqueda: sin tildes, sin palabras vacías,
    sin plurales simples y sin importar el orden («cómo se mide el ruido» y
    «como medir ruido» no caen juntas, pero «termometro infrarrojo cocina» y
    «termómetro cocina infrarrojos» sí)."""
    sin_tildes = "".join(
        c for c in unicodedata.normalize("NFD", consulta.lower()) if unicodedata.category(c) != "Mn"
    )
    palabras = []
    for p in re.findall(r"[a-z0-9]+", sin_tildes):
        if p in VACIAS:
            continue
        if len(p) > 4 and p.endswith("es"):
            p = p[:-2]
        elif len(p) > 3 and p.endswith("s"):
            p = p[:-1]
        palabras.append(p)
    return " ".join(sorted(palabras))


def fila(f):
    return {
        "keys": f.get("keys", []),
        "clics": f.get("clicks", 0),
        "impr": f.get("impressions", 0),
        "pos": f.get("position", 0.0),
    }


def ctr(clics, impr):
    return clics / impr if impr else 0.0


# ── datos ──────────────────────────────────────────────────────────────────────

def descargar(sesion, sitio, inicio, fin):
    def q(dims, a=inicio, b=fin):
        return [fila(f) for f in consultar(sesion, sitio, a.isoformat(), b.isoformat(), dims, "FINAL")]

    dias = (fin - inicio).days + 1
    ant_fin = inicio - timedelta(days=1)
    ant_inicio = ant_fin - timedelta(days=dias - 1)
    return {
        "total": (q([]) or [fila({})])[0],
        "total_ant": (q([], ant_inicio, ant_fin) or [fila({})])[0],
        "paginas": q(["page"]),
        "paginas_ant": q(["page"], ant_inicio, ant_fin),
        "pagina_consulta": q(["page", "query"]),
        "consultas": q(["query"]),
        "ant": (ant_inicio, ant_fin),
    }


# ── análisis ───────────────────────────────────────────────────────────────────

def titulos_que_no_convierten(d, min_impr, max_pos, max_ctr):
    por_pagina = defaultdict(list)
    for r in d["pagina_consulta"]:
        por_pagina[r["keys"][0]].append(r)

    salida = []
    for p in d["paginas"]:
        url = p["keys"][0]
        if p["impr"] < min_impr or p["pos"] > max_pos or ctr(p["clics"], p["impr"]) > max_ctr:
            continue
        consultas = sorted(por_pagina.get(url, []), key=lambda r: -r["impr"])
        visibles = sum(r["impr"] for r in consultas)
        top = consultas[0] if consultas else None
        salida.append({
            "url": url,
            "impr": p["impr"],
            "clics": p["clics"],
            "pos": p["pos"],
            "consultas": consultas[:3],
            # GSC anonimiza las búsquedas raras: esta es la parte que sí se ve.
            "visible": visibles / p["impr"] if p["impr"] else 0,
            # Si una sola búsqueda aporta casi todo, puede ser una persona o un
            # bot repitiéndola, no demanda real.
            "concentrada": bool(top and top["impr"] / p["impr"] >= 0.6),
        })
    return sorted(salida, key=lambda x: -x["impr"])


def demanda_sin_pagina(d, min_impr, min_pos):
    mejor_pagina = {}
    for r in d["pagina_consulta"]:
        url, consulta = r["keys"]
        if consulta not in mejor_pagina or r["pos"] < mejor_pagina[consulta]["pos"]:
            mejor_pagina[consulta] = {"url": url, "pos": r["pos"]}

    grupos = defaultdict(lambda: {"impr": 0, "clics": 0, "pos_x_impr": 0.0, "variantes": []})
    for r in d["consultas"]:
        consulta = r["keys"][0]
        g = grupos[clave_de_grupo(consulta)]
        g["impr"] += r["impr"]
        g["clics"] += r["clics"]
        g["pos_x_impr"] += r["pos"] * r["impr"]
        g["variantes"].append((r["impr"], consulta))

    salida = []
    for g in grupos.values():
        pos = g["pos_x_impr"] / g["impr"] if g["impr"] else 0
        if g["impr"] < min_impr or pos <= min_pos:
            continue
        variantes = [c for _, c in sorted(g["variantes"], reverse=True)]
        pagina = mejor_pagina.get(variantes[0])
        salida.append({**g, "pos": pos, "variantes": variantes, "pagina": pagina})
    return sorted(salida, key=lambda x: -x["impr"])


def movimientos(d, n=5):
    antes = {p["keys"][0]: p for p in d["paginas_ant"]}
    cambios = []
    for p in d["paginas"]:
        a = antes.get(p["keys"][0])
        cambios.append((p["impr"] - (a["impr"] if a else 0), p, a))
    for url, a in antes.items():
        if url not in {p["keys"][0] for p in d["paginas"]}:
            cambios.append((-a["impr"], {"keys": [url], "impr": 0, "clics": 0, "pos": 0}, a))
    cambios.sort(key=lambda x: x[0])
    return cambios[-n:][::-1], cambios[:n]


# ── salida ─────────────────────────────────────────────────────────────────────

def variacion(ahora, antes):
    if not antes:
        return "sin datos previos"
    return f"{(ahora - antes) / antes:+.0%}"


def markdown(d, inicio, fin, titulos, demanda, subidas, bajadas, args):
    t, ta = d["total"], d["total_ant"]
    a_ini, a_fin = d["ant"]
    L = [
        f"# Informe de Search Console, {inicio:%d/%m} – {fin:%d/%m/%Y}",
        "",
        f"Generado el {date.today():%d/%m/%Y} con `scripts/informe_mensual.py`. Datos consolidados; "
        f"se comparan con los {(fin - inicio).days + 1} días anteriores ({a_ini:%d/%m} – {a_fin:%d/%m}).",
        "",
        "| | Ahora | Antes | Cambio |",
        "|---|---|---|---|",
        f"| Impresiones | {t['impr']:.0f} | {ta['impr']:.0f} | {variacion(t['impr'], ta['impr'])} |",
        f"| Clics | {t['clics']:.0f} | {ta['clics']:.0f} | {variacion(t['clics'], ta['clics'])} |",
        f"| CTR | {ctr(t['clics'], t['impr']):.1%} | {ctr(ta['clics'], ta['impr']):.1%} | |",
        f"| Posición media | {t['pos']:.1f} | {ta['pos']:.1f} | |",
        "",
        "Con estos volúmenes, una diferencia de 2-3 clics entre periodos es ruido.",
        "",
        "## 1. Títulos que no convierten",
        "",
        f"Páginas con ≥ {args.min_impr_titulos} impresiones, posición media ≤ {args.max_pos:g} y "
        f"CTR ≤ {args.max_ctr:.0%}. Candidatas a reescribir `title` y `description`.",
        "",
    ]
    if not titulos:
        L += ["Ninguna este mes.", ""]
    for x in titulos:
        aviso = " ⚠️ **una sola búsqueda aporta ≥ 60 %: puede ser ruido**" if x["concentrada"] else ""
        L.append(
            f"- **{corta(x['url'])}** — {x['impr']:.0f} impr., {x['clics']:.0f} clics, "
            f"posición {x['pos']:.1f}{aviso}"
        )
        if x["consultas"]:
            for c in x["consultas"]:
                L.append(f"  - «{c['keys'][1]}»: {c['impr']:.0f} impr., posición {c['pos']:.1f}")
            L.append(f"  - (búsquedas visibles: {x['visible']:.0%} de las impresiones; el resto, anonimizado)")
        else:
            L.append("  - (todas sus búsquedas están anonimizadas)")
    L += [
        "",
        "## 2. Demanda sin página propia",
        "",
        f"Búsquedas (agrupando variantes) con ≥ {args.min_impr_demanda} impresiones y posición media "
        f"> {args.min_pos:g}. La página indicada es la mejor colocada para la variante principal: "
        "si no responde a esa intención, falta un post.",
        "",
    ]
    if not demanda:
        L += ["Ninguna este mes.", ""]
    for g in demanda[: args.max_filas]:
        otras = g["variantes"][1:4]
        extra = f" (también: {', '.join('«' + v + '»' for v in otras)})" if otras else ""
        pagina = (
            f" → hoy sale **{corta(g['pagina']['url'])}** en posición {g['pagina']['pos']:.0f}"
            if g["pagina"] else ""
        )
        L.append(
            f"- «{g['variantes'][0]}»{extra}: {g['impr']:.0f} impr., posición {g['pos']:.1f}{pagina}"
        )
    L += ["", "## 3. Páginas que más se mueven", "", "| Cambio en impresiones | Ahora | Pos. | Página |", "|---|---|---|---|"]
    for delta, p, a in subidas + bajadas:
        if delta == 0:
            continue
        L.append(f"| {delta:+.0f} | {p['impr']:.0f} | {p['pos']:.1f} | {corta(p['keys'][0])} |")
    L.append("")
    return "\n".join(L)


def resumen_telegram(d, inicio, fin, titulos, demanda, ruta):
    t, ta = d["total"], d["total_ant"]
    L = [
        f"📈 Physics of Hobbies · GSC {inicio:%d/%m}–{fin:%d/%m}",
        f"{t['impr']:.0f} impresiones ({variacion(t['impr'], ta['impr'])}), "
        f"{t['clics']:.0f} clics (antes {ta['clics']:.0f}), posición {t['pos']:.1f}",
        "",
        f"Títulos que no convierten: {len(titulos)}",
    ]
    for x in titulos[:4]:
        ruido = " (¿ruido?)" if x["concentrada"] else ""
        L.append(f"• {corta(x['url'])[:55]} — {x['impr']:.0f} impr., pos {x['pos']:.1f}{ruido}")
    L += ["", f"Demanda sin página: {len(demanda)}"]
    for g in demanda[:4]:
        L.append(f"• «{g['variantes'][0]}» — {g['impr']:.0f} impr., pos {g['pos']:.0f}")
    if ruta:
        L += ["", f"Informe completo: {ruta}"]
    return "\n".join(L)[:4000]


def enviar_telegram(texto):
    token, chat = os.getenv("TELEGRAM_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat:
        sys.exit("--telegram necesita TELEGRAM_TOKEN y TELEGRAM_CHAT_ID en el entorno")
    datos = urllib.parse.urlencode({"chat_id": chat, "text": texto, "disable_web_page_preview": "true"})
    with urllib.request.urlopen(
        f"https://api.telegram.org/bot{token}/sendMessage", data=datos.encode(), timeout=30
    ) as respuesta:
        if not json.load(respuesta).get("ok"):
            sys.exit("Telegram respondió ok=false")


# ── main ───────────────────────────────────────────────────────────────────────

def main():
    if load_dotenv:
        load_dotenv(RAIZ / ".env")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--site", default=os.getenv("GSC_SITE_URL", "sc-domain:physicsofhobbies.com"))
    p.add_argument("--credentials", default=os.getenv("GSC_SERVICE_ACCOUNT_JSON"))
    p.add_argument("--dias", type=int, default=28, help="ventana (28 por defecto: cuatro semanas enteras)")
    p.add_argument("--out", default=str(DESTINO))
    p.add_argument("--stdout", action="store_true", help="imprime el informe y no escribe fichero")
    p.add_argument("--telegram", action="store_true", help="manda además un resumen por Telegram")
    p.add_argument("--min-impr-titulos", type=int, default=30)
    p.add_argument("--max-pos", type=float, default=10)
    p.add_argument("--max-ctr", type=float, default=0.01)
    p.add_argument("--min-impr-demanda", type=int, default=8)
    p.add_argument("--min-pos", type=float, default=15)
    p.add_argument("--max-filas", type=int, default=20)
    args = p.parse_args()

    fin = date.today() - timedelta(days=3)
    inicio = fin - timedelta(days=args.dias - 1)
    d = descargar(abrir_sesion(args.credentials), args.site, inicio, fin)

    titulos = titulos_que_no_convierten(d, args.min_impr_titulos, args.max_pos, args.max_ctr)
    demanda = demanda_sin_pagina(d, args.min_impr_demanda, args.min_pos)
    subidas, bajadas = movimientos(d)
    texto = markdown(d, inicio, fin, titulos, demanda, subidas, bajadas, args)

    ruta = None
    if args.stdout:
        print(texto)
    else:
        destino = Path(args.out).expanduser()
        destino.mkdir(parents=True, exist_ok=True)
        ruta = destino / f"informe-{fin:%Y-%m-%d}.md"
        ruta.write_text(texto, encoding="utf-8")
        print(f"Informe: {ruta}")

    if args.telegram:
        enviar_telegram(resumen_telegram(d, inicio, fin, titulos, demanda, ruta))
        print("Resumen enviado por Telegram.")


if __name__ == "__main__":
    main()
