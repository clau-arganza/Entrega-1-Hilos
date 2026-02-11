import threading
import time
import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Archivo:
    nombre: str
    segundos_base: float  # tiempo “aprox” que tardará


total_descargas = 0
lock_total = threading.Lock()

lock_print = threading.Lock()


def descargar_archivo(archivo: Archivo) -> None:
    """
    Simula la descarga de un archivo:
    - “Tamaño” aleatorio
    - Progreso en % en varios pasos
    - Al final incrementa total_descargas con Lock
    """
    global total_descargas

    tam_mb = random.randint(20, 250)          # tamaño simulado
    pasos = random.randint(4, 8)              # cuántas actualizaciones de progreso
    tiempo_total = archivo.segundos_base + random.uniform(0.0, 1.5)
    tiempo_por_paso = tiempo_total / pasos

    with lock_print:
        print(f"Iniciando descarga de {archivo.nombre} ({tam_mb}MB)...")

    descargado = 0
    for i in range(1, pasos + 1):
        time.sleep(tiempo_por_paso)  # simula “descargar un trozo”
        porcentaje = int(i * 100 / pasos)
        descargado = int(tam_mb * i / pasos)

        with lock_print:
            print(f"Descargando {archivo.nombre} [{porcentaje}%] ({descargado}/{tam_mb}MB)")

    with lock_print:
        print(f"Descarga de {archivo.nombre} completada en {tiempo_total:.2f} segundos.")

    with lock_total:
        total_descargas += 1


def main() -> None:
    archivos = [
        Archivo("Archivo1.zip", 3),
        Archivo("Archivo2.zip", 2),
        Archivo("Archivo3.zip", 4),
        Archivo("Archivo4.zip", 1.5),
    ]

    hilos: list[threading.Thread] = []

    for a in archivos:
        t = threading.Thread(target=descargar_archivo, args=(a,), daemon=False)
        hilos.append(t)
        t.start()
        
    for t in hilos:
        t.join()

    print(f"\nSe descargaron {total_descargas} archivos en total.")


if __name__ == "__main__":
    main()
