"""Placar ao vivo - Brasileirão (Inter, Botafogo).

Serve a página na rede de casa. Abra no celular: http://<IP-do-PC>:8090
A própria página busca os placares na API pública da ESPN, então ela
também funciona publicada no GitHub Pages, sem este servidor.
"""
import socket
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

PORTA = 8090


def ip_local():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()


class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print("Placar ao vivo rodando!")
    print(f"  No PC:      http://localhost:{PORTA}")
    print(f"  No celular: http://{ip_local()}:{PORTA}  (mesma rede Wi-Fi)")
    print("Para parar: feche esta janela ou Ctrl+C")
    handler = partial(Handler, directory=str(Path(__file__).parent))
    ThreadingHTTPServer(("0.0.0.0", PORTA), handler).serve_forever()
