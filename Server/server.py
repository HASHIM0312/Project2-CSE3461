from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import time
import json
HOST = ""
PORT = 5000


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        #check if the requested endpoint is valid
        if self.path != "/data":
            self.send_error(404, "Endpoint not found")
            return

        print("Received GET request for /data", flush=True)

        #Simulate a slow backend server
        time.sleep(2)

        #make/ encode the JSON response
        response = {"message": "Hello from the server!"}
        data = json.dumps(response).encode("utf-8")

        #send the response
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

        print("Response sent", flush=True)


def main():
    server = ThreadingHTTPServer((HOST, PORT), RequestHandler)
    print(f"The server is ready to receive on port {PORT}", flush=True)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()