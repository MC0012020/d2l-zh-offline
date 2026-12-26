"""Local, read-only textbook web server. No external network connections."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webbrowser
ROOT=Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
    def do_POST(self): self.send_error(405)
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Handler,directory=str(ROOT)))
url=f'http://127.0.0.1:{server.server_port}/index.html'
print('Offline D2L:',url)
print('Keep this window open. Ctrl+C to stop.')
webbrowser.open(url)
try: server.serve_forever()
except KeyboardInterrupt: pass
finally: server.server_close()
