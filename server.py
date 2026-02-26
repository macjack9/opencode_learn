from http.server import HTTPServer, SimpleHTTPRequestHandler

class CustomHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<h1>Hello, World!</h1><p>Welcome to my server</p>')
        else:
            super().do_GET()

if __name__ == '__main__':
    server = HTTPServer(('localhost', 8080), CustomHandler)
    print('Server running at http://localhost:8080')
    server.serve_forever()
