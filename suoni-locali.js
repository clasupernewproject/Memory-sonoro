// Tutti i suoni sono salvati nel progetto (audio/suoni/), così il gioco
// funziona anche senza internet e su iPhone/iPad. Elenco delle fonti: audio/fonti.tsv
(function(){
  const cartelle=['fattoria','citta','mare','montagna','bosco','giungla','notte','monelli'];
  LEVELS.forEach((livello,i)=>livello.items.forEach(x=>{
    if(x.audio && /^https?:/.test(x.audio)){ x.audio='audio/suoni/'+cartelle[i]+'-'+x.id+'.mp3'; delete x.start; }
  }));
})();
