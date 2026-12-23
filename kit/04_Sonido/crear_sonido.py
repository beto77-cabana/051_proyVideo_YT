"""Boceto de mezcla de 18 s SIN locución. Sintetiza música, ambiente y FX propios.
Python 3.10+ con NumPy y SciPy. python crear_sonido.py   (WAV a 48 kHz)
Usa las cuatro pistas madre, o la premezcla, nunca ambas a la vez.
"""
from pathlib import Path
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
DIR=Path(__file__).resolve().parent
SR=48000; N=SR*18; rng=np.random.default_rng(317)
def sec(d):return np.arange(round(SR*d),dtype=float)/SR
def f(x):return np.clip(x,0.,1.)
def noise(d,lo,hi):
 x=rng.standard_normal(round(d*SR));x=sosfilt(butter(3,[lo,hi],btype='bandpass',fs=SR,output='sos'),x);return x/(np.std(x)+1e-10)
def env(t,d,a,b):return f(t/a)**1.3*f((d-t)/b)**1.3
def osc(hz,t=0):return np.sin(np.cumsum(np.broadcast_to(hz,np.shape(t))) * (2*np.pi/SR))
def insert(dst,at,x,pan=0):
 s=round(at*SR); x=x[:min(N-s,len(x))];dst[s:s+len(x)]+=np.asarray(x)[:,None]*np.sqrt([1-pan,1+pan])[None,:]
def seal(x):return (np.clip(x,-.999,.999)*32767).astype('int16')
def wav(k,x): write(str(DIR/(k+'.wav')),SR,seal(x))
def chip():
 d=.71;t=sec(d);bloom=noise(d,520,3100)*np.exp(-((t-.083)/.045)**2)*.044;tap=osc(89+280*np.exp(-t*30),t)*np.exp(-t*15)*.34;zing=(osc(1046.5,t)+.50*osc(1567.98,t))*.035*np.exp(-t*8)
 return env(t,d,.003,.10)*(bloom+tap+zing)
def area():
 d=.7;t=sec(d);q=noise(d,210,2100)*np.exp(-((t-.195)/.085)**2)*.068;ping=osc(261.6+200*f(t/.16),t)*np.exp(-((t-.23)/.072)**2)*.07
 return env(t,d,.008,.14)*(q+ping+osc(74+125*np.exp(-t*28),t)*np.exp(-t*7)*.26)
def shift():
 d=1.14;t=sec(d);sh=noise(d,76,920)*np.exp(-((t-.46)/.19)**2)*.076;low=osc(52+110*np.exp(-t*8),t)*np.exp(-((t-.53)/.27)**2)*.16;return env(t,d,.05,.35)*(sh+low)
def valve():
 d=1.;t=sec(d);x=noise(d,250,3400)*np.exp(-t*44)*.162;metal=0.
 for i,h in enumerate([137,239,420,716,1170,2187]):metal+=osc(h,t)*np.exp(-t*(6+4*i))*(.164/(i+1))
 return env(t,d,.002,.18)*(x+metal)

def main():
 music,air,fx,foley=[np.zeros((N,2),dtype=float) for _ in range(4)];t=sec(18)
 # Música original, 100 pulsos/min, acordes suspendidos sin melodía dominante.
 for at,chord in [(0.,(110.,164.814,220.,293.665,329.628)),(4.63,(87.307,130.813,220.,261.626,329.628)),(9.50,(73.416,146.832,220.,261.626,329.628)),(12.56,(65.406,130.813,195.998,261.626,329.628,391.995))]:
  d=6.50;u=sec(d)
  for j,h in enumerate(chord):
   pan=0 if j==0 else .38*(-1)**j
   x=osc(h*(1+.001*np.sin(3.8*u)),u)+.39*osc(h*1.0032,u)+.1*osc(h*2,u)
   insert(music,at,env(u,d,.63,2.51)*x*(.052 if j==0 else .032/(1+j*.24)),pan)
 for i in range(29):
  if i in (7,8,20):continue
  at=.1+i*.60;u=sec(.74);z=env(u,.74,.005,.28);h=55 if i<8 else 43.65 if i<16 else 36.71 if i<21 else 65.406
  insert(music,at,osc(h+78*np.exp(-u*35),u)*z*np.exp(-u*7)*(.155 if i%2==0 else .078))
  if i>6:
   hh=[440,329.628,587.33,329.628,293.665,523.251,391.995,523.251][i%8];x=osc(hh,u)+.23*osc(hh*2,u);insert(music,at+.3,x*z*np.exp(-u*8)*.034,(-1)**i*.45)
 for side in [0,1]:
  air[:,side]=(noise(18,70,245)*.012+noise(18,520,4200)*.004)*(1+.4*np.cos(2*t+.3*side))
  # Remolino suave al llenar, no grabación de campo
  stream=(noise(18,95,470)*.025+noise(18,540,6100)*.009);foley[:,side]+=stream*env(t-5.57,5.95,.8,1.18)*(1+.29*np.sin(14.3*t+.29*side))
 for at,h,d in [(0.,109.,4.6),(.0,219.1,4.6),(4.95,82.41,1.36)]:
  u=sec(d);insert(foley,at,env(u,d,.19,.55)*osc(h*(1+.008*np.sin(u*9)),u)*.026)
 a,b,c,d=chip(),area(),shift(),valve()
 for at,signal,pan in [(.67,b,-.10),(4.08,c,0),(8.10,a,-.1),(12.12,c,0),(14.24,a,-.09)]:insert(fx,at,signal,pan)
 for at in [5.62,11.18]:insert(foley,at,d,.22);insert(foley,at+.14,d*.39,.17)
 for at,p in [(13.13,-.32),(13.71,0),(14.29,.31)]:insert(foley,at,d*.25,p)
 g=env(t,18,.052,.88)[:,None];bed=music+air+fx+foley;level=min(1.85,.81/np.max(np.abs(g*bed)))
 for k,x in [('01_musica',music),('02_ambiente',air),('03_graficos',fx),('04_mecanica',foley),('00_premezcla',bed)]:wav(k,g*level*x)
 for k,x in [('dato',a),('lugar',b),('puente',c),('valvula',d)]:wav('fx_'+k,x*.78/np.max(np.abs(x)))
 print('Duración:',len(t)/SR,'s. Máximo PCM:',np.max(np.abs(bed*g*level)))
if __name__=='__main__':main()
