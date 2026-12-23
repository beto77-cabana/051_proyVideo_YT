from more import *
from pathlib import Path
import statistics as st

def getsegments(i):
 txt=Path(i+'.panel.txt').read_text();ls=txt.splitlines()[2:];
 segs=[];n=0
 for l in ls:
  if re.fullmatch(r'\d+:\d{2}',l):mm,ss=l.split(':');segs.append({'tm':l,'t':int(mm)*60+int(ss),'text':''})
  elif re.fullmatch(r'[\d\sa-zó]+',l) and any(tok in l for tok in ('segundo','minuto')):continue
  elif segs:segs[-1]['text']+=' '+l.strip()
 for s in segs:s['text']=s['text'].strip();s['nomusic']=re.sub(r'\s+', ' ',re.sub(r'\[[^\]]+\]', '', s['text'])).strip()
 return segs
if __name__=='__main__':
 for v,i in zip('ABCD',ids):
  if not Path(i+'.panel.txt').is_file():continue
  segs=getsegments(i);txt=' '.join(x['nomusic'] for x in segs);print(v,len(segs),len(txt),len(txt.split()),sum(1 for x in segs if '[música]' in x['text']),re.findall(r'\[[^\]]+\]', ' '.join(x['text'] for x in segs))[:6]); print('gaps',[(x['tm'],y['tm']) for x,y in zip(segs,segs[1:]) if not 0<y['t']-x['t']<16]);print(segs[0],segs[-1]);Path('../vis/'+v+'words.txt').write_text('\n'.join(f"{s['tm']} {s['nomusic']}" for s in segs));
