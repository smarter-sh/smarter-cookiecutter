---
name: smarter-app-architecture
description: Choose the Smarter resources that an application needs, and how they fit together. Use before you propose a design, add a capability, name a kind of resource, or decide which folder a manifest goes in. Covers which kind solves which problem, one assistant or several, who owns and sees a resource, folders, names, and the order in which resources depend on each other.
---

# Designing an application of Smarter resources

An application is a small tree. An LLMClient, the assistant that people talk to, is at its root. Everything else is
there because the assistant uses it. Start with the assistant and add a resource only when a requirement needs it: each
one is something that somebody must understand, pay for and keep up to date.

## Which kind solves which problem

`smarter-app-kinds` is the whole catalogue, by purpose. Open it first. These are the choices that come up most:

| The app must | Use | Rather than |
| ------------ | --- | ----------- |
| Answer from a few facts that seldom change, e.g. opening hours | StaticPlugin | A database for one page of text |
| Answer from records in a database that exists | SqlPlugin and SqlConnection | Copying the records into a StaticPlugin, where they go stale |
| Keep records of the app's own, e.g. bookings | Database and SqlPlugins | A SqlConnection to a database that somebody must make first |
| Keep texts that the app writes, e.g. letters | FileStore and FileLibraryPlugins | Long texts in a database's rows |
| Read from, or write to, another system that has a web API | ApiPlugin and ApiConnection | SQL against that system's own database |
| Use a service that offers an MCP server | MCPClient | An ApiPlugin for each of its calls |
| Find passages in many documents, by meaning | Vectorstore and Vectorsearch | Long documents in a system prompt |
| Hand out files, e.g. brochures or forms | FileLibraryPlugin | Links written into a prompt, which break |
| Follow a procedure or a house style in some conversations | SkillPlugin | A system prompt that covers every case |
| Look up current public information | WebsearchPlugin | The model's memory, which has a cut-off date |
| Ask a fixed set of questions, take an order or a booking, or give a quiz | Interview, with a Catalog for an order's prices | Instructions that tell the model to remember to ask |
| Notify staff by email or Slack | `spec.config.actions` of the LLMClient | An ApiPlugin to a mail service |
| Hand a question to another department's assistant | `spec.config.agents` of the LLMClient | One assistant that knows everything |
| Have several assistants carry out a longer piece of work | Orchestrator | A chain of prompts that a person copies by hand |
| Stop, redact or record certain messages | Guardrail | A sentence in the system prompt |
| Limit what may be spent | Budget, which only an administrator can apply | Hoping |

Anything that must always happen belongs in a resource that Smarter enforces: a Guardrail, an Interview, an approval, a
Budget. A system prompt is advice that a model usually follows.

## One assistant or several

Begin with one. Split it when two groups of people need different information, when one part needs access that the
other must not have, or when the instructions for one job confuse the other. Splitting only because there are many tools
is seldom worth it.

An assistant for the public and one for employees are always two LLMClients, because everything that an assistant can
read, a determined visitor can get it to say.

## Who owns a resource, and who sees it

A resource belongs to the person who applies it, and is private unless it says `sharing: shared` under `spec`, which lets
the members of the owner's account use it, and of the accounts that it shares with (ADR-036). A name in a manifest finds
the nearest resource of that name: the owner's own, then their account's, then those shared with it (ADR-043). If you share an assistant, share what it depends on too. Share nothing that
holds a department's confidential data more widely than that department.

## Where a manifest goes

Each kind has one folder. Who uses a resource doesn't change where its manifest goes.

- `src/frontoffice/`, what people see and use: `llm-clients/`, `interviews/` and `catalogs/`. Nothing else.
- `src/core/`, who owns the resources and what they share: `accounts/`, `users/`, `budgets/`, `secrets/`, `auth-tokens/`
  and `custom-domains/`.
- `src/backoffice/`, what works behind the assistants: `databases/`, `file-stores/`, `connections/sql/`, `connections/api/`, `plugins/static/`,
  `plugins/sql/`, `plugins/api/`, `plugins/skill/`, `plugins/websearch/`, `plugins/image-search/`, `plugins/files/`,
  `mcp-clients/`, `vectorstores/`, `vectorsearches/`, `guardrails/`, `orchestrators/`, `prompts/`, `providers/`,
  `proxies/`, `llm-hosts/` and `llm-host-computes/`.

The numbered SQL scripts that make a Database's tables are in `src/backoffice/databases/scripts/<the Database's name>/`,
e.g. `001-create-visits.sql`. They aren't manifests, and Smarter runs each one once, when the person has approved it.

A department that owns resources of its own gets a subfolder in each folder that it needs, e.g. `src/core/secrets/hr/`, and
`owners.yaml` says who owns it.

One file holds one resource. `metadata.name` is in snake_case and starts with the app's own prefix, so that it can't
collide with somebody else's, e.g. `clinic_front_desk`. The file has the same name with hyphens,
`clinic-front-desk.yaml`.

## The order of dependencies

A manifest can name only resources that exist when it is applied. Smarter sorts the manifests that are applied together, so
write them in this order and apply them together: Secrets, Databases and FileStores, connections, plugins and searches, Catalogs, Interviews and
Guardrails, LLMClients, then Orchestrators.

## Start small

Propose a first version that one person can try within the hour: the assistant, the one source of information that
matters most, and the safeguards that the situation demands. List the rest in the design as later steps.
