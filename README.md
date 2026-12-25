# smarter-cookiecutter

[![Test](https://github.com/smarter-sh/smarter-cookiecutter/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/smarter-sh/smarter-cookiecutter/actions/workflows/test.yml)
[![Latest Release](https://img.shields.io/github/v/release/smarter-sh/smarter-cookiecutter?label=release)](https://github.com/smarter-sh/smarter-cookiecutter/releases)
[![Smarter](https://img.shields.io/badge/built%20for-Smarter-blue)](https://smarter.sh)

A [Cookiecutter](https://cookiecutter.readthedocs.io) template that sets up a new GitHub repository for a
[Smarter](https://smarter.sh) project: AI applications declared in SAM manifests, kept in git, checked on every pull
request, and applied to a Smarter platform from GitHub.

It generates the structure, not the application. The repository it makes is laid out like
[Stackademy](https://github.com/smarter-sh/stackademy), Smarter's complete example project, with a folder for every
SAM kind and no manifests in them: you write those, starting from `docs/Design.md`.

## Use it

With Python 3:

```console
pip install cookiecutter
cookiecutter gh:smarter-sh/smarter-cookiecutter
```

Cookiecutter asks the questions below, then creates the repository in a folder of its own, and prints the next steps.
To generate from a given release of the template, add `--checkout v<version>`. The repository's `.smarter-cookiecutter`
says which release it was generated from.

## The questions

| Question | Default | What it decides |
| -------- | ------- | --------------- |
| `project_name` | Acme Support | The project's name, in the README, the design document and CLAUDE.md |
| `project_slug` | from the name: `acme-support` | File and folder names, e.g. the Agent Skill's |
| `repository_name` | the slug | The repository's folder, and its GitHub name in the README's badges |
| `resource_prefix` | from the slug: `acme_support` | The prefix of every resource's name, which the docs give as the naming rule |
| `organization_name` | Acme Corp | The organization, in the docs and the design document's account tree |
| `project_description` | | The first line of the README and of the design document |
| `annotation_domain` | from the slug: `acme-support.example` | The start of the keys of the resources' annotations |
| `github_owner` | | The GitHub user or organization that owns the repository, for CODEOWNERS and the badges |

The pre-generation hook refuses answers that break Smarter's naming rules, e.g. a prefix that isn't lowercase words
separated by underscores, before anything is generated.

## What it generates

```text
acme-support/
  src/
    core/            accounts, users, budgets, secrets, auth-tokens, custom-domains
    backoffice/      databases, file-stores, connections/{sql,api}, plugins/{static,sql,api,skill,websearch,image-search,files}, mcp-clients,
                     vectorstores, vectorsearches, guardrails, orchestrators, prompts, providers, proxies, llm-hosts,
                     llm-host-computes
    frontoffice/     llm-clients, interviews, catalogs
  data/              data that scripts load
  media/             files that resources hand out
  scripts/           scripts.yaml: the scripts a platform runs when it loads the repository (none yet)
  docs/              Design.md, a design document to fill in, and tutorials/
  skills/            Agent Skills: designing an application, and writing each kind of manifest
  tests/             validates every manifest on a Smarter platform
  owners.yaml        which user, in which account, applies each folder (none yet)
  .smarterignore     every folder but src/, which a platform never applies
  .smarter-cookiecutter     which release of this template generated the repository
  .pre-commit-config.yaml   checks every file, and every manifest against its kind's JSON Schema, by its folder
  .github/           the Checks and Test workflows, Dependabot and CODEOWNERS
  CLAUDE.md, README.md, Makefile, pyproject.toml, requirements.txt, .gitignore, .yamllint.yaml
```

Every SAM kind has one folder, in the group of its app in Smarter: `core`, `backoffice` or `frontoffice`. Each group has a README that lists its folders
and their kinds. Empty folders hold a `.gitkeep`, so that git keeps them.

## Work on the template

```console
make init             # a virtual environment with cookiecutter and pre-commit
make test             # generate repositories with different answers, and check them
make bake             # generate one with the default answers into build/, to look at
make lint-generated   # generate one, and run its own pre-commit hooks
make lint             # this repository's own hooks
```

`cookiecutter.json` holds the questions, `hooks/` checks the answers and creates `src/`, and
`{{cookiecutter.repository_name}}/` is everything else the template generates. See [CLAUDE.md](CLAUDE.md).

semantic-release makes a release on each push to `main` that has a `fix` or `feat` commit.

Smarter is community-supported open-source software. This template is licensed under the AGPL-3.0, as Smarter is;
the repositories it generates are yours.
