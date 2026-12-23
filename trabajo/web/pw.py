from playwright.sync_api import sync_playwright
import sys,re,time, pathlib,os, urllib.parse as up
from get import ids

def run(i):
 with sync_playwright() as p:
  b=p.chromium.launch(headless=True,args=['--disable-dev-shm-usage']); co=b.new_context(locale='es-ES',viewport={'width':1340,'height':800});page=co.new_page();
  def res(r):
   if 'timedtext' in r.url or 'get_transcript' in r.url or 'videoplayback' in r.url:print(r.status,up.urlsplit(r.url).path[:51],r.headers.get('content-type'),r.headers.get('content-length'),flush=True);
   if 'get_transcript' in r.url and r.ok:open(i+'.yt_transcript.json','wb').write(r.body())
   if 'timedtext' in r.url and r.ok:open(i+'.yt_text.json','wb').write(r.body())
  page.on('response',res)
  def rt(r):
   if 'watch?' in r.request.url:print('watch request',flush=True)
   if 'doubleclick.net' in r.request.url: r.abort();return
   r.continue_()
  page.on('requestfailed', lambda r: print(r.failure,up.urlsplit(r.url).netloc[-20:],up.urlsplit(r.url).path[:46],flush=True) if re.search('transcript|timedtext|videoplayback',r.url) else None)
  try:
   page.goto('https://www.youtube.com/watch?v='+i+'&hl=es',wait_until='domcontentloaded',timeout=22000);page.wait_for_timeout(4250);print('Arrived',page.title()[:150],flush=True);text=page.locator('body').inner_text(timeout=4000);print(text[:620],flush=True);page.screenshot(path='before.png',timeout=6700);
   if any(x in text for x in ['Rechazar todo','Reject all','Rechazarlas todas']):page.get_by_role('button',name=re.compile(r'Rechazar todo|Reject all|Rechazarlas todas')).first.click(timeout=4000);page.wait_for_timeout(3200);
   if 'confirma que no eres un robot' in text.lower() or 'not a bot' in text: print('verification needed');return
   print('video state',page.evaluate('''() => [...document.querySelectorAll('video')].map(v=>[v.duration, v.currentTime, v.readyState, v.paused, v.videoWidth])'''),flush=True);
   if page.locator('button.ytp-subtitles-button').count() and page.locator('button.ytp-subtitles-button').first.is_visible():
    print('subs'),page.locator('button.ytp-subtitles-button').first.click(timeout=3000,force=True);page.wait_for_timeout(1200)
   print('expand',page.locator('#description-inline-expander #expand').count());
   if page.locator('#description-inline-expander #expand').count(): page.locator('#description-inline-expander #expand').first.click(timeout=3800); page.wait_for_timeout(1200)
   elif page.locator('ytd-watch-metadata #description').count(): page.locator('ytd-watch-metadata #description').first.click(timeout=3400); page.wait_for_timeout(1200)
   text=page.locator('body').inner_text(timeout=4000);print('text',[(t[:110]) for t in text.split('\n') if re.search('transcrip|m[aá]s|sesión',t,re.I)][:18]);
   btn=page.get_by_role('button',name=re.compile(r'Mostrar transcripci[oó]n|Show transcript|Transcripci[oó]n',re.I)); print('buttons',btn.count());
   if btn.count():btn.first.click(timeout=6500);page.wait_for_timeout(5000)
   else:
    print('alt',page.locator('ytd-video-description-transcript-section-renderer button').count());
    if page.locator('ytd-video-description-transcript-section-renderer button').count():page.locator('ytd-video-description-transcript-section-renderer button').first.click(timeout=5000);page.wait_for_timeout(5000)
   print('text2',page.locator('body').inner_text(timeout=5000)[:710]);page.screenshot(path='after.png',timeout=6000);open(i+'.watched.txt','w').write(page.locator('body').inner_text(timeout=4000));print('final',page.evaluate('''() => [...document.querySelectorAll('video')].map(v=>[v.duration, v.currentTime, v.readyState, v.paused, v.videoWidth])'''))
  except Exception as e:print(str(e)[:390]);
  finally:b.close()
if __name__=='__main__':run(ids[0] if len(sys.argv)<2 else ids[int(sys.argv[1])])
