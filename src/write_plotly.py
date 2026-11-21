import plotly.express as px
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import duckdb
try:
    from .config import DB_PATH, HTML_DIR, TEMPLATES_DIR
except ImportError:
    from config import DB_PATH, HTML_DIR, TEMPLATES_DIR

page_name = 'index'

with duckdb.connect(DB_PATH) as conn:
        r = conn.sql("""
        CREATE OR REPLACE TEMP TABLE precip_total_estacion AS         
        select ano, mes, dia, make_date(ano, cast(mes as int), dia) fecha , estacion,estacion_desc, sum(valor) total
        from v_CALAIR 
        where magnitud = 89 --precipitacion 
        and validez = 'V'
        --and estacion_desc in ['Casa de Campo'] --, 'Juan Carlos I', 'El Pardo','Peñagrande', 'Plaza Elíptica']
        and date_diff ('day',TS, current_date()) < (30)
        group by all
        order by all
        """)

        df = conn.sql("""
        select  fecha 
        ,avg(total) precip_media, max(total) precip_max, min(total) precip_min, median(total) precipt_mediana
        , stddev(total) desviacion, count(total) n
        from precip_total_estacion
        group by all
        order by all
        """).df()

        df2 = conn.sql("""
        select *
        from precip_total_estacion
        """).df()


date = datetime.now().strftime('%Y-%m-%d %H:%M:%S ')
fig = px.bar(df, x="fecha", y="precip_media", title = 'Precipitación media',  template='plotly_dark')
fig2 = px.box(df2, x= 'fecha', y = 'total', title = 'Distribución precipitaciones', hover_name='ESTACION_DESC', template='plotly_dark')
plotly_jinja_data = {
        "fig":fig.to_html(full_html=False, include_plotlyjs=False , default_width='600px'), 
        "fig2":fig2.to_html(full_html=False, include_plotlyjs=False),
        "date" : date,
        "title":"Precipitaciones"
        }

environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
template = environment.get_template("plotly.html")
HTML_DIR.mkdir(parents=True, exist_ok=True)
output_html_path=HTML_DIR / f"{page_name}.html"

with open(output_html_path, "w", encoding="utf-8") as output_file:
        output_file.write(template.render(plotly_jinja_data))

  