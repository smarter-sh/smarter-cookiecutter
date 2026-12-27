---
name: smarter-app-kinds
description: The catalogue of every kind of Smarter resource, as a tree by purpose. Open it first, whenever you are designing - before you propose a design, add a capability, or say that something can't be done. Covers what each kind is for, which kinds belong together (assistants, tools, information retrieval, databases, files, credentials, safeguards, models, organization), what an LLMClient does by a setting instead of a kind, when to use a Smarter Extension, e.g. for a weather forecast, and kinds that are easily confused.
---

# The catalogue of Smarter's kinds

**An application is made of these kinds, and of Smarter Extensions where no kind does the job.** Most needs are met by combining two or three. Read the tree
from the top: find the branch that matches the need, then the kind. If two fit, see "Easily confused". If none does, see
"What isn't a kind". If that doesn't help either, see "When no kind does it". Never fill a gap with a server, another
product or code of any other sort.

## The tree

```text
An application
├── Talking with people
│   ├── LLMClient ............. an assistant: its AI model, instructions, tools, safeguards and chat window
│   ├── Interview ............. a fixed conversation: a survey, a quiz, a booking or an order, step by step
│   ├── Catalog ............... what a business sells, with options and prices, for an order Interview
│   ├── CustomDomain .......... a domain name of the organization's own, for its LLMClients and Proxies
│   └── Prompt ................ one chat session with an LLMClient. An app's design seldom needs one
│
├── Several assistants together
│   └── Orchestrator .......... LLMClients that work on one objective: in turn, in parallel, or led by one of them
│
├── Information and tools, which an LLMClient uses
│   ├── Facts and procedures, kept in the manifest
│   │   ├── StaticPlugin ...... fixed facts, e.g. opening hours
│   │   └── SkillPlugin ....... a procedure or a style guide, which the model reads when it needs it
│   ├── Records in a database
│   │   ├── Database .......... a new database of the app's own, which Smarter creates, with its SqlConnection
│   │   ├── SqlConnection ..... where an existing database is, and how to sign in
│   │   └── SqlPlugin ......... one statement that an assistant may run: a query, or a change to rows
│   ├── Other systems
│   │   ├── ApiConnection ..... where a web API is, and how to sign in
│   │   ├── ApiPlugin ......... one call that an assistant may make, through an ApiConnection
│   │   └── MCPClient ......... an MCP server, and which of its tools assistants may call
│   ├── Searching documents by meaning
│   │   ├── Vectorstore ....... the documents, prepared for searching
│   │   └── Vectorsearch ...... a way of searching one Vectorstore
│   ├── Files
│   │   ├── FileStore ......... a new private folder of the app's own, for the text files that it writes
│   │   └── FileLibraryPlugin . shows files of the organization's, or reads, writes or deletes those of a FileStore
│   └── The public web
│       ├── WebsearchPlugin ... finds current web pages
│       └── ImageSearchPlugin . finds pictures
│
├── Credentials
│   ├── Secret ................ every password, API key and token that the app uses, encrypted
│   └── AuthToken ............. a key with which a program or a person calls Smarter itself
│
├── Safeguards
│   ├── Guardrail ............. blocks, redacts or records messages that match a rule
│   └── Budget ................ limits what the resources that it lists may spend
│
├── The organization
│   ├── Account ............... who owns resources: a company, a department, a course
│   └── User .................. a person who may sign in, and their accounts
│
└── AI models, which the platform's operator usually sets up once for everybody
    ├── Provider .............. an AI company's service, e.g. OpenAI, and the Secret with its key
    ├── Proxy ................. one governed address through which the organization's other programs reach a Provider
    ├── LLMHost ............... an AI model that the organization runs itself
    └── LLMHostCompute ........ the computers that an LLMHost runs on
```

## What isn't a kind

An LLMClient does these by a setting in its own manifest, under `spec.config`. Never design a resource, a table or a
service for one of them:

| The need | The setting |
| -------- | ----------- |
| Send staff an email or a Slack message | `actions` |
| Ask another assistant a question | `agents` |
| Wait for a person to approve a tool's call | `approval` |
| Know who the visitor is | `authentication` |
| Remember a visitor between conversations | `memory` |
| Ask a visitor about themselves | `profile` |
| Read a photo, a document or a recording that a visitor attaches; make images or speech | `media` |
| Collect a thumbs up or down | `feedback` |
| Compare two versions with real visitors | `experiment` |

## When no kind does it: Smarter Extensions

An Extension is a tool written in Python, which the platform's operator installs, and which an LLMClient uses by naming it
in `spec.extensions`. It is the answer for whatever is outside of what the kinds do. The operator chooses which ones a
platform has. These are official, and most platforms have them:

| Extension | What it does |
| --------- | ------------ |
| `weather` | The current weather, and a 24-hour forecast, for any place |
| `calculator` | Exact arithmetic. An AI model makes mistakes with numbers |
| `date-calculator` | Days between dates, and dates before or after another |

If none does the job, build one. Open `smarter-app-extensions`, which goes from the design to the installed Extension: you
write the Python, the person needn't know any, and the platform's administrator installs it.

## Easily confused

- **A credential is always a Secret.** Any password, key or token, the app's own included, goes in one. Another
  resource names it. Only its owner, or an administrator, can put a Secret in a connection, so it is safe there. Never
  invent another place for a credential.
- **An Extension and an ApiPlugin.** If an installed Extension already offers it, e.g. the weather, use the Extension: it
  needs no connection or credential of the app's. For a system of the organization's own, or a service that no
  Extension covers, a web API needs only an ApiConnection and an ApiPlugin, and no programmer.
- **Database and SqlConnection.** When the organization already has the database, write a SqlConnection to it. When the
  app needs a new one, write a Database: Smarter creates it, with its logins, their Secrets and a SqlConnection of the
  same name, so never write those three yourself.
- **Database and FileStore.** Records with fields, which people look up, count or change, go in a Database. A whole text,
  such as a letter or a report, goes in a FileStore.
- **A connection comes with a plugin.** The connection says where a system is, and the plugin what may be asked of it. One
  connection serves many plugins.
- **Vectorstore and Vectorsearch.** The first holds the documents. An assistant uses the second.
- **FileLibraryPlugin and Vectorstore.** The first gives a person the file itself. The second finds the passage that
  answers a question.
- **StaticPlugin, SkillPlugin and the system prompt.** Facts go in a StaticPlugin, a procedure for some
  conversations in a SkillPlugin, and only what applies to every conversation in the system prompt.
- **Interview and Orchestrator.** An Interview leads a person through steps. An Orchestrator leads assistants.
- **`agents` and Orchestrator.** One assistant that asks another a question during a chat needs only the setting.
- **Guardrail and `approval`.** A Guardrail checks text by a rule. An approval asks a person about an action.
- **Secret and AuthToken.** The first opens somebody else's system. The second opens Smarter.
- **Provider and Proxy.** An LLMClient names a Provider. A Proxy is for programs that aren't Smarter's.

## What to do next

Open `smarter-app-architecture` to put the kinds that you chose together. Then read each one's JSON Schema before you
write its manifest. This catalogue says what a kind is for, and the schema says what it can do in this version of
Smarter. If the platform has a kind that isn't here, trust the platform.
