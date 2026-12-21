# Memory Sonoro · Colori da Ascoltare

Gioco di memory sonoro per bambini: si girano le carte, si ascoltano i suoni e si trovano le coppie.

## File del progetto
- `index.html` – menu con la scelta dei livelli
- `play.html` – il gioco (tutti i livelli tranne La savana, scelti con `?level=`; Natale è `?level=9`)
- `savana.html` – livello La savana
- `natale.html` – vecchio indirizzo del livello Natale: ora porta a `play.html?level=9`
- `halloween.html` – livello Halloween (non ancora nel menu)
- `levels.js` – elenco dei livelli, dei suoni e logica del gioco
- `finish.js` – animazione finale
- `custom-audio.js` – suoni registrati da Claudio
- `suoni-locali.js` – fa usare al gioco i suoni salvati in `audio/suoni/`
- `mix.js` – livello "Mix a sorpresa" (Livello 11): a ogni partita pesca 6 suoni a caso da tutti i livelli e uno sfondo a caso
- `levels.css` – grafica
- `progress.js` – ricorda i livelli completati (sul dispositivo) e tiene bloccati i "Suoni monelli" finché non sono stati completati tutti gli altri livelli; il "Mix a sorpresa" si sblocca dopo aver completato i Suoni monelli. Per provare l'app: 5 tocchi veloci sul titolo del menu sbloccano tutto.
- `artwork/` – sfondi dei livelli (`natale.png` è generato da `scripts/sfondo-natale.py`)
- `audio/` – suoni registrati da Claudio (`audio/natale/`) e suoni d'archivio convertiti in MP3 (`audio/suoni/`, fonti in `audio/fonti.tsv`)

Per aggiungere un suono d'archivio: aggiungi una riga in `audio/fonti.tsv`; l'automazione GitHub "Scarica e converti i suoni" lo scarica e lo converte da sola.

Le versioni precedenti (play-v20 … v65, ecc.) sono state rimosse a dicembre 2026 e restano consultabili nella cronologia di GitHub.

## Pubblicazione su GitHub Pages
Settings → Pages → Deploy from a branch → `main` / `root`.

- `privacy.html` – privacy policy dell'app (link richiesto da App Store e Google Play): https://clasupernewproject.github.io/memory-sonoro/privacy.html
- `supporto.html` – pagina di supporto con contatti e crediti: https://clasupernewproject.github.io/memory-sonoro/supporto.html

Queste due pagine non entrano nell'app (`scripts/prepara-www.sh` copia solo i file del gioco).

## App iOS (TestFlight)
Il gioco viene trasformato in app con Capacitor e compilato sui Mac di GitHub (non serve un Mac).
- `capacitor.config.json` – nome e identificativo dell'app (`it.claudiobocchi.memorysonoro`)
- `resources/` – icona e schermata di avvio
- `scripts/prepara-www.sh` – copia in `www/` i file del gioco
- `.github/workflows/ios-testflight.yml` – compila e carica su TestFlight; si avvia a mano da Actions e usa i secrets `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8`.

## App Android (Google Play)
Stesso gioco e stesso progetto Capacitor dell'app iOS, compilato sui computer di GitHub (non serve Android Studio).
- `.github/workflows/android-play.yml` – si avvia a mano da Actions → "App Android per Google Play".
  - Produce sempre `MemorySonoro-APK-di-prova`: un APK da installare su un telefono Android per provare il gioco.
  - Se ci sono i secrets `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD` produce anche `MemorySonoro-AAB-per-Google-Play`, il file firmato da caricare su Google Play Console.
- Il numero di versione (versionCode) è il numero dell'esecuzione dell'automazione, così ogni caricamento su Google Play ha un numero nuovo.
- La chiave di caricamento (file .jks) e le sue password vanno conservate al sicuro: servono per tutti gli aggiornamenti futuri.
