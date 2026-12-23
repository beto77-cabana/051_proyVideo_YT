from testav import *
import math
ch=extracts('ch_videos','ytInitialData'); vv=[v.get('contentId') for v in crawl(ch,'lockupViewModel')]
def multi(uu,n=4):
 with cf.ThreadPoolExecutor(n) as pool: list(pool.map(check,uu))
def allsb(ind,from0=True):
 us=[]
 for i in ind:
  ss=next(crawl(extracts(i).get('storyboards'),'spec')).split('|'); n=math.ceil(int(ss[4].split('#')[2])/9)
  us+= [sb(i,3,m) for m in range(0 if from0 else 1,n)]
 return us
if __name__=='__main__':
 u=[('https://www.youtube.com/@Science_Pulse-d3e/videos?hl=es','ch_es.html')]; u+= [('https://www.youtube.com/watch?v='+i+'&hl=es',i+'_es.html') for i in ids]
 u+= [('https://www.youtube.com/watch?v='+i, i+'.html') for i in vv if i not in ids]
 u+= [('https://i.ytimg.com/vi/'+i+'/maxresdefault.jpg', i+'.jpg') for i in vv if i not in ids]
 u+= [('https://i.ytimg.com/vi/'+i+'/hq'+str(x)+'.jpg', 'other/'+i+'-'+str(x)+'.jpg') for x in [1,2,3] for i in ids]
 u+=allsb([ids[0],ids[1],ids[3]],False);multi(u,5)
