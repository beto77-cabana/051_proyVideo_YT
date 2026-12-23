from aud import *
from contact import *
from pathlib import Path
from collections import defaultdict
import json

def dpack(v,t0,dt=30):
 a=np.loadtxt(f'{v}/measure.csv',delimiter=','); t=a[:,0]/1e6;sel=(t>t0)&(t<=t0+dt+.0001);i=np.where(sel)[0];t=t[sel];
 f,m,s=get(v,dt); r=subprocess.run(['ffmpeg','-hide_banner','-f','s16le','-ar','48000','-ac','2','-i',v+'/aud.bin','-t',str(dt),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('  Integrated loudness:')[-1].strip();import re
 vals=[float(z) for z in re.findall(r'(?:I|LRA|Peak):\s+([+-]?[0-9.]+)',r)];
 hp=ss.butter(3,60,btype='highpass',fs=48000,output='sos');y=ss.sosfilt(hp,m);pit=pm.Sound(y,sampling_frequency=48000).to_pitch_ac(time_step=.01,pitch_floor=65,pitch_ceiling=330,voicing_threshold=.45);ts=pit.xs(); hz=pit.selected_array['frequency'];strength=pit.selected_array['strength'];
 rr=np.array([db(rms(y[int(max(0,i-.015)*48000):int((i+.015)*48000)])) for i in ts]); ok=(rr>=-30)&(hz>0)&(strength>.65);qs=np.round(np.percentile(hz[ok],[10,50,90]),1).tolist();
 ener=db(rms(m.reshape(-1,480),1));z=(ener<-30).astype(int);di=np.diff(np.r_[0,z,0]);gaps=[(i/100,j/100,(j-i)/100) for i,j in zip(np.where(di==1)[0],np.where(di==-1)[0]) if j-i>=15];
 d={'v':v,'inicio':t0,'fin':t0+dt,'s':dt,'muestras':int(len(t)),'posibles':int(30*dt),'dmax':round(np.max(np.diff(t)),3),'LUFS':vals[0],'LRA':vals[1],'TP':vals[2],'p10':qs[0],'p50':qs[1],'p90':qs[2],'f0n':int(ok.sum()),'valles':len(gaps),'medms':int(np.median([g[-1]*1000 for g in gaps])) if gaps else None,'maxms':int(max(g[-1] for g in gaps)*1000) if gaps else None,'corr':round(np.corrcoef(f.T)[0,1],4),'MS_dB':round(db(rms(m))-db(rms(s)),2)};return d
if __name__=='__main__':
 sep=[(v,0,40) for v in 'ABCD']+[(v+'final',t,30) for v,t in zip('ABCD',[1104,1153,1370,1424])]+[('Amap',42,16),('Aboat',99,30),('Awat',481,30),('Bair',270,30),('Bmap',532,30),('Cmeas',184,30),('Drain',820,30),('Dadrift',1022,30)]
 DD=[]
 for v,t,dt in sep:
  if not Path(v+'/measure.csv').exists() or Path(v+'/aud.bin').stat().st_size<48000*4*dt:continue
  e=dpack(v,t,dt);DD.append(e);print(*e.values());
  if len(v)>1:fc(v,np.linspace(t+.1,t+dt-.15,30),'sum'+v,228,6,'m');
 print('SUM',sum(d['s'] for d in DD), sum(d['muestras']for d in DD),sum(d['posibles']for d in DD));json.dump(DD,open('allwav.json','w'),ensure_ascii=False,indent=2)
