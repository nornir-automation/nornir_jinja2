from pathlib import Path

from jinja2 import TemplateSyntaxError
from nornir.core import Nornir
from typing_extensions import assert_type

from nornir_jinja2.plugins.tasks import template_string

data_dir = f"{Path(__file__).resolve().parent}/test_data"

simple_j2 = """

host-name: {{ host }}

my_var: {{ my_var}}

"""

simple2_j2 = """

host-name: {{ host }}

my_var: {{ my_var | to_upper }}

"""

broken_j2 = """
#Broken template

host-name {{ host

my_var: {{ my_var}}
"""


def jinja_filter_to_upper(value: object) -> str:
    return str(value).upper()


class Test:
    def test_template_string(self, nr: Nornir) -> None:
        result = nr.run(template_string, template=simple_j2, my_var="asd")

        assert result
        for h, r in result.items():
            assert not r.failed
            assert_type(r.result, str)
            assert f"host-name: {h}" in r.result
            assert "my_var: asd" in r.result

    def test_stream_results(self, nr: Nornir) -> None:
        stream = nr.stream(template_string, template="{{ host.name }}")
        results = list(stream.results())

        assert len(results) == len(nr.inventory.hosts)
        for result in results:
            assert not result.failed
            assert_type(result.result, str)
            assert result.host is not None
            assert result.result == result.host.name

    def test_jinja_filter(self, nr: Nornir) -> None:
        filters = {
            "to_upper": jinja_filter_to_upper,
        }
        result = nr.run(template_string, template=simple2_j2, my_var="asd", jinja_filters=filters)

        assert result
        for h, r in result.items():
            assert not r.failed
            assert f"host-name: {h}" in r.result
            assert "my_var: ASD" in r.result

    def test_template_string_error_broken_string(self, nr: Nornir) -> None:
        results = nr.run(template_string, template=broken_j2)
        processed = False
        for result in results.values():
            processed = True
            assert isinstance(result.exception, TemplateSyntaxError)
        assert processed
