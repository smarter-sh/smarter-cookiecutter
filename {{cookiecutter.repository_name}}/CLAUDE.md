# CLAUDE.md

Guidance for Claude Code (and other coding agents) working in this repository.

{{ cookiecutter.project_name }} is {{ cookiecutter.organization_name }}'s project of [Smarter](https://github.com/smarter-sh/smarter) manifests: {{ cookiecutter.project_description }}
`docs/Design.md` explains the design; read it before adding to the project. It is laid out like
[Stackademy](https://github.com/smarter-sh/stackademy), whose `src/` is the reference for every kind of manifest.

Detailed know-how lives in the Agent Skills under `skills/` (symlinked to `.claude/skills`). **Load
`{{ cookiecutter.project_slug }}-development` first for any change.**

## Hard rules

1. **Never commit a real secret.** A Secret's manifest holds a placeholder; the real value goes in a `*.private.yaml`
   copy, which `.gitignore` keeps out of git. No API keys, tokens or private hostnames anywhere else either.
2. **Only `src/` holds manifests that a platform applies.** `src/core/` is the organization, `src/backoffice/<dept>/`
   the departments, `src/frontoffice/` the public. Everything else is listed in `.smarterignore`.
3. **One kind per folder**, as the READMEs in `src/core/`, `src/backoffice/` and `src/frontoffice/` list them: the
   checks tell a manifest's kind by its folder. A new kind needs a hook in `.pre-commit-config.yaml`.
4. **Names**: every resource is `{{ cookiecutter.resource_prefix }}_<what it is>`, in lowercase words separated by underscores, and its
   file the same in hyphens. Annotation keys start with `{{ cookiecutter.annotation_domain }}/`.
5. **The pre-commit hooks are the standard**, and CI runs exactly them. Run `make check` before you finish, and
   `make test` when a Smarter platform and an api key are available.
6. **Don't run git commands that change the repository's history** (commit, push, reset, rebase) unless asked.

## Common commands

```bash
make init    # once: venv/ with pre-commit, and the git hook
make check   # every hook on every file, as CI runs them
make test    # validate every manifest on a Smarter platform; needs SMARTER_API_KEY (and SMARTER_BASE_URL)
```
