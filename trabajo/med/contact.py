from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np, math
import sys
def fc(v,times,out,sz=240,ncols=5,unit='s',crop=None):
 folder=Path(v)/'f';d={int(p.stem)/1000:p for p in folder.glob('*.jpg')};
 if not d:return
 keys=np.sort(list(d));
 h0=540 if crop is None else crop[3]-crop[1];w0=960 if crop is None else crop[2]-crop[0];h=round(h0/w0*sz);
 times=[t for t in times if keys[0]-.25<=t<=keys[-1]+.35];
 if len(times)==0:return
 im=Image.new('RGB',(sz*ncols,(h+18)*math.ceil(len(times)/ncols)),(22,20,20));dr=ImageDraw.Draw(im);font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
 for j,t in enumerate(times):
  k=keys[np.argmin(abs(t-keys))];p=Image.open(d[k]);x=j%ncols*sz;y=j//ncols*(h+18);
  if crop:p=p.crop(crop)
  im.paste(p.resize((sz,h),Image.Resampling.LANCZOS),(x,y));dr.text((x+5,y+h+1),v+'  '+(f'{k:.3f}' if unit=='s' else f'{int(k)//60:02d}:{k%60:05.2f}'),font=font,fill=(241,224,157));
 im.save('../vis/'+out+'.jpg',quality=94,subsampling=0)
if __name__=='__main__':
 for v in 'ABCD':fc(v,[i+.2 for i in range(42)],'open'+v,220,6)
