from glyph import *
checks=[('A',9.8,11.4,(25,190,88,232)),('A',23.1,25.3,(16,190,238,234)),('B',1.1,2.8,(20,172,170,212)),('B',4.9,6.5,(20,172,200,212)),('B',11.0,11.8,(22,190,140,222)),('B',28.,29.,(20,190,217,225)),('B',33.6,34.6,(20,189,210,225)),('C',2.6,4.1,(20,158,180,212)),('C',17.5,19.2,(20,158,153,212)),('C',20.4,21.7,(20,187,94,227)), ('D',19.,20.7,(16,176,123,211)),('D',22.7,24.1,(15,190,155,230)),('Bair',289.7,291.1,(18,171,170,221))]
for v,ts,te,roi in checks:
 tm=sorted(t for t in fs[v] if ts<=t<=te);print(v,ts,roi)
 for t in tm:
  a,bd,bx,im,rgb=crop(v,t,roi);print(f'{t:7.3f}',bd if bd is not None else '-', int(np.count_nonzero(im)) if bd else '',np.round(np.mean(rgb,axis=0)).astype(int) if bd else '');
