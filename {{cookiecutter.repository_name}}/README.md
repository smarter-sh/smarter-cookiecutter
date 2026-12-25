# {{ cookiecutter.project_name }}

[![Checks](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}/actions/workflows/checks.yml)
[![Test](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}/actions/workflows/test.yml)
[![Smarter](https://img.shields.io/badge/built%20with-Smarter-blue)](https://smarter.sh)

{{ cookiecutter.project_description }}

This repository holds {{ cookiecutter.organization_name }}'s [Smarter](https://smarter.sh) project. Every part of it is a **manifest**: a
short YAML file that describes one resource, such as an assistant, a tool it may call, the connection that tool
uses, or a password. Smarter reads the manifests and builds the applications, with no code. Keeping them in GitHub
gives the project a history of every change, a review before a change reaches anyone, and automatic checks on every
pull request.

The repository is laid out like [Stackademy](https://github.com/smarter-sh/stackademy), Smarter's complete example
project, whose `src/` holds a working example of every folder below. It starts with the folders and no manifests:
the applications are yours to design, in [`docs/Design.md`](docs/Design.md), and to write.

## Put this repository on GitHub

This folder isn't a git repository yet. Make it one, and set up your computer, from the folder, with git and Python 3
installed:

```console
git init -b main
make init
git add .
git commit -m "chore(repo): start the {{ cookiecutter.project_name }} project"
```

`make init` installs the automated checks, which then run before each commit, so the first commit is checked too.

Then create the repository on GitHub, and link this one to it. Make it **public** if you'll apply it from GitHub with
the Smarter web console, which reads only public repositories. Either way works:

- **With the GitHub CLI** ([`gh`](https://cli.github.com)), which creates the repository, links it, and pushes, in
  one command:

  ```console
  gh repo create {{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }} --public --source=. --remote=origin --push
  ```

- **On github.com.** Open [github.com/new](https://github.com/new), choose `{{ cookiecutter.github_owner }}` as the owner, and name the
  repository `{{ cookiecutter.repository_name }}`. Leave it empty, with no README, `.gitignore` or license: files that GitHub adds
  would make the first push fail. Add a license afterwards, if you want one. Then link and push:

  ```console
  git remote add origin https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}.git
  git push -u origin main
  ```

`git remote -v` shows the link. From now on, `git push` sends your commits to GitHub, and `git pull` brings back
everyone else's. GitHub runs the Checks and Test workflows on the first push; their badges, at the top of this page,
turn green when they pass.

To keep `main` reviewed, protect it in the repository's **Settings → Rules**: require a pull request, and the Checks
workflow, before a change is merged. [`.github/CODEOWNERS`](.github/CODEOWNERS) names who reviews each pull request.

## The Makefile

The Makefile holds the commands for working on the repository from your own computer. `make` lists them.

| Command | What it does |
| ------- | ------------ |
| `make init` | Once per clone: a Python virtual environment in `venv/`, with the packages in [`requirements.txt`](requirements.txt), and the checks installed as a git hook, which then runs before each commit |
| `make check` | Runs the checks on every file, as the Checks workflow does |
| `make test` | Asks a Smarter platform to validate every manifest, as the Test workflow does, then runs `make check`. Export `SMARTER_API_KEY`, and `SMARTER_BASE_URL` for a platform other than the default, first |
| `make clean` | Removes `venv/` |

## What's in this repository

| Path | What's in it |
| ---- | ------------ |
| [`src/core/`](src/core/) | Who owns the resources, and what they share: accounts, the people who may sign in, AI budgets, Secrets, custom domains |
| [`src/backoffice/`](src/backoffice/) | What works behind the assistants: connections, plugins, MCP clients, document searches, Guardrails, Orchestrators and AI models |
| [`src/frontoffice/`](src/frontoffice/) | What people see and use: the assistants, Interviews and Catalogs |
| [`data/`](data/) | Data that the scripts load, e.g. the SQL that creates a database the tools read |
| [`media/`](media/) | Files that resources hand out, e.g. the documents of a FileLibraryPlugin |
| [`scripts/`](scripts/) | Scripts that a platform runs when it loads the repository, listed in [`scripts.yaml`](scripts/scripts.yaml) |
| [`docs/`](docs/) | The project's design, in [`Design.md`](docs/Design.md), and tutorials, in [`tutorials/`](docs/tutorials/) |
| [`skills/`](skills/) | Agent Skills for working on this repository with an AI coding agent, such as Claude Code (`.claude/skills` points to them) |
| [`tests/`](tests/) | Validates every manifest on a Smarter platform |
| [`owners.yaml`](owners.yaml) | Which user, in which account, applies each folder of `src/` |
| [`.smarterignore`](.smarterignore) | The folders that Smarter never applies: all but `src/` |
| [`.smarter-cookiecutter`](.smarter-cookiecutter) | The template that generated this repository, and its release |
| [`.pre-commit-config.yaml`](.pre-commit-config.yaml) | The checks, which `make check` and the Checks workflow run |
| [`.github/`](.github/) | The Checks and Test workflows, Dependabot, which keeps the packages and actions current, and CODEOWNERS |
| [`CLAUDE.md`](CLAUDE.md) | The rules of the repository, for an AI coding agent |
| [`pyproject.toml`](pyproject.toml), [`requirements.txt`](requirements.txt) | The project's description, and the Python packages for working on it |

Every kind of Smarter resource has one folder, in one of the three groups of `src/`, and each group has a README that
lists its folders and the kind each one holds. The folders are empty, with a `.gitkeep` so that git keeps them.

## Build the project

1. **Describe it in [`docs/Design.md`](docs/Design.md)**: who it serves, the questions they ask, where the answers
   are, and who owns what. The manifests follow from it.
2. **Write the manifests**, each in the folder of its kind. Name every resource `{{ cookiecutter.resource_prefix }}_<what it is>`, and its
   file the same in hyphens, e.g. `{{ cookiecutter.resource_prefix }}_catalog_db` in
   `src/backoffice/connections/sql/{{ cookiecutter.project_slug }}-catalog-db.yaml`. Start each file with a comment on what the resource does.
   Copy from Stackademy's, or from the examples in the
   [Smarter Manifest extension for VS Code](https://marketplace.visualstudio.com/items?itemName=Querium.smarter-manifest),
   which also checks them as you type.
3. **Commit them on a branch**, push it, and open a pull request. The checks run on it, and a reviewer approves it.
4. **Apply them**, as below, once the pull request is merged.

A typical assistant needs four or five resources, applied in this order, because a resource can only name resources
that already exist:

```mermaid
flowchart LR
    S["🔑 Secret<br/>core/secrets/"] --> C["🔌 SqlConnection<br/>backoffice/connections/sql/"] --> P["🛠️ SqlPlugin<br/>backoffice/plugins/sql/"] --> L["💬 LLMClient<br/>frontoffice/llm-clients/"]
```

### Annotations

Annotations attach your own information to a resource: Smarter stores them, and your own software reads them. Start
their keys with `{{ cookiecutter.annotation_domain }}/`, a domain that {{ cookiecutter.organization_name }} controls, so they never collide with anyone else's:

```yaml
metadata:
  annotations:
    {{ cookiecutter.annotation_domain }}/finance/cost-center: "4410"
    {{ cookiecutter.annotation_domain }}/support/owner: help-desk
```

### Keep secrets secret

**Never commit a real password, API key or other secret**, even to a private repository: anyone who can read it, now
or later, has your secret, and git's history keeps it after you delete the file. Keep each Secret's manifest here
with a placeholder value. To apply it, copy it to a file whose name ends in `.private.yaml`, which `.gitignore` keeps
out of git, put the real value in the copy, and apply the copy. The checks catch private keys, but they can't
recognize every password.

## Apply the manifests

- **From GitHub, all at once.** In the Smarter web console, open **Apply**, and give it
  `https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.repository_name }}`. Smarter applies every manifest in `src/`, in the order of their
  dependencies, as you, in your account, and shows each one's result. It never runs the scripts, and skips the
  folders that `owners.yaml` gives an owner. Accounts, Users and Budgets fail unless you're a Smarter administrator,
  and the rest is still applied.
- **One file at a time.** In the web console's **Apply Manifest** page, drop a file on the drop zone.
- **As the platform.** A Smarter administrator loads the whole repository with `manage.py load_from_github`: it runs
  the `pre` scripts in `scripts/scripts.yaml`, applies the manifests in the order of their dependencies, each folder as its owner in `owners.yaml`,
  then runs the `post` scripts.

Resources are private to the user who applies them, unless their manifest says `sharing: shared` under `spec`, which
lets every member of the account use them.

Smarter reads every `*.yaml`, `*.yml` and `*.yaml.tpl` file whose `apiVersion` starts with `smarter.sh/`, skips what
[`.smarterignore`](.smarterignore) lists, and applies the rest in the order of their dependencies: the folders are
for people. A file that ends in `.yaml.tpl` is a template, whose `${environment_platform_scheme}` and
`${environment_platform_domain}` the platform fills in with its own address, e.g. for an ApiConnection to the
platform's own API.

## The automated checks

Every pull request, and every change to `main`, runs two workflows, and GitHub shows their result on the pull request:

- **Checks** ([`.github/workflows/checks.yml`](.github/workflows/checks.yml)) runs the hooks in
  [`.pre-commit-config.yaml`](.pre-commit-config.yaml): every file is valid, tidy YAML, free of typos and private keys,
  shell scripts are free of common mistakes, and **each manifest matches the JSON Schema of its kind**, which Smarter
  publishes. A manifest's kind is told by its folder, so keep each kind in its own folder.
- **Test** ([`.github/workflows/test.yml`](.github/workflows/test.yml)) starts a throwaway Smarter platform, and asks it
  to validate every manifest, as `apply` would, without applying anything.

## Learn more

- [Smarter's documentation](https://docs.smarter.sh), and its
  [manifests](https://docs.smarter.sh/en/latest/smarter-framework/smarter-manifests.html)
- [How tool calling works](https://docs.smarter.sh/en/latest/smarter-resources/llmtool/how-tools-work.html)
- [Stackademy](https://github.com/smarter-sh/stackademy), the complete example project laid out like this one
