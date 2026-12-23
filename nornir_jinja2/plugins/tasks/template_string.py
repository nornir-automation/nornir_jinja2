from jinja2 import Environment, StrictUndefined
from nornir.core.task import Result, Task

from ._filters import FiltersDict


def template_string(
    task: Task,
    template: str,
    jinja_filters: FiltersDict | None = None,
    jinja_env: Environment | None = None,
    **kwargs: object,
) -> Result[str]:
    """
    Render a Jinja2 string with the current host available as ``host``.

    Arguments:
        template (string): template string
        jinja_filters: Additional filters to register on the environment.
        jinja_env: A configured Jinja2 environment to use for rendering.
        **kwargs: additional data to pass to the template

    Returns:
        Result object with the following attributes set:
          * result (``string``): rendered string
    """
    jinja_filters = jinja_filters or {}

    if jinja_env:
        env = jinja_env
    else:
        env = Environment(
            undefined=StrictUndefined,
            trim_blocks=True,
        )
    env.filters.update(jinja_filters)
    t = env.from_string(template)
    text = t.render(host=task.host, **kwargs)

    return Result(host=task.host, result=text)
