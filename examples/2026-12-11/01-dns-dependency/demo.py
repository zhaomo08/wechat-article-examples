import http.server, threading, socket, urllib.request, json, platform, sys
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        body=b'{"ok":true}'
        self.send_response(200);self.end_headers();self.wfile.write(body)
    def log_message(self,*args): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
port=server.server_port
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
original=socket.getaddrinfo
rows=[]
for case in ['正常解析','解析器返回失败','显式指定本机IP']:
    def resolver(host,*args,**kwargs):
        if host=='orders.test':
            if case=='解析器返回失败':
                raise socket.gaierror(socket.EAI_FAIL,'teaching DNS failure')
            host='127.0.0.1'
        return original(host,*args,**kwargs)
    socket.getaddrinfo=resolver
    host='127.0.0.1' if case=='显式指定本机IP' else 'orders.test'
    try:
        with opener.open(f'http://{host}:{port}/health',timeout=3) as r:
            rows.append({'case':case,'http':r.status,'body':r.read().decode()})
    except urllib.error.URLError as e:
        rows.append({'case':case,'error_type':type(e.reason).__name__,'error':str(e.reason)})
socket.getaddrinfo=original
server.shutdown();server.server_close()
assert rows[0]['http']==200 and rows[1]['error_type']=='gaierror' and rows[2]['http']==200
print(json.dumps({'python':sys.version.split()[0],'platform':platform.platform(),'scope':'教学：替换当前进程域名解析函数，不访问1.1.1.1，不修改系统DNS','results':rows,'assertions':'passed'},ensure_ascii=False,indent=2))
