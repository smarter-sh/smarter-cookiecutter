---
name: smarter-app-extensions
description: Build a Smarter Extension for a need that no kind of resource and no installed Extension meets, e.g. reading a device, or a calculation of the organization's own. Use before you propose, design, write, release or install one. Covers deciding that one is needed, describing it in the design, generating its repository from smarter-extension-cookiecutter, writing and testing its Python, GitHub, the release, the registry, installing it, and naming it in an LLMClient.
---

# Building a Smarter Extension

You write the Extension. The person needs no Python: they say what it must do, agree to each step that leaves their
computer, and own the result.

## Decide that one is needed

Look first, in this order:

1. The kinds, in `smarter-app-kinds`. A web API needs only an ApiConnection and an ApiPlugin.
2. The Extensions on the platform, then those in the
   [registry](https://github.com/smarter-sh/extensions-registry), which the platform's administrator can install.
3. A service that offers the same through an MCP server, for an MCPClient.

If none does the job, propose an Extension, and say what it adds and what it costs: code that somebody must keep up to
date, and an administrator of the platform who agrees to install it. An Extension runs on the platform's servers, so it reaches
only what they can reach. For a device in a building, ask how its readings get to the internet.

## Describe it in docs/Design.md

Before any code, write down and agree on: what the tool is for, in the words that the assistant's model will read; what
it receives and returns, with an example of each; the service that it calls, and what a call costs; its settings, and which
of them are secret; and what it answers when the service fails. Prefer one tool that does one thing.

## Generate its repository

An Extension has a GitHub repository of its own, beside the app's, because other apps may use it too. Generate it with
[smarter-extension-cookiecutter](https://github.com/smarter-sh/smarter-extension-cookiecutter):

```console
cookiecutter gh:smarter-sh/smarter-extension-cookiecutter
```

Answer its questions from the design. Three of them matter most:

- **`extension_slug`** is permanent, because manifests name it. Say what the Extension does, e.g. `tide-tables`, not who
  made it.
- **`starter`** is `web-api` for a tool that calls a service, and `pure-function` for one that only calculates.
- **`cache_ttl`** is above 0 only for a tool that changes nothing and answers everybody alike.

## Write and test it

The new repository has a `CLAUDE.md` and skills of its own. **From here on, follow those**, starting with
`smarter-extension-development`. In short:

- The starter works and its tests pass. Change it into the tool that you designed, in small steps.
- Put an API key in a secret setting, which the platform keeps in a Secret. Never in the code or the tests.
- Import only what the platform installs. An Extension can't install a library.
- Tests never call the real service, and cover all of the code.
- `make validate` needs a Smarter development environment on the computer. Without one, the repository's `Tests` workflow
  runs the same tests on GitHub. Say which of the two passed, and never that it works before one has.

## GitHub and the release

The person creates the repository on GitHub, and commits and pushes each time themselves, or agrees to it. It is public,
unless they decide otherwise, and the registry takes only public ones: check that it holds no key, private host name or
customer data. Before the first push, give GitHub's workflows read and write permission in the repository's settings.

A push to `main` releases a version by itself, when a commit's type is `feat` or `fix`, and attaches the Extension's archive to
a GitHub release. Nobody edits the version number.

## Publish and install it

1. Publish the release in the registry, with a pull request to `smarter-sh/extensions-registry` that adds
   `extensions/<slug>/<version>.yaml`. The release's summary has the values. The first time, it also adds the person or
   their organization to `publishers.yaml`. The registry's maintainers merge it, so allow for a wait.
2. The platform's administrator installs it from the list of Extensions, enters its settings, and enables it. Write
   them a short note: what it does, which service it calls, and which settings it needs.
3. Name it in the LLMClient's `spec.extensions`, and apply. An LLMClient that names an Extension that isn't installed
   can't be applied, so do this last. Then try it with a real question.
