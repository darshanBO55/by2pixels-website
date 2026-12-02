# Local preview that behaves like the live host: /seo-services serves seo-services.html,
# unknown paths get 404.html. Run from the site folder: python3 _src/serve.py 8766
import http.server, os, sys
class H(http.server.SimpleHTTPRequestHandler):
    def send_head(self):
        path = self.path.split('?')[0].split('#')[0]
        if path != '/' and not os.path.splitext(path)[1] and os.path.exists('.' + path + '.html'):
            self.path = path + '.html'
        elif not os.path.exists('.' + path) and path != '/':
            self.path = '/404.html'
            f = open('404.html', 'rb')
            self.send_response(404); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.end_headers()
            return f
        return super().send_head()
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8766
http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
