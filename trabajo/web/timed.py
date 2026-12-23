from pathlib import Path
z=Path('watch.py').read_text().split("if __name__==")[0]
z=z.replace("+i+'&hl=es',wait_until", "+i+'&hl=es&t='+str(int(t0))+'s',wait_until")
z=z.replace("v.pause(); v.currentTime=start;v.playbackRate=1;", "v.pause();if(Math.abs(start-v.currentTime)<4)v.currentTime=start;v.playbackRate=1;")
z=z.replace("say('ready',ready)","say('ready',ready)\n  if abs(ready[1]-t0)>4: say('no match');return False")
z=z.replace("for x in range(5)","for x in range(3)").replace('timeout=19500','timeout=17000');z=z.replace("except:pass\n   say('waiting'", "except:pass\n   if 'error' in page.locator('body').inner_text(timeout=3500)[:250].lower():return False\n   say('waiting'")
Path('timedv.py').write_text(z + 'args=[\'--disable-dev-shm-usage\']\n'+ 'with sync_playwright() as p:'+Path('segment.py').read_text().split('with sync_playwright() as p:')[1])
