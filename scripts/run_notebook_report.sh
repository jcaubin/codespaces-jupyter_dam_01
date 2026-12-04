#LANZADERA  PARA EJECUTAR NOTEBOOKS Y GENERAR INFORMES EN HTML Y MARKDOWN

current_time=$(date "+%Y.%m.%d-%H.%M.%S")
echo "Current Time : $current_time"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
VENV_PYTHON="${PROJECT_ROOT}/.venv/bin/python"
cd "${PROJECT_ROOT}"

########################################
# DESCARGA Y GUARDA LOS DATOS METEO Y CALAIR EN DDB USANDO UN SCRIPT DE PYTHON
echo "descarga y guarda los datos meteo y calair en ddb"
echo "ejecutando módulo: ${VENV_PYTHON} -m meteo_mad.pato_calair_data"
"${VENV_PYTHON}" -m meteo_mad.pato_calair_data

#######################################
#INFORMES HTML
echo "INFORMES DE MAGNITUDES"
"${VENV_PYTHON}" -m meteo_mad.write_plotly_magnitud

#precipitaciones2
echo "precipitaciones"
"${VENV_PYTHON}" -m meteo_mad.write_plotly


########################################
# DESCARGA Y GUARDA LOS DATOS PORTUS
echo "descarga y guarda los datos portus en ddb"
echo "ejecutando módulo: ${VENV_PYTHON} -m meteo_mad.portus_data"
"${VENV_PYTHON}" -m meteo_mad.portus_data


