#grafica de temperaturas

import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
from jinja2 import Environment, FileSystemLoader
from datetime import datetime
import duckdb
from config import DB_PATH, HTML_DIR, TEMPLATES_DIR


def informe_magnitud(magnitud, page_name, limites = []):
        print(f"Generando informe desde {DB_PATH} ")

        with duckdb.connect(DB_PATH) as conn:
                magnitud_nombre, unidad = conn.execute(
                        """
                        SELECT PARAMETRO, UNIDAD
                        FROM magnitudes
                        WHERE CODIGO = ?
                        """,
                        [magnitud],
                        ).fetchone()
                conn.complete()

                df = conn.sql(f"""
                        select TS, dia,  h, estacion_desc,valor 
                        from v_CALAIR 
                        where magnitud = {magnitud}
                        and validez = 'V'
                        and date_diff ('hour',TS, current_localtimestamp()) < (25)
                        order by  TS, estacion_desc
                """).df()      
                fig = px.box(df, x= 'TS', y ='VALOR', title = f'Distribución diaria - {magnitud_nombre}', hover_name='ESTACION_DESC',  
                        color_discrete_sequence=["#8484A7"], template='plotly_dark', labels={'VALOR': unidad, 'TS': 'Fecha'})
                
                df = conn.sql(f"""
                        select TS, dia,  h, estacion_desc,valor 
                        from v_CALAIR 
                        where magnitud = {magnitud}
                        and validez = 'V'
                        and date_diff ('hour',TS, current_localtimestamp()) < (7*24)+1
                        order by  TS, estacion_desc
                """).df()   
                fig2 = px.box(df, x= 'TS', y = 'VALOR', title = f'Distribución semanal - {magnitud_nombre}', hover_name='ESTACION_DESC',  
                        color_discrete_sequence=["#8484A7"], template='plotly_dark', labels={'VALOR': unidad, 'TS': 'Fecha'})
                for limite in limites:
                        fig.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)
                        fig2.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)   
                
        page_data = {
                "fig":fig.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
                "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
                "title": f"{magnitud_nombre}",
                "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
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
                magnitud_nombre, unidad = conn.execute(
                        """
                        select p.nombreParametro , p.unidad 
                        from PORTUS p
                        where p.id = ?
                        """,
                        [magnitud],
                        ).fetchone()
                conn.complete()

                df = conn.sql(f"""
                        SELECT fecha, e.nombre , nombreParametro,valor, factor, unidad, (cast(valor as double)/factor) valor_calc
                        FROM PORTUS p
                        left join PORTUS_ESTACIONES e on e.id = p.station 
                        where p.id = {magnitud}
                        and e.id in [1414, 1421, 2442, 2446]
                        and p.valor is not null
                        and date_diff ('hour',fecha, current_localtimestamp()) < (25)
                        order by fecha, e.nombre;
                """).df()      
                fig = px.line(df, x="fecha", y="valor_calc", color='nombre', title='Temperaturas',template='plotly_dark')

                df = conn.sql(f"""
                        SELECT fecha, e.nombre , nombreParametro,valor, factor, unidad, (cast(valor as double)/factor) valor_calc
                        FROM PORTUS p
                        left join PORTUS_ESTACIONES e on e.id = p.station 
                        where p.id = {magnitud}
                        and e.id in [1414, 1421, 2442, 2446]
                        and p.valor is not null
                        and date_diff ('hour',fecha, current_localtimestamp()) < (7*24)+1
                        order by fecha, e.nombre;
                """).df()   
                fig2 = px.line(df, x="fecha", y="valor_calc", color='nombre', title='Temperaturas',template='plotly_dark')

                for limite in limites:
                        fig.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)
                        fig2.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)   
                
        page_data = {
                "fig":fig.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
                "date" : datetime.now().strftime('%Y-%m-%d %H:%M:%S '),
                "title": f"{magnitud_nombre}",
                "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
                }

        environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
        template = environment.get_template("plotly.html")
        output_html_path= f"{HTML_DIR}/{page_name}.html"
        with open(output_html_path, "w", encoding="utf-8") as output_file:
                output_file.write(template.render(page_data))
        print(f"Archivo generado: {output_html_path}")        

def informe_precipitaciones(magnitud=89, page_name='precipitaciones', limites = []):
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
        page_data = {
                "fig":fig.to_html(full_html=False, include_plotlyjs=False , default_width='100%'), 
                "fig2":fig2.to_html(full_html=False, include_plotlyjs=False, default_width='100%'),
                "date" : date,
                "title":"Precipitaciones"
                }

        environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))
        template = environment.get_template("plotly.html")
        output_html_path= f"{HTML_DIR}/{page_name}.html"
        with open(output_html_path, "w", encoding="utf-8") as output_file:
                output_file.write(template.render(page_data))
        print(f"Archivo generado: {output_html_path}")



if __name__=='__main__' :
        informe_magnitud(magnitud=12, page_name='nox', limites=[200])
        informe_magnitud(magnitud=10, page_name='pm10', limites=[50])
        informe_magnitud(magnitud=9, page_name='pm25', limites=[25])
        informe_magnitud(magnitud=14, page_name='ozono', limites=[120, 180, 240]) #ozono
        informe_magnitud(magnitud=88, page_name='radiacion') #radiacion
        informe_magnitud(magnitud=83, page_name='temperaturas') #temperatura
        informe_magnitud(magnitud=86, page_name='humedad') #humedad relativa
        informe_portus_magnitud(magnitud=38, page_name='portus_temperaturas') #temperatura agua
        informe_precipitaciones(magnitud=89, page_name='precipitaciones', limites = [])

        

