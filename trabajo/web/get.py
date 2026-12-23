import urllib.request as ur, concurrent.futures as cf
ids=['KeLvOg5UcBU','1Ppca99-nKI','_ic_Wy4QPss','xFuGM35PDi8']
def get(t):
 u,f=t; 
 try:
  req=ur.Request(u)
  with ur.urlopen(req,timeout=17) as r:
   data=r.read();open(f,'wb').write(data);print(f, r.status,len(data), r.url, str(data[:130]))
 except Exception as e: print(f, str(e),str(e.read(120)) if hasattr(e,'read') else '')
if __name__ == '__main__':
 urls=[('https://www.youtube.com/@Science_Pulse-d3e'+p,'ch'+p.replace('/','_')+'.html') for p in ('','/videos','/about')]
 urls+= [('https://www.youtube.com/watch?v='+i, i+'.html') for i in ids]
 urls+= [('https://i.ytimg.com/vi/'+i+'/maxresdefault.jpg', i+'.jpg') for i in ids]
 urls+= [('https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v='+i+'&format=json',i+'.json') for i in ids]
 with cf.ThreadPoolExecutor(5) as pool: list(pool.map(get,urls))
