from watch import *
args=['--disable-dev-shm-usage','--disable-background-timer-throttling','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding'];
with sync_playwright() as p:
 br=p.chromium.launch(headless=True,args=args)
 for pair in sys.argv[1:]:
  v,tag,lo,hi=pair.split(':');lo=float(lo);hi=float(hi)
  r=analyse(v,br,tag,lo,hi)
 br.close()
