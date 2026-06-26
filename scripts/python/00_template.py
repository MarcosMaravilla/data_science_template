"""
Plantilla base para scripts de Python.
Usa pathlib para rutas OS-agnostic.
"""
from pathlib import Path

# Raíz del proyecto (sube dos niveles desde scripts/python/)
ROOT = Path(__file__).resolve().parents[2]

DATA_RAW       = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
REPORTS        = ROOT / "reports" / "figures"

def main():
    print(f"Raíz del proyecto: {ROOT}")
    print(f"Datos crudos:      {DATA_RAW}")
    print(f"Datos procesados:  {DATA_PROCESSED}")

if __name__ == "__main__":
    main()
