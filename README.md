# smarter-cookiecutter

[![Test](https://github.com/smarter-sh/smarter-cookiecutter/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/smarter-sh/smarter-cookiecutter/actions/workflows/test.yml)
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

## The questions

| Question | Default | What it decides |
| -------- | ------- | --------------- |
| `project_name` | Acme Support | The project's name, in the README, the design document and CLAUDE.md |
| `project_slug` | from the name: `acme-support` | File and folder names, e.g. the Agent Skill's |
| `repository_name` | the slug | The repository's folder, and its GitHub name in the README's badges |
| `resource_prefix` | from the slug: `acme_support` | The prefix of every resource's name, which the docs give as the naming rule |
| `organization_name` | Acme Corp | The organization, in the docs and the design document's account tree |
| `project_description` | | The first line of the README and of the design document |
| `backoffice_departments` | `it, hr` | A folder in `src/backoffice/` for each department, separated by commas; empty puts the backoffice's kind folders in `src/backoffice/` itself |
| `annotation_domain` | from the slug: `acme-support.example` | The start of the keys of the resources' annotations |
| `github_owner` | | The GitHub user or organization that owns the repository, for CODEOWNERS and the badges |

The pre-generation hook refuses answers that break Smarter's naming rules, e.g. a prefix that isn't lowercase words
separated by underscores, before anything is generated.

## What it generates

```text
acme-support/
  src/
    core/            accounts, users, secrets, budgets, auth-tokens, providers, llm-hosts, llm-host-computes,
                     custom-domains, proxies
    frontoffice/     llm-clients, prompts, plugins/{static,sql,api,skill,websearch,image-search,files}, mcp-clients,
                     connections/{sql,api}, secrets, vectorstores, vectorsearches, guardrails, interviews, catalogs
    backoffice/
      it/, hr/       the same as frontoffice, without interviews and catalogs, with orchestrators
  data/              data that scripts load
  media/             files that resources hand out
  scripts/           scripts.yaml: the scripts a platform runs when it loads the repository (none yet)
  docs/              Design.md, a design document to fill in, and tutorials/
  skills/            Agent Skills: designing an application, and writing each kind of manifest
  tests/             validates every manifest on a Smarter platform
  owners.yaml        which user, in which account, applies each folder (none yet)
  .smarterignore     every folder but src/, which a platform never applies
  .pre-commit-config.yaml   checks every file, and every manifest against its kind's JSON Schema, by its folder
  .github/           the Checks and Test workflows, Dependabot and CODEOWNERS
  CLAUDE.md, README.md, Makefile, pyproject.toml, requirements.txt, .gitignore, .yamllint.yaml
```

Every SAM kind has a folder in one of the three groups of `src/`, and each group has a README that lists its folders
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

Smarter is community-supported open-source software. This template is licensed under the AGPL-3.0, as Smarter is;
the repositories it generates are yours.
