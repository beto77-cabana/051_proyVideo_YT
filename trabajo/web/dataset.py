from panel import *
from datetime import datetime as dt
from collections import Counter
import numpy as np,csv
out=Path('../data/')
co=extracts('ch_es','ytInitialData');print(co['metadata']['channelMetadataRenderer']['title']);print('const')
A=[]
for v in crawl(co,'lockupViewModel'):
 i=v['contentId'];j=i+'_es' if i in ids else i;pl=extracts(j);vds=pl['videoDetails'];mf=pl['microformat']['playerMicroformatRenderer'];ad=pl['streamingData']['adaptiveFormats'];title=vds['title'];d=mf['publishDate'][:10];view=int(vds['viewCount']);lk=int(mf.get('likeCount','0'));tm=next((x['text'] for x in crawl(v,'thumbnailBadgeViewModel') if 'text'in x));m,s=tm.split(':');secs=int(m)*60+int(s);ms=float(ad[0]['approxDurationMs'])/1000
 q={a['audioTrack']['id'] for a in ad if 'audioTrack'in a};vc=next(a for a in ad if a.get('itag')==140 and a.get('audioTrack',{}).get('id','').startswith('es') and not a.get('isVb',False) and not a.get('isDrc',False));
 vb=next((a for a in ad if a.get('itag')==140 and a.get('audioTrack',{}).get('id','').startswith('es') and a.get('isVb',False)),{});
 drc=next((a for a in ad if a.get('itag')==140 and a.get('audioTrack',{}).get('id','').startswith('es') and a.get('isDrc',False)),{});
 desc=vds['shortDescription'];src=[k.strip()for k in desc.split('Fuentes principales:')[-1].strip().splitlines() if k and not k.startswith('#')] if 'Fuentes principales:' in desc else []
 for key in ["Fuentes utilizadas:","Documentación consultada:"]:
  if key in desc:src=[k.strip() for k in desc.split(key)[-1].strip().split("\n\n")[0].splitlines() if k.strip()]
 ends=[(int(a['startMs'])/1000, int(a['endMs'])/1000) for a in crawl(pl,'endscreenElementRenderer') if a.get('style')=='VIDEO'];
 A.append(dict(c='ABCD'[ids.index(i)] if i in ids else '',id=i,fecha=d,titulo=title,letras=len(title),inte='¿'in title,como='cómo' in title.lower(),cifra=any(x.isdigit() for x in title),vistas=view,gusta=lk,tiempo=tm,s=secs,sfile=ms,idiomas=len(q),base=round(vc['trackAbsoluteLoudnessLkfs'],2),drc=round(drc.get('trackAbsoluteLoudnessLkfs',0),2),diffvb=round(vb.get('vocalsBackgroundLoudnessDifferenceDb',0),2),fin=ends[0][0] if ends else None,nend=len(ends),fuentes=len(src),desc_chars=len(desc),link='https://www.youtube.com/watch?v='+i,qlabel=ad[0].get('qualityLabel'),mas='más' in title.lower(),dat=mf['publishDate']))
A.sort(key=lambda x:-x['vistas']);
for rank,a in enumerate(A,1):a['rank']=rank
A.sort(key=lambda x:x['fecha'], reverse=True);json.dump(A,open(out/'canal.json','w'),ensure_ascii=False,indent=1)
for a in A:print(a['c'] or '-',a['rank'],a['fecha'],a['vistas'],a['tiempo'],a['nend'],a['fuentes'],a['letras'],a['diffvb'],a['titulo'][:40])
for k in ['inte','como','cifra','mas','idiomas','s','letras','vistas','nend','fuentes','desc_chars']:
 l=[a[k] for a in A]; print(k,min(l),st.median(l),max(l),np.mean(l),sum(l))
for subset in [A,[x for x in A if x['c']],[x for x in A if not x['c']],A[:5],A[5:],A[:11],A[11:]]:
 v0=sum(x['vistas'] for x in A);v1=sum(x['vistas']for x in subset);print('subset',len(subset),v1,round(v1/v0*100,2), st.median(x['s']for x in subset),st.mean(x['s']for x in subset),st.median(x['vistas'] for x in subset),sum(x['s']for x in subset));
ddiff=[(dt.fromisoformat(a['fecha'])-dt.fromisoformat(b['fecha'])).days for a,b in zip(A,A[1:])];print('ddiff',ddiff,len(ddiff),st.mean(ddiff),st.median(ddiff),Counter(ddiff));print('A share',100*A[3]['vistas']/sum(x['vistas']for x in A),A[3]['vistas']/[x for x in A if x['c']=='B'][0]['vistas']);
print('total top ',[(a['c'],a['s'],a['sfile'],a['fin'],a['sfile']-a['fin'],a['base'],a['drc'],a['diffvb'],a['letras'],a['fuentes']) for a in A if a['c']]);
stats=[]
for v,i in zip('ABCD',ids):
 q=next(x for x in A if x['c']==v);se=getsegments(i);txt=' '.join(s['nomusic'] for s in se);words=txt.split();ss=[x.strip()for x in re.split(r'(?<=[.?!])\s+',txt) if x.strip()];nws=[len(x.split()) for x in ss];P={'A':[0,74,235,290,372,466,561,650,726,779,864,943,1008,1085,1139],'B':[0,85,136,223,288,328,398,472,506,590,646,736,775,844,901,991,1055,1121,1188],'C':[0,56,157,283,408,437,545,619,687,758,884,962,1090,1245,1299,1351,1405],'D':[0,60,134,207,324,413,515,550,669,729,787,869,975,1022,1109,1164,1258,1321,1409,1459]}[v]
 tx={'v':v,'nseg':len(se),'s':q['s'],'tokens':len(words),'ppm':round(len(words)*60/q['s'],2),'oraciones':len(nws),'pal_frase':round(float(np.mean(nws)),2),'mediana':st.median(nws),'p25':round(float(np.percentile(nws,25)),2),'p75':round(float(np.percentile(nws,75)),2),'preg':txt.count('¿'),'dig':sum(any(ch.isdigit() for ch in w)for w in words),'segun':len(re.findall(r'\bsegún\b',txt.lower())),'pero':len(re.findall(r'\bpero\b',txt.lower())),'porello':len(re.findall(r'\bpor eso\b',txt.lower())),'musica':sum(s['text'].count('[música]')for s in se),'ini':P[1],'cierre':P[-2],'cierredur':q['s']-P[-2]}
 print(tx);print('cue',Counter(x for s in se for x in re.findall(r'\[[^\]]+\]',s['text'])));print('prompts',[(s['tm'],s['nomusic'][s['nomusic'].index('¿'):s['nomusic'].index('¿')+23]) for s in se if '¿' in s['nomusic']]);
 stats.append(tx)
 mins=[]
 for t in range(0,q['s'],60):
  n=0; to=min(q['s'],t+60)
  for s,j in zip(se,se[1:]+[{'t':q['s']}]):
   if j['t']>s['t']:n+=len(s['nomusic'].split())*max(0,min(to,j['t'])-max(t,s['t']))/(j['t']-s['t'])
  mins.append([t, to, round(n,1),round(60*n/(to-t),1)])
 print('minutos',mins[:2],min(l[3] for l in mins[:-1]),max(l[3]for l in mins[:-1]));tx['minutos']=mins
print('tot',sum(x['tokens']for x in stats),sum(x['tokens']for x in stats)*60/sum(x['s']for x in stats),st.median(x['ppm']for x in stats),sum(x['oraciones']for x in stats));json.dump(stats,open(out/'texto.json','w'),ensure_ascii=False,indent=1)
