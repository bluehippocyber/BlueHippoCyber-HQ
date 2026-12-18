from resources import *
from hashlib import sha256

def calculator_asset(path, filename):
 if filename=='theme.css' or path in ('/tools/downtime-calculator','/tools/automation-roi-calculator'):
  version=sha256((out/filename).read_bytes()).hexdigest()[:12]
  return f'/{filename}?v={version}'
 return '/'+filename

def head(path,title,desc):
 url=root+path
 name=esc(title)+' | BlueHippoCyber'
 data=json.dumps(dict(**{'@context':'https://schema.org','@type':'Organization'},name='BlueHippoCyber',url=root+'/',founder={'@type':'Person','name':'Keenan McGriff'},areaServed='United States',sameAs=['https://github.com/keenan371']))
 data=json.dumps({'@context':'https://schema.org','@type':'WebPage','url':url,'name':title,'description':desc,'publisher':json.loads(data)})
 return lines(1,5)+'\n'+''.join(x for x in src if x.startswith('<link ') and 'canonical' not in x)+f"""
<title>{name}</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:type" content="website">
<meta property="og:title" content="{name}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{root}/assets/bhc-logo-black.png">
<script type="application/ld+json">{data}</script><link rel="stylesheet" href="{calculator_asset(path, 'theme.css')}"><script defer src="{calculator_asset(path, 'shop.js')}"></script></head>
"""+lines(331,337)
def links(paths):return '<nav>'+''.join(f'<a href="/{x}">{x.title()}</a>' for x in paths.split())+'</nav>'
for path,(title,desc,body) in pages.items():
 put(path[1:]+'.html',head(path,title,desc)+'<header class="top"><a href="/" class="brand"><span class="dot"></span>BlueHippoCyber</a>'+link('/tools','Free tools')+'</header><main class="sheet"><article class="glass">'+term(path[1:])+f'<div class="pad"><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p>'+body+'<hr style="margin:22px 0;border-color:var(--edge)">'+(book if path=='/contact' else call)+links('services industries locations pricing resources projects about contact')+'</div></article></main></body></html>')
title='Technology that keeps operations running.'
desc='BlueHippoCyber helps manufacturers, distributors and industrial shops reduce downtime, protect job files and automate work from order to invoice.'
home=lines(349,351)+f'<div class="kicker">Lakeland, Florida · Remote IT/OT &amp; cybersecurity</div><h1>{title}</h1><p class="lead">{desc}</p><div class="prices"><a class="chip" href="/services">Managed IT/OT</a><a class="chip" href="/services/industrial-cybersecurity">Cybersecurity</a><a class="chip" href="/services/ai-automation">AI automation</a></div><div class="btns">'+book+link('/tools/downtime-calculator','Calculate downtime costs')+'</div>'+lines(365,365).split('</b>')[0]+'</b> · 8 years in welding and fabrication</div>'+lines(366,366)+'</div></div>'+request()
chapters=[('home','Home','hero',home),('about','Who I Am','story','<div><div class="kicker">From the trades</div><h2>I’m Keenan McGriff.</h2><p class="lead">'+bio+'</p><p class="lead">I founded BlueHippoCyber in Lakeland to help shops manage computers, protect job files and simplify paperwork remotely.</p>'+link('/projects','View technical projects')+'</div>'+story)]
for key,label in [('services','Services'),('how','How It Works'),('pricing','Pricing'),('tools','Free Tools'),('resources','Resources'),('faq','FAQ'),('contact','Contact')]:
 t,d,body=pages['/'+key]
 intro=f'<h2>{esc(t)}</h2><p class="lead">{d}</p>'
 if key=='contact':body='<div>'+intro+book+link('sms:+18634404145','Text Keenan')+links('privacy terms locations')+'</div>'+request()
 else:body=intro+body
 chapters.append((key,label,'contact' if key=='contact' else '',body))
if partners:
 pagestrip='<div class="logos" tabindex="0">'+''.join(f'<a href="{url}"><img alt="{name}" src="{logo}" height="54"></a>' for name,logo,url in partners)+'</div>'
else:pagestrip=''
html=head('/','Industrial IT/OT support in Lakeland, FL',desc)+lines(338,345).replace('Get Help Now','Contact')
for k,l,c,b in chapters:
 html+=f'<section class="ch" data-id="{k}" data-label="{l}"><div class="inner {c}" tabindex="0">'+b+(pagestrip if k=='services' else '')+'</div></section>'
html+=lines(525,537)+"""<button id="dock" class="glass dock" onclick="toggleChat(true)">Ask BlueHippoCyber</button>
<div id="chatbox" class="glass chatbox"><div class="term">Shop guide <button onclick="toggleChat(false)">Close</button></div><div class="tool"><h4>What do you need?</h4>"""+links('faq tools projects industries locations contact')+book+"""</div></div><script>
const $=id=>document.getElementById(id),BG_VIDEO=""
function toggleChat(on){$('chatbox').classList.toggle('on',on);hideTip()}
const TIPS={home:'Where does your shop lose time? Explore the tools or talk with Keenan.'}
"""+lines(764,804).replace('if(isMobile()||','const panel=e.target.closest(".inner");if(panel && panel.scrollHeight>panel.clientHeight+1)return; if(isMobile()||').replace('k===i||isMobile()));','k===i||isMobile())); chs.forEach((c,k)=>c.inert=!isMobile()&&k!==i);')+lines(914,945).replace('See prices','See scope').replace('blog:', 'tools:')+lines(973,989)+"""
$('whoImg').src=document.querySelector('.me').src
function route(){go(location.pathname.slice(1)||'home',false)}
window.onpopstate=route
window.addEventListener('resize',()=>setActive(cur))
route()
</script></body></html>"""
html=html.replace('const TIPS=',lines(553,558)+lines(713,715)+'\nconst TIPS=').replace('home:[.945,.86]','home:[.94,.86]')
html=html.replace('id="orb"', 'id="orb" role="button" tabindex="0" aria-label="Shop guide"')
html=html.replace("window.onpopstate=route", """$('orb').onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();$('orb').click()}}
window.onpopstate=route""")
html=re.sub(r'const io=new IntersectionObserver.*?chs.forEach\(c=>io.observe\(c\)\);','',html)
html=html.replace("if(isMobile()) chs[i].scrollIntoView({behavior:'smooth'}); else ","").replace("k===i||isMobile()","k===i").replace("if(isMobile())return; const i=Math.round","const i=Math.round").replace("if(!isMobile()) track.scrollTo","track.scrollTo").replace("if(changed||!guided)", "nav.children[i]?.scrollIntoView({block:'nearest',inline:'nearest'}); if(changed||!guided)")
html=html.replace('!isMobile()&&k!==i','k!==i')
put('index.html',html)
put('404.html','<!doctype html><title>Page unavailable</title><a href="/">Return to BlueHippoCyber</a>')
put('robots.txt',f'User-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=no\nAllow: /\nSitemap: {root}/sitemap.xml\n')
put('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{root}{x}</loc></url>' for x in ['/',*pages,'/privacy','/terms'])+'</urlset>')
put('_redirects','/free-audit /tools 301\n/portfolio-classic /projects 301\n/blog /resources 301\n/demos /projects 301\n')
put('_headers',Path('_headers').read_text()+"""
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Content-Security-Policy-Report-Only: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; script-src 'self' 'unsafe-inline'; frame-ancestors 'none'
""")
print(len(pages)+3,'routes')
