---
name: {{ cookiecutter.project_slug }}-development
description: Start here for any change to the {{ cookiecutter.project_name }} repository of Smarter manifests, e.g. adding an assistant, a tool, a connection, a Secret, an Interview or a department. Covers where each kind of manifest goes, naming, the order of dependencies, Secrets, the checks, and validating on a Smarter platform.
---

# Working on {{ cookiecutter.project_name }}

Read `CLAUDE.md` for the rules, the ADRs that govern manifests and what outranks what, and `docs/Design.md` for what the
project is for. Load the `smarter-app-*` skill for the kind of resource before you write it. Every resource is a manifest in
`src/`, and a platform applies nothing else.

## Where a manifest goes

The READMEs in `src/core/`, `src/backoffice/` and `src/frontoffice/` list each folder and its kind. Put a manifest in
the folder of its kind, because the checks choose the JSON Schema by the folder. Each kind has one folder, whoever uses
the resource: a Secret is always in `src/core/secrets/`, and an assistant in `src/frontoffice/llm-clients/`. A department
that owns resources has subfolders, e.g. `src/core/secrets/hr/`. For a kind that has no folder yet, add one, add its hook to `.pre-commit-config.yaml` (copy one, and change the folder and the schema's url), and add it to the
folder's README.

## Writing a manifest

1. Find the same kind in [Stackademy](https://github.com/smarter-sh/stackademy/tree/main/src), or in the schema's
   example, `https://raw.githubusercontent.com/smarter-sh/smarter/main/smarter/smarter/apps/backoffice/api/v1/contract/sam/<Kind>.example.json`,
   and copy its structure.
2. Name it `{{ cookiecutter.resource_prefix }}_<what it is>`; the file is the same in hyphens. A name is a reference: other manifests name
   it, so a rename changes them too.
3. Start the file with a comment on what the resource does, and a link to its page on docs.smarter.sh.
4. Give it `version: 1.0.0`, and raise it with each change.
5. Say `sharing: shared` under `spec` when other members of the account must use it, and do the same for everything
   it depends on.
6. Annotation keys start with `{{ cookiecutter.annotation_domain }}/`.

A resource can only name resources that already exist, so a platform applies them in this order: Secrets, then
connections, then plugins, Interviews and Guardrails, then LLMClients, then Orchestrators. Budgets, Accounts and Users
need a Smarter administrator.

## Secrets

A Secret's manifest holds a placeholder, never the real value. Apply a `*.private.yaml` copy with the real value; git
ignores it.

## Checking

- `make check` runs every hook on every file. Run it before you finish.
- `make test` validates every manifest on a Smarter platform, as `apply` would, without applying it. It needs
  `SMARTER_API_KEY`, and `SMARTER_BASE_URL` (e.g. `http://localhost:9357`) or `~/.smarter/config.yaml`.
- Try a changed assistant in the web console's workbench, with the questions in `docs/Design.md`.
