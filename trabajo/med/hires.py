from contact import *
for v in ['A','B','C','D']:
 a=np.loadtxt(v+'/measure.csv',delimiter=',');sel=(a[:,0]<=40.e6+.5);print(v,len(a[sel]));
 print('clips',[(round(float(a[i,0]/1e6),3),round(float(a[i,2]),1)) for i in range(1,len(a)-1) if a[i,2] < min(a[i-1,2]+.001,a[i+1,2]) and a[i,2]<10]);
