"""
Caching Proxy

Listens on port 8080, keeps an in-memory cache of responses keyed by request
path, and forwards cache misses to the backend server (port 5000).

Usage:
    python proxy.py                                   # forwards to http://localhost:5000
    BACKEND_URL=http://server:5000 python proxy.py    # inside docker-compose
Every response carries an "X-Cache: HIT" or "X-Cache: MISS" header 
"""

import os
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


PROXY_HOST = "0.0.0.0"  # listen on all interfaces 
PROXY_PORT = int(os.environ.get("PROXY_PORT", 8080))
BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:5000").rstrip("/")


# key:   request path ("/data")
# value: (status_code, content_type, body_bytes)
cache = {}


def fetch_from_backend(path):
    """Cache miss: forward the request to the server."""
    url = BACKEND_URL + path
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            content_type = resp.headers.get("Content-Type", "application/octet-stream")
            return resp.status, content_type, resp.read()
    except urllib.error.HTTPError as e:
        # Backend answered with an error code; pass it through
        return e.code, e.headers.get("Content-Type", "text/plain"), e.read()


class CachingProxyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        """Check the cache, then serve a hit or handle a miss."""
        start = time.perf_counter()
        key = self.path

        if key in cache:
            # Cache hit, answer immediately without touching the backend
            status, content_type, body = cache[key]
            cache_state = "HIT"
        else:
            # Cache miss, go to the backend, store, then answer
            try:
                status, content_type, body = fetch_from_backend(key)
            except (urllib.error.URLError, TimeoutError) as e:
                self.send_error(502, f"Bad Gateway: {e}")
                return
            if status == 200:  # only cache successful responses
                cache[key] = (status, content_type, body)
            cache_state = "MISS"

        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Cache", cache_state)
        self.end_headers()
        self.wfile.write(body)

        elapsed = time.perf_counter() - start
        print(f"[proxy] {cache_state:<4} {key}  {elapsed:.3f}s", flush=True)

    def log_message(self, format, *args):
        pass  # silence default logging; custom line above. 


def main():
    server = ThreadingHTTPServer((PROXY_HOST, PROXY_PORT), CachingProxyHandler)
    print(f"[proxy] listening on {PROXY_HOST}:{PROXY_PORT}, forwarding to {BACKEND_URL}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
