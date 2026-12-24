# Agent Skills

This folder holds the [Agent Skills](https://agentskills.io/specification) for working on this repository with an AI
coding agent such as Claude Code. `.claude/skills` is a symlink to it, so Claude Code finds them. `CLAUDE.md`, at the
repository's root, holds the rules for every task.

| Skill | Use it when |
| ----- | ----------- |
| `{{ cookiecutter.project_slug }}-development` | You're making any change. Start here. |

## Security

A skill is a set of instructions that an agent follows, often without asking. Review a change to this folder with the
same care as a change to a workflow: look for instructions unrelated to a skill's purpose, and text that tells an agent
to skip confirmations or safety rules. No keys or tokens.
