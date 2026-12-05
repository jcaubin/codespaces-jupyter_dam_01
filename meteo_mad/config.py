from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PACKAGE_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
MAESTRAS_DIR = PROJECT_ROOT / "maestras"
SQL_DIR = PROJECT_ROOT / "sql"
TEMPLATES_DIR = PACKAGE_DIR / "templates"
HTML_DIR = PROJECT_ROOT / "html"
REPORTS_DIR = PROJECT_ROOT / "reports"

DB_PATH = DATA_DIR / "duck_test.db"
SCHEMA_PATH = SQL_DIR / "001_schema.sql"

URLS = {
    #"meteo": "https://datos.madrid.es/egob/catalogo/300392-11041819-meteorologia-tiempo-real.csv",
    #"calair": "https://datos.madrid.es/egob/catalogo/212531-10515086-calidad-aire-tiempo-real.csv",
    #"estaciones": "https://datos.madrid.es/egob/catalogo/300360-1-meteorologicos-estaciones.csv",
    "calair_csv": "https://datos.madrid.es/dataset/212531-0-calidad-aire-tiempo-real/resource/212531-2-calidad-aire-tiempo-real/download/212531-2-calidad-aire-tiempo-real.csv",
    "estaciones_calair": "https://datos.madrid.es/dataset/212629-0-estaciones-control-aire/resource/212629-0-estaciones-control-aire-csv/download/212629-0-estaciones-control-aire-csv.csv",
    "estaciones_meteo": "https://datos.madrid.es/dataset/300360-0-meteorologicos-estaciones/resource/300360-1-meteorologicos-estaciones-csv/download/300360-1-meteorologicos-estaciones-csv.csv",
    "meteo_csv": "https://datos.madrid.es/dataset/300392-0-meteorologia-tiempo-real/resource/300392-2-meteorologia-tiempo-real/download/300392-2-meteorologia-tiempo-real.csv",
    "portus": "https://portus.puertos.es/portussvr/api/lastData/station",
    "portus_estaciones": "https://portus.puertos.es/portussvr/api/estaciones/rt/",
}

MAGNITUDES_CSV = MAESTRAS_DIR / "parametros_meteo.csv"