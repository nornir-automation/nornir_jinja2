# Changelog

## 1.1.0

nornir_jinja2 1.1.0 adds Python 3.15 support and typed results for both
Jinja2 tasks. With Nornir 3.7, you can also process each host's configuration
as soon as it finishes rendering.

### Breaking change and upgrade instructions

**Nornir 3.7.0 or later in the 3.x series is required.** If you pin an
older version, update the constraint to `nornir>=3.7.0,<4` and refresh
your lockfile. If you need to stay on Nornir 3.6, keep `nornir-jinja2==1.0.0`.

To upgrade from 1.0.0 with pip, run the following command. Your existing
templates, custom filters and `nr.run()` calls work unchanged.

```sh
python -m pip install --upgrade "nornir-jinja2==1.1.0"
```

> [!IMPORTANT]
> We test Python 3.10 through 3.15. **1.1.0 is the last release to support
> Python 3.10.** Upgrade to Python 3.11 or later before the next release.

### Typed results for both template tasks

`template_file` and `template_string` now return `Result[str]`. With the
`py.typed` marker in the installed package, mypy and Pyright infer `str`
for `results[host].result` where they previously inferred `Any`
([#44](https://github.com/nornir-automation/nornir_jinja2/pull/44)).
For example, they can flag `.get("hostname")` on a rendered configuration
before you run the task. Your editor can suggest string methods such as
`.splitlines()`.

### Process each configuration as its host finishes

With the default threaded runner, you can inspect one configuration while
other hosts are still rendering. Pass the same task and arguments you use
with `nr.run()` to `nr.stream()` in [Nornir 3.7](https://github.com/nornir-automation/nornir/releases/tag/v3.7.0).

```python
from nornir_jinja2.plugins.tasks import template_string

stream = nr.stream(template_string, template="hostname {{ host.name }}")
for result in stream.results():
    if result.failed:
        print(f"{result.host} failed to render: {result.exception}")
        continue
    print(result.result.rstrip())
```

Check `failed` before sending a configuration to a device. When rendering
fails, `result.result` can contain a traceback.

### Publishing

GitHub releases now use PyPI Trusted Publishing to upload the wheel and
source distribution without a stored PyPI token
([#46](https://github.com/nornir-automation/nornir_jinja2/pull/46)).

### Contributors

Thanks to [Damien Garros](https://github.com/dgarros) and
[Patrick Ogenstad](https://github.com/ogenstad) for their contributions to 1.1.0.

## 1.0.0

First stable release. The major bump signals the breaking change below, and leaves the
`0.x` range where dependency resolvers treat every release as potentially breaking (#8).

### Breaking changes

- `template_file` no longer overrides the loader on a user-supplied `jinja_env` (#17).
  Previously, passing `jinja_env` caused the task to set `env.loader = FileSystemLoader(path)`
  on every run, mutating the caller's environment. This caused wrong-template and
  template-not-found errors when a single `jinja_env` was shared across threads rendering
  from different paths (#5).
- `path` is now optional (`path: Optional[str] = None`) and is **ignored when `jinja_env`
  is provided**. If you pass a `jinja_env`, you are responsible for configuring its loader.
- Calling `template_file` with neither `path` nor `jinja_env` now raises `ValueError`.

#### Who is affected

Anyone calling `template_file(jinja_env=<env without a loader>, path=<dir>)` and relying on
the task to wire up the loader from `path`. After 1.0.0 that environment must carry its own
loader, otherwise `get_template` raises `TypeError`.

#### Migration

Before:

```python
task.run(template_file, template=tpl, jinja_env=my_env, path=f"templates/{platform}")
```

After — set the loader on your own environment. A per-path factory also avoids the
shared-mutation race:

```python
def env_for(path):
    return Environment(
        loader=FileSystemLoader(path),
        undefined=StrictUndefined,
        trim_blocks=True,
    )


task.run(template_file, template=tpl, jinja_env=env_for(f"templates/{platform}"))
```

The `path`-only usage is unchanged:

```python
task.run(template_file, template=tpl, path="templates")
```

### Other changes

- Python 3.10 through 3.14 are supported and tested; Python 3.8 and 3.9 are dropped (#18, #26).
- The project builds with `uv` instead of Poetry, and all tooling configuration now lives in
  `pyproject.toml` (#23, #25, #27).
- Formatting and linting moved from black/pylama to ruff (#20, #25).
- Fixed the spelling of `template_string` (#11).

## 0.2.0

- Bumped to jinja2 3 (#7).
- Fixed handling of a custom jinja environment (#3).

## 0.1.0

Initial release.
