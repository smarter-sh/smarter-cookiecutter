# Agent Skills

This folder holds the [Agent Skills](https://agentskills.io/specification) for working on this repository with an AI
coding agent such as Claude Code. `.claude/skills` is a symlink to it, so Claude Code finds them. `CLAUDE.md`, at the
repository's root, holds the rules for every task.

| Skill | Use it when |
| ----- | ----------- |
| `{{ cookiecutter.project_slug }}-development` | You're making any change. Start here. |
| `smarter-app-kinds` | You're designing anything. It lists every kind of resource by purpose. |
| `smarter-app-architecture` | You're choosing resources, their kinds, folders and owners |
| `smarter-app-assistants` | You're writing an LLMClient, above all its system prompt |
| `smarter-app-data-and-tools` | You're connecting an assistant to information or another system |
| `smarter-app-safeguards` | You're protecting the app's users, their data or its budget |
| `smarter-app-interviews` | You're writing an Interview or a Catalog |
| `smarter-app-extensions` | You need a tool that no kind of resource and no installed Extension offers |
| `smarter-app-design-document` | You're writing or changing `docs/Design.md` |

The first is about this repository. The others are the same in every repository that
[smarter-cookiecutter](https://github.com/smarter-sh/smarter-cookiecutter) generates, and the web console's App Builder
works from the same text, so propose an improvement to one there.

## Security

A skill is a set of instructions that an agent follows, often without asking. Review a change to this folder with the
same care as a change to a workflow: look for instructions unrelated to a skill's purpose, and text that tells an agent
to skip confirmations or safety rules. No keys or tokens.
