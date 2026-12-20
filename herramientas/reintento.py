"""Windows a veces bloquea unos segundos un archivo recién escrito (antivirus o indexador) y la escritura siguiente falla con
OSError 22. Al importarse, io.open reintenta las escrituras con esperas crecientes (unos 10 s en total) antes de rendirse.
Lo importan construir_paginas.py, galeria_colecciones.py e inicio_secciones.py (alta_fidelidad.py corre dentro de ellos).
El 20/12/2026 los 1,5 s que había antes no alcanzaron dos veces seguidas."""
import io
import time

_abrir = io.open


def _abrir_con_reintento(archivo, modo='r', *a, **k):
    if 'w' not in modo:
        return _abrir(archivo, modo, *a, **k)
    espera = .25
    for intento in range(10):
        try:
            return _abrir(archivo, modo, *a, **k)
        except OSError:
            if intento == 9:
                raise
            time.sleep(espera)
            espera = min(2, espera * 1.5)


io.open = _abrir_con_reintento
