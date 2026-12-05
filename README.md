# Memory Sonoro · Colori da Ascoltare

Gioco di memory sonoro per bambini: si girano le carte, si ascoltano i suoni e si trovano le coppie.

## File del progetto
- `index.html` – menu con la scelta dei livelli
- `play.html` – il gioco (livelli 1–8, scelti con `?level=`)
- `savana.html` – livello La savana
- `natale.html` – livello Natale
- `halloween.html` – livello Halloween (non ancora nel menu)
- `levels.js` – elenco dei livelli, dei suoni e logica del gioco
- `finish.js` – animazione finale
- `custom-audio.js` – suoni registrati da Claudio
- `suoni-locali.js` – fa usare al gioco i suoni salvati in `audio/suoni/`
- `levels.css` – grafica
- `artwork/` – sfondi dei livelli
- `audio/` – suoni registrati da Claudio (`audio/natale/`) e suoni d'archivio convertiti in MP3 (`audio/suoni/`, fonti in `audio/fonti.tsv`)

Per aggiungere un suono d'archivio: aggiungi una riga in `audio/fonti.tsv`; l'automazione GitHub "Scarica e converti i suoni" lo scarica e lo converte da sola.

Le versioni precedenti (play-v20 … v65, ecc.) sono state rimosse a dicembre 2026 e restano consultabili nella cronologia di GitHub.

## Pubblicazione su GitHub Pages
Settings → Pages → Deploy from a branch → `main` / `root`.
