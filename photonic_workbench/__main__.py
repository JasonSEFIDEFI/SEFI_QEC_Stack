"""Run the local interactive photonic simulator."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlsplit

from quantum.photonic_rails import OpticalSetup, report


class WorkbenchHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if urlsplit(self.path).path != "/api/simulate":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 < length <= 4096:
                raise ValueError("invalid request length")
            parameters = json.loads(self.rfile.read(length))
            data = report(OpticalSetup(**parameters))
            status = 200
        except (ValueError, TypeError) as error:
            data = {"error": str(error)}
            status = 400
        payload = json.dumps(data, allow_nan=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    handler = partial(WorkbenchHandler, directory=Path(__file__).parent / "static")
    with ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"SEFI photonics workbench: http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
