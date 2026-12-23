import cv2,numpy as np
from pathlib import Path
from PIL import ImageFont, Image, ImageDraw
import json,glob
from scipy.ndimage import find_objects
fs={}
for v in ['A','B','C','D','Amap','Aboat','Awat','Bair','Bmap','Cmeas','Drain','Dadrift']:
 fs[v]={int(p.stem)/1000:p for p in Path(v+'/f').glob('*.jpg')}
def frame(v,t):
 d=fs[v];x=min(d,key=lambda a:abs(a-t)); return x, np.array(Image.open(d[x]));
items=[('A',24.9,'Fedor Konyukhov',(15,188,249,232)),('D',24.5,'Poon Lim',(16,188,174,232)),('B',2.63,'Tuesday',(18,9,158,51)),('B',2.63,'Shenzhen',(19,170,166,211)),('B',6.9,'Mexico City',(20,165,213,215)),('B',29.5,'China Southern',(22,185,212,223)),('B',34.6,'Pilot Seats',(47,180,226,221)),('B',12.8,'Hours',(50,178,167,226)),('C',4,'20,000',(23,162,175,212)),('C',19,'1,500',(22,163,133,211)),('D',20.6,'Hainan',(19,168,151,210))]
def crop(v,t,roi,clr='w'):
 a,im=frame(v,t);x,y,X,Y=roi;o=im[y:Y,x:X].astype('int32');
 if clr=='w':mask=(o.min(axis=-1)>170)&(o.max(axis=-1)-o.min(axis=-1)<48)
 elif clr=='a':mask=(o[:,:,0]>190)&(o[:,:,1]>110)&(o[:,:,1]<225)&(o[:,:,2]<108)
 elif clr=='red':mask=(o[:,:,0]>148)&(o[:,:,1]<70)&(o[:,:,2]<85)
 lab=cv2.connectedComponentsWithStats(mask.astype(np.uint8),8);bx=[];out=mask.astype('uint8')*0
 for k,(xx,yy,w,h,area) in enumerate(lab[2][1:],1):
  if area>=5:
   bx.append([int(j) for j in (xx+x,yy+y,w,h,area)]);out[lab[1]==k]=255
 if bx and out.any():
  xyb=cv2.boundingRect(out);ix,iy,w,h=xyb;sub=out[iy:iy+h,ix:ix+w];return a,(ix+x,iy+y,w,h),bx,sub, o[mask]
 else:return a,None,None,None,None
if __name__=='__main__':
 for v,t,txt,roi in items:
  a,bounds,bx,sub,rgb=crop(v,t,roi);print(v,a,txt,bounds, str(bx)[:305]);
 for v,t,roi,key in [('B',12.8,(25,182,51,220),'a'),('D',24.6,(24,230,212,248),'a'),('B',2.63,(20,211,80,230),'red'),('B',6.9,(20,211,103,230),'red'),('C',4,(24,213,60,232),'a'),('B',12.8,(20,222,84,235),'a'),('D',20.7,(20,211,82,232),'red')]:
  a,bounds,bx,sub,rgb=crop(v,t,roi,key);print(v,a,key,bounds, str(bx)[:178],np.percentile(rgb,[20,50,75,90],axis=0).astype(int) if rgb is not None else '')
