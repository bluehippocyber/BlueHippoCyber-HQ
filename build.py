from pathlib import Path
from html import escape as esc
import shutil,json,re
from content import *
root='https://www.bluehippocyber.com'
out=Path('dist')
out.mkdir(exist_ok=True)
src=Path('index.html').read_text(encoding='utf8').splitlines()
def lines(a,b):return '\n'.join(src[a-1:b])
assert '<style>' in lines(33,33) and 'class="me"' in lines(402,402)
def put(file,data):
 p=out/file
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(data,encoding='utf8')
for file in ['favicon.ico','favicon-32.png','apple-touch-icon.png','shop.js','assets/bhc-logo-black.png','assets/obsidian-brain-blue.jpg','privacy.html','terms.html']:
 (out/file).parent.mkdir(exist_ok=True)
 if file.endswith('.html'):
  put(file,Path(file).read_text(encoding='utf8').replace('<script defer src="/_vercel/insights/script.js"></script>',''))
 else:shutil.copy(file,out/file)
for file in re.findall('/(assets/[a-zA-Z0-9.-]+)',lines(534,537)):
 shutil.copy(file,out/file)
# Keep existing public download URLs intact on Direct Upload releases.
for directory in ('assets','zeroadmin','za-kit-x7h39q'):
 for item in Path(directory).iterdir():
  if item.is_file() and item.suffix.lower() in {'.jpg','.png','.mp4','.pdf','.xlsx'}:
   (out/directory).mkdir(exist_ok=True)
   shutil.copyfile(item,out/item)
put('theme.css',lines(34,328)+"""
.inner nav,.tool nav{display:flex;gap:12px;flex-wrap:wrap;margin-top:10px}
.dock,.chatbox button{color:var(--ink)}
.chatbox:not(.on){visibility:hidden}
.ch .inner{scroll-padding:16px}
@media(min-width:761px){.ch .inner{padding-bottom:30px}}
[hidden]{display:none!important}
.ch .inner{max-height:100%;overflow-y:auto;overscroll-behavior:contain;padding:15px;scrollbar-width:thin}
.ch.in .inner:focus-visible,:focus-visible{outline:2px solid var(--cyan);outline-offset:-2px}
.ch:not(.in) .inner{pointer-events:none}
.ch .inner a:not(.btn),.sheet a:not(.btn){color:#62c6ff;text-decoration:underline}
.btn-p,.cta-pill{color:#04101f}
.cards>*{min-width:0}
.cards .pad,.sheet .pad{padding:22px}
.cards p,article p,.sheet p,details{line-height:1.55;color:var(--soft);margin:12px 0}
summary{cursor:pointer;font-weight:600;color:white}
.sheet{position:fixed;inset:84px 6vw 32px;overflow:auto;z-index:12}
.sheet article{max-width:850px;margin:12px auto;overflow-wrap:anywhere}
.sheet h1{font-size:clamp(26px,4vw,44px)}
.sheet h2{font-size:21px;margin-top:22px}
.sheet nav,.logos{display:flex;gap:16px;overflow:auto;padding:12px 0}
.fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:14px;margin:18px 0}
.fields label{line-height:1.5}
.fields input,.fields select{display:block;margin-top:6px}
.fields input[type=checkbox]{display:inline;width:20px;height:20px;vertical-align:middle}
#result{white-space:pre-line;line-height:1.7;color:var(--green);margin:16px 0}
.request .in{margin:6px 0}
.request label{font-size:15px}
.btn{white-space:normal;text-align:center}
@media(max-width:1100px){.chapters{overflow:auto}.chapters button{white-space:nowrap}.hero,.story,.contact,.cards{grid-template-columns:1fr}.topcta .txt-pill{display:none}}
@media(max-width:760px){.ch .inner{max-height:none;overflow:visible;padding:0}.sheet{inset:68px 8px 10px}.brand{flex-shrink:0}.top{gap:5px}.orb-wrap{pointer-events:none}.orb-wrap .orb{pointer-events:auto}.dock{display:none}.ch{padding-bottom:105px}.topcta{flex-shrink:0}}
""")
def link(url,label,kind='g'):return f'<a class="btn btn-{kind}" href="{url}">{esc(label)}</a>'
book=link('https://calendar.app.google/ikEVkrWRQRKCw77V7','Book a free 15-minute discovery call','p')
call='<div class="btns">'+book+link('/contact','Request a technology review')+'</div>'
def term(name):return f'<div class="term"><i></i><i></i><i></i><span>keenan@bhc $ ./{name}</span></div>'
def plate(name,body):return '<div class="glass plate">'+term(name)+'<div class="pad">'+body+'</div></div>'
def request():
 return '<form class="glass form float request" style="animation-delay:-3s">'+term('discovery')+"""<div class="pad"><h3>Where does work slow down?</h3>
<p class="sub">Ask Keenan for a free 15-minute call. Leave out passwords, drawings and customer details.</p>
<label>What would you like to discuss?<textarea class="in" name="note" required maxlength="450" placeholder="We retype every order twice."></textarea></label>
<label>Preferred time and time zone<input class="in" name="when" required pattern=".*\\S.*" maxlength="75"></label>
<input hidden name="companyUrl" autocomplete="off">
<button type="submit" disabled class="btn btn-p">Open email draft</button>
<p class="fine">Send from your email app to complete your request. No mailing list. Or email <a href="mailto:bluehippo.cyber@gmail.com">bluehippo.cyber@gmail.com</a>.</p></div></form>"""
pages={}
def page(path,title,desc,body):
 pages[path]=(title,desc,body)
