import shutil
import subprocess
import sys


def run_step(description, command):
    print(f"\n=== {description} ===")
    result = subprocess.run(command)
    if result.returncode != 0:
        print(f"ERROR en: {description}")
        sys.exit(result.returncode)


if __name__ == "__main__":
    py = sys.executable
    run_step("1. Instalando dependencias",
             [py, "-m", "pip", "install", "pytest", "flake8"])
    run_step("2. Ejecutando pruebas unitarias",
             [py, "-m", "pytest", "-v"])
    run_step("3. Ejecutando análisis estático",
             [py, "-m", "flake8", "src", "tests", "build.py"])
    run_step("4. Generando documentación",
             [py, "-m", "pydoc", "-w", "src.calculadora"])
    shutil.move("src.calculadora.html", "docs/calculadora.html")
    print("\n[OK] Ciclo de construcción completado exitosamente.")
