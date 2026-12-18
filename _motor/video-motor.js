// Motor de videos (EducaGuate; usado en Expresión Artística y TAC) (canvas 1280×720 + narración WAV → MP4 con MediaRecorder).
// Cada semana define window.EAV_CFG = {semana, titulos:[], subs:[], escenas:[fn(c,p,t,util)]}
// y luego EAVM.record(files) graba usando nNN.wav. La grabación debe iniciarse con un clic real.
(function(){
const W=1280,H=720;
const C={NAVY:'#1B2A4A',NAVY2:'#24386a',BLUE:'#2563EB',OR:'#F57C00',GR:'#E5E7EB',RED:'#C62828',YEL:'#F9A825',INK:'#1f2937',PAPER:'#fbf8f1',GREEN:'#16a34a',VIOLET:'#7c3aed'};
const ease=p=>p<0?0:p>1?1:1-Math.pow(1-p,3);
const seg=(p,a,b)=>ease((p-a)/(b-a));
function rnd(seed){let s=seed;return()=>{s=(s*9301+49297)%233280;return s/233280;};}
function round(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath();}
function frame(c,title){c.fillStyle=C.PAPER;c.fillRect(0,0,W,H);const g=c.createLinearGradient(0,0,W,0);g.addColorStop(0,C.NAVY);g.addColorStop(1,C.NAVY2);c.fillStyle=g;c.fillRect(0,0,W,84);c.fillStyle=C.OR;c.fillRect(0,84,W,6);
 c.fillStyle='#fff';c.font='700 34px Helvetica Neue, Arial';c.textBaseline='middle';c.textAlign='left';c.fillText(title,40,44);c.fillStyle='#9db9f7';c.font='600 20px Helvetica Neue, Arial';c.textAlign='right';c.fillText((window.EAV_CFG&&EAV_CFG.curso)||'Expresión Artística · 2.º Básico',W-40,44);c.textAlign='left';}
function subs(c,t,p){c.font='600 26px Helvetica Neue, Arial';c.textBaseline='middle';const w=Math.min(W-120,c.measureText(t).width+48);c.globalAlpha=Math.min(1,p*6);c.fillStyle='rgba(27,42,74,.88)';round(c,(W-w)/2,H-78,w,52,14);c.fill();c.fillStyle='#fff';c.textAlign='center';c.fillText(t,W/2,H-52);c.textAlign='left';c.globalAlpha=1;}
function label(c,t,x,y,col,size){c.fillStyle=col||C.INK;c.font='700 '+(size||26)+'px Helvetica Neue, Arial';c.textAlign='center';c.textBaseline='middle';c.fillText(t,x,y);c.textAlign='left';}
function pathPart(c,pts,p){if(p<=0)return;let L=0;const d=[];for(let k=1;k<pts.length;k++){const l=Math.hypot(pts[k][0]-pts[k-1][0],pts[k][1]-pts[k-1][1]);d.push(l);L+=l;}let rem=L*Math.min(1,p);c.beginPath();c.moveTo(pts[0][0],pts[0][1]);for(let k=1;k<pts.length&&rem>0;k++){const l=d[k-1];const f=Math.min(1,rem/l);c.lineTo(pts[k-1][0]+(pts[k][0]-pts[k-1][0])*f,pts[k-1][1]+(pts[k][1]-pts[k-1][1])*f);rem-=l;}c.stroke();}
// esfera sombreada (luz desde arriba a la izquierda)
function esfera(c,x,y,r,a){c.save();c.globalAlpha=a==null?1:a;const g=c.createRadialGradient(x-r*.38,y-r*.42,r*.06,x,y,r);g.addColorStop(0,'#ffffff');g.addColorStop(.25,'#e5e7eb');g.addColorStop(.62,'#9ca3af');g.addColorStop(.86,'#374151');g.addColorStop(1,'#6b7280');c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,7);c.fill();c.restore();}
function sombraProy(c,x,y,r,a){c.save();c.globalAlpha=(a==null?1:a)*.55;const g=c.createRadialGradient(x+r*.6,y+r*.95,4,x+r*.6,y+r*.95,r*1.2);g.addColorStop(0,'#111827');g.addColorStop(1,'rgba(17,24,39,0)');c.fillStyle=g;c.beginPath();c.ellipse(x+r*.6,y+r*.95,r*1.25,r*.32,0,0,7);c.fill();c.restore();}
const U={W,H,C,ease,seg,rnd,round,frame,subs,label,pathPart,esfera,sombraProy};
// Música de fondo suave (acordes de Do-La menor-Fa-Sol) a volumen bajo, para que la narración no suene «sola».
function fondoMusical(ac,dest,t0,dur){const bus=ac.createGain();bus.gain.setValueAtTime(0,t0);bus.gain.linearRampToValueAtTime(.05,t0+2);bus.gain.setValueAtTime(.05,t0+dur-2.5);bus.gain.linearRampToValueAtTime(0,t0+dur);const lp=ac.createBiquadFilter();lp.type="lowpass";lp.frequency.value=900;bus.connect(lp);lp.connect(dest);const prog=[[130.81,164.81,196,261.63],[110,130.81,164.81,220],[87.31,130.81,174.61,220],[98,123.47,146.83,196]];const L=4;for(let t=0,i=0;t<dur;t+=L,i++){prog[i%4].forEach(f=>{const o=ac.createOscillator(),g=ac.createGain();o.type="triangle";o.frequency.value=f;g.gain.setValueAtTime(0,t0+t);g.gain.linearRampToValueAtTime(.22,t0+t+.8);g.gain.linearRampToValueAtTime(.16,t0+t+L-.4);g.gain.linearRampToValueAtTime(0,t0+t+L+.3);o.connect(g);g.connect(bus);o.start(t0+t);o.stop(t0+t+L+.4);});[0,1,2,3].forEach(b=>{const tt=t0+t+b;if(tt<t0+dur-1)SND.marimba(ac,bus,tt,prog[i%4][3]*2*(b%2?1.5:1),.12);});}}
async function record(files){
 const cfg=window.EAV_CFG,n=cfg.escenas.length;const ac=new AudioContext();await ac.resume();const dest=ac.createMediaStreamDestination();
 const bufs=[];for(let i=1;i<=n;i++){bufs.push(await ac.decodeAudioData(await files['n'+String(i).padStart(2,'0')+'.wav'].arrayBuffer()));}
 const cv=document.createElement('canvas');cv.width=W;cv.height=H;cv.style.cssText='position:fixed;left:0;top:0;width:640px;height:360px;z-index:99999;border:3px solid #F57C00';document.body.appendChild(cv);const c=cv.getContext('2d');
 const stream=new MediaStream([...cv.captureStream(30).getVideoTracks(),...dest.stream.getAudioTracks()]);
 const types=['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm'];const mime=types.find(t=>MediaRecorder.isTypeSupported(t));
 const rec=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:2500000});const chunks=[];rec.ondataavailable=e=>e.data.size&&chunks.push(e.data);
 const PAD=0.9,X=cfg.extra||[],durs=bufs.map((b,i)=>b.duration+PAD+(X[i]||0));const draw=(i,p,t)=>{frame(c,cfg.titulos[i]);cfg.escenas[i](c,p,t,U);subs(c,cfg.subs[i],p);};
 draw(0,0,0);rec.start(1000);await new Promise(r=>setTimeout(r,300));
 const t0=ac.currentTime+0.2;let acc=0;bufs.forEach((b,i)=>{const s=ac.createBufferSource();s.buffer=b;s.connect(dest);s.start(t0+acc+0.3);if(cfg.sonidos&&cfg.sonidos[i])cfg.sonidos[i](ac,dest,t0+acc+0.3+b.duration+0.4);acc+=durs[i];});const total=acc;if(cfg.fondo!==false&&window.SND)fondoMusical(ac,dest,t0,total+0.4);
 let fin=false,last=performance.now(),gap=0,stall=0,sp0;await new Promise(done=>{const step=()=>{if(fin)return;const now=performance.now();gap=Math.max(gap,now-last);if(now-last>100)stall+=now-last;last=now;const t=ac.currentTime-t0;if(t>=total+0.5){fin=true;clearInterval(iv);done();return;}let i=0,a=0;while(i<n-1&&t>a+durs[i]){a+=durs[i];i++;}const p=Math.max(0,Math.min(1,(t-a)/durs[i]));draw(i,p,t);window.EAVM.progress=Math.round(t/total*100);};const raf=()=>{step();if(!fin)requestAnimationFrame(raf);};const iv=setInterval(step,33);const sp=ac.createScriptProcessor(1024,1,1);const z=ac.createGain();z.gain.value=0;sp.connect(z);z.connect(ac.destination);sp.onaudioprocess=step;raf();});(window.EAVM.gaps=window.EAVM.gaps||[]).push(Math.round(gap)+"/"+Math.round(stall/1000)+"s");
 rec.stop();await new Promise(r=>rec.onstop=r);cv.remove();ac.close();return new Blob(chunks,{type:mime.split(';')[0]});
}
// ---------- Render offline (WebCodecs): no depende de que la ventana esté visible ni de un clic ----------
// EAVM.offline(files) → Blob MP4 (H.264 + AAC), cuadro por cuadro a 30 fps, audio mezclado con OfflineAudioContext.
async function offline(files,onp){
 const cfg=window.EAV_CFG,n=cfg.escenas.length,FPS=30,SR=48000,LEAD=0.5;
 const tmp=new OfflineAudioContext(2,SR,SR);const bufs=[];for(let i=1;i<=n;i++)bufs.push(await tmp.decodeAudioData(await files['n'+String(i).padStart(2,'0')+'.wav'].arrayBuffer()));
 const PAD=0.9,X=cfg.extra||[],durs=bufs.map((b,i)=>b.duration+PAD+(X[i]||0));const total=durs.reduce((a,b)=>a+b,0);const LEN=LEAD+total+0.5;
 const ac=new OfflineAudioContext(2,Math.ceil(LEN*SR),SR),dest=ac.destination;let acc=0;
 bufs.forEach((b,i)=>{const s=ac.createBufferSource();s.buffer=b;s.connect(dest);s.start(LEAD+acc+0.3);if(cfg.sonidos&&cfg.sonidos[i])cfg.sonidos[i](ac,dest,LEAD+acc+0.3+b.duration+0.4);acc+=durs[i];});
 if(cfg.fondo!==false&&window.SND)fondoMusical(ac,dest,LEAD,total+0.4);
 const audio=await ac.startRendering();
 const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
 const draw=(i,p,t)=>{frame(c,cfg.titulos[i]);cfg.escenas[i](c,p,t,U);subs(c,cfg.subs[i],p);};
 const vch=[];let vdesc=null;const venc=new VideoEncoder({output:(ch,m)=>{if(m&&m.decoderConfig&&m.decoderConfig.description&&!vdesc)vdesc=new Uint8Array(m.decoderConfig.description);const d=new Uint8Array(ch.byteLength);ch.copyTo(d);vch.push({d,key:ch.type==='key'});},error:e=>{throw e}});
 venc.configure({codec:'avc1.42E01F',width:W,height:H,bitrate:2500000,framerate:FPS,avc:{format:'avc'}});
 const NF=Math.ceil(LEN*FPS);
 for(let k=0;k<NF;k++){const t=k/FPS-LEAD;if(t<0)draw(0,0,0);else{let i=0,a=0;while(i<n-1&&t>a+durs[i]){a+=durs[i];i++;}draw(i,Math.max(0,Math.min(1,(t-a)/durs[i])),t);}
  const f=new VideoFrame(cv,{timestamp:Math.round(k*1e6/FPS),duration:Math.round(1e6/FPS)});venc.encode(f,{keyFrame:k%60===0});f.close();
  while(venc.encodeQueueSize>6)await new Promise(r=>venc.addEventListener("dequeue",r,{once:true}));
  if(k%30===0){window.EAVM.progress=Math.round(k/NF*100);onp&&onp(k/NF);}}
 await venc.flush();venc.close();
 const ach=[];let adesc=null;const aenc=new AudioEncoder({output:(ch,m)=>{if(m&&m.decoderConfig&&m.decoderConfig.description&&!adesc)adesc=new Uint8Array(m.decoderConfig.description);const d=new Uint8Array(ch.byteLength);ch.copyTo(d);ach.push(d);},error:e=>{throw e}});
 aenc.configure({codec:'mp4a.40.2',sampleRate:SR,numberOfChannels:2,bitrate:128000});
 const L0=audio.getChannelData(0),L1=audio.getChannelData(1),FR=1024;
 for(let s=0;s<audio.length;s+=FR){const m=Math.min(FR,audio.length-s);const pl=new Float32Array(m*2);pl.set(L0.subarray(s,s+m),0);pl.set(L1.subarray(s,s+m),m);const ad=new AudioData({format:'f32-planar',sampleRate:SR,numberOfFrames:m,numberOfChannels:2,timestamp:Math.round(s*1e6/SR),data:pl});aenc.encode(ad);ad.close();}
 await aenc.flush();aenc.close();
 if(!adesc)adesc=new Uint8Array([0x11,0x90]);
 window.EAVM.progress=100;
 return mp4mux({w:W,h:H,fps:FPS,chunks:vch,avcC:vdesc},{sr:SR,ch:2,chunks:ach,asc:adesc});
}
// Empaquetador MP4 mínimo (no fragmentado): ftyp + mdat + moov con una pista de video y una de audio.
function mp4mux(V,A){
 const enc=new TextEncoder();
 const u32=v=>[(v>>>24)&255,(v>>>16)&255,(v>>>8)&255,v&255],u16=v=>[(v>>8)&255,v&255];
 const box=(type,...parts)=>{let len=8;const arr=parts.map(p=>p instanceof Uint8Array?p:new Uint8Array(p));arr.forEach(a=>len+=a.length);const o=new Uint8Array(len);o.set(u32(len),0);o.set(enc.encode(type),4);let off=8;arr.forEach(a=>{o.set(a,off);off+=a.length;});return o;};
 const full=(type,ver,flags,...parts)=>box(type,[ver,(flags>>16)&255,(flags>>8)&255,flags&255],...parts);
 const MAT=[0,1,0,0, 0,0,0,0, 0,0,0,0, 0,0,0,0, 0,1,0,0, 0,0,0,0, 0,0,0,0, 0,0,0,0, 64,0,0,0];
 const vdur=V.chunks.length,aDurTicks=A.chunks.length*1024;
 const ftyp=box('ftyp',enc.encode('isom'),u32(512),enc.encode('isomiso2avc1mp41'));
 // mdat: video primero, luego audio
 let mlen=8;V.chunks.forEach(c=>mlen+=c.d.length);A.chunks.forEach(c=>mlen+=c.length);
 const mk=base=>{const vOff=[],aOff=[];let pos=base;V.chunks.forEach(c=>{vOff.push(pos);pos+=c.d.length;});A.chunks.forEach(c=>{aOff.push(pos);pos+=c.length;});
 OFFS=[vOff,aOff];};let OFFS;mk(0);const mdat=new Uint8Array(mlen);mdat.set(u32(mlen),0);mdat.set(enc.encode('mdat'),4);let o=8;V.chunks.forEach(c=>{mdat.set(c.d,o);o+=c.d.length;});A.chunks.forEach(c=>{mdat.set(c,o);o+=c.length;});
 const movieTS=1000,vMs=Math.round(vdur*1000/V.fps),aMs=Math.round(aDurTicks*1000/A.sr),mvDur=Math.max(vMs,aMs);
 const mvhd=full('mvhd',0,0,u32(0),u32(0),u32(movieTS),u32(mvDur),u32(0x00010000),u16(0x0100),new Array(10).fill(0),MAT,new Array(24).fill(0),u32(3));
 const tkhd=(id,dur,w,h,vol)=>full('tkhd',0,3,u32(0),u32(0),u32(id),u32(0),u32(dur),new Array(8).fill(0),u16(0),u16(0),u16(vol),u16(0),MAT,u32(w*65536),u32(h*65536));
 const mdhd=(ts,dur)=>full('mdhd',0,0,u32(0),u32(0),u32(ts),u32(dur),u16(0x55c4),u16(0));
 const hdlr=(t,name)=>full('hdlr',0,0,u32(0),enc.encode(t),new Array(12).fill(0),enc.encode(name),[0]);
 const dinf=box('dinf',full('dref',0,0,u32(1),full('url ',0,1)));
 const stco=offs=>full('stco',0,0,u32(offs.length),...offs.map(u32));
 const stsz=sizes=>full('stsz',0,0,u32(0),u32(sizes.length),...sizes.map(u32));
 const stsc=full('stsc',0,0,u32(1),u32(1),u32(1),u32(1));
 const build=()=>{
 const vTS=V.fps*1000,vDelta=1000;
 const avc1=box('avc1',new Array(6).fill(0),u16(1),new Array(16).fill(0),u16(V.w),u16(V.h),u32(0x00480000),u32(0x00480000),u32(0),u16(1),new Array(32).fill(0),u16(0x18),u16(0xffff),box('avcC',V.avcC));
 const keys=[];V.chunks.forEach((c,i)=>{if(c.key)keys.push(i+1);});
 const vstbl=box('stbl',full('stsd',0,0,u32(1),avc1),full('stts',0,0,u32(1),u32(vdur),u32(vDelta)),full('stss',0,0,u32(keys.length),...keys.map(u32)),stsc,stsz(V.chunks.map(c=>c.d.length)),stco(OFFS[0]));
 const vtrak=box('trak',tkhd(1,vMs,V.w,V.h,0),box('mdia',mdhd(vTS,vdur*vDelta),hdlr('vide','VideoHandler'),box('minf',full('vmhd',0,1,u16(0),u16(0),u16(0),u16(0)),dinf,vstbl)));
 // audio
 const dsi=[0x05,A.asc.length,...A.asc];const dcd=[0x04,13+dsi.length,0x40,0x15,0,0,0,...u32(128000),...u32(128000),...dsi];const esd=[0x03,3+dcd.length+3,...u16(2),0,...dcd,0x06,1,0x02];
 const mp4a=box('mp4a',new Array(6).fill(0),u16(1),new Array(8).fill(0),u16(A.ch),u16(16),u16(0),u16(0),u32(A.sr*65536),full('esds',0,0,esd));
 const astbl=box('stbl',full('stsd',0,0,u32(1),mp4a),full('stts',0,0,u32(1),u32(A.chunks.length),u32(1024)),stsc,stsz(A.chunks.map(c=>c.length)),stco(OFFS[1]));
 const atrak=box('trak',tkhd(2,aMs,0,0,0x0100),box('mdia',mdhd(A.sr,aDurTicks),hdlr('soun','SoundHandler'),box('minf',full('smhd',0,0,u16(0),u16(0)),dinf,astbl)));
 return box('moov',mvhd,vtrak,atrak);};let moov=build();mk(ftyp.length+moov.length+8);moov=build();
 return new Blob([ftyp,moov,mdat],{type:'video/mp4'});
}
function preview(target,p){const cfg=window.EAV_CFG,n=cfg.escenas.length,cols=3,rows=Math.ceil(n/cols);const g=document.createElement('canvas');g.width=W*cols;g.height=H*rows;const gc=g.getContext('2d');const t=document.createElement('canvas');t.width=W;t.height=H;const tc=t.getContext('2d');
 for(let i=0;i<n;i++){frame(tc,cfg.titulos[i]);cfg.escenas[i](tc,p==null?0.95:p,10,U);subs(tc,cfg.subs[i],1);gc.drawImage(t,(i%cols)*W,Math.floor(i/cols)*H);}g.style.cssText='position:fixed;left:0;top:0;width:1200px;height:'+Math.round(1200/cols*rows*H/W)+'px;z-index:99999;background:#fff';(target||document.body).appendChild(g);return g;}
window.EAVM={record,offline,preview,U,progress:0};
})();
