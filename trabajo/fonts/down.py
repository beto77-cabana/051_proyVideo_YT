import urllib.request as ul, concurrent.futures as cf,os
fs={'anton':['Anton-Regular.ttf'],'barlowcondensed':['BarlowCondensed-Bold.ttf','BarlowCondensed-ExtraBold.ttf','BarlowCondensed-Black.ttf'],'oswald':['Oswald[wght].ttf'],'bebasneue':['BebasNeue-Regular.ttf'],'robotocondensed':['RobotoCondensed[wght].ttf'],'roboto':['Roboto[wdth,wght].ttf'],'inter':['Inter[opsz,wght].ttf'],'librefranklin':['LibreFranklin[wght].ttf'],'ibmplexmono':['IBMPlexMono-Medium.ttf'],'archivo':['Archivo[wdth,wght].ttf'],'barlow':['Barlow-Medium.ttf','Barlow-Regular.ttf','Barlow-SemiBold.ttf','Barlow-Bold.ttf','Barlow-ExtraBold.ttf'],'worksans':['WorkSans[wght].ttf'],'tektur':['Tektur[wdth,wght].ttf'],'ibmplexsans':['IBMPlexSans[wdth,wght].ttf'],'spacegrotesk':['SpaceGrotesk[wght].ttf'],'barlowsemicondensed':['BarlowSemiCondensed-Bold.ttf','BarlowSemiCondensed-ExtraBold.ttf'],'manrope':['Manrope[wght].ttf'],'leaguegothic':['LeagueGothic[wdth].ttf']}
def get(q):
 k,fn=q; url='https://raw.githubusercontent.com/google/fonts/main/ofl/'+k+'/'+ul.quote(fn);path=k+'-'+fn if fn=='OFL.txt' else fn
 if os.path.exists(path): return
 try:
  res=ul.urlopen(url,timeout=17); d=res.read();print(path,len(d));open(path,'wb').write(d)
 except Exception as e:print(k,fn,e)
with cf.ThreadPoolExecutor(6) as s:list(s.map(get,[(k,f) for k,v in fs.items() for f in v+['OFL.txt']]))