def group(key,items):
 cards=''
 for slug,(title,desc,a,b) in items.items():
  path='/'+key+'/'+slug
  cards+=plate(slug,f'<h3>{esc(title)}</h3><p>{desc}</p>'+link(path,'Explore '+title))
  page(path,title,desc,f'<h2>Where to start</h2><p>{a}</p><h2>Next step</h2><p>{b}</p>'+link('/tools','Explore free tools')+link('/pricing','How pricing works'))
 return '<div class="cards">'+cards+'</div>'
service=group('services',services)
industry=group('industries',industries)
local=group('locations',locations)
page('/industries','Industrial businesses we support','Trace an order from the first quote through production, shipping and billing.',industry)
page('/locations','Central Florida and beyond','Remote support from Lakeland for Florida businesses and suitable projects across the US.',local)
def select(name,caption,options):
 return f'<label>{caption}<select class="in" name="{name}">'+''.join('<option>'+s+'</option>' for s in options.split('|'))+'</select></label>'
toolcards=''
for slug,(name,desc,mode,limits,fields,defaults) in tools.items():
 path='/tools/'+slug
 toolcards+=f'<div class="tool"><h4><a href="{path}">{esc(name)}</a></h4><p>{desc}</p></div>'
 body=''
 if mode=='down':body=select('metric','What do you want to measure?','Revenue affected|Contribution at risk|Idle labor')
 if mode=='roi':body=select('task','What task are you automating?','Purchase orders|Invoices|Quotes|Job tracking|File organization|Customer follow-up|Other')
 for i,label in enumerate(fields.split('|')):
  if defaults:
   whole=i in ([0,1] if mode=='down' else [2])
   minimum=1 if whole and i!=1 else 0
   maximum=( [10000,100000,10000,1000000,744,10000] if mode=='down' else [10080,10080,100000,10000,100,100000000,10000000] )[i]
   body+=f'<label>{label}<input class="in" type="number" step="{1 if whole else "any"}" min="{minimum}" max="{maximum}" required value="{defaults[i]}"></label>'
  else:body+=f'<label><span>{i+1}. {label}</span> <input type="checkbox"></label>'
 action='Calculate' if defaults else 'Prioritize unchecked items'
 page(path,name,desc,f'<form id="worksheet" data-mode="{mode}"><div class="fields">{body}</div><button class="btn btn-p">{action}</button></form><section class="readout"><strong id="headline"></strong><progress aria-label="Result breakdown" max="100"></progress><small id="legend"></small><div role="status" tabindex="-1" id="result"></div><button class="btn btn-g" hidden id="download">Download report</button><button class="btn btn-g" id="copy">Copy results</button><button class="btn btn-g" id="print">Print / PDF</button><button class="btn btn-g" id="reset">Reset</button></section><p id="limits">{limits} Inputs stay in this tab.</p>')
