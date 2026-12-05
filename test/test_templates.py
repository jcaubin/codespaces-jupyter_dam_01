import pytest
from jinja2 import Environment, FileSystemLoader

from meteo_mad.config import TEMPLATES_DIR


@pytest.mark.parametrize("template_name", ["home_template.html", "plotly.html"])
def test_package_templates_load_with_menu_include(template_name):
    environment = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

    rendered = environment.get_template(template_name).render()

    assert "Datos Madrid" in rendered
