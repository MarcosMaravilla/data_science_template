# data-science-template

> Plantilla de Data Science bilingüe (R + Python) — reproducible y OS-agnostic.

## Requisitos previos

- Python >= 3.10
- R >= 4.3
- Radian (`pip install radian`)
- Quarto CLI

## Inicio rapido

### 1. Clonar y activar entorno Python

```bash
git clone <url>
cd <repo>
python -m venv .venv

# Linux/Mac:
source .venv/bin/activate

# Windows (PowerShell):
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 2. Instalar paquetes de R

Abrir R o Rscript y ejecutar:

```r
install.packages(c(
  "IRkernel", "here", "tidyverse", "janitor",
  "skimr", "httpgd", "languageserver", "rmarkdown", "quarto"
), repos = "https://cloud.r-project.org")

IRkernel::installspec(
  user = TRUE,
  name = "r-ds-template",
  displayname = "R (ds-template)"
)
```

### 3. Registrar kernels de Jupyter

```bash
python -m ipykernel install --user --name=ds-template --display-name "Python (ds-template)"
python -m jupyter kernelspec list
```

## Estructura del proyecto

```
data_science_template/
|-- data/
|   |-- raw/
|   |-- processed/
|   `-- external/
|-- notebooks/
|-- scripts/
|   |-- R/
|   `-- python/
|-- reports/
|   `-- figures/
|-- src/
|-- .venv/
|-- .vscode/
|-- .gitignore
|-- README.md
`-- requirements.txt
```

## Descripcion de carpetas

### data/

Contiene todos los datos del proyecto. Nunca mezclar datos de distintas etapas.

#### data/raw/
Datos originales tal como fueron recibidos o descargados: archivos .csv, .xlsx,
.sav, .dta, bases de datos exportadas, archivos de instrumentos, etc.
REGLA: esta carpeta es de solo lectura. Ningun script debe escribir aqui.
Si el archivo original se corrompe, debe poder restaurarse sin reprocesar nada.
Los archivos de esta carpeta NO se suben a Git (.gitignore los excluye).

#### data/processed/
Salidas de los scripts de limpieza y transformacion: datos filtrados, variables
recodificadas, datasets fusionados, subconjuntos listos para analisis.
Convencion de nombres: 01_datos_limpios.csv, 02_dataset_fusionado.parquet.
Estos archivos tampoco se suben a Git — son reproducibles desde raw/ + scripts/.

#### data/external/
Datos de fuentes externas al proyecto: descargas de APIs, shapefiles,
tablas de referencia normativa, datos de literatura para comparacion.
Se documenta la fuente y fecha de descarga en un archivo externas_fuentes.md
dentro de esta misma carpeta.

### notebooks/

Cuadernos interactivos para exploracion, visualizacion y comunicacion de resultados.
Soporta .ipynb (Jupyter) y .qmd (Quarto) en R y Python.
Convencion de nombres: 01_exploracion_inicial.ipynb, 02_analisis_descriptivo.qmd.
Los notebooks NO son codigo de produccion: estan permitidos los experimentos,
las celdas comentadas y las visualizaciones intermedias.
Para analisis reproducibles finales, el codigo se migra a scripts/.

### scripts/

Codigo de produccion: scripts limpios, lineales, sin celdas muertas.
Cada script tiene una sola responsabilidad y puede ejecutarse de forma autonoma.
Convencion de nombres: prefijo numerico que indica el orden de ejecucion.

#### scripts/python/
Scripts .py para ingesta, limpieza, modelado y exportacion en Python.
Todas las rutas se construyen con pathlib. Ejemplo tipico de contenido:
  01_importar_datos.py
  02_limpiar_variables.py
  03_modelado.py
  04_exportar_resultados.py

#### scripts/R/
Scripts .R para analisis estadistico, visualizacion con ggplot2 y reportes.
Todas las rutas se construyen con here(). Ejemplo tipico de contenido:
  01_importar_datos.R
  02_analisis_descriptivo.R
  03_modelos_estadisticos.R
  04_figuras_publicacion.R

### reports/

Salidas comunicables del proyecto: documentos, presentaciones, reportes.

#### reports/figures/
Graficos exportados en alta resolucion listos para publicacion o presentacion.
Formato recomendado: .png (pantalla/web) o .pdf (vectorial para articulos).
Convencion de nombres: fig_01_distribucion_edad.png, fig_02_regresion.pdf.
Los scripts de R y Python guardan aqui sus salidas usando here() o pathlib.

### src/

Modulos y funciones reutilizables que se importan desde scripts/ o notebooks/.
En Python: modulos .py que se importan con `from src.utils import ...`.
En R: funciones .R que se cargan con `source(here('src', 'utils.R'))`.
Ejemplo tipico de contenido:
  src/utils.py         — funciones auxiliares generales
  src/visualizacion.py — funciones de graficos reutilizables
  src/estadistica.R    — funciones estadisticas propias

## Convenciones generales

- Rutas siempre con `here` (R) o `pathlib` (Python). Cero rutas absolutas.
- Los datos en data/raw/ nunca se modifican ni se suben a Git.
- Un script = una responsabilidad.
- Nombrar archivos con prefijo numerico: 01_, 02_, 03_...
- Commits en ingles, tiempo presente: "Add cleaning script", "Fix path resolution".

## Kernels disponibles

| Kernel          | Lenguaje | Nombre en Jupyter     |
|-----------------|----------|-----------------------|
| ds-template     | Python   | Python (ds-template)  |
| r-ds-template   | R        | R (ds-template)       |
