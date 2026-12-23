from metrics2 import *
for v,t0 in D2:
 p=Path(v+'/measure.csv');
 if p.is_file() and p.stat().st_size>44000:fc(v,np.linspace(t0+.15,t0+30-.2,30),'sum'+v,228,6,'m')
