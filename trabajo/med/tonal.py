from xcorr import *
for v in list(qt):
 f,m,s=get(v,next(a['s']for a in ll if a['v']==v));X=ss.resample_poly(s,1,6);x=ss.sosfilt(ss.butter(2,1300,fs=8000,btype='highpass',output='sos'),X).astype(np.float64)
 def autoc(x):
  sr=8000; n=len(x);a=ss.correlate(x,x,mode='full',method='fft')[n-1:];energy=np.cumsum(np.r_[0,x*x]);d=a/np.maximum(np.sqrt(energy[:0:-1]*(energy[-1]-energy[:-1])),1e-8);ids=ss.find_peaks(d,height=0.008,distance=.45*sr)[0];ids=ids[(ids>=2*sr)&(ids<=n-4*sr)];return [(round(float(i/sr),4),round(float(d[i]),2))for i in ids[np.argsort(-d[ids])][:6]]
 print(v,'full',autoc(X),'hp',autoc(x));
