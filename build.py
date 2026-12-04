import subprocess
import sys

def run_step(description, command):
    print(f"\n=== {description} ===")
    result = subprocess.run(command)
    if result.returncode != 0:
        print(f"ERROR en: {description}")
        sys.exit(result.returncode)

if __name__ == "__main__":
    run_step("1. Instalando dependencias", [sys.executable, "-m", "pip", "install", "pytest"])
    run_step("2. Ejecutando pruebas unitarias", [sys.executable, "-m", "pytest", "-v"])
    print("\n[OK] Build completado exitosamente.")
