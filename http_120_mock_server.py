"""
HTTP Mock Server for testing
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class MockHandler(BaseHTTPRequestHandler):
    responses = {}
    
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"method": "GET", "path": self.path}).encode())
    
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)
        self.send_response(201)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"method": "POST", "body": body.decode()}).encode())
    
    def log_message(self, format, *args):
        pass

def start_mock_server(port=8000):
    server = HTTPServer(("localhost", port), MockHandler)
    print(f"Mock server running on port {port}")
    server.serve_forever()
