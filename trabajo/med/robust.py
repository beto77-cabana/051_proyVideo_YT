from xcorr import hits,get,ss,sr,qt,np,db,rms
import json,itertools
D=json.load(open('allmed.json'));peaks=json.load(open('../data/picos.json')); XX={}; falls=[]
for d in D:
 v=d['v'];t0=d['inicio'];dt=d['s']; m=np.loadtxt(v+'/measure.csv',delimiter=',');t=m[:,0]/1e6;iy=(t>t0)&(t<t0+dt+.0001);Y=m[iy,2];ts=t[iy]
 for tag,typ,tc,*a in peaks:
  if v!=tag or typ!='caída':continue
  k=np.argmin(abs(ts-tc));
  if k<12 or k+12>=len(Y):continue
  if ts[k+12]-ts[k-12]>.81:continue
  left=Y[k-12:k-8];right=Y[k+9:k+13];L=np.median(left);R=np.median(right)
  if min(L,R)<30:continue
  x=(Y[k-12:k+1][::-1]-Y[k])/(L-Y[k]);y=(Y[k:k+13]-Y[k])/(R-Y[k]);xx=np.nonzero(x>=.9)[0][0];yy=np.nonzero(y>=.9)[0][0];falls.append([v,tc,int(xx),int(yy),round(float(L),2),round(float(R),2),round(float(Y[k]),2),[round(float(x),4) for x in [*x[::-1],*y[1:]]]])
 f,m,s=get(v,d['s']);x=ss.resample_poly(s,1,4);XX[v]=ss.sosfilt(ss.butter(3,350,fs=sr,btype='highpass',output='sos'),x).astype(np.float32)
print('dias',len(falls));print('stats',np.percentile([q[2:4]for q in falls],[10,25,50,75,90],axis=0));print('fi',np.percentile([q[2]+q[3]for q in falls],[10,25,50,75,90]));print('curve',np.round(np.median([q[-1]for q in falls],axis=0),2));print('data',falls[:2]);json.dump(falls,open('../data/falls.json','w'))
results=[]
for tag,id,t0 in [('dato','A',10.68),('lugar','B',1.83),('fondo','A',15.57)]:
 for dur in [.23,.7,1.5,4]:
  l=int((t0-max(.04,(dur-.23)/2))*sr);_tpl=XX[id][l:l+int(sr*dur)] if l>=0 else None
  if _tpl is None:continue
  h=[]
  for M in D:
   v=M['v'];x=XX[v];ht=hits(x,_tpl)
   for j,r in ht:
    k=round((j-l)/sr+t0,3)
    if v==id and abs(k-t0)<.3:continue
    if r>.48:h.append((v,round(k+M['inicio'],3),round(r,3)))
    if r>.66:results.append([tag,id,t0,v,round(k+M['inicio'],3),dur,round(r,3)])
  print(tag,dur,len(h),sorted(h,key=lambda a:-a[-1])[:30]);
json.dump(results,open('../data/cues.json','w'))
