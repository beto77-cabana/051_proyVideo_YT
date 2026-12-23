from contact import *
import cv2, json
for e in json.load(open('allwav.json')):
 v,t0,dt=e['v'],e['inicio'],e['s'];v0=v[0];can={int(p.stem)/1000:p for p in Path(v+'/f').glob('*.jpg')};rr=list(can.keys()); ims=np.array([cv2.resize(cv2.imread(str(can[x])),(96,54),interpolation=cv2.INTER_AREA) for x in rr],np.float32)
 for z in [k for k in range(math.ceil(t0/10),math.ceil((t0+dt)/10)) if k>0]:
  p=Path(f'../vis/{v0}/{z:03d}.png');f=cv2.resize(cv2.imread(str(p)), (96,54),interpolation=cv2.INTER_AREA).astype('float32');d=np.mean(abs(ims-f),axis=(1,2,3));j=np.argmin(d);print(v,z*10, 'best',rr[j], 'mae',round(float(d[j]),2),'offset',round(rr[j]-z*10,3),'nearest',round(float(d[np.argmin(abs(np.array(rr)-z*10))]),1))
