from analyse import *
from collections import defaultdict
D2=[('Cchain',454),('Dpart',478),('Bmath',663),('Atrip',849),('Chold',748),('Dbody',730),('Adist',647),('Btech',907),('Cflip',685),('Dsalt',222),('Across',928),('Bcrew',370),('Croll',313),('Dfx',95)]
if __name__=='__main__':
 st=json.load(open('allwav.json'));DD=[]
 for v,t0 in D2:
  if not Path(v+'/measure.csv').exists() or Path(v+'/aud.bin').stat().st_size<48000*4*30:continue
  e=dpack(v,t0,30);DD.append(e);print(*e.values());fc(v,np.linspace(t0+.15,t0+30-.2,30),'sum'+v,228,6,'m')
 print('SUM',sum(d['s'] for d in DD), sum(d['muestras']for d in DD),sum(d['posibles']for d in DD));json.dump(st+DD,open('allmed.json','w'),ensure_ascii=False,indent=2)
