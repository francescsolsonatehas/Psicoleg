/* Guia per veu i vibració, compartida per «Calma't ara» i «Eines». Opcional; la preferència es guarda al dispositiu
   («psi-calma-opts»: v = veu, b = vibració). Les caselles amb classe veu-v / veu-b s'hi connecten soles. */
(function(){
  var synth=('speechSynthesis' in window&&typeof SpeechSynthesisUtterance!=='undefined')?window.speechSynthesis:null;
  var canVib=typeof navigator.vibrate==='function',lang=document.documentElement.lang||'ca',voice=null,pref={},buzzed=false;
  try{pref=JSON.parse(localStorage.getItem('psi-calma-opts'))||{}}catch(e){}
  function pickVoice(){var l=lang.toLowerCase();voice=synth.getVoices().filter(function(v){return v.lang.toLowerCase().indexOf(l)===0})[0]||null}
  if(synth){pickVoice();if(synth.addEventListener)synth.addEventListener('voiceschanged',pickVoice)}
  var V={
    canSpeak:!!synth,canVibrate:canVib,
    on:function(k){return !!pref[k]&&(k==='v'?!!synth:canVib)},
    set:function(k,v){pref[k]=!!v;try{localStorage.setItem('psi-calma-opts',JSON.stringify(pref))}catch(e){}if(!v)V.stop(k);sync()},
    say:function(t){if(!V.on('v'))return;synth.cancel();var u=new SpeechSynthesisUtterance(t);u.lang=lang;if(voice)u.voice=voice;u.rate=0.8;synth.speak(u)},
    buzz:function(p){if(V.on('b')){buzzed=true;navigator.vibrate(p)}},
    stop:function(k){if((!k||k==='v')&&synth)synth.cancel();if((!k||k==='b')&&buzzed){buzzed=false;navigator.vibrate(0)}}
  };
  function boxes(k){return [].slice.call(document.querySelectorAll('input.veu-'+k))}
  function sync(){['v','b'].forEach(function(k){boxes(k).forEach(function(c){c.checked=!!pref[k]})})}
  ['v','b'].forEach(function(k){
    var ok=k==='v'?!!synth:canVib;
    boxes(k).forEach(function(c){
      var w=c.closest('label');if(w&&ok)w.hidden=false;
      c.addEventListener('change',function(){V.set(k,c.checked)});
    });
  });
  sync();
  addEventListener('pagehide',function(){V.stop()});
  window.PSI_VEU=V;
})();
