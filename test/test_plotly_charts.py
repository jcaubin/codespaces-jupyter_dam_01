import duckdb
import plotly.graph_objects as go
import pytest

from meteo_mad.plotly_charts import (
    build_magnitud_figure,
    build_portus_figure,
    build_precipitation_figure,
)
from meteo_mad.pato_calair_data import (
    ensure_schema,
    create_tables_maestras,
)


@pytest.fixture
def connection():
    conn = duckdb.connect(":memory:")
    try:
        ensure_schema(conn)
        create_tables_maestras(conn)
        yield conn
    finally:
        conn.close()


def test_build_magnitud_figure_returns_plotly_figure(connection):
    result = build_magnitud_figure(
        conn=connection,
        magnitud=83,
        window_hours=24,
        limits=(35.0,),
    )

    assert isinstance(result, go.Figure)


def test_build_portus_figure_returns_plotly_figure(connection):
    result = build_portus_figure(
        conn=connection,
        magnitud=38,
        window_hours=168,
    )

    assert isinstance(result, go.Figure)


def test_build_precipitation_figure_returns_plotly_figure(connection):
    result = build_precipitation_figure(conn=connection)

    assert isinstance(result, go.Figure)
