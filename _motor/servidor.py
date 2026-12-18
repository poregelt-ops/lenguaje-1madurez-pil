#!/usr/bin/env python3
"""Servidor local para renderizar las cápsulas: sirve la carpeta del curso y guarda POST /guardar?s=NN en capsula-NN/video.mp4."""
import http.server, os, re, urllib.parse
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=RAIZ, **k)
    def do_POST(self):
        u = urllib.parse.urlparse(self.path); s = urllib.parse.parse_qs(u.query).get('s', [''])[0]
        if u.path != '/guardar' or not re.fullmatch(r'\d\d', s): self.send_error(400); return
        data = self.rfile.read(int(self.headers['Content-Length']))
        d = os.path.join(RAIZ, 'capsula-' + s); os.makedirs(d, exist_ok=True)
        f = urllib.parse.parse_qs(u.query).get('f', ['video.mp4'])[0]
        if f not in ('video.mp4', 'poster.jpg'): self.send_error(400); return
        open(os.path.join(d, f), 'wb').write(data)
        self.send_response(200); self.end_headers(); self.wfile.write(b'guardado')
http.server.ThreadingHTTPServer(('127.0.0.1', 8771), H).serve_forever()
