# Agent Skills

This folder holds the [Agent Skills](https://agentskills.io/specification) for working on this template with an AI
coding agent such as Claude Code. `.claude/skills` is a symlink to it, so Claude Code finds them. `CLAUDE.md`, at the
repository's root, holds the rules for every task.

| Skill                              | Use it when                           |
| ---------------------------------- | ------------------------------------- |
| `smarter-cookiecutter-development` | You're making any change. Start here. |

The generated repository has skills of its own, in `{{cookiecutter.repository_name}}/skills/`: how to design an
application and write each kind of manifest. They are part of the template's output, and Smarter's App Builder works from
them too.

## Security

A skill is a set of instructions that an agent follows, often without asking. The generated skill reaches every new
project's contributors, so review a change to either folder with the same care as a change to a workflow. No keys or
tokens.
