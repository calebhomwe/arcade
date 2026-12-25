import sys, base64, json, threading, http.server, functools, os, numpy as np, shutil
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/work/chloe-sound/build'); import lib as L, soundfile as sf
GAME='/home/claude/arcade-chloe/ChloesKitchen'; T='/home/claude/work/chloe-sound/test'
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=GAME,**k)
    def translate_path(s,p): return T+'/t.html' if p.split('?')[0]=='/__t.html' else super().translate_path(p)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start(); URL=f'http://127.0.0.1:{srv.server_port}/__t.html'
def pcm(r): return np.frombuffer(base64.b64decode(r['pcm']),np.int16).reshape(-1,2)/32767.
def page(p,n):
    b=getattr(p,n).launch(args=['--autoplay-policy=no-user-gesture-required'] if n=='chromium' else []); pg=b.new_page(viewport=dict(width=390,height=844)); pg.goto(URL); return b,pg
