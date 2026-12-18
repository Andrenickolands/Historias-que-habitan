"""Servidor local de los prototipos: igual que `py -3 -m http.server`, pero sin copias viejas.

El servidor estándar no le dice al navegador cada cuánto revisar, así que después de reconstruir
el navegador mostraba a veces la versión anterior de una página guardada en su caché (pasó con el
cuestionario y con la estantería del inicio el 13/12/2026). Este le pide revisar siempre: si el
archivo no cambió, responde «sin cambios» (304) y no lo vuelve a enviar.

Uso:  py -3 herramientas/servidor.py [puerto] [carpeta]     (por defecto: 4173 y prototipos/)
"""
import functools
import http.server
import os
import sys


class SinCopiasViejas(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()


if __name__ == '__main__':
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 4173
    carpeta = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else
                              os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'prototipos'))
    manejador = functools.partial(SinCopiasViejas, directory=carpeta)
    with http.server.ThreadingHTTPServer(('127.0.0.1', puerto), manejador) as servidor:
        print('Sirviendo %s en http://localhost:%d' % (carpeta, puerto), flush=True)
        servidor.serve_forever()
