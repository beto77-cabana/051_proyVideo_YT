from contact import *
from collections import Counter
import json,math
from scipy.signal import find_peaks
DD=json.load(open('allmed.json'));D={d['v']:d for d in DD}
meas=[];neigh={};trans=[]
for d in DD:
 v,t0,dt=d['v'],d['inicio'],d['s'];a=np.loadtxt(f'{v}/measure.csv',delimiter=','); t=a[:,0]/1e6;i=np.where((t>t0)&(t<t0+dt+.0001))[0];a=a[i];t=t[i]; l=a[:,2];w=a[:,3];hh=a[:,4]; ii=find_peaks(-l, distance=21, prominence=6)[0];jj=find_peaks(w, distance=20, prominence=12)[0];
 sets=[(p,'caída') for p in ii if l[p]<12]+[(p,'salto')for p in jj if w[p]>22 and (hh[p]>.13 or w[p]>33) and np.min(l[max(p-9,0):p+9])>10];sets.sort();neigh[v]=[round(float(t[p]),3) for p,n in sets];
 for p,n in sets:
  meas.append([v,n,round(float(t[p]),3),round(float(l[p]),1),round(float(w[p]),1),round(float(hh[p]),3)])
if __name__=='__main__':
 from PIL import Image,ImageFont,ImageDraw
 for v,n in zip('ABCD',[114,119,141,146]):
  for st in [0,60,120]:
   if st>=n:continue
   lst=[];w=202;h=114;cols=6;ls=list(range(st,min(st+60,n)));im=Image.new('RGB',(cols*w,math.ceil(len(ls)/cols)*(h+16)),(10,15,28));draw=ImageDraw.Draw(im);ff=ImageFont.truetype('../fonts/IBMPlexMono-Medium.ttf',13)
   for j,i in enumerate(ls):
    F=Image.open('../vis/'+v+'/'+str(i).zfill(3)+'.png');x=j%cols*w;y=j//cols*(h+16);im.paste(F.resize((w,h)),(x,y));draw.text((x+3,y+h),f'{v}{i:03d}   {i//6:02d}:{10*(i%6):02d}',fill=(250,233,177),font=ff)
   im.save('../vis/line_'+v+str(st)+'.jpg',quality=93,subsampling=0)
 print('auto',len(meas),Counter(m[1] for m in meas));print('auto intr',sum(len(q)-1 for q in neigh.values()));
 for v,nn in neigh.items():print(v,','.join('%.2f'%x for x in nn));
 print('dips',Counter(m[0][0] for m in meas if m[1]=='caída'));print('j',Counter(m[0][0] for m in meas if m[1]=='salto'));json.dump(meas,open('../data/picos.json','w'),ensure_ascii=False)
