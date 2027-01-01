import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import urlopen
from urllib.error import URLError

role = os.environ["ROLE"]

class API(BaseHTTPRequestHandler):
    def do_GET(self):
        status = 200

        if role == "catalogue" and self.path == "/produit":
            data = {
                "service": role,
                "produit": "clavier",
                "prix_DH": 250
            }

        elif role == "commandes" and self.path == "/commande":
            try:
                with urlopen("http://catalogue:8080/produit", timeout=5) as r:
                    data = {
                        "service": role,
                        "article": json.load(r)
                    }
            except (URLError, OSError, ValueError):
                status = 502
                data = {"erreur": "catalogue indisponible"}

        else:
            status = 404
            data = {"erreur": "route inconnue"}

        body = json.dumps(data).encode() + b"\n"
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

ThreadingHTTPServer(("0.0.0.0", 8080), API).serve_forever()
