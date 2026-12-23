from contact import *
import scipy.signal as ss
for o in sorted(Path('.').glob('*/measure.csv')):
 if o.stat().st_size==0:continue
 a=np.loadtxt(o,delimiter=','); v=o.parent.name; print(v,round(a[0,0]/1e6,3),round(a[-1,0]/1e6,3),len(a), 'fps',round(1/np.median(np.diff(a[:,0]/1e6)),1)); print('miss', (np.diff(a[:,0])>35000).sum(),np.max(np.diff(a[:,0]))); print('MAD / Y hist Ymin per 1s')
 for i in range(int(a[0,0]//1e6),int(a[-1,0]//1e6)+1):
  b=a[np.floor(a[:,0]/1e6)==i];
  if not len(b):continue
  c=b[np.argmax(b[:,3])];print(f'{i} {c[0]/1e6:.3f} {np.min(b[:,2]):.0f}-{np.max(b[:,2]):.0f} {c[3]:.1f} {c[4]:.2f} {np.median(b[:,3]):.2f}')
