import json
import os

def cargar_historial(email):
    print("EMAIL RECIBIDO:", email)
    nombre_archivo = email.replace("@", "_").replace(".", "_") + ".json"

    ruta_archivo = os.path.join("historiales", nombre_archivo)

    os.makedirs("historiales", exist_ok=True)

    if os.path.exists(ruta_archivo):
        with open( ruta_archivo, "r") as archivo:
            historial = json.load(archivo)
            return historial

    return []

def guardar_historial(email, historial):
    nombre_archivo = email.replace("@", "_").replace(".", "_") + ".json"

    ruta_archivo = os.path.join("historiales", nombre_archivo)

    os.makedirs("historiales", exist_ok=True)

    with open(ruta_archivo, "w") as archivo:
        json.dump(historial, archivo)

    