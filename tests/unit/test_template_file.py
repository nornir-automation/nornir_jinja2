from pathlib import Path

from jinja2 import Environment, TemplateSyntaxError
from nornir.core import Nornir
from typing_extensions import assert_type

from nornir_jinja2.plugins.tasks import template_file

data_dir = f"{Path(__file__).resolve().parent}/test_data"


class Test:
    def test_template_file(self, nr: Nornir) -> None:
        result = nr.run(template_file, template="simple.j2", my_var="asd", path=data_dir)

        assert result
        for h, r in result.items():
            assert not r.failed
            assert_type(r.result, str)
            assert f"host-name {h}" in r.result
            assert "my_var: asd" in r.result

    def test_template_file_error_broken_file(self, nr: Nornir) -> None:
        results = nr.run(template_file, template="broken.j2", path=data_dir)
        processed = False
        for result in results.values():
            processed = True
            assert isinstance(result.exception, TemplateSyntaxError)
        assert processed

    def test_template_file_no_path_or_jinja_env(self, nr: Nornir) -> None:
        results = nr.run(template_file, template="simple.j2", my_var="asd")

        processed = False
        for result in results.values():
            processed = True
            assert isinstance(result.exception, ValueError)
        assert processed

    def test_template_file_jinja_env_without_loader(self, nr: Nornir) -> None:
        jinja_env = Environment(
            loader=None,
            trim_blocks=True,
        )
        results = nr.run(template_file, template="simple.j2", my_var="asd", jinja_env=jinja_env)

        processed = False
        for result in results.values():
            processed = True
            assert isinstance(result.exception, TypeError)
        assert processed
