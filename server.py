
#!/usr/bin/env python3

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import subprocess

HOST = "0.0.0.0"
PORT = 4499


class WisecowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            result = subprocess.run(
                ["fortune"],
                capture_output=True,
                text=True,
                timeout=5,
                check=True
            )

            cow = subprocess.run(
                ["cowsay"],
                input=result.stdout,
                capture_output=True,
                text=True,
                timeout=5,
                check=True
            )

            body = (
                "<html><body><pre>"
                + cow.stdout
                + "</pre></body></html>"
            ).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(body)

        except Exception:
            self.send_error(500, "Unable to generate Wisecow response")

    def log_message(self, format, *args):
        print(format % args)


if __name__ == "__main__":
    print(f"Wisecow server started on port {PORT}", flush=True)
    server = ThreadingHTTPServer((HOST, PORT), WisecowHandler)
    server.serve_forever()
