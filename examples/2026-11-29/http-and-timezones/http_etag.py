"""仅演示单个强 ETag 的条件 GET；不是完整缓存服务器。"""
import hashlib
import http.client
import json
import platform
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

state = {'body': b'{"items":["alpha","beta"]}'}

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        body = state['body']
        tag = '"' + hashlib.sha256(body).hexdigest()[:16] + '"'
        not_modified = self.headers.get('If-None-Match') == tag
        self.send_response(304 if not_modified else 200)
        self.send_header('ETag', tag)
        self.send_header('Cache-Control', 'private, no-cache')
        if not not_modified:
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        if not not_modified:
            self.wfile.write(body)

server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
rows = []

def fetch(label, tag=None):
    conn = http.client.HTTPConnection(*server.server_address, timeout=5)
    conn.request('GET', '/items', headers={'If-None-Match': tag} if tag else {})
    response = conn.getresponse()
    data = response.read()
    result = {'step': label, 'status': response.status, 'body_bytes': len(data), 'etag': response.getheader('ETag')}
    rows.append(result)
    conn.close()
    return result

try:
    first = fetch('first')
    second = fetch('unchanged', first['etag'])
    state['body'] = b'{"items":["alpha","beta","gamma"]}'
    third = fetch('updated', first['etag'])
    assert [r['status'] for r in rows] == [200, 304, 200]
    assert second['body_bytes'] == 0 and third['etag'] != first['etag']
    print(json.dumps({'python': platform.python_version(), 'platform': platform.platform(), 'requests': rows}, indent=2))
finally:
    server.shutdown()
    server.server_close()
    thread.join()
