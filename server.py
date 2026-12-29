from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import quote

VIDEO = "https://vt.tiktok.com/ZSt6RRRjA/"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            page = """
            <!DOCTYPE html>
            <html lang="es">
            <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>tiktok-view</title>
            </head>
            <body style="background:#10131c;color:white;font-family:Arial;text-align:center;padding:50px">
            <h1>tiktok-view</h1>
            <p>Estás a punto de abrir un video de TikTok.</p>
            <p>Al continuar, se registrará una visita anónima con información técnica básica del navegador.</p>
            <a href="/go" style="color:white">Continuar a TikTok</a>
            </body>
            </html>
            """
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(page.encode())
        elif self.path == "/go":
            self.send_response(302)
            self.send_header("Location", VIDEO)
            self.end_headers()
        else:
            self.send_error(404)

HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
