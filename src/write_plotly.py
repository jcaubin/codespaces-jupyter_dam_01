import plotly.express as px
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import duckdb
from config import DB_PATH, HTML_DIR, TEMPLATES_DIR
from config import DB_PATH, HTML_DIR, TEMPLATES_DIR
from plotly_charts import build_magnitud_figure, build_portus_figure, build_precipitation_figure_media_diaria, build_precipitation_figure_boxplot


def render_home_page(page_name = 'index'):
    with duckdb.connect(DB_PATH) as conn:
        fig1 = build_magnitud_figure(conn, magnitud=83,  window_hours=25)
        fig2 = build_magnitud_figure(conn, magnitud=86,  window_hours=25)
        fig3 = build_magnitud_figure(conn, magnitud=88,  window_hours=25)
        fig4 = build_magnitud_figure(conn, magnitud=9,  window_hours=25)
        fig5 = build_magnitud_figure(conn, magnitud=10,  window_hours=25)
        fig6 = build_magnitud_figure(conn, magnitud=12,  window_hours=25)
        fig7 = build_magnitud_figure(conn, magnitud=14,  window_hours=25)
        fig8 = build_magnitud_figure(conn, magnitud=83,  window_hours=25)
        fig9 = build_magnitud_figure(conn, magnitud=83,  window_hours=25)

    page_data = {
        "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
        "title":"Meteo",
        "fig1":fig1.to_html(full_html=False, include_plotlyjs=False), 
        "fig2":fig2.to_html(full_html=False, include_plotlyjs=False),
        "fig3":fig3.to_html(full_html=False, include_plotlyjs=False),
        "fig4":fig4.to_html(full_html=False, include_plotlyjs=False),
        "fig5":fig5.to_html(full_html=False, include_plotlyjs=False),
        "fig6":fig6.to_html(full_html=False, include_plotlyjs=False),
        "fig7":fig7.to_html(full_html=False, include_plotlyjs=False),
        "fig8":fig8.to_html(full_html=False, include_plotlyjs=False),
        "fig9":fig9.to_html(full_html=False, include_plotlyjs=False),
        }        
    environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
    template = environment.get_template("home_template.html")
    output_html_path= f"{HTML_DIR}/{page_name}.html"

    with open(output_html_path, "w", encoding="utf-8") as output_file:
        output_file.write(template.render(page_data))

if __name__=='__main__' :
    render_home_page()