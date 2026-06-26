# Plantilla base para scripts de R
# Usa {here} para rutas OS-agnostic
library(here)

# Rutas del proyecto (here() detecta la raíz automáticamente)
path_raw       <- here("data", "raw")
path_processed <- here("data", "processed")
path_figures   <- here("reports", "figures")

cat("Raíz del proyecto:", here(), "\n")
cat("Datos crudos:     ", path_raw, "\n")
cat("Datos procesados: ", path_processed, "\n")
