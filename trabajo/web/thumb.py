from more import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np
pubs={}
def font(n=14):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def tcode(n):return f'{n//60:02d}:{n%60:02d}'
def make_contact(lst,cols,w,h,title,fname):
 p=22;big=Image.new('RGB',(cols*w,(h+p)*math.ceil(len(lst)/cols)),(14,27,39));dr=ImageDraw.Draw(big);
 for idx,(a,lab) in enumerate(lst):
  if type(a)==str:a=Image.open(a)
  xx=idx%cols*w; yy=idx//cols*(h+p);big.paste(a.resize((w,h),Image.Resampling.LANCZOS),(xx,yy)); dr.text((xx+8,yy+h+3),lab,font=font(), fill=(255,236,157));
 big.save('../vis/'+fname+'.jpg',quality=97,subsampling=0)
if __name__=='__main__':
 make_contact([(i+'.jpg',str(k+1)+'  '+i) for k,i in enumerate(vv)],3,400,225,'','ch_thumbs')
 make_contact([(i+'.jpg',v+'    '+i) for v,i in zip('ABCD',ids)],2,640,360,'','f4_thumbs')
 make_contact([('other/'+i+'-'+str(x)+'.jpg',v+'  '+str(x)) for v,i in zip('ABCD',ids) for x in [1,2,3]],3,400,266,'','arti')
 for v,i in zip('ABCD',ids):
  iv=i if i!=ids[2] else i+'_es';d=extracts(iv);n=int(next(crawl(d.get('storyboards'),'spec')).split('|')[4].split('#')[2]);lst=[]
  for f in range(n):
   path=sb(iv,3,f//9)[1]; im=Image.open(path); x=f%3*320;y=f%9//3*180; a=im.crop((x,y,x+320,y+180));a.save(f'../vis/{v}/{f:03d}.png');lst.append((a,f'{v}{f:03d}  ~{tcode(f*10)}'))
   if f==0 or f>=n-3:print(v,f,tcode(f*10),np.asarray(a).mean(),np.asarray(a).std())
  for st in range(0,n,24):make_contact(lst[st:st+24],4,320,180,'',v+str(st//24))
