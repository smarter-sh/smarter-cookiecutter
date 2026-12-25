---
name: smarter-app-data-and-tools
description: Connect an assistant to information and systems. Use when it needs facts, a database, a web API, an MCP server, documents, files or web search, or when a connection needs a password or an API key. Covers a Database or a FileStore of the app's own, SqlPlugin, ApiPlugin, static Plugin, SkillPlugin, connections, Secrets, MCPClient, Vectorstore and Vectorsearch, how to describe a tool so that the model uses it correctly, and the least access that works.
---

# Giving an assistant information and tools

## Ask first

Before you choose a kind, learn where the information is kept, who looks after it, how often it changes, who may see it,
and whether the assistant only reads it or also changes it. The person may not know the technical answers. Ask what program
they open to look it up, and offer a short note that they can send to whoever runs that system.

## Describe a tool for the model

A model decides whether to call a tool, and with what, from three texts. Most failures are in these, not in the query.

- **`metadata.description`** says what the tool returns, and when to use it. "Looks up a clinic's opening hours by
  clinic and day, including public holidays" is useful. "Clinic plugin" isn't.
- **Each parameter's `description`** says what it means, with an example value, and the format for dates.
- **`enum`** lists the allowed values, when there are few. It prevents more mistakes than any explanation.

Make one plugin for each question that people ask, not one that does everything.

`spec.selector.directive` says when a plugin is offered: `always`, `search_terms` (when the conversation contains one of
`searchTerms`), or `llm`. Prefer `always` for an assistant that has a few plugins. With `search_terms`, a person who words
a question unexpectedly gets an assistant without its tool.

`spec.prompt.systemRole` tells the model how to use what the plugin returns, e.g. "Quote the times exactly as they are."

## A place for the app's own data: Database and FileStore

An app that must still know something tomorrow, and has nowhere to keep it, gets a place of its own.

- **Database** holds records with fields. Applying it creates a MariaDB database, two logins with their Secrets, and a
  SqlConnection with the Database's name. SqlPlugins name that connection. Write no Secret or SqlConnection for it.
- **FileStore** holds text files that the app writes. FileLibraryPlugins with the source `fileStore` use it, each with one
  access: `read`, `write` or `delete`.
- **Decide with the person when the data is deleted.** `spec.config.lifecycle` is required and has no default: after a
  number of days without use, on a date, or never.
- **Make the tables with numbered SQL scripts**, which the person reads and approves. A script that ran is never changed.
  A later change is a new script. Design the tables before the plugins, whose statements name their columns.
- A SqlPlugin that changes rows says `access: write`, and has one statement. For a change that could do harm, list the
  plugin in the LLMClient's `approval.tools`.

## A database that exists: SqlConnection and SqlPlugin

- Ask for a database user that can only read, and only the tables that are needed. This is the most important safeguard,
  because it holds whatever the model does.
- Write the query yourself. The model supplies only parameters, each written as `{name}` in the query, without quotes. An
  optional parameter needs its own test: `(o.weekday = {weekday} OR {weekday} IS NULL)`.
- Select only the columns that the answer needs, by name. Never `SELECT *`.
- Set `limit`, and give `testValues` for every parameter.
- For a person's own records, compare with `{smarter_user_id}`, which Smarter fills in from the signed-in user. Never take
  a customer number from the conversation as proof of who somebody is.

## A web API: ApiConnection and ApiPlugin

- `baseUrl` is in the connection, and the plugin's `endpoint` is the path after it.
- The API key is the connection's `apiKey`, which names a Secret. Never put a key in a header, a url or a body.
- A call that changes something, e.g. a refund, needs a safeguard: list the plugin in the LLMClient's `approval.tools`, or
  collect the details with an Interview that submits them only once the person has confirmed.

## An MCP server: MCPClient

Many services publish one. Prefer it to writing plugins when it exists. List only the tools that are needed in
`allowedTools`. Keep `confirmDestructive` and `pinTools` on. Use only a server run by somebody the organization trusts: its
descriptions and results reach the model.

## Documents: Vectorstore and Vectorsearch

Use them when the answer is somewhere in many pages of prose. A price list or a timetable belongs in a database or a
static Plugin, which answers exactly. Decide with the person who will keep the documents current. A Vectorstore that
Smarter hosts runs all the time and costs money each month, so ask before you add one.

## Facts and procedures: Plugin and SkillPlugin

A static Plugin holds structured facts under `spec.data.staticData`, with keys that say what they are. A SkillPlugin holds
a procedure or a style guide as a `SKILL.md`. Its description says when to use it, and the model reads the rest only then.

## Secrets

- A manifest never holds a password, a key or a token. It holds the name of a Secret, e.g.
  `password: clinic_database_password`.
- Name a Secret for what it opens, in snake_case. Say what it is for, and where the person finds its value.
- The person enters the value in Smarter themselves. Never ask for it in the conversation, and if somebody pastes one,
  tell them to replace it at its source, because it has been exposed.
- One Secret for each system. A password that is shared by two apps can't be changed for one of them.
