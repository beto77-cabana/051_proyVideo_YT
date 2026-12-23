from glyph import *
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import io
fonts=glob.glob('../fonts/*.ttf');dd=[]
for path in fonts:
 if '[' in path:
  ff=ImageFont.truetype(path,size=152); axes=ff.get_variation_axes();
  for w in [600,700,800,900]:
   if any('weight' in a['name'].decode().lower() and a['maximum']<w for a in axes):continue
   ft=ImageFont.truetype(path,size=152);ft.set_variation_by_axes([w if 'weight' in a['name'].decode().lower() else a['default'] for a in axes]);dd.append((Path(path).stem.split('[')[0]+str(w),ft))
   if not any('weight' in a['name'].decode().lower() for a in axes):break
 else: dd.append((Path(path).stem,ImageFont.truetype(path,size=152)))
items[6]=('B',34.6,'Pilot Seats',(51,180,209,221));items[2]=('B',2.63,'Tuesday',(17,9,150,55));items[4]=('B',6.9,'Mexico City',(25,174,195,213))
data=[(txt,crop(v,t,roi)[3]) for v,t,txt,roi in items[:-1]];J=0;res=[]
for key,f in dd:
 scores=[];ratios=[]
 for tx,orig in data:
  gl=Image.new('L',(1800,380));ImageDraw.Draw(gl).text((20,10),tx,font=f,fill=255);pos=gl.getbbox();gl=gl.crop(pos);sh=orig.shape;ratios.append(round((gl.width/gl.height)/(sh[1]/sh[0]),2));
  v=cv2.resize(np.array(gl),(sh[1],sh[0]),interpolation=cv2.INTER_AREA)/255.; v2=orig/255.;m=(v*v2).sum()/np.sqrt((v*v).sum()*v2.sum());scores.append(round(float(m),3))
 res.append((round(np.mean(scores),3),key,round(np.mean(ratios),2),scores,ratios))
for r in sorted(res,reverse=True)[:12]:print(*r)
for jj,(txt,im) in enumerate(data):print(txt,sorted([(row[3][jj],row[1],row[4][jj]) for row in res],reverse=True)[:4])
