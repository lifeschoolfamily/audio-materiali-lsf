# audio-materiali-lsf
Audio dei materiali LSF (kit di schede) con la voce di Mary. Le schede stampate hanno QR che portano qui.

Sito: https://lifeschoolfamily.github.io/audio-materiali-lsf/ (GitHub Pages, ramo main)

## Indirizzi fissi (non cambiarli mai: sono stampati sui QR)
- pagina del kit: `https://lifeschoolfamily.github.io/audio-materiali-lsf/<collana>/<kit>/`
- traccia singola: `.../<collana>/<kit>/#t01`, `#t02` ... (due cifre, uguale al numero sulla scheda)
- collane: `inglese-5` (pagine tutte in inglese, niente italiano: titoli in `titolo_pagina`) (kit `kit-01` ... `kit-14`, `halloween`, `natale`, `san-valentino`, `carnevale`, `pasqua`, `fine-anno`)

## Aggiungere audio a un kit
1. Metti gli mp3 nella cartella del kit con i nomi `t01.mp3`, `t02.mp3` ...
2. Scrivi `tracce.json` nella stessa cartella: `[{"n": 1, "titolo": "Hello and goodbye"}, ...]`
3. `python3 strumenti/genera.py` rifà tutte le pagine. Commit e push su main.

Un audio si può sostituire con lo stesso nome: il QR resta valido e il telefono scarica la versione nuova.
Un kit nuovo o una collana nuova si aggiungono in `materiali.json` (mai rinominare uno slug già stampato).

## QR
`python3 strumenti/genera.py --qr inglese-5/kit-01 --tracce 8 --out qr-kit-01`
crea `kit.png` (pagina del kit) e `t01.png` ... `t08.png` (tracce). Serve `pip install "qrcode[pil]"`.
