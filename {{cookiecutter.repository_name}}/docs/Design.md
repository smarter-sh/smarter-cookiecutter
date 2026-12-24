# {{ cookiecutter.project_name }}: design

{{ cookiecutter.project_description }}

<!--
Replace this paragraph with three or four sentences: what the project is, whom it serves, and why it is worth
building, i.e. what its users can do with it that a general chatbot can't, because it answers from
{{ cookiecutter.organization_name }}'s own data and tools.
-->

This document explains what the project is for, how it is organized, and why, for anyone who adds to it, person or
AI coding agent. The [README](../README.md) is the guided tour for a first-time reader. Keep this document current: a
change that it doesn't explain is a change to it too. Stackademy's
[design](https://github.com/smarter-sh/stackademy/blob/main/docs/Design.md) is a complete example.

## Goals

<!-- What the project must achieve, each as something you can check, e.g. "Customers find a product's price and
availability without calling support." Then what it deliberately won't do. -->

- _Goal_

Not goals:

- _Non-goal_

## Who it serves

<!-- One row per audience: the public, and each group of {{ cookiecutter.organization_name }}'s own people. -->

| Audience | Where they use it | What they need |
| -------- | ----------------- | -------------- |
| _e.g. customers_ | _e.g. the website_ | _e.g. answers about products, prices and orders_ |

## The organization

<!-- The accounts, as a tree, as the organization is. A department's resources live in its own account when others
mustn't use them. Declare each account in src/core/accounts/ and each person in src/core/users/. -->

| Account | Number | Parent | Members | Shares its resources with |
| ------- | ------ | ------ | ------- | ------------------------- |
| {{ cookiecutter.organization_name }} | _0000-0000-0000_ | | _the executives_ | _its members_ |
| _e.g. a department_ | _0000-0000-0001_ | {{ cookiecutter.organization_name }} | _..._ | _its members_ |

**Ownership.** [`owners.yaml`](../owners.yaml) says which user applies, and so owns, each folder of `src/`, in
which account. Folders that it doesn't list are applied by the user who loads the repository.

<!-- A department that owns its resources has a subfolder in each kind's folder, e.g. src/core/secrets/hr/. Say who owns
each one, and who owns the credentials, if that is someone else, e.g. IT, so that the people who use a connection never
hold its password. -->

## Applications

<!-- One subsection per assistant (LLMClient). Its name is {{ cookiecutter.resource_prefix }}_<what it is>. -->

### _Assistant name_ (`{{ cookiecutter.resource_prefix }}_...`)

| | |
| --- | --- |
| **Serves** | _the audience: the public, or which of the organization's own people_ |
| **Answers** | _three to five questions, as its users would put them; they become its example prompts and its tests_ |
| **Must refuse** | _what it must decline, e.g. questions outside its subject, other departments' records_ |
| **Tools** | _its plugins, and what each one looks up_ |
| **Starts with** | _an Interview, if any_ |
| **Guardrails** | _the Guardrails it lists_ |
| **Budget** | _the Budget that caps it_ |
| **Deployed** | _whether it has a public address, and which sites may embed its chat (`allowedOrigins`)_ |

## Data and tools

<!-- Every source of the applications' answers. A database user reads only the tables its tools need, so the
database itself keeps each department's records from the others. -->

| Source | Kind | Connection | Reads as | May read | Tools |
| ------ | ---- | ---------- | -------- | -------- | ----- |
| _e.g. the product database_ | _MariaDB_ | `{{ cookiecutter.resource_prefix }}_..._db` | _a read-only user_ | _the tables_ | `{{ cookiecutter.resource_prefix }}_..._sql` |

<!-- Data that a script loads goes in data/, and files that resources hand out in media/. Say here whether they are
typed by hand or generated, and by what: generated files are never edited by hand. -->

## The resources

<!-- The resources and what each names, from Secrets to the assistants. A resource can only name resources that
already exist, so this is also the order a platform applies them in. -->

```mermaid
flowchart LR
    S["🔑 Secret"] --> C["🔌 SqlConnection"] --> P["🛠️ SqlPlugin"] --> L["💬 LLMClient"]
    G["🛡️ Guardrail"] --> L
    B["💰 Budget"] -. limits .-> L
```

## Governance

- **Secrets.** A Secret's manifest holds a placeholder, never the real value. The real value is applied from a
  `*.private.yaml` copy, which git ignores. <!-- Say who holds each real value. -->
- **Sharing.** A resource is private to the user who applies it, unless its manifest says `sharing: shared`, which
  shares it with its account. <!-- Say what is shared, with whom, and why. -->
- **Guardrails.** <!-- What each Guardrail checks, and which assistants list it. -->
- **Budgets.** <!-- Each Budget's limits, and what it covers. -->
- **Review.** Every change reaches `main` through a pull request, after the checks pass.
  <!-- Say who reviews what, e.g. in .github/CODEOWNERS. -->

## The layout

```text
src/              the manifests that a platform applies, and nothing else
  core/           who owns the resources, and what they share: accounts, users, budgets, Secrets, domains
  backoffice/     what works behind the assistants: connections, plugins, searches, Guardrails, AI models, ...
  frontoffice/    what people see and use: the assistants, Interviews and Catalogs
data/             the data that scripts load, e.g. a database's SQL
media/            the files that resources hand out
scripts/          the scripts that a platform runs, listed in scripts.yaml
docs/             this document, and tutorials
skills/           Agent Skills for working on this repository with an AI coding agent
tests/            the validation of every manifest on a Smarter platform
```

Every SAM kind has one folder, named for the kind in the plural (`llm-clients/`, `plugins/sql/`, `connections/api/`), in
one of the three groups: the README of each lists its folders. The folders are only for people: a platform applies
manifests in the order of their kinds' dependencies. The checks choose the JSON Schema to validate a file against by
its folder, so a manifest in an unexpected folder goes unchecked. Every resource is named
`{{ cookiecutter.resource_prefix }}_<what it is>`, and its file the same in hyphens; annotation keys start with `{{ cookiecutter.annotation_domain }}/`.

## How a platform loads the repository

Smarter finds every YAML file whose `apiVersion` starts with `smarter.sh/`, outside the folders that
[`.smarterignore`](../.smarterignore) lists, fills in the templates (`*.yaml.tpl`), and applies the manifests in
dependency order. Each manifest records its file in the `smarter.sh/source-path` annotation. Applying never deletes:
a resource whose manifest is removed or renamed stays until someone deletes it.

- **The web console's Apply page** applies the repository as the user who runs it, in their account. It never runs
  scripts, and skips the folders that `owners.yaml` gives an owner.
- **`manage.py load_from_github`**, run by a Smarter administrator, runs the `pre` scripts in
  [`scripts/scripts.yaml`](../scripts/scripts.yaml), applies each folder as its owner, deploys the assistants that
  should be deployed, then runs the `post` scripts.

<!-- Say which of the two this project uses, and when, e.g. at every merge to main. -->

## Decisions

<!-- One row per decision that someone might otherwise undo: what was decided, and why. -->

| Date | Decision | Why |
| ---- | -------- | --- |
| _YYYY-MM-DD_ | _..._ | _..._ |

## Adding to {{ cookiecutter.project_name }}

1. **Find the need.** Decide who uses the new resource: the organization, a department or the public. That decides its
   owner and its account, and its kind decides its folder. Add it to this document first.
2. **Copy a neighbour.** Start from a manifest of the same kind, here or in
   [Stackademy](https://github.com/smarter-sh/stackademy/tree/main/src), and keep its header comment, tags and
   annotations.
3. **Give it data, if it needs any**, in `data/` or `media/`, and the script that loads it in `scripts/`.
4. **Check it.** `make check` validates each manifest against its kind's JSON Schema. `make test` validates every
   manifest on a Smarter platform.
5. **Tell the reader.** Add it to the README.
