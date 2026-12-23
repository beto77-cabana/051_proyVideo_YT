from get import ids
from playwright.sync_api import sync_playwright
import sys,re, time, json
from pathlib import Path

def trans(page,i):
 page.goto('https://www.youtube.com/watch?v='+i+'&hl=es',timeout=25900,wait_until='domcontentloaded'); page.locator('#description-inline-expander').first.wait_for(state='visible',timeout=10500); page.wait_for_timeout(950);txt=page.locator('body').inner_text(timeout=5000);print(i,txt[:164],flush=True)
 loc=page.locator('#description-inline-expander #expand').first
 if loc.count() and loc.is_visible():loc.click(timeout=3800)
 elif page.locator('ytd-watch-metadata #description').count(): page.locator('ytd-watch-metadata #description').first.click(timeout=4700)
 btn=page.get_by_role('button',name=re.compile(r'Mostrar transcripci[oó]n|Show transcript|Transcripci[oó]n',re.I)).first;btn.click(timeout=7600)
 try:page.get_by_text('0 segundos',exact=True).first.wait_for(state='attached',timeout=7200)
 except Exception:pass
 page.wait_for_timeout(1900);txt=page.locator('body').inner_text(timeout=5000);print(i, 'timecodes',len(re.findall(r'^\d+:\d{2}$',txt,flags=re.M)),'ms',len(txt),flush=True);fn=Path(i+'.watched.txt');
 if (not fn.is_file()) or len(txt)>len(fn.read_text())-80:fn.write_text(txt)
 dat=page.evaluate('''()=>[...document.querySelectorAll('[id*="transcript"], [class*=transcript-segment],ytd-transcript-segment-renderer,yt-transcript-segment-view-model,yt-transcript-segment-view-model-v2')].slice(0,27).map(x=>[x.tagName,x.id,x.className,(x.innerText??'').length, (x.innerText??'').slice(0,25)])''');print(str(dat)[:1000],flush=True); 
 html=page.evaluate('''()=> {let a=[...document.querySelectorAll('ytd-engagement-panel-section-list-renderer')].find(x=>(x.getAttribute('target-id')||'').includes('transcript'));return a?.innerText||''}'''); print('panel',len(html), html[:110],html[-190:]);
 if len(html)>300:Path(i+'.panel.txt').write_text(html)
 print('state',page.evaluate('''() => [...document.querySelectorAll('video')].map(v=>[v.duration, v.currentTime, v.readyState, v.paused, v.videoWidth, v.currentSrc.substring(0,5),v.mediaKeys!=null])'''),flush=True)
 page.screenshot(path='trans_'+i+'.jpg',quality=72,timeout=5600);
if __name__=='__main__':
 with sync_playwright() as p:
  br=p.chromium.launch(headless=True,args=['--disable-dev-shm-usage']);co=br.new_context(locale='es-ES',viewport={'width':1340,'height':800});
  for k in (sys.argv[1:] if len(sys.argv)>1 else [0,2,3]):
   page=co.new_page()
   try:trans(page,ids[int(k)])
   except Exception as e:print('error',str(e)[:410],flush=True);
   page.close()
  br.close()
