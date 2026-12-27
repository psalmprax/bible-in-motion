import http.server,gzip,os
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        p=s.translate_path(s.path)
        if os.path.isdir(p):p=os.path.join(p,'index.html')
        if p.endswith(('.js','.json','.html','.webmanifest')) and os.path.exists(p) and 'gzip' in s.headers.get('Accept-Encoding',''):
            d=gzip.compress(open(p,'rb').read(),6);s.send_response(200);s.send_header('Content-Type',s.guess_type(p));s.send_header('Content-Encoding','gzip');s.send_header('Content-Length',str(len(d)));s.end_headers();s.wfile.write(d)
        else:super().do_GET()
http.server.ThreadingHTTPServer(('',8128),H).serve_forever()
