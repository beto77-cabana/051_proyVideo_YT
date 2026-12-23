from pathlib import Path
import numpy as np, parselmouth as pm,scipy.signal as ss,sys,subprocess

def db(x):return 20*np.log10(np.maximum(x,1e-8))
def rms(x,axis=None):return np.sqrt(np.mean(np.square(x),axis=axis))
def get(v,dur=40,start=0):
 f=np.fromfile(v+'/aud.bin',dtype='<i2',count=int((dur+start)*48000*2)).reshape(-1,2)[int(48000*start):].astype(float)/32768
 return f, np.mean(f,axis=1),(f[:,0]-f[:,1])/2

def pstat(s,ctl=75,ceil=330,verbose=False):
 hp=ss.butter(3,60,btype='highpass',fs=48000,output='sos');y=ss.sosfilt(hp,s);pit=pm.Sound(y,sampling_frequency=48000).to_pitch_ac(time_step=.01,pitch_floor=ctl,pitch_ceiling=ceil,voicing_threshold=.45);t=pit.xs(); hz=pit.selected_array['frequency'];strength=pit.selected_array['strength'];
 rr=np.array([db(rms(y[int(max(0,i-.015)*48000):int((i+.015)*48000)])) for i in t]); ok=(rr>=-30)&(hz>0)&(strength>.65)
 print('pitch',ctl,ceil,'pctvoiced',sum(ok)/len(t),'range:', np.round(np.percentile(hz[ok],[5,10,25,50,75,90,95]),2), 'halftones',round(12*np.log2(np.percentile(hz[ok],90)/np.percentile(hz[ok],10)),2));
 if verbose:
  print('by 5s',[(round(np.mean(m)*len(m)/500,2), np.round(np.percentile(hz[m],[10,50,90])).tolist())for q in range(0,40,5) if np.any(m:=ok&(t>q)&(t<q+5))]);
  print('median per second',[int(round(np.median(hz[m]))) if np.any(m:=ok&(t>q)&(t<q+1)) else '' for q in range(40)])
  np.savetxt('pitch'+v+'.csv',np.c_[t,hz,rr,strength,ok.astype(int)],fmt='%.5f',delimiter=',')
 return hz[ok]

def stats(v,skip_pitch=False):
 f,m,s=get(v);print(v,f.shape,'lev',db(rms(f)),db(rms(m)),db(rms(s)), 'corr', np.corrcoef(f.T)[0,1]);
 print('ebur128',subprocess.run(['ffmpeg','-hide_banner','-f','s16le','-ar','48000','-ac','2','-i',v+'/aud.bin','-t','40','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('  Integrated loudness:')[-1].strip().replace('\n',' '));
 for x,n in [(m,'M'),(s,'S')]:
  a=db(rms(x.reshape(-1,480),1)); b=db(rms(x.reshape(-1,4800),axis=1)); c=db(rms(x.reshape(-1,24000),axis=1));print(n,'pcts RMS 100ms',np.round(np.percentile(b,[1,5,10,25,50,75,90,95,99]),2),'peak',round(db(np.max(abs(x))),2));
  for thresh in [-30,-32,-34,-36,-38] if n=='M' else []:
   x0=(a<thresh).astype(int);edges=np.diff(np.r_[0,x0,0]);gaps=[(i/100,j/100, (j-i)/100) for i,j in zip(np.where(edges==1)[0],np.where(edges==-1)[0]) if j-i>=15];
   print(n,'gaps',thresh,len(gaps),sorted(gaps,key=lambda v:v[2],reverse=True)[:10]);
  if n=='S':
   print('side 0.5s:',np.round(c).astype(int).tolist());
   fre,po=ss.welch(x,fs=48000,nperseg=48000);print('side freq',[(k,round(db(np.sqrt(po[k])),1)) for k in np.argsort(-po)[:16]])
  if n=='M':np.savetxt(v+'/Mosc.csv',a,fmt='%.2f');
  if n=='S':np.savetxt(v+'/Sosc.csv',a,fmt='%.2f');
 if not skip_pitch:hz=pstat(m,65,330,True);pstat(m,75,270);pstat(m,58,230)
if __name__=='__main__':
 for v in 'ABCD':stats(v)
