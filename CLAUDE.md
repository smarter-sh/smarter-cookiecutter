# CLAUDE.md

Guidance for Claude Code (and other coding agents) working in this repository.

This is the Cookiecutter template for new Smarter projects: GitHub repositories of SAM manifests. `cookiecutter.json`
holds the questions, `hooks/pre_gen_project.py` checks the answers, `hooks/post_gen_project.py` creates `src/` and its
READMEs, and `{{cookiecutter.repository_name}}/` is everything else it generates. The generated repository is laid out
like Stackademy (`../stackademy`), and follows Smarter's (`../smarter`) conventions.

Detailed know-how lives in the Agent Skills under `skills/` (symlinked to `.claude/skills`). **Load
`smarter-cookiecutter-development` first for any change.** The `CLAUDE.md`, the skills and
`.claude/permissions.json` inside `{{cookiecutter.repository_name}}/` are part of the template's output, for the
generated repository, not instructions for this one.

## Hard rules

1. **Never run git write commands.** "Write a git commit" means print the command as text.
2. **The template generates no manifests.** It sets up the structure; the user writes the manifests.
3. **Every SAM kind has exactly one folder**, in `src/core/`, `src/backoffice/` or `src/frontoffice/`, whichever group its
   app is in under `smarter/smarter/apps/` in smarter, and a hook in the generated
   `.pre-commit-config.yaml` that validates it against the kind's schema. The folders are listed once, in
   `hooks/post_gen_project.py`; `tests/test_bake.py` lists the kinds by group (`GROUPS`, the kinds of
   `SAMKinds` in smarter-types); and the skill `smarter-app-kinds` describes each. A new kind changes all four.
4. **Run the tests yourself** after any change: `make test`, and `make lint-generated` for any change to what is
   generated. Report failures honestly.
5. **The generated `smarter-app-*` skills hold no Jinja**, so that every repository, and App Builder in Smarter's web
   console, reads exactly the same text. Check each claim in them against Smarter's code, schemas and ADRs.
6. **This repository is public.** No API keys, tokens, account ids or private hostnames.

## Commit authorship

You are the author: `--author="Claude <noreply@anthropic.com>"`. Lawrence McDaniel is the co-author: the last `-m` is
`Co-authored-by: Lawrence McDaniel <lpm0073@gmail.com>`.

## Definition of done

- `make test` and `make lint-generated` pass, and `make lint` on the changed files.
- The README's questions table and tree match `cookiecutter.json` and what the template generates.
- Your summary says what changed, what you verified, and what you skipped.
