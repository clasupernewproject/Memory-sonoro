// Memory Sonoro — livelli completati e sblocco dei "Suoni monelli" e del "Mix a sorpresa".
// I progressi restano salvati sul dispositivo (localStorage).
(function(){
  const STORE='memorySonoro.completati';
  // Livelli da completare per sbloccare i Suoni monelli (tutti gli altri del menu).
  const REQUIRED=['level-0','level-1','level-5','level-3','level-4','level-6','level-2','savana','natale'];
  const LOCKED_KEY='level-7';
  // Il Mix a sorpresa si sblocca dopo aver completato i Suoni monelli.
  const MIX_KEY='level-8';

  function load(){try{return JSON.parse(localStorage.getItem(STORE))||{}}catch(e){return {}}}
  function save(d){try{localStorage.setItem(STORE,JSON.stringify(d))}catch(e){}}

  const P={
    required:REQUIRED,
    isDone:k=>!!load()[k],
    markDone:k=>{const d=load();if(!d[k]){d[k]=Date.now();save(d)}},
    doneCount:()=>REQUIRED.filter(k=>load()[k]).length,
    monelliUnlocked:()=>REQUIRED.every(k=>load()[k]),
    mixUnlocked:()=>!!load()[LOCKED_KEY],
    unlockAll:()=>{const d=load();REQUIRED.concat(LOCKED_KEY).forEach(k=>d[k]=d[k]||Date.now());save(d)},
    reset:()=>{try{localStorage.removeItem(STORE)}catch(e){}}
  };
  window.MSProgress=P;

  // Quale livello è questa pagina?
  const path=location.pathname;
  let key=null;
  if(/savana\.html$/.test(path)) key='savana';
  else if(/natale\.html$/.test(path)) key='natale';
  else if(/play\.html$/.test(path)) key='level-'+(Number(new URLSearchParams(location.search).get('level'))||0);
  // Natale ora gira in play.html (livello 9) ma tiene la stessa chiave di prima.
  if(key==='level-9') key='natale';
  if(!key) return;

  // Suoni monelli ancora bloccati: torna al menu.
  if(key===LOCKED_KEY && !P.monelliUnlocked()){location.replace('index.html');return}
  if(key===MIX_KEY && !P.mixUnlocked()){location.replace('index.html');return}

  // Quando compare il pannello "Bravissimo!" il livello è completato.
  function watch(){
    const win=document.querySelector('#win');
    if(!win) return;
    new MutationObserver(()=>{if(!win.hidden) P.markDone(key)}).observe(win,{attributes:true,attributeFilter:['hidden']});
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',watch); else watch();
})();
