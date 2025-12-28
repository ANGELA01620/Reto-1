import shutil
from pathlib import Path

def ingest_data():
    base_dir = Path(__file__).parent
    landing_dir = base_dir / "landing"
    bronze_dir = base_dir / "bronze"
    bad_data_dir = base_dir / "bad_data"

    # Verificar que existen los directorios
    if not landing_dir.exists():
        print(f"Error: No se encuentra el directorio {landing_dir}")
        return

    # Asegurar que los directorios destino existen
    bronze_dir.mkdir(exist_ok=True)
    bad_data_dir.mkdir(exist_ok=True)

    print("Iniciando el procesamiento de archivos...")

    # Iterar sobre los archivos en landing
    for file_path in landing_dir.iterdir():
        if file_path.is_file():
            try:
                # Verificar tamaño del archivo
                if file_path.stat().st_size > 0:
                    # Archivo válido a Bronze
                    target = bronze_dir / file_path.name
                    shutil.move(str(file_path), str(target))
                    print(f"Procesado: {file_path.name} -> Bronze")
                else:
                    # Archivo vacío a Bad Data
                    target = bad_data_dir / file_path.name
                    shutil.move(str(file_path), str(target))
                    print(f"Rechazado: {file_path.name} -> Bad Data")
            except Exception as e:
                print(f"Error al procesar {file_path.name}: {e}")

    print("Procesamiento completado. La carpeta landing debe estar vacía.")

if __name__ == "__main__":
    ingest_data()
