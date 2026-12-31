import json, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
ROOT=Path(__file__).parent
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        if self.path.startswith('/api/bing'):
            try:
                req=urllib.request.Request('https://www.bing.com/HPImageArchive.aspx?format=js&idx=0&n=8&mkt=zh-CN',headers={'User-Agent':'Mozilla/5.0'})
                data=urllib.request.urlopen(req,timeout=15).read()
                self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Cache-Control','max-age=3600');self.end_headers();self.wfile.write(data)
            except Exception as e:
                self.send_response(502);self.end_headers();self.wfile.write(b'{"images":[]}')
            return
        p=ROOT/'index.html'
        body=p.read_bytes()
        self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(body)));self.end_headers();self.wfile.write(body)
import os;ThreadingHTTPServer(('0.0.0.0',int(os.environ.get('PORT',3002))),H).serve_forever()
