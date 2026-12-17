from pathlib import Path
import threading,re,os
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
class Handler(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  if Path('.'+self.path+'.html').is_file():self.path+='.html'
  super().do_GET()
Path('../evidence').mkdir(exist_ok=True)
os.chdir('dist')
server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base='http://127.0.0.1:'+str(server.server_port)
routes=re.findall('com([^<]+)</loc>',Path('sitemap.xml').read_text())
errors=[]
with sync_playwright() as p:
 browser=p.chromium.launch(channel='chrome' if os.name=='nt' else None)
 for w,h in [(1440,900),(390,844),(1024,700)]:
  t=browser.new_page(viewport=dict(width=w,height=h))
  t.on('pageerror',lambda e:errors.append(str(e)))
  t.on('response',lambda r:errors.append(r.url) if r.status>=400 and r.url.startswith(base) else None)
  t.set_default_timeout(4500)
  titles=set()
  for path in routes+['/terms','/privacy']:
   assert t.goto(base+path,wait_until='domcontentloaded').status==200
   assert t.title() not in titles
   titles.add(t.title())
   if path=='/':
    t.wait_for_timeout(1050)
    t.screenshot(path=f'../../evidence/after{w}.png')
    print(w,t.locator('.ch.in').count(),errors[:3],flush=True)
    if w>760:
     t.keyboard.press('ArrowRight')
     t.wait_for_timeout(900)
     assert t.url.endswith('/about'),t.url
   for url in t.locator('a[href]').evaluate_all('(a)=>a.map(x=>x.getAttribute("href"))'):
    if url.startswith('/'):assert url in routes+['/terms','/privacy'],url
   assert t.evaluate('document.body.scrollWidth<=innerWidth+1'),path
   if path=='/contact':
    assert not t.locator('form').evaluate('(f)=>f.checkValidity()')
    t.fill('textarea','Order entry')
    t.fill('input[name=when]','Monday ET')
    assert t.locator('form').evaluate('(f)=>f.checkValidity()')
    assert t.locator('form button').is_enabled()
   if path.startswith('/tools/'):
    assert t.locator('.sheet').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
    t.locator('#worksheet button').click()
    text=t.locator('#result').inner_text()
    if 'downtime' in path:
     assert '$1,200.00' in text and '$14,400.00' in text
     t.select_option('select','Idle labor')
     t.locator('#worksheet button').click()
     assert '$4,800.00' in t.inner_text('#result')
    elif 'roi' in path:
     assert '13.00' in text and '$340.00' in text
     t.locator('input').last.fill('400')
     t.locator('#worksheet button').click()
     assert 'Not reached' in t.inner_text('#result')
    else:
     t.locator('input').first.check()
     t.locator('#worksheet button').click()
     assert '1. ' not in t.inner_text('#result')
    with t.expect_download() as d:t.click('#download')
    assert d.value.path().stat().st_size>90
  assert t.goto(base+'/not-a-route').status==404
  errors.remove(base+'/not-a-route')
  t.close()
assert not errors,errors[:6]
print('Passed',len(routes)+2,'routes x 3 sizes')
