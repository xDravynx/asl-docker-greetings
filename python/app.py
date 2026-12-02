from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer


class GreetingHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        local_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        message = f"Hello from Python! Local time: {local_time}".encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(message)))
        self.end_headers()
        self.wfile.write(message)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8084), GreetingHandler)
    print("Python greeting server listening on port 8084...", flush=True)
    server.serve_forever()