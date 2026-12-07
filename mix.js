// Memory Sonoro — "Mix a sorpresa": ogni partita pesca 6 suoni a caso
// da tutti i livelli del menu (anche La savana e Natale) e uno sfondo a caso.
// Va caricato dopo suoni-locali.js, così usa i suoni salvati nel progetto.
(function(){
  if(levelIndex!==8) return;

  // Suoni dei livelli che hanno una pagina propria (savana.html, natale.html).
  const EXTRA=[
    {id:'lion',name:'Leone',emoji:'🦁',audio:'audio/suoni/savana-lion.mp3'},
    {id:'elephant',name:'Elefante',emoji:'🐘',audio:'audio/suoni/savana-elephant.mp3'},
    {id:'zebra',name:'Zebra',emoji:'🦓',audio:'audio/suoni/savana-zebra.mp3'},
    {id:'giraffe',name:'Giraffa',emoji:'🦒',audio:'audio/suoni/savana-giraffe.mp3'},
    {id:'hippo',name:'Ippopotamo',emoji:'🦛',audio:'audio/suoni/savana-hippo.mp3'},
    {id:'leopard',name:'Leopardo',emoji:'🐆',audio:'audio/suoni/savana-leopard.mp3'},
    {id:'bells',name:'Campanelli',emoji:'🔔',audio:'audio/suoni/natale-bells.mp3'},
    {id:'santa',name:'Babbo Natale',emoji:'🎅',audio:'audio/natale/babbo-natale-claudio.mp3'},
    {id:'sleigh',name:'Slitta',emoji:'🛷',audio:'audio/natale/slitta-claudio.mp3'},
    {id:'gift',name:'Regalo',emoji:'🎁',audio:'audio/natale/regalo-claudio.mp3'},
    {id:'fire',name:'Camino',emoji:'🔥',audio:'audio/suoni/natale-fire.mp3'},
    {id:'snow',name:'Neve',emoji:'❄️',audio:'audio/suoni/natale-wind.mp3'}
  ];
  const POOL=LEVELS.slice(0,8).flatMap(l=>l.items).concat(EXTRA).filter(x=>x.audio);

  // 6 suoni diversi: niente doppioni dello stesso suono né della stessa figurina.
  function pick(){
    const ids=new Set(),emojis=new Set(),out=[];
    for(const x of shuffle(POOL)){
      if(ids.has(x.id)||emojis.has(x.emoji)) continue;
      ids.add(x.id);emojis.add(x.emoji);out.push({...x});
      if(out.length===6) break;
    }
    level.items.splice(0,level.items.length,...out);
  }

  // Sfondo a caso tra quelli dei livelli, con l'insegna del Mix sopra quella originale.
  const banner=document.createElement('div');
  banner.className='mix-banner';
  banner.textContent='Livello 11 - Mix a sorpresa 🎲';
  screen.appendChild(banner);
  let lastBg=-1;
  function pickBg(){
    const BGS=[0,1,2,3,4,5,6,7,9];
    let bg;do{bg=BGS[Math.floor(Math.random()*BGS.length)]}while(bg===lastBg);lastBg=bg;
    for(let i=0;i<10;i++){art.classList.remove('l'+i);screen.classList.remove('l'+i)}
    art.classList.add('l'+bg);screen.classList.add('l'+bg);
    document.body.style.backgroundImage=getComputedStyle(art).backgroundImage;
  }

  function newGame(){pick();pickBg();reset()}
  // "Ricomincia" e "Gioca ancora" fanno un nuovo mix (finish.js ha già agganciato i suoi reset).
  ['#restart','#again'].forEach(sel=>{
    const b=document.querySelector(sel);if(!b)return;
    const old=b.onclick;b.onclick=()=>{pick();pickBg();if(old)old()};
  });
  newGame();
})();
