import http.server
import cgi
import os

class U(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        ctype, pdict = cgi.parse_header(self.headers.get('Content-Type'))
        if ctype == 'multipart/form-data':
            if 'boundary' in pdict:
                if isinstance(pdict['boundary'], str):
                    pdict['boundary'] = pdict['boundary'].encode('utf-8')
            form = cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={'REQUEST_METHOD ':'POST'}, keep_blank_values=True)
            if 'file' in form:
                fileitem = form['file']
                if fileitem.filename:
                    filename = os.path.basename(fileitem.filename)
                    with open(filename, 'wb') as f:
                        f.write(fileitem.file.read())
                    self.send_response(200)
                    self.end_headers()
                    self.wfile.write(f'Success: {filename} uploaded!'.encode())
                    return

        self.send_response(400)
        self.end_headers()
        self.wfile.write(b'Upload failed')

if __name__ == '__main__':
    server = http.server.HTTPServer(('0.0.0.0', 8080), U)
    print("Upload server started on port 8080...")
    server.serve_forever()