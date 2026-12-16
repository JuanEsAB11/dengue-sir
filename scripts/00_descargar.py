"""Descarga del Portal SIVIGILA los archivos públicos de dengue (210) y dengue grave (220). Lo corre una persona, no el agente.

Son registros individuales de salud: antes de correrlo hay que leer las condiciones de uso del portal y decidir dónde se guardan.
No abre los archivos. Solo muestra nombres y tamaños.
- Baja lo que falta. Si un archivo ya está, compara su tamaño con el del portal y no lo reemplaza.
- Baja uno a la vez, con una pausa, y escribe primero en un archivo .parcial: si se corta, no queda uno incompleto con nombre bueno.

Uso: python scripts/00_descargar.py 220               baja los de dengue grave, de 2007 a 2025, en datos/crudos/sivigila/
     python scripts/00_descargar.py 210 220 --ver     solo compara tamaños, sin bajar nada
     python scripts/00_descargar.py 220 --carpeta D:/otra/carpeta
Termina con código 1 si algún archivo falta, falló o tiene otro tamaño.
"""
import argparse
import sys
import time
import urllib.request
from pathlib import Path

PORTAL = "https://portalsivigila.ins.gov.co/Microdatos"
CARPETA = Path(__file__).resolve().parents[1] / "datos" / "crudos" / "sivigila"
ANIOS = range(2007, 2026)
PAUSA = 1.0      # segundos entre archivos


def pedir(url, metodo):
    return urllib.request.urlopen(urllib.request.Request(url, method=metodo, headers={"User-Agent": "Mozilla/5.0"}), timeout=60)


def tamano(url):
    with pedir(url, "HEAD") as r:
        return int(r.headers["Content-Length"])


def bajar(url, destino, esperado):
    parcial = destino.with_name(destino.name + ".parcial")
    with pedir(url, "GET") as r, open(parcial, "wb") as f:
        inicio = r.read(4)
        if inicio != b"PK\x03\x04":      # así empieza todo .xlsx; una página de error no
            raise ValueError("el portal no devolvió un archivo de Excel")
        f.write(inicio)
        while bloque := r.read(1 << 20):
            f.write(bloque)
    if parcial.stat().st_size != esperado:
        raise ValueError(f"llegaron {parcial.stat().st_size} bytes de {esperado}")
    parcial.rename(destino)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("eventos", nargs="+", choices=["210", "220"])
    p.add_argument("--ver", action="store_true")
    p.add_argument("--carpeta", type=Path, default=CARPETA)
    a = p.parse_args()
    if not a.ver:
        a.carpeta.mkdir(parents=True, exist_ok=True)
    bien = total = 0
    for evento in a.eventos:
        for anio in ANIOS:
            nombre, total = f"Datos_{anio}_{evento}.xlsx", total + 1
            url, destino = f"{PORTAL}/{nombre}", a.carpeta / nombre
            try:
                esperado = tamano(url)
                if destino.exists():
                    igual = destino.stat().st_size == esperado
                    estado = "ya estaba, completo" if igual else f"OTRO TAMAÑO: {destino.stat().st_size} bytes aquí, {esperado} en el portal"
                elif a.ver:
                    igual, estado = False, "FALTA"
                else:
                    bajar(url, destino, esperado)
                    igual, estado = True, "descargado"
                    time.sleep(PAUSA)
            except (OSError, ValueError, TypeError) as e:
                igual, estado = False, f"FALLÓ: {e}"
            bien += igual
            print(f"{nombre}: {estado}", flush=True)
    print(f"\n{bien} de {total} archivos completos en {a.carpeta}")
    sys.exit(0 if bien == total else 1)


if __name__ == "__main__":
    main()
