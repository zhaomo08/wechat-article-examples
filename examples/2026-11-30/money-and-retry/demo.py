import json, platform, threading, socket
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP, ROUND_HALF_EVEN
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.request import Request, urlopen

money = {
 'float_sum': 0.1 + 0.2,
 'float_round_2_675': round(2.675, 2),
 'decimal_from_float': str(Decimal(2.675)),
 'decimal_from_text': str(Decimal('2.675')),
 'decimal_half_up': str(Decimal('2.675').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
 'decimal_half_even_2_665': str(Decimal('2.665').quantize(Decimal('0.01'), rounding=ROUND_HALF_EVEN)),
 'decimal_half_up_2_665': str(Decimal('2.665').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)),
 'json_decimal': str(json.loads('{"price": 2.675}', parse_float=Decimal)['price']),
 'integer_cents_sum': 10 + 20,
}
state={'plain':0,'keyed':0,'seen':{}}
class H(BaseHTTPRequestHandler):
 def log_message(self, *args): pass
 def do_POST(self):
  body=self.rfile.read(int(self.headers.get('Content-Length', 0)))
  kind=self.path.strip('/')
  key=self.headers.get('X-Demo-Key')
  cached=kind=='keyed' and key in state['seen']
  if not cached:
   state[kind]+=1
   result={'receipt':state[kind]}
   if kind=='keyed': state['seen'][key]=result
   self.close_connection=True
   self.connection.shutdown(socket.SHUT_RDWR)
   self.connection.close()
   return
  payload=json.dumps(state['seen'][key]).encode()
  self.send_response(200); self.end_headers(); self.wfile.write(payload)
server=HTTPServer(('127.0.0.1',0),H)
t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
traces=[]
try:
 for kind in ['plain','keyed']:
  for attempt in [1,2]:
   req=Request(f'http://127.0.0.1:{server.server_port}/{kind}',data=b'{"item":"demo"}',headers={'X-Demo-Key':'order-demo-001'},method='POST')
   try:
    with urlopen(req,timeout=2) as r: outcome=f'{r.status} {r.read().decode()}'
   except Exception as e: outcome=type(e).__name__
   traces.append({'mode':kind,'attempt':attempt,'client':outcome,'server_created':state[kind]})
finally:
 server.shutdown(); server.server_close();t.join()
assert money['decimal_half_up']=='2.68'
assert state['plain']==2 and state['keyed']==1
print(json.dumps({'run_at':datetime.now().astimezone().isoformat(),'python':platform.python_version(),'os':platform.platform(),'money':money,'retry':traces},ensure_ascii=False,indent=2))
