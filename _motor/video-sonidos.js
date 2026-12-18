// Sonidos de ejemplo para los videos de música (Web Audio). Se usan desde cfg.sonidos[i](ac, dest, t).
(function(){
const F={do:261.63,re:293.66,mi:329.63,fa:349.23,sol:392,la:440,si:493.88,do2:523.25,re2:587.33,mi2:659.25};
function tono(ac,dest,t,f,d,g,tipo){const o=ac.createOscillator(),v=ac.createGain();o.type=tipo||'sine';o.frequency.value=f;v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g,t+.03);v.gain.setValueAtTime(g,t+Math.max(.04,d-.08));v.gain.linearRampToValueAtTime(0,t+d);o.connect(v);v.connect(dest);o.start(t);o.stop(t+d+.05);}
// voz cantada aproximada: tono con vibrato suave
function voz(ac,dest,t,f,d,g){const o=ac.createOscillator(),l=ac.createOscillator(),lg=ac.createGain(),v=ac.createGain(),fl=ac.createBiquadFilter();o.type='sawtooth';o.frequency.value=f;l.frequency.value=5.5;lg.gain.value=f*.012;l.connect(lg);lg.connect(o.frequency);fl.type='lowpass';fl.frequency.value=1400;v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g,t+.12);v.gain.setValueAtTime(g,t+d-.15);v.gain.linearRampToValueAtTime(0,t+d);o.connect(fl);fl.connect(v);v.connect(dest);o.start(t);l.start(t);o.stop(t+d+.05);l.stop(t+d+.05);}
// marimba: golpe con caída rápida y armónico agudo
function marimba(ac,dest,t,f,g){g=g||.4;[[1,1,1.1],[4,.25,.25]].forEach(([m,a,d])=>{const o=ac.createOscillator(),v=ac.createGain();o.type='sine';o.frequency.value=f*m;v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(g*a,t+.005);v.gain.exponentialRampToValueAtTime(.0008,t+d);o.connect(v);v.connect(dest);o.start(t);o.stop(t+d+.05);});}
function ruido(ac,dest,t,d,g,frec,q){const n=Math.floor(ac.sampleRate*d),b=ac.createBuffer(1,n,ac.sampleRate),x=b.getChannelData(0);for(let i=0;i<n;i++)x[i]=(Math.random()*2-1)*Math.pow(1-i/n,3);const s=ac.createBufferSource();s.buffer=b;const fl=ac.createBiquadFilter();fl.type='bandpass';fl.frequency.value=frec;fl.Q.value=q||1;const v=ac.createGain();v.gain.value=g;s.connect(fl);fl.connect(v);v.connect(dest);s.start(t);}
const palma=(ac,d,t,g)=>ruido(ac,d,t,.12,g||1.2,1500,.8);
const chasquido=(ac,d,t,g)=>ruido(ac,d,t,.05,g||1.4,3500,2);
const golpe=(ac,d,t,g)=>{tono(ac,d,t,110,.18,g||.5);ruido(ac,d,t,.08,.5,200,1);};
const madera=(ac,d,t,g)=>{const o=ac.createOscillator(),v=ac.createGain();o.frequency.value=900;v.gain.setValueAtTime(g||.5,t);v.gain.exponentialRampToValueAtTime(.001,t+.08);o.connect(v);v.connect(d);o.start(t);o.stop(t+.1);};
const maraca=(ac,d,t,g)=>ruido(ac,d,t,.09,g||.8,6000,.7);
function melodia(ac,dest,t,notas,dur,inst){let x=t;notas.forEach(n=>{const [nota,len]=Array.isArray(n)?n:[n,1];if(nota!=='-'){const f=F[nota];inst==='marimba'?marimba(ac,dest,x,f):inst==='voz'?voz(ac,dest,x,f,dur*len*.95,.18):tono(ac,dest,x,f,dur*len*.92,.28,'triangle');}x+=dur*len;});return x;}
window.SND={F,tono,voz,marimba,palma,chasquido,golpe,madera,maraca,melodia};
})();
