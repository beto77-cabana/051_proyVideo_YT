from glyph import *
import json
from scipy.signal import find_peaks
DD=json.load(open('allmed.json'));D={d['v']:d for d in DD}
for d in DD:
 v,t0,dt=d['v'],d['inicio'],d['s'];a=np.loadtxt(f'{v}/measure.csv',delimiter=','); t=a[:,0]/1e6;i=np.where((t>t0)&(t<t0+dt+.0001))[0];a=a[i];t=t[i]; l=a[:,2];w=a[:,3];hh=a[:,4]; ii=find_peaks(-l, distance=21, prominence=6)[0];jj=find_peaks(w, distance=20, prominence=12)[0];
 black=['%.3f (%.0f)'%(t[p],l[p]) for p in ii if l[p]<12];hard=['%.3f (%.0f %.2f)'%(t[p],w[p],hh[p]) for p in jj if w[p]>22 and (hh[p]>.13 or w[p]>33) and np.min(l[max(p-9,0):p+9])>10];print(v, t[0],t[-1], 'dips', ' '.join(black),'cuts', ' '.join(hard))