toolpanel=plate('tools',toolcards)
questions=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)
prices='<div class="cards">'+''.join(plate(label,f'<h3>{label}</h3><p>{detail}</p>') for label,detail in [('Essential','Agreed workstations, account upkeep, maintenance and remote troubleshooting within a defined hour allowance.'),('Managed','Essential plus access reviews, backup checks and vendor coordination for covered systems.'),('Advanced','Managed plus monitoring and maintenance for named automations with agreed usage limits.')])+'</div><p class="lead">The paid assessment delivers a system inventory, workflow map and prioritized roadmap. Implementation is optional. We quote onboarding, builds and licensing separately. Your proposal sets hours, extra work rates, term and cancellation conditions before you agree. Machine repairs and emergency coverage are excluded.</p>'
story=re.sub(r'src="data:image/webp;base64,[^"]+"','src="/assets/keenan.png"',lines(400,407)).replace('published prices, no surprise bills','written scope before work')+'</div></div>'
bio='I spent eight years welding and fabricating, including three running my own business. I know what it costs to stop and hunt for a drawing while a job waits.'
portfolio=''.join('<div class="tool"><a href="https://github.com/keenan371/'+slug+'">'+title+'</a><p>'+detail+'</p></div>' for slug,title,detail in [
 ('local-help-desk-agent','Local help desk agent','Explore a local approach to handling repeat support questions.'),
 ('Enterprise-AD-RBAC-Lab','Role-based access lab','See how job roles can guide access decisions.'),
 ('Azure-Network-File-Shares','Network file shares','Review shared storage and permissions in a lab environment.'),
 ('ai-grc-risk-assessment-lab','AI risk assessment','Examine governance questions before using AI with business data.'),
 ('azure-secured-rag-helpdesk','Azure help desk lab','Explore a document-based support assistant.'),
 ('bhc-mini-spark-lab','Mini Spark lab','See the local computing setup.')])
page('/projects','Technical projects','Keenan McGriff’s lab work in infrastructure, security and AI. These are learning projects, separate from paid client work.',portfolio+link('https://github.com/keenan371','All public repositories'))
page('/resources','Shop resources','Bring one closed job to your next workflow review. Use sample data and leave customer names out.','<h2>Trace an order in ten minutes</h2><p>Write the PO number on a blank sheet. Under it list each place someone retyped it, who checked the revision and who released the invoice. Circle any handoff with no owner. Time that step on three orders before estimating the value of automation.</p>'+link('/tools/automation-roi-calculator','Estimate recovered time')+questions)
page('/how','How we work','Start with a free call about one interruption or repetitive task.','<p>We agree on the problem, confirm remote access limits and scope a paid review if needed. You get a prioritized plan. Choose what to implement, test a small change with a rollback plan and decide who will maintain it.</p>')
page('/services','Managed IT/OT, cybersecurity and automation','Remote support for production, warehousing and distribution systems.',service+link('/industries','Browse industries')+link('/how','How we work'))
page('/about','Keenan McGriff, founder of BlueHippoCyber',bio,story+link('/projects','View technical projects')+link('https://www.linkedin.com/in/keenanmcgriff','LinkedIn'))
page('/pricing','How much does managed IT/OT support cost?','We price by users, devices, tools and agreed support hours. The discovery call is free.',prices)
page('/tools','Free tools for shop owners','Calculate downtime, estimate recovered capacity or plan your next backup review.',toolpanel)
page('/faq','Questions from shop owners','Practical answers about production files, remote support and automation.',questions)
page('/contact','Talk with Keenan','Based in Lakeland, Florida. Remote support for Polk County and across the US.',request()+link('sms:+18634404145','Text (863) 440-4145')+link('/privacy','Privacy')+link('/terms','Terms'))
