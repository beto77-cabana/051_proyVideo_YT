from urllib.request import urlopen
import subprocess, lzma, os, re, concurrent.futures as cf
base='https://deb.debian.org/debian/'
if not os.path.isfile('Packages.xz'):
 open('Packages.xz','wb').write(urlopen(base+'dists/bookworm/main/binary-amd64/Packages.xz',timeout=35).read())
wanted={'libnss3','libnspr4','libatk1.0-0','libatk-bridge2.0-0','libxcomposite1','libxdamage1','libatspi2.0-0'}
f={};p=''
for ln in lzma.open('Packages.xz','rt'):
 if ln.startswith('Package:'):p=ln.split()[-1]
 if ln.startswith('Filename:') and p in wanted:f[p]=ln.split()[-1]
 if len(f)==len(wanted): break
def gt(k):
 print(f[k]); data=urlopen(base+f[k],timeout=15).read();open(k+'.deb','wb').write(data);subprocess.check_call(['dpkg-deb','-x',k+'.deb','.'])
with cf.ThreadPoolExecutor(5) as th: list(th.map(gt,f))
