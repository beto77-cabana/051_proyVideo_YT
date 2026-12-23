#!/usr/bin/env python3
"""Rótulos de documental en RGBA · Python 3.10+ / Pillow 10+ / ffmpeg para MOV.
Ejemplo: python rotulos.py ejemplos.json salida.mov --ancho 1920 --fps 30
O:       python rotulos.py ejemplos.json fotogramas --ancho 1280 --fps 30
PNG individual: python rotulos.py ejemplos.json prueba.png --tiempo 1.1
Todos los tiempos están en segundos; salida es exclusiva. Sin paquetes de pago.
"""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
from pathlib import Path
import argparse,json,subprocess,shutil,math,sys
from decimal import Decimal,ROUND_HALF_UP
FONT=Path(__file__).resolve().with_name('BarlowCondensed-Bold.ttf')
BLANCO='#FEFEFC';AMBAR='#F5B53F';ROJO='#D12B37';NEGRO='#132131'
@lru_cache(None)
def font(size):return ImageFont.truetype(str(FONT),max(1,round(size)))
def norm(x):return min(1,max(0,x))
def ease(u):return 1-(1-norm(u))**3
def etiqueta(n,d=0):
 v=Decimal(str(n)).quantize(Decimal(1).scaleb(-d),rounding=ROUND_HALF_UP)
 return f'{v:,.{d}f}'.replace(',',' ').replace('.',',')
def tipografia(alto,medir='H'):
 b=font(500).getbbox(medir);return font(round(500*alto/(b[3]-b[1])))
def ancho(f,text):return round(f.getlength(str(text)))
def glifo(dr,xy,s,f,color):
 # Alinear por versal, no por caja de los descendentes; admitir nombres acentuados.
 x,y=xy; bx=f.getbbox(str(s));dr.text((round(x-bx[0]),round(y-f.getbbox('H')[1])),str(s),font=f,fill=color)
def capa(W,H,t,c):
 t0=c['in'];t1=c['out'];s=t-t0;rest=t1-t;dt=c.get('entrada',.58);alf=norm(s/.075)*norm(rest/max(.002,c.get('salida',.19)))
 if t<t0 or t>=t1:return None
 nom=c['tipo'];color=c.get('acento',AMBAR);fg=c.get('blanco',BLANCO);rojo=c.get('placa',ROJO);texto=c.get('texto','');uu=c.get('unidad','');p=ease(s/dt);q=ease((s-.12)/max(.16,dt*.67));tam=c.get('tam',1)
 # alturas de mayúsculas, no cuerpos tipográficos
 heights={'lugar':.113,'nombre':.092,'cifra':.155,'mixto':.109,'fecha':.075}
 top={'lugar':.712,'nombre':.790,'cifra':.665,'mixto':.751,'fecha':.789}
 x=int(W*c.get('x',.066));y=int(H*c.get('y',top[nom]));cap=H*heights[nom]*tam;f=tipografia(cap);sc=H*tam;f2=tipografia(.032*sc);label=str(c.get('pais','') or uu).upper()
 if nom in ['lugar','nombre','fecha']:
  wide=max(ancho(f,texto),ancho(f2,label)+.035*sc)+.02*sc
 else:
  start=c.get('desde',c['valor']);end=c['valor'];digits=c.get('decimales',0);v=ease((s-c.get('retardo',0))/max(.01,c.get('conteo',.71)));vtxt=c.get('prefijo','')+etiqueta(start+(end-start)*v,digits)
  big=max(ancho(f,c.get('prefijo','')+etiqueta(z,digits)) for z in (start,end,start+(end-start)*.5))+.035*sc
  wide=max(big+(ancho(f,texto)+.03*sc if nom=='mixto' else 0),ancho(f2,label)+.07*sc)
 # Si el texto largo excede las guías, reducir como bloque, sin deformar caracteres.
 if x+wide>W*.955 and tam>.27:
  return capa(W,H,t,dict(c,tam=tam*.92))
 pad=round(.04*sc);cw=max(64,round(wide)+pad*2);ch=max(64,round(cap+.12*sc)+pad*2);part=Image.new('RGBA',(cw,ch));d=ImageDraw.Draw(part)
 gx=pad;gy=pad;dy=int((1-p)*cap);gap=.022*sc
 def placa(yy,txt,bg,tc):
  if not txt:return
  hh=.054*sc;ww=ancho(f2,txt)+.028*sc;l=round(gx-.003*sc);top0=yy+(1-q)*.025*sc
  if q<=0:return
  d.rounded_rectangle((l,top0,l+ww,top0+hh),radius=max(1,round(.004*sc)),fill=bg)
  glifo(d,(l+.014*sc,top0+.011*sc),txt,f2,tc)
 if nom=='lugar':
  glifo(d,(gx,gy+dy),texto,f,fg);d.rectangle((0,gy+cap*1.057,cw,ch),fill=(0,0,0,0));placa(gy+cap+.018*sc,label,rojo,fg)
 elif nom=='nombre':
  glifo(d,(gx,gy+dy),texto,f,fg);d.rectangle((0,gy+cap*1.28,cw,ch),fill=(0,0,0,0));
  if q>.02 and c.get('linea',True):d.rectangle((gx,gy+cap*1.306,gx+q*min(.223*sc,ancho(f,texto)),gy+cap*1.306+.006*sc),fill=color)
 elif nom=='cifra':
  glifo(d,(gx,gy+dy),vtxt,f,fg);d.rectangle((0,gy+cap*1.065,cw,ch),fill=(0,0,0,0));placa(gy+cap+.021*sc,label,color,NEGRO)
 elif nom=='mixto':
  glifo(d,(gx,gy+dy),vtxt,f,color);glifo(d,(gx+ancho(f,vtxt)+gap,gy+dy),texto,f,fg);d.rectangle((0,gy+cap*1.24,cw,ch),fill=(0,0,0,0))
 elif nom=='fecha':
  n=round(len(texto)*norm(s/dt));glifo(d,(gx,gy),texto[:n],f,fg);a=gx+ancho(f,texto[:n])+.008*sc
  if s<dt+.6:d.rectangle((a,gy,a+.0038*sc,gy+cap),fill=color)
 # Sombra suave, lienzo más holgado que la caja de los glifos para no recortarla.
 mask=part.getchannel('A').filter(ImageFilter.GaussianBlur(max(.7,.007*sc))).point(lambda a:round(a*.81));sh=Image.new('RGBA',part.size,(0,0,0,0));sh.putalpha(mask);fin=Image.new('RGBA',part.size);fin.alpha_composite(sh,(round(.002*sc),round(.004*sc)));fin.alpha_composite(part)
 if alf<.999:fin.putalpha(fin.getchannel('A').point(lambda a:round(a*alf)))
 return fin,(x-pad,y-pad)
