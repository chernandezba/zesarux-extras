#!/usr/bin/env python3
import sys

data = open(sys.argv[1], "rb").read()
start = None

def es_cirilico(b):
    return (0x80 <= b <= 0xAF or
            0xE0 <= b <= 0xF1)

def mostrar(inicio, fin):
    if inicio is not None and fin - inicio >= 10:
        cadena = data[inicio:fin]
        if any(es_cirilico(b) for b in cadena):
            print(f"{inicio:06X}: {cadena.decode('cp866')}")

for i, b in enumerate(data):
    valido = 0x20 <= b <= 0x7E or es_cirilico(b)

    if valido:
        if start is None:
            start = i
    else:
        mostrar(start, i)
        start = None

mostrar(start, len(data))
