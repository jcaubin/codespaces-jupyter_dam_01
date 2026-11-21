#grafica de temperaturas

import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
from jinja2 import Template
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import duckdb
try:
    from .config import DB_PATH, REPORTS_DIR, TEMPLATES_DIR
except ImportError:
    from config import DB_PATH, REPORTS_DIR, TEMPLATES_DIR


def main():
        with duckdb.connect(DB_PATH) as conn:
                df = conn.sql("""
                        select TS, dia,  h, estacion_desc,valor 
                        from v_CALAIR 
                        where magnitud = 83
                        and validez = 'V'
                        and date_diff ('hour',TS, current_localtimestamp()) < (25)
                        order by  TS, estacion_desc
                """).df()      
                fig = px.box(df, x= 'TS', y = 'VALOR', title = 'Distribución diaria', hover_name='ESTACION_DESC',  
                        color_discrete_sequence=["#8484A7"], template='plotly_dark')
                df = conn.sql("""
                        select TS, dia,  h, estacion_desc,valor 
                        from v_CALAIR 
                        where magnitud = 83
                        and validez = 'V'
                        and date_diff ('hour',TS, current_localtimestamp()) < (7*24)+1
                        order by  TS, estacion_desc
                """).df()   
                fig2 = px.box(df, x= 'TS', y = 'VALOR', title = 'Distribución temperaturas semanal', hover_name='ESTACION_DESC',  
                        color_discrete_sequence=["#8484A7"], template='plotly_dark')

        plotly_jinja_data = {
                "fig":fig.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
                "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
                "title": "Temperaturas",
                "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
                }

        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
        template = environment.get_template("plotly.html")
        output_html_path=REPORTS_DIR / "temperaturas.html"
        with open(output_html_path, "w", encoding="utf-8") as output_file:
                output_file.write(template.render(plotly_jinja_data))

if __name__=='__main__' :
        main()