def superponer(im,t,cues):
 if im.mode!='RGBA':raise ValueError('Necesito una imagen RGBA')
 for c in cues:
  z=capa(*im.size,t,c)
  if z:im.alpha_composite(*z)
 return im
def check(spec):
 assert 0<float(spec['duracion'])<=7200
 for c in spec['rotulos']:
  assert c['tipo'] in ('nombre','lugar','cifra','mixto','fecha'),c
  assert 0<=c['in']<c['out']<=spec['duracion']+.001,c
  if c['tipo'] in ('cifra','mixto'):assert isinstance(c['valor'],(float,int)),c
  if c['tipo']!='cifra':assert c.get('texto','').strip(),c
  assert c.get('entrada',.58)>0 and 0<c.get('tam',1)<3 and 0<=c.get('x',0)<.95 and 0<=c.get('y',0)<.95,c

def main():
 ap=argparse.ArgumentParser(description='Genera MOV ProRes 4444 con transparencia, secuencia PNG o PNG en un segundo exacto.')
 ap.add_argument('archivo',type=Path);ap.add_argument('salida',type=Path);ap.add_argument('--fps',type=int,default=30);ap.add_argument('--ancho',type=int,default=1920);ap.add_argument('--tiempo',type=float,default=1.0);a=ap.parse_args();spec=json.loads(a.archivo.read_text(encoding='utf-8-sig'));check(spec);fps=a.fps;w=a.ancho;h=round(w*9/16);count=math.ceil(spec['duracion']*fps);out=a.salida;suf=out.suffix.lower();assert w>=320 and w%16==0 and 1<=fps<=120
 def render(t):return superponer(Image.new('RGBA',(w,h)),t,spec['rotulos'])
 if suf in ('.mov','.png'):out.parent.mkdir(exist_ok=True,parents=True)
 if suf=='.png':render(a.tiempo).save(out);print(out);return
 if suf=='.mov':
  if not shutil.which('ffmpeg'):raise SystemExit('Instala ffmpeg o elige carpeta de PNG.')
  command=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r',str(fps),'-i','-','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuva444p10le','-c:v','prores_ks','-profile:v','4','-alpha_bits','16','-threads','2','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',str(out)]
  with subprocess.Popen(command,stdin=subprocess.PIPE)as enc:
   for i in range(count):enc.stdin.write(render(i/fps).tobytes())
   enc.stdin.close();code=enc.wait()
   if code:raise SystemExit(code)
 else:
  if suf:raise SystemExit('Usa una carpeta sin extensión, un archivo .mov o un .png.')
  out.mkdir(exist_ok=True,parents=True)
  for i in range(count):render(i/fps).save(out/f'fx_{i:06d}.png',compress_level=3)
 print(out, count,'cuadros RGBA a',fps,'fps')
if __name__=='__main__':main()
