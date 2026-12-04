"""Consultas y constructores de figuras Plotly para los informes del proyecto."""

from __future__ import annotations

import duckdb
import plotly.express as px

def build_magnitud_figure(
    conn: duckdb.DuckDBPyConnection,
    magnitud: int,
    window_hours: int,
    limits: tuple[float, ...] = (),
) -> px.Figure:
    """Construye el gráfico de distribución de una magnitud meteorológica.

    La implementación consultará DuckDB, preparará los datos y creará una
    figura Plotly para el intervalo de horas indicado. Consulta y construcción
    del gráfico se mantienen juntas; el renderizado HTML corresponde a otra
    capa.

    Args:
        conn: Conexión DuckDB abierta por el llamador.
        magnitud: Código de la magnitud en la tabla de datos.
        window_hours: Número de horas incluidas en el gráfico.
        limits: Valores opcionales que se mostrarán como líneas de referencia.

    Returns:
        px.Figure: La figura Plotly construida.
    """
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
            and date_diff ('hour',TS, current_localtimestamp()) < ({window_hours})
            order by  TS, estacion_desc
    """).df()      
    fig = px.box(df, x= 'TS', y ='VALOR', title = f'Distribución diaria - {magnitud_nombre}', hover_name='ESTACION_DESC',  
            color_discrete_sequence=["#8484A7"], template='plotly_dark', labels={'VALOR': unidad, 'TS': 'Fecha'})
    for limite in limits:
            fig.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)
                    
    return fig


def build_portus_figure(
    conn: duckdb.DuckDBPyConnection,
    magnitud: int,
    window_hours: int,
    limits: tuple[float, ...] = (),
) ->  px.Figure:
    """Construye el gráfico de una magnitud procedente de PORTUS.

    La implementación aplicará el tratamiento específico de PORTUS, incluida
    la conversión del valor mediante su factor, y devolverá una figura Plotly.
    La consulta y la construcción del gráfico se mantienen en este método.

    Args:
        conn: Conexión DuckDB abierta por el llamador.
        magnitud: Identificador del parámetro PORTUS.
        window_hours: Número de horas incluidas en el gráfico.
        limits: Valores opcionales que se mostrarán como líneas de referencia.

    Returns:
        None. Función pendiente de implementación.
    """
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
            and date_diff ('hour',fecha, current_localtimestamp()) < ({window_hours})
            order by fecha, e.nombre;
    """).df()      
    fig = px.line(df, x="fecha", y="valor_calc", color='nombre', title='Temperaturas',template='plotly_dark')   
    for limite in limits:
        fig.add_hline(y=limite, line_dash='dash', line_color='red', annotation_text='', annotation_position='top right', line_width=1)
    return fig
    


def build_precipitation_figure_media_diaria(
    conn: duckdb.DuckDBPyConnection,
    magnitud: int = 89,
    window_days: int = 30,
) -> None:
    """Construye el gráfico de distribución de precipitaciones por estación.

    La implementación agregará las mediciones horarias por día y estación,
    aplicará el intervalo en días y devolverá una figura Plotly.

    Args:
        conn: Conexión DuckDB abierta por el llamador.
        magnitud: Código de la magnitud de precipitación.
        window_days: Número de días incluidos en la agregación.

    Returns:
        None. Función pendiente de implementación.
    """

    r = conn.sql(f"""
    CREATE OR REPLACE TEMP TABLE precip_total_estacion AS         
    select ano, mes, dia, make_date(ano, cast(mes as int), dia) fecha , estacion,estacion_desc, sum(valor) total
    from v_CALAIR 
    where magnitud = 89 --precipitacion 
    and validez = 'V'
    and date_diff ('day',TS, current_date()) < ({window_days})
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
    fig = px.bar(df, x="fecha", y="precip_media", title = 'Precipitación media',  template='plotly_dark')
    return fig


def build_precipitation_figure_boxplot(
    conn: duckdb.DuckDBPyConnection,
    magnitud: int = 89,
    window_days: int = 30,
) -> px.Figure:
    """Construye el gráfico de distribución de precipitaciones por estación.

    La implementación agregará las mediciones horarias por día y estación,
    aplicará el intervalo en días y devolverá una figura Plotly.

    Args:
        conn: Conexión DuckDB abierta por el llamador.
        magnitud: Código de la magnitud de precipitación.
        window_days: Número de días incluidos en la agregación.

    Returns:

    """

    r = conn.sql(f"""
    CREATE OR REPLACE TEMP TABLE precip_total_estacion AS         
    select ano, mes, dia, make_date(ano, cast(mes as int), dia) fecha , estacion,estacion_desc, sum(valor) total
    from v_CALAIR 
    where magnitud = 89 --precipitacion 
    and validez = 'V'
    and date_diff ('day',TS, current_date()) < ({window_days})
    group by all
    order by all
    """)

    df2 = conn.sql("""
    select *
    from precip_total_estacion
    """).df()
    fig2 = px.box(df2, x= 'fecha', y = 'total', title = 'Distribución precipitaciones', hover_name='ESTACION_DESC', template='plotly_dark')
    return fig2