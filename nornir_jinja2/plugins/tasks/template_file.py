from jinja2 import Environment, FileSystemLoader, StrictUndefined
from nornir.core.task import Result, Task

from ._filters import FiltersDict


def template_file(
    task: Task,
    template: str,
    path: str | None = None,
    jinja_filters: FiltersDict | None = None,
    jinja_env: Environment | None = None,
    **kwargs: object,
) -> Result[str]:
    """
    Render a Jinja2 template file with the current host available as ``host``.

    Either ``path`` or ``jinja_env`` must be provided.

    Arguments:
        template: filename
        path: path to dir with templates. Optional, and ignored when ``jinja_env`` is given
        jinja_filters: Additional filters to register on the environment.
        jinja_env: A fully configured jinja2 environment, including its own loader. The
            loader is never overridden from ``path``, so the environment must be able to
            find ``template`` on its own
        **kwargs: additional data to pass to the template

    Returns:
        Result object with the following attributes set:
          * result (``string``): rendered string

    Raises:
        ValueError: if neither ``path`` nor ``jinja_env`` is provided
    """
    jinja_filters = jinja_filters or {}

    if jinja_env:
        env = jinja_env
    elif path:
        env = Environment(
            loader=FileSystemLoader(path),
            undefined=StrictUndefined,
            trim_blocks=True,
        )
    else:
        raise ValueError("Either jinja_env or path must be provided")

    env.filters.update(jinja_filters)
    t = env.get_template(template)
    text = t.render(host=task.host, **kwargs)

    return Result(host=task.host, result=text)
