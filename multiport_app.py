# multiport_app.py
import threading
from http.server import HTTPServer, SimpleHTTPRequestHandler

class CustomHandler(SimpleHTTPRequestHandler):
    """Custom HTTP handler that responds with the port number."""
    def do_GET(self):
        """Handle GET requests."""
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        response = f"Hello from port {self.server.server_port}!\n"
        self.wfile.write(response.encode("utf-8"))

def run_server(port):
    """Run an HTTP server on the specified port."""
    server = HTTPServer(("127.0.0.1", port), CustomHandler)
    print(f"Starting server on port {port}")
    server.serve_forever()

if __name__ == "__main__":
    ports = [58081, 58082, 58083]
    for port in ports:
        threading.Thread(target=run_server, args=(port,), daemon=True).start()
    print(f"Servers running on ports {ports}")
    # keep the main thread alive
    threading.Event().wait()
