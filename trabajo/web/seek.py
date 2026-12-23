from watch import *
import sys
v=sys.argv[1]; t0=int(sys.argv[2]);i=ids['ABCD'.index(v)]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,args=['--disable-dev-shm-usage']);co=b.new_context(locale='es-ES',viewport={'width':915,'height':645});page=co.new_page()
 page.goto('https://www.youtube.com/watch?v='+i+'&hl=es&t='+str(t0)+'s',wait_until='domcontentloaded',timeout=25000);page.wait_for_timeout(4450)
 print(page.locator('body').inner_text(timeout=4200)[:220]);
 sc='''()=>{let v=document.querySelector('video');return [v?.duration,v?.currentTime,v?.paused,v?.videoWidth,v?.readyState,v?.mediaKeys!==null]}'''
 print(page.evaluate(sc));
 if page.evaluate('''()=>document.querySelector('video')?.paused''') and page.locator('button.ytp-play-button').first.is_visible():page.locator('button.ytp-play-button').first.click(timeout=3400)
 page.wait_for_timeout(3800);print(page.evaluate(sc));print(page.locator('body').inner_text()[:240]);
 if page.evaluate('''()=>document.querySelector('video')?.readyState>2'''):page.screenshot(path='grab'+v+str(t0)+'.jpg',quality=94)
 b.close()
