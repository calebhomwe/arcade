"""A tiny server for the tests; started and stopped by each script that uses it."""
import http.server,threading,functools,socketserver
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
class S(socketserver.ThreadingMixIn,http.server.HTTPServer): daemon_threads=True
def start(root=None,port=0):
    import os;root=root or os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
    s=S(('127.0.0.1',port),functools.partial(Q,directory=root));threading.Thread(target=s.serve_forever,daemon=True).start()
    return s,f'http://127.0.0.1:{s.server_address[1]}/ChloesKitchen/index.html'
