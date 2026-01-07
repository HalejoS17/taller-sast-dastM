import subprocess
import pickle
import os

# ❌ Vulnerabilidad: ejecución de comandos
def ejecutar_comando(cmd):
    subprocess.call(cmd, shell=True)

# ❌ Vulnerabilidad: deserialización insegura
def cargar_archivo():
    with open("data.pkl", "rb") as f:
        data = pickle.load(f)
    return data

# ❌ Credenciales hardcodeadas
DB_PASSWORD = "admin123"

if __name__ == "__main__":
    ejecutar_comando("ls")
