import http.server
import json
import os
import subprocess
import sys
import threading
import requests

PORT = 5050
BASE = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE, **kwargs)

    def do_POST(self):
        if self.path == '/api/call':
            length = int(self.headers.get('Content-Length', 0))
            payload = json.loads(self.rfile.read(length))

            method  = payload.get('method')
            url     = payload.get('url')
            api_key = payload.get('api_key')
            body    = payload.get('body')

            try:
                kwargs = {
                    'headers': {'Content-Type': 'application/json'},
                    'auth': (api_key, 'X'),
                    'timeout': 15
                }
                if body:
                    kwargs['data'] = body

                resp = requests.request(method, url, **kwargs)

                try:
                    body_text = json.dumps(resp.json())
                except Exception:
                    body_text = json.dumps({'raw': resp.text})

                result = json.dumps({'status': resp.status_code, 'body': body_text})

            except requests.exceptions.ConnectionError:
                result = json.dumps({'status': None, 'body': json.dumps(
                    {'error': 'Connection failed. Check your domain and internet connection.'})})
            except requests.exceptions.Timeout:
                result = json.dumps({'status': None, 'body': json.dumps({'error': 'Request timed out.'})})
            except Exception as e:
                result = json.dumps({'status': None, 'body': json.dumps({'error': str(e)})})

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(result.encode())
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def log_message(self, format, *args):
        pass  # suppress request logs


def open_browser():
    url = f'http://localhost:{PORT}/index.html'
    if sys.platform == 'win32':
        os.startfile(url)
    else:
        # WSL — open in Windows browser via full path
        try:
            subprocess.Popen(['/mnt/c/Windows/System32/cmd.exe', '/c', 'start', url])
        except Exception:
            pass  # server still runs; open http://localhost:5050/index.html manually


if __name__ == '__main__':
    server = http.server.HTTPServer(('localhost', PORT), Handler)
    print(f'Freshservice API Explorer running at http://localhost:{PORT}/index.html')
    print('Press Ctrl+C to stop.')
    threading.Timer(1.0, open_browser).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
