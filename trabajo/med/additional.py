from contact import *
from aud import *
for o in sorted(Path('.').glob('??*/measure.csv')):
 if o.stat().st_size<1024:continue
 a=np.loadtxt(o,delimiter=',');v=o.parent.name;t=a[:,0]/1e6; d=t[-1]-t[0];n=int(min(30,d-0.25));print(v,round(t[0],3),round(t[-1],3),len(a),len(a)/(d+.033), round(np.max(np.diff(t)),4),np.unique(a[:,9]))
 fc(v,np.linspace(t[0]+.1,t[-1]-.12,30),'sum'+v,216,6,'m');
 if n<=12:continue
 f,m,s=get(v,n);print('  s,m',round(db(rms(s)),2),round(db(rms(m)),2)); pp=pstat(m); print(' ebu',subprocess.run(['ffmpeg','-hide_banner','-f','s16le','-ar','48000','-ac','2','-i',v+'/aud.bin','-t',str(n),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('  Integrated loudness:')[-1].strip().replace('\n',' ')[:209]);
