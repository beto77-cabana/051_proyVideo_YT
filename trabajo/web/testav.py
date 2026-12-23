from parse import *
import os

def sb(i,l=3,m=0):
 d=extracts(i);ss=next(crawl(d.get('storyboards'),'spec')).split('|'); parts=ss[l+1].split('#'); url=ss[0].replace('$L',str(l)).replace('$N',parts[6].replace('$M',str(m)))+'&sigh='+parts[-1];return(url,f'sb/{i}_{l}_{m}.jpg')

def sub(i):
 d=extracts(i); urls=[t['baseUrl'] for c in crawl(d,'captionTracks') for t in c];return [(urls[0]+fmt,i+'.'+nm) for nm,fmt in [('xml',''),('json3','&fmt=json3'),('vtt','&fmt=vtt')]]

def check(t):
 u,f=t;
 if os.path.exists(f) and os.path.getsize(f)>0: print('cached',f);return
 try:
  req=ur.Request(u)
  with ur.urlopen(req,timeout=25) as r:
   data=r.read();open(f,'wb').write(data);print(f,r.status,len(data), r.info().get('content-type','-'),str(data[:32]))
 except Exception as e: print(f,str(e),str(e.read(78)) if hasattr(e,'read') else '')
if __name__=='__main__':
 urls=[]
 for i in (ids[0],ids[1],ids[3]): urls+= [sb(i,3),sb(i,2),sb(i,0)]+sub(i)
 with cf.ThreadPoolExecutor(5) as pool: list(pool.map(check,urls))
