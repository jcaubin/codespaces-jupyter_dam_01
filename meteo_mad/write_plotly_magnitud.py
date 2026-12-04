#grafica de temperaturas

import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import duckdb
from .config import DB_PATH, HTML_DIR, TEMPLATES_DIR
from .plotly_charts import build_magnitud_figure, build_portus_figure, build_precipitation_figure_media_diaria, build_precipitation_figure_boxplot



def informe_magnitud(magnitud, page_name, limites = []):
    print(f"Generando informe desde {DB_PATH} ")

    with duckdb.connect(DB_PATH) as conn:
        fig1 = build_magnitud_figure(conn, magnitud=magnitud, limits=limites, window_hours=25)
        fig2 = build_magnitud_figure(conn, magnitud=magnitud, limits=limites, window_hours=7*24+1)
    page_data = {
        "fig":fig1.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
        "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
        "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
        "title": f"{page_name}",
        }

    environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
    template = environment.get_template("plotly.html")
    output_html_path= f"{HTML_DIR}/{page_name}.html"
    with open(output_html_path, "w", encoding="utf-8") as output_file:
        output_file.write(template.render(page_data))
    print(f"Archivo generado: {output_html_path}")


def informe_portus_magnitud(magnitud, page_name, limites = []):
    print(f"Generando informe desde {DB_PATH} ")

    with duckdb.connect(DB_PATH) as conn:
        fig1 = build_portus_figure(conn, magnitud=magnitud, window_hours=25)
        fig2 = build_portus_figure(conn, magnitud=magnitud, window_hours=24*7+1)
            
    page_data = {
        "fig":fig1.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
        "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
        "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
        "title": f"{page_name}",
        }

    environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
    template = environment.get_template("plotly.html")
    output_html_path= f"{HTML_DIR}/{page_name}.html"
    with open(output_html_path, "w", encoding="utf-8") as output_file:
        output_file.write(template.render(page_data))
    print(f"Archivo generado: {output_html_path}")        

def informe_precipitaciones(magnitud=89, page_name='precipitaciones', limites = []):
    with duckdb.connect(DB_PATH) as conn:
        f1 = build_precipitation_figure_media_diaria(conn)
        f2 = build_precipitation_figure_boxplot(conn)        

    page_data = {
        "fig":f1.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
        "fig2":f2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
        "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
        "title":"Precipitaciones"
        }

    environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
    template = environment.get_template("plotly.html")
    output_html_path= f"{HTML_DIR}/{page_name}.html"
    with open(output_html_path, "w", encoding="utf-8") as output_file:
        output_file.write(template.render(page_data))
    print(f"Archivo generado: {output_html_path}")



if __name__=='__main__' :
    informe_precipitaciones(magnitud=89, page_name='precipitaciones', limites = [])
    informe_magnitud(magnitud=12, page_name='nox', limites=[200])
    informe_magnitud(magnitud=10, page_name='pm10', limites=[50])
    informe_magnitud(magnitud=9, page_name='pm25', limites=[25])
    informe_magnitud(magnitud=14, page_name='ozono', limites=[120, 180, 240]) #ozono
    informe_magnitud(magnitud=88, page_name='radiacion') #radiacion
    informe_magnitud(magnitud=83, page_name='temperaturas') #temperatura
    informe_magnitud(magnitud=86, page_name='humedad') #humedad relativa
    informe_portus_magnitud(magnitud=38, page_name='portus_temperaturas') #temperatura agua
    

        

