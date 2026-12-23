from get import *
import re, json, glob

def extracts(i,what='ytInitialPlayerResponse'):
 text=open(i+'.html').read()
 m=re.search(r'\b'+what+r'\s*=\s*',text)
 if m:return json.JSONDecoder().raw_decode(text[m.end():])[0]

def crawl(d,key):
 if isinstance(d,dict):
  if key in d: yield d[key]
  for v in d.values():yield from crawl(v,key)
 elif isinstance(d,list):
  for v in d:yield from crawl(v,key)
if __name__=='__main__':
 for i in ids:
  d=extracts(i);print(i,d.keys());print('playable:',d['playabilityStatus'].get('status'),d['playabilityStatus'].get('reason',''));print({k:v for k,v in d.get('videoDetails',{}).items() if k not in {'thumbnail'}});mf=d.get('microformat',{}).get('playerMicroformatRenderer',{}); print({k:v for k,v in mf.items() if k not in {'thumbnail','availableCountries','embed','title','description','ownerProfileUrl'}})
  print('formats',[(f.get('itag'),f.get('qualityLabel'),f.get('fps'),f.get('audioQuality'), 'url' in f) for key in ['formats','adaptiveFormats'] for f in d.get('streamingData',{}).get(key,[])])
  print('captions:', [(t['languageCode'],t['name']) for c in crawl(d,'captionTracks') for t in c]);print('storyboards ',[(x.split('|',1)[0][:50], [p.split('#')[:5] for p in x.split('|')[1:]]) for x in crawl(d.get('storyboards'),'spec')]);print()
 for i in ['ch','ch_about','ch_videos']:
  d=extracts(i,'ytInitialData');print(i,d.keys());print({k:v for k,v in d.get('metadata',{}).get('channelMetadataRenderer',{}).items() if k not in {'avatar','availableCountryCodes'}}); print('header',str(list(crawl(d.get('header'),'metadataParts')))[:700]);print('tabs',[(t.get('title'),t.get('selected',False)) for t in crawl(d,'tabRenderer')]);print('vids',[(key,len(list(crawl(d,key)))) for key in ['videoRenderer','gridVideoRenderer','lockupViewModel','richItemRenderer','shelfRenderer','compactVideoRenderer']]); print('video',str(list(crawl(d,'lockupViewModel')))[:400]);print()
