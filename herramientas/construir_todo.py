"""Reconstruye todos los prototipos en orden: páginas y fichas, galería de colecciones, inicio y fotos.
    python herramientas/construir_todo.py prototipos
Es lo mismo que correr los tres comandos de LEEME.md uno tras otro."""
import os
import subprocess
import sys

aqui = os.path.dirname(os.path.abspath(__file__))
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(aqui, '..', 'prototipos')
for paso in ('construir_paginas.py', 'galeria_colecciones.py', 'inicio_secciones.py'):
    r = subprocess.run([sys.executable, os.path.join(aqui, paso), dest])
    if r.returncode:
        sys.exit('Falló %s' % paso)
print('listo: todo reconstruido en', dest)
