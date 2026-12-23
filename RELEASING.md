# Releasing nornir_jinja2

Publishing a GitHub release, including a pre-release, starts
[release.yaml](.github/workflows/release.yaml). A tag push alone runs CI.

## One-time setup

1. As a repository admin, open [GitHub environments](https://github.com/nornir-automation/nornir_jinja2/settings/environments).
   Select **New environment**, enter `pypi`, and select **Configure environment**.
   Under **Deployment branches and tags**, choose **Selected branches and tags**.
   Add a **Tag** rule for `v*` and leave branches disabled. To require approval
   before each upload, add a maintainer or team under **Required reviewers**
   and save the protection rules.
2. As a PyPI project owner, open [Publishing](https://pypi.org/manage/project/nornir-jinja2/settings/publishing/)
   for the existing project. Under **Add a new publisher**, select **GitHub**,
   enter the values below and click **Add**.

   | Field | Value |
   | --- | --- |
   | Owner | `nornir-automation` |
   | Repository name | `nornir_jinja2` |
   | Workflow name | `release.yaml` |
   | Environment name | `pypi` |

   Enter only the workflow filename. The publish job uses GitHub OIDC and
   needs no environment secrets or variables.
3. Once the new workflow is on `main`, remove the old `PYPI_PASSWORD` secret
   from [Actions secrets](https://github.com/nornir-automation/nornir_jinja2/settings/secrets/actions).
   Revoke its [PyPI token](https://pypi.org/manage/account/#api-tokens) if no other
   project uses it.

## Publish a version

1. Update `version` in `pyproject.toml`, run `uv lock`, and update `CHANGELOG.md`.
   Run `make tests` and `make wheel`. The latter clears `dist/`, builds the
   source distribution and wheel, and imports both tasks from the installed
   wheel in an isolated environment.
2. Merge the changes into `main` after CI passes. [Create a GitHub release](https://github.com/nornir-automation/nornir_jinja2/releases/new)
   from that commit with the tag `v` followed by the exact project version,
   for example `v1.1.0`. Add the changelog entry and publish the release.
3. Follow the [release workflow](https://github.com/nornir-automation/nornir_jinja2/actions/workflows/release.yaml).
   It checks the tag against the package version and runs `make wheel`.
   A separate job downloads the distributions and publishes them. Approve
   the `pypi` deployment if prompted.
4. Verify that [PyPI](https://pypi.org/project/nornir-jinja2/#files) lists
   both files for the new version. If the workflow fails, check PyPI before
   retrying. You can rerun a transient failure before upload. Replacing
   an uploaded file requires a new version.
