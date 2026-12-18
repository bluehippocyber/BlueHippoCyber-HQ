from resources import guides,out,safe
from playwright.sync_api import sync_playwright
import os
(out/'guides').mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome' if os.name=='nt' else None)
 tab=b.new_page()
 for i,(k,(title,desc,items)) in enumerate(guides.items(),1):
  rows=''.join(f'<section><b>□ &nbsp; {a}</b><br>{d}</section>' for a,d in [v.split(' | ') for v in items])
  tab.set_content(f"""<title>{title}</title><style>@page{{size:letter;margin:0}}*{{box-sizing:border-box}}body{{margin:0;color:#0c2433;font:15px/1.4 Arial}}header{{padding:36px 50px;background:#041424;color:white;border-top:7px solid #00def6}}code{{color:#3eeaff;font:bold 15px monospace}}h1{{font-size:33px;line-height:1.1;margin:22px 0 10px}}main{{padding:18px 50px}}section{{padding:12px 0;border-bottom:1px solid #acd6dc}}b{{font-size:17px;color:#00596a}}aside{{margin:18px 0;padding:14px;background:#e7fafd;border-left:4px solid #008699}}footer{{position:fixed;bottom:22px;left:50px;font:14px monospace}}</style><header><code>BLUEHIPPOCYBER &nbsp; / &nbsp; FIELD NOTES &nbsp; 0{i} &nbsp; · &nbsp; v1.0</code><h1>{title}</h1>{desc}</header><main>{rows}<aside>{safe}</aside>Owner ____________________ &nbsp; Review date __________ &nbsp; Site ______________<p>Next action ___________________________________________________________</p></main><footer>www.bluehippocyber.com/resources/{k}</footer>""")
  assert tab.locator('main').bounding_box()['y']+tab.locator('main').bounding_box()['height']<1015,k
  dest=out/'guides' if i!=1 else out.parent.parent/'evidence'
  dest.mkdir(exist_ok=True)
  tab.pdf(path=str(dest/(k+'.pdf')),prefer_css_page_size=True,print_background=True)
  print(k,flush=True)
