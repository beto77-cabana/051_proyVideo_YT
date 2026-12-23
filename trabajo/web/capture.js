async info=>{
 const v=document.querySelector('#movie_player video.html5-main-video')||document.querySelector('video');
 const pl=document.getElementById('movie_player'), dur=v.duration;
 if(v.mediaKeys!=null || !v || !isFinite(v.duration) || Math.abs(v.duration-info.len)>2) return ['nodata',v?.duration];
 let w=144,h=81,dim=w*h, ta=window._labs={v,ff:[],au:[],imgs:[],sinc:0,lastt:-1,next:0,lastpush:-1,ad:false};
 function ad(){return !isFinite(v.duration)||Math.abs(v.duration-dur)>1||pl?.classList.contains('ad-showing')||!!v.mediaKeys || new URL(location.href).searchParams.get('v')!==info.id}
 let c=document.createElement('canvas');c.width=w;c.height=h;let ctx=c.getContext('2d',{willReadFrequently:true,alpha:false});ctx.imageSmoothingEnabled=true;ctx.imageSmoothingQuality='low';
 let thumbs=document.createElement('canvas');thumbs.width=448;thumbs.height=252;let cx=thumbs.getContext('2d',{alpha:false});cx.imageSmoothingEnabled=true;
 let old=new Uint8Array(dim),prevHist=new Uint16Array(64), prevTime=-2;
 function tick(ts,frame){
  v.requestVideoFrameCallback(tick); if(ad()){ta.ad=true;return;}
  let t=frame.mediaTime; if(t<0 || t>dur+.01||Math.abs(prevTime-t)<1e-4)return;ta.ad=false;ta.lastt=t;
  ctx.drawImage(v,0,0,w,h);let p=ctx.getImageData(0,0,w,h).data; let hist=new Uint16Array(64);
  let sy=0,sd=0,tsat=0,struct=0,nd=0,wh=0,bk=0;
  for(let k=0,j=0;k<dim;k++,j+=4){let r=p[j],g=p[j+1],b=p[j+2],v=(54*r+183*g+19*b)>>8, dif=Math.abs(v-old[k]);sy+=v;sd+=dif;nd+=(dif>38);wh+=(v>210);bk+=(v<26);tsat+=Math.max(r,g,b)-Math.min(r,g,b);old[k]=v;hist[((r>>6)<<4)+((g>>6)<<2)+(b>>6)]++}
  let d=0;for(let j=0;j<64;j++) d+=Math.abs(hist[j]-prevHist[j]);prevHist=hist;
  const rnd=a=>Math.round(a*1000)/1000;
  ta.ff.push([Math.round(t*1e6),frame.presentedFrames,rnd(sy/dim),rnd(sd/dim),rnd(d/(2*dim)),rnd(nd/dim),rnd(tsat/dim),rnd(wh/dim),rnd(bk/dim),frame.width||v.videoWidth]);
  if(t>=ta.next-.008 || t<prevTime || (sd/dim>24 && d/(2*dim)>.15 && t-ta.lastpush>.11)){
   cx.drawImage(v,0,0,thumbs.width,thumbs.height);let u=thumbs.toDataURL('image/jpeg',0.78);ta.imgs.push([Math.round(t*1000),u.slice(u.indexOf(',')+1)]);ta.lastpush=t;let spacing=(t<90||info.dense.some(a=>t>=a[0]&&t<a[1]))?.125:.5;
   if(t>=ta.next-.008 || t<prevTime)ta.next=(Math.floor((t+.008)/spacing)+1)*spacing;
  }prevTime=t;
 }
 v.requestVideoFrameCallback(tick);
 let a=new AudioContext({sampleRate:48000});await a.resume();ta.ac=a;
 function beginAudio(){let st=v.captureStream(),source=a.createMediaStreamSource(st),n=a.createScriptProcessor(4096,2,2);ta.node=n;ta.source=source;ta.stream=st;
 n.onaudioprocess=e=>{if(ad()||v.paused||v.readyState<2)return;let b=e.inputBuffer, l=b.getChannelData(0), r=b.getChannelData(1), z=new Int16Array(l.length*2);for(let j=0;j<l.length;j++){z[2*j]=Math.max(-32768,Math.min(32767,Math.round(32767*l[j])));z[2*j+1]=Math.max(-32768,Math.min(32767,Math.round(32767*r[j])))}
 let u=btoa(String.fromCharCode(...new Uint8Array(z.buffer)));ta.au.push([Math.round(v.currentTime*10000), Math.round(e.playbackTime*10000),u]);ta.sinc++}; source.connect(n);n.connect(a.destination)};
 try{beginAudio()}catch(e){ta.err='No audio: '+e.message}
 ta.resetA=async()=>{if(ta.source)ta.source.disconnect();if(ta.node)ta.node.disconnect();beginAudio()};
 ta.pop=()=>{let tr=pl?.getAudioTrack?.()?.getLanguageInfo?.()?.getName?.()||'';let output=[ta.ff,ta.au,ta.imgs,[v.duration,v.currentTime,v.videoWidth,v.paused,v.ended,v.readyState,ad(),tr,v.volume,v.muted,v.playbackRate,ta.sinc,ta.lastt, document.querySelector('#movie_player video.html5-main-video')===v,ta.stream?.getAudioTracks()?.[0]?.readyState,ta.ac.state,ta.err||'']];ta.ff=[];ta.au=[];ta.imgs=[];return output};
 return [dur,v.currentTime,ta.err||'ok'];
}
