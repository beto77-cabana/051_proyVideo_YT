from aud import *
from scipy.signal import fftconvolve,correlate, resample_poly,find_peaks,sosfilt
import json,os
ll=json.load(open('allwav.json')); sr=12000;qt={}
for a in ll:
 v=a['v']; l=a['s'];f,m,s=get(v,l);x=ss.resample_poly(s,1,4); qt[v]=ss.sosfilt(ss.butter(3,350,fs=sr,btype='highpass',output='sos'),x).astype(np.float32);

def ff(x,sr=sr):
 z=db(rms(x.reshape(-1,sr//100),1)); peaks=ss.find_peaks(z,height=-47,distance=45,prominence=8)[0];return [round(float(i/100),2) for i in peaks[np.argsort(-z[peaks])][:15] if z[i]>-46]

def hits(x,y,N=None):
 x=x.astype(np.float64);y=y.astype(np.float64);N=len(y);yx=np.sum(y**2);
 xy=ss.correlate(x,y,mode='valid',method='fft');xx=np.cumsum(np.r_[0.,x**2]);coeff=xy / np.maximum(np.sqrt((xx[N:]-xx[:-N])*yx),1e-6);ind=ss.find_peaks(abs(coeff),height=.32,distance=.29*sr)[0];return [(int(i),float(coeff[i])) for i in ind];

def explore():
 ds=[];dic=[];s0=0;w=[];rev=[];picks=[]
 for e in ll:
  v=e['v'];x=qt[v];a=ff(x);print(v,a);w.append(x);picks+=[(v,t) for t in a];rev.append([s0,len(x),v]);s0+=len(x)
 comb=np.concatenate(w);ust=set()
 def which(t):
  for r in rev:
   if t<r[0]+r[1]:return (r[2],round((t-r[0])/sr,3))
 for v,t in picks:
  if (v,round(t,1)) in ust:continue
  x=qt[v];p=int(t*sr);l=max(p-int(.04*sr),0);y=x[l:l+int(.23*sr)];ht=hits(comb,y);found=[]
  for a,b in ht:
   vr,tr=which(a+p-l);found.append((vr,tr,round(b,3)));ust.add((vr,round(tr,1)));
  if len(found)>=2:print('MATCH',v,t,found[:42]);dic.append((v,t,found))
 json.dump(dic,open('matches.json','w'),indent=2)
if __name__=='__main__':explore()
