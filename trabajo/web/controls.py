from more import *
from thumb import make_contact
from PIL import Image
from io import BytesIO
study=[('1U-uVthASuc','Cápsula'),('YzlEVRs8bYc','Antártida'),('ZZLNAQTCjIg','Aerodeslizador'),('kMzbbVF8lXE','Moto')]
ul=[]
for i,n in study:
 for k in [0,2,5,10]:
  try:ul+=[sb(i,3,k)]
  except Exception as e:print(str(e))
multi(ul,4)
for i,n in study:
 lst=[]
 for k in [0,2,5,10]:
  try:
   path=sb(i,3,k)[1];im=Image.open(path)
   for f in range(9):
    x=f%3*320;y=f%9//3*180;sec=90*k+f*10;a=im.crop((x,y,x+320,y+180));lst.append((a,f'{n}   {sec//60}:{sec%60:02d}'))
  except:pass
 if lst:make_contact(lst,6,220,124,'','ctrl_'+i[:4])
