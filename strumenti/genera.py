#!/usr/bin/env python3
"""Genera le pagine del sito audio dei materiali LSF e, su richiesta, i QR.

Uso:
  python3 strumenti/genera.py                 # rifà tutte le pagine
  python3 strumenti/genera.py --qr inglese-5/kit-01 --tracce 8 --out cartella_qr
      # QR della pagina del kit (kit.png) e di ogni traccia (t01.png ... t08.png)

Regole fisse (gli indirizzi stampati non devono cambiare mai):
  pagina kit:      BASE/<collana>/<kit>/
  traccia singola: BASE/<collana>/<kit>/#t01   (due cifre, uguale al numero sulla scheda)
  file audio:      <collana>/<kit>/t01.mp3     (si può sostituire, il QR resta valido)
"""
import argparse, hashlib, html, json, os, sys

BASE = "https://lifeschoolfamily.github.io/audio-materiali-lsf"
RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def e(s):
    return html.escape(str(s))


TESTI = {
    "it": {"aiuto": "Trova il numero che vedi sulla scheda e premi ▶", "presto": "Presto qui 🎈",
           "vuoto": "Gli audio di questo kit arrivano presto 🎈", "capo": "↺ Da capo", "lento": "🐢 Piano",
           "voce": "Voce di Mary", "tutti": "tutti gli audio"},
    "en": {"aiuto": "Find your number 🔢 and press ▶ 🎧", "presto": "Soon 🎈",
           "vuoto": "Coming soon 🎈", "capo": "↺ Again", "lento": "🐢 Slow",
           "voce": "Mary's voice", "tutti": "all audio"},
}


def pagina(titolo, corpo, prof, sottotitolo="Life School Family", lingua="it"):
    T = TESTI[lingua]
    css = "../" * prof + "assets/stile.css"
    js = "../" * prof + "assets/lettore.js"
    home = "../" * prof or "./"
    return f"""<!DOCTYPE html>
<html lang="{lingua}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{e(titolo)} - Audio LSF</title>
<link rel="stylesheet" href="{css}">
</head>
<body>
<header><div class="marchio">🎧 {e(sottotitolo)}</div><h1>{e(titolo)}</h1></header>
<main>
{corpo}
</main>
<footer>{T["voce"]} · <a href="{home}">{T["tutti"]}</a> · <a href="https://lifeschoolfamily.github.io/">Life School Family</a></footer>
<script src="{js}"></script>
</body>
</html>
"""


def versione(path):
    with open(path, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def pagina_kit(collana, kit, lingua="it"):
    T = TESTI[lingua]
    cartella = os.path.join(RADICE, collana, kit["slug"])
    os.makedirs(cartella, exist_ok=True)
    tj = os.path.join(cartella, "tracce.json")
    tracce = json.load(open(tj, encoding="utf-8")) if os.path.exists(tj) else []
    righe = []
    for i, t in enumerate(tracce, 1):
        n = int(t.get("n", i))
        tid = f"t{n:02d}"
        mp3 = os.path.join(cartella, tid + ".mp3")
        testa = f'<div class="num">{n}</div><div class="info"><h2>{e(t["titolo"])}</h2>'
        if os.path.exists(mp3):
            righe.append(
                f'<section class="traccia" id="{tid}" data-src="{tid}.mp3?v={versione(mp3)}">'
                f'{testa}<div class="barra"><span></span></div>'
                f'<div class="tasti"><button class="ripeti">{T["capo"]}</button>'
                f'<button class="lento" aria-pressed="false">{T["lento"]}</button></div></div>'
                f'<button class="play" aria-label="Ascolta">▶</button></section>')
        else:
            righe.append(f'<section class="traccia" id="{tid}">{testa}</div>'
                         f'<div class="presto">{T["presto"]}</div></section>')
    if righe:
        corpo = (f'<p class="aiuto">{T["aiuto"]}</p>\n'
                 + "\n".join(righe))
    else:
        corpo = f'<p class="aiuto">{T["vuoto"]}</p>'
    with open(os.path.join(cartella, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina(kit.get("titolo_pagina", kit["titolo"]), corpo, 2, lingua=lingua))


def tutte_le_pagine():
    materiali = json.load(open(os.path.join(RADICE, "materiali.json"), encoding="utf-8"))
    voci_home = []
    for collana, dati in materiali.items():
        voci = []
        for kit in dati["kit"]:
            pagina_kit(collana, kit, dati.get("lingua", "it"))
            voci.append(f'<a href="{e(kit["slug"])}/">{e(kit.get("titolo_pagina", kit["titolo"]))}</a>')
        os.makedirs(os.path.join(RADICE, collana), exist_ok=True)
        with open(os.path.join(RADICE, collana, "index.html"), "w", encoding="utf-8") as f:
            f.write(pagina(dati.get("titolo_pagina", dati["titolo"]), '<nav class="elenco">' + "\n".join(voci) + "</nav>", 1, lingua=dati.get("lingua", "it")))
        voci_home.append(f'<a href="{e(collana)}/">{e(dati["titolo"])}'
                         f'<small>{len(dati["kit"])} kit</small></a>')
    corpo = ('<p class="aiuto">Qui ci sono gli audio delle schede, letti da Mary. '
             'Inquadra il QR sulla scheda oppure scegli il materiale.</p>'
             '<nav class="elenco">' + "\n".join(voci_home) + "</nav>")
    with open(os.path.join(RADICE, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina("Audio dei materiali", corpo, 0))


def qr(percorso, tracce, out):
    import qrcode
    os.makedirs(out, exist_ok=True)
    url = f"{BASE}/{percorso.strip('/')}/"
    lista = [("kit", url)] + [(f"t{n:02d}", f"{url}#t{n:02d}") for n in range(1, tracce + 1)]
    for nome, u in lista:
        q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=2)
        q.add_data(u)
        q.make(fit=True)
        q.make_image(fill_color="black", back_color="white").save(os.path.join(out, nome + ".png"))
        print(nome, u)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--qr")
    ap.add_argument("--tracce", type=int, default=0)
    ap.add_argument("--out", default="qr")
    a = ap.parse_args()
    if a.qr:
        qr(a.qr, a.tracce, a.out)
    else:
        tutte_le_pagine()
        print("pagine aggiornate")
