"""A tiny AI service: it "loads a model", then answers questions about pets. Plain Python, nothing to install.

  /          an answer, with the name of the Pod that gave it
  /healthz   is the app alive?
  /readyz    has the model finished loading?
"""
import json
import os
import signal
import socket
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

MODELS = {"pet-small": "Pepper may be adopted soon.", "pet-large": "Pepper may be adopted soon. Luna may wait longer."}
MODEL = os.environ.get("MODEL", "pet-small")
LOAD_SECONDS = float(os.environ.get("LOAD_SECONDS", "3"))
ready = threading.Event()


def load_model():
    print(f"loading {MODEL} ...", flush=True)
    if MODEL not in MODELS:
        print(f"error: there is no model named {MODEL}. Pick one of: {', '.join(MODELS)}", flush=True)
        return
    time.sleep(LOAD_SECONDS)
    ready.set()
    print("ready", flush=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/healthz":
            self.send(200, {"alive": True})
        elif self.path == "/readyz":
            self.send(200 if ready.is_set() else 503, {"ready": ready.is_set()})
        elif self.path == "/":
            if ready.is_set():
                self.send(200, {"answer": MODELS[MODEL], "model": MODEL, "pod": socket.gethostname()})
            else:
                self.send(503, {"error": "the model is still loading"})
        else:
            self.send(404, {"error": "no such page"})

    def send(self, code, body):
        data = (json.dumps(body) + "\n").encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, lambda *_: os._exit(0))  # leave right away when Kubernetes says stop
    threading.Thread(target=load_model, daemon=True).start()
    ThreadingHTTPServer(("", int(os.environ.get("PORT", "5000"))), Handler).serve_forever()
