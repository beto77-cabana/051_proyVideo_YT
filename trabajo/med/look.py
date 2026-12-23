from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json
D=json.load(open('allmed.json'))
cols=7; W,H=205,116
groups=[[('A',[.6,7.5,10.8,15,18.7,24.9,33.9]),('B',[2.6,6.9,12.7,19,25.4,29.5,34.6]),('C',[.2,4,9,14,19,21.3,34.6]),('D',[.2,7.4,14,20.6,24.5,28,35]),('Amap',[]),('Aboat',[]),('Awat',[482.5,485.5,489,491.6,498,503.5,508])],[('Bair',[271,274,280,285,288,291.4,297]),('Bmap',[534,538.7,543,548,553,556,561]),('Cmeas',[]),('Drain',[]),('Dadrift',[])],[(v+'final',[]) for v in 'ABCD']]
for n,rows in enumerate(groups):
 im=Image.new('RGB',(W*cols,(H+16)*len(rows)),(8,20,29));dp=ImageDraw.Draw(im);ft=ImageFont.truetype('../fonts/IBMPlexMono-Medium.ttf',12)
 for rr,(v,times) in enumerate(rows):
  f={int(p.stem)/1000:p for p in Path(v+'/f').glob('*.jpg')};d=next(d for d in D if d['v']==v);times=times or [d['inicio']+d['s']*(k/7.02+.05)for k in range(7)]
  for j,t in enumerate(times):
   z=min(f,key=lambda a:abs(a-t));x=W*j;y=(H+16)*rr;im.paste(Image.open(f[z]).resize((W,H)),(x,y));dp.text((x+2,y+H),f'{v}: {int(z//60):02d}:{z%60:05.2f}',font=ft,fill=(254,197,79))
 im.save('../vis/look'+str(n)+'.jpg',quality=94,subsampling=0)
