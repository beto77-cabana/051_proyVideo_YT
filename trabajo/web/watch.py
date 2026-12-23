from playwright.sync_api import sync_playwright
from get import ids
from pathlib import Path
import json,re,sys,time,base64,os, traceback, datetime,struct

DENSE={
 'A':[[98,128],[157,168],[200,225],[254,276],[393,414],[486,512],[655,675],[732,752],[894,922],[936,944],[1000,1026],[1075,1116]],
 'B':[[143,158],[205,230],[288,318],[382,414],[545,571],[720,757],[906,940],[964,990],[1050,1072],[1110,1145]],
 'C':[[98,129],[172,210],[234,255],[320,348],[393,423],[529,550],[718,740],[900,920],[977,999],[1290,1314],[1368,1404]],
 'D':[[106,126],[176,205],[249,266],[364,382],[512,566],[618,633],[714,740],[810,826],[996,1022],[1200,1222],[1406,1459]]}

def analyse(k,browser,tag='',t0=0,until=None):
 k='ABCD'.index(k); v='ABCD'[k]; i=ids[k];dur=[1138.8,1187.5,1404.7,1458.83][k];
 folder=Path('../med/'+v+tag);folder.mkdir(exist_ok=True);(folder/'f').mkdir(exist_ok=True)
 def say(*a):print(datetime.datetime.now().strftime('%H:%M:%S'),v,*a,flush=True)
 co=browser.new_context(locale='es-ES',viewport={'width':824,'height':602});page=co.new_page();
 try:
  page.goto('https://www.youtube.com/watch?v='+i+'&hl=es',wait_until='domcontentloaded',timeout=33000);page.wait_for_timeout(2800)
  txt=page.locator('body').inner_text(timeout=4200)[:320];say('arrival',txt[:110].replace('\n',' '));
  if any(w in txt.lower() for w in ('no eres un bot','not a bot','no eres un robot')):say('no playback');return False
  if page.evaluate('''()=>document.querySelector('video')?.paused'''):
   if page.locator('button.ytp-play-button').first.is_visible():page.locator('button.ytp-play-button').first.click(timeout=3400)
   else: page.keyboard.press('k')
  ok=False
  for x in range(5):
   try:
    page.wait_for_function(f'''()=>{{let v=document.querySelector('video');return v && !document.querySelector('#movie_player')?.classList.contains('ad-showing') && Math.abs(v.duration-{dur})<2 && v.readyState>=2}}''',timeout=19500);ok=True;break
   except:pass
   say('waiting',page.locator('body').inner_text(timeout=3500)[:99].replace('\n',' '))
   if page.evaluate('''()=>document.querySelector('video')?.paused'''):page.keyboard.press('k')
   if any(w in page.locator('body').inner_text()[:200].lower() for w in ('no eres un bot','not a bot','no eres un robot')):break
  if not ok:say('no stream');return False
  ready=page.evaluate('''async start=>{let v=document.querySelector('video');v.pause(); v.currentTime=start;v.playbackRate=1;let p=document.querySelector('#movie_player');return [v.duration,v.currentTime,v.volume,v.muted,p?.getAudioTrack?.()?.getLanguageInfo?.()?.getName?.(),p?.getPlaybackQuality?.()]}''',t0);say('ready',ready)
  page.wait_for_timeout(400);page.wait_for_function('''()=>document.querySelector('video').readyState>=2''',timeout=20000)
  js=Path('capture.js').read_text();r=page.evaluate(js,dict(id=i,len=dur,dense=DENSE[v]));say('init',r)
  if r[0]=='nodata':return False
  resp=page.evaluate('''()=>{let v=_labs.v; v.play();return _labs?.ac?.state}''');say('start',resp)
  real0=time.time(); ti=t0; stoppage=0; adt=0; totalf=0; totala=0; nn=0; zero=0;nta=0;fail=0;complete=False; totalp=0
  with open(folder/'measure.csv','w') as F,open(folder/'atest.csv','w') as G,open(folder/'aud.bin','wb') as A,open(folder/'status.txt','w') as S:
   while time.time()-real0<(until or dur)-t0+370:
    page.wait_for_timeout(1500 if nn<2 or dur-ti<4 else 3750);
    try:frames,aud,pics,sta=page.evaluate('''()=>window._labs.pop()''');
    except Exception as e:
     say('error reading',str(e)[:110]);break
    S.write(json.dumps(sta)+'\n');S.flush();nn+=1
    if frames:F.write(''.join(','.join(map(str,x))+'\n' for x in frames));F.flush()
    sump=0
    for at,ck,b in aud:
     if len(b)>44000:continue
     d=base64.b64decode(b);G.write(f'{at},{ck},{len(d)}\n');A.write(d);sump+=len(set(d[:96]))
    G.flush();A.flush()
    for mt,im in pics:
     if type(mt)==int and 0<=mt<1500000 and len(im)<280000:(folder/'f'/f'{mt:07d}.jpg').write_bytes(base64.b64decode(im))
    totalf+=len(frames);totala+=len(aud);totalp+=len(pics)
    if nn in (1,2,4) or nn%18==0 or bool(sta[6])!=bool(adt):say('at',round(sta[1],2),str(sta[2:11]), 'frames',totalf,'audio',totala, 'stereo',sump,'pics',totalp, 'elapsed',round(time.time()-real0))
    if ti>dur-2.15 and (sta[6] or sta[4] or sta[1]<ti-.8):complete=True;break
    if (until and ti>=until) or (sta[4] and ti>dur-8):complete=True;break
    if sta[6]:
     adt+=1
     if (adt>=3 and sta[2]==0) or adt>24:say('interrupt',page.locator('body').inner_text(timeout=3300)[:186].replace('\n',' '));break
     continue
    adt=0
    if not sta[13]:say('changed element');break
    if sta[3] and not sta[4]:
     say('paused');page.evaluate('''()=>{_labs.v.play()}''');
    if not aud or sump<1.2*len(aud) or sta[14]!='live':zero+=1
    else:zero=0
    if zero>=2 and nta<6:
     say('silence',sta[1]); nta+=1;zero=0
     try:page.evaluate('''()=>_labs.resetA()''')
     except:pass
    if abs(ti-sta[1])<.09:stoppage+=1
    else:stoppage=0
    if stoppage>9:say('stopped',sta);break
    ti=sta[1]
  say('END',ti,'completed', complete,'frames',totalf,'audio',totala,'pics',totalp);return complete
 except Exception as e:
  say('failed',str(e)[:260]);traceback.print_exc();return False
 finally:co.close()
if __name__=='__main__':
 args=['--disable-dev-shm-usage','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']
 with sync_playwright() as p:
  for i in sys.argv[1]:
   br=p.chromium.launch(headless=True,args=args);r=analyse(i,br,sys.argv[2] if len(sys.argv)>2 else '',float(sys.argv[3]) if len(sys.argv)>3 else 0,float(sys.argv[4]) if len(sys.argv)>4 else None);br.close()
