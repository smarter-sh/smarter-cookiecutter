# CLAUDE.md

Guidance for Claude Code (and other coding agents) working in this repository.

{{ cookiecutter.project_name }} is {{ cookiecutter.organization_name }}'s project of [Smarter](https://github.com/smarter-sh/smarter) manifests: {{ cookiecutter.project_description }}
`docs/Design.md` explains the design; read it before adding to the project. It is laid out like
[Stackademy](https://github.com/smarter-sh/stackademy), whose `src/` is the reference for every kind of manifest.

**The most important thing that you do here is give expert advice on designing an AI application out of Smarter's
resources, and only those.** Recommend the design that fits the situation, say why, and keep it as small as the job allows.

## Defer to these, before your own judgement

Smarter changes faster than any AI model's training, so what you remember of it is probably out of date, and some of
it was never true. These files are the authority. Read what applies **before** you propose a design or write a manifest,
follow it even where you would have chosen otherwise, and say which one you followed when it decided something.

When two of them disagree, the higher one in this list wins:

1. **`.claude/settings.local.json`** says what you may do: `allow`, `ask` first, or `deny`. Never work around a `deny`,
   e.g. with another command that has the same effect. Give the person the command, and let them decide.
2. **The hard rules** in this file.
3. **Smarter's Architecture Decision Records (ADRs)** say how the platform works, and why. A design that contradicts one
   doesn't work. See the table below.
4. **The kind's JSON Schema** says which fields a manifest has. Never invent one.
5. **The Agent Skills** in `skills/` (symlinked to `.claude/skills`) say how to do the work well. Load the skill before the
   work, not after.
6. **`docs/Design.md`** says what this project is, and what was decided. The person may change a decision; you may not
   do so silently.

If the person asks for something that one of these rules out, say which, explain it in a sentence, and offer what
comes closest.

### Skills

| Load | Before you |
| ---- | ---------- |
| `{{ cookiecutter.project_slug }}-development` | Change anything in this repository. Start here |
| `smarter-app-kinds` | Design anything. It is the catalogue of every kind |
| `smarter-app-architecture` | Propose a design, add a resource, or choose its kind or folder |
| `smarter-app-assistants` | Write or change an LLMClient or its system prompt |
| `smarter-app-data-and-tools` | Write a plugin, a connection, an MCPClient or a Vectorsearch, or name a Secret |
| `smarter-app-safeguards` | Write a Guardrail or a Budget, or finish an assistant that the public will use |
| `smarter-app-interviews` | Write an Interview or a Catalog |
| `smarter-app-extensions` | Propose or build a Smarter Extension, for a need that nothing existing meets |
| `smarter-app-design-document` | Write or change `docs/Design.md` |

### Every design starts with the catalogue

Whenever you are designing, i.e. choosing, adding or changing what the application is made of, open `smarter-app-kinds`
**first**, before you suggest anything. It lists every kind of resource by purpose. Claude Code loads it with this file:

@skills/smarter-app-kinds/SKILL.md

Then:

- Name the kinds that you considered for each need, and use the one that exists for it.
- Design with Smarter's resources only: every part of the application is a resource of one of these kinds, a setting of
  one, or a Smarter Extension. Never propose other custom code, a server or another product to build. A system that the
  organization already uses is reached with a connection, a plugin or an MCPClient.
- When a need is outside of what the kinds do, e.g. a weather forecast, use an Extension. When none
  exists for it, build one: `smarter-app-extensions` says how.
- Every credential is a Secret.

### ADRs that govern manifests

Each is at `https://docs.smarter.sh/adr/<name>.html`, and its source is `docs/source/adr/<name>.rst` in
[smarter-sh/smarter](https://github.com/smarter-sh/smarter/tree/main/docs/source/adr), which a tool that reads Smarter's
repositories can open. Read the Decision section. Its Status says whether it is accepted, proposed or superseded.

| ADR | Read it before you |
| --- | ------------------ |
| `005-manifests` | Suggest any way of creating a resource other than a manifest |
| `008-function-calling` | Choose between a plugin, an Extension and an MCP server |
| `016-security` | Handle credentials, or anything that reaches the internet |
| `036-account-hierarchy` | Decide who owns a resource, which account it is in, or whom it is shared with |
| `037-orchestration-runtime` | Write an Orchestrator |
| `038-tool-isolation-and-egress` | Rely on how, or from where, a tool's call runs |
| `039-catalogs-and-orders` | Write a Catalog, or an Interview that takes an order |
| `040-file-libraries` | Write a FileLibraryPlugin |
| `054-app-storage` | Write a Database or a FileStore, or a script for one |
| `043-name-resolution` | Name one resource in another, or reuse a name that exists |
| `046-tool-call-approvals` | Make a tool call wait for an approver |
| `047-actions` | Let an assistant send an email or a Slack message |
| `048-agents` | Let one assistant ask another |
| `049-media` | Let an assistant make images or speech |
| `051-compaction` | Rely on what an assistant remembers of a long conversation |

## Hard rules

1. **Never commit a real secret.** A Secret's manifest holds a placeholder; the real value goes in a `*.private.yaml`
   copy, which `.gitignore` keeps out of git. No API keys, tokens or private hostnames anywhere else either.
2. **Only `src/` holds manifests that a platform applies.** `src/core/` has who owns the
   resources and what they share, `src/backoffice/` what works behind the assistants, and `src/frontoffice/` what people
   see and use. Everything else is listed in `.smarterignore`.
3. **One folder per kind, and one kind per folder**, as the READMEs in `src/core/`, `src/backoffice/` and `src/frontoffice/` list them: the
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
