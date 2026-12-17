from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent/'dist')
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if not self.path.startswith('/') or self.path.startswith('//'):return self.send_error(400)
  path=self.translate_path(self.path)
  if Path(path+'.html').is_file():
   self.path=self.path.split('?')[0]+'.html'
  super().do_GET()
 def list_directory(self,path):return self.send_error(404)
ThreadingHTTPServer(('127.0.0.1',49173),Handler).serve_forever()
