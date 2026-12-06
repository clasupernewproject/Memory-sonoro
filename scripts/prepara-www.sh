#!/usr/bin/env bash
# Copia nella cartella www/ solo i file che servono all'app.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf www && mkdir -p www/audio
cp index.html play.html savana.html halloween.html natale.html progress.js \
   levels.js finish.js custom-audio.js suoni-locali.js mix.js levels.css www/
cp -R artwork www/
cp -R audio/suoni audio/natale www/audio/
cp audio/*.mp3 www/audio/
rm -f www/audio/suoni/RAPPORTO.txt
echo "www pronta: $(find www -type f | wc -l) file, $(du -sh www | cut -f1)"
