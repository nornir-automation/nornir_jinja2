from collections.abc import Mapping
from typing import Any, Protocol


class _Filter(Protocol):
    """Keep arbitrary filter signatures without exposing Callable[..., str] to mypy.

    An Any in a task signature makes mypy infer Any for Nornir's overloaded run().
    """

    def __call__(self, *args: Any, **kwargs: Any) -> str: ...


FiltersDict = Mapping[str, _Filter]
