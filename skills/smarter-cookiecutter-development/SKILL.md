---
name: smarter-cookiecutter-development
description: Start here for any change to smarter-cookiecutter, the Cookiecutter template for new repositories of Smarter SAM manifests, e.g. a new question, a new SAM kind's folder, a change to the generated README, design document, hooks or workflows. Covers where each part lives, Jinja in the template's files, the post-generation hook that creates src/, keeping the kinds, folders and schema hooks in step, and the tests.
---

# Working on smarter-cookiecutter

Read `CLAUDE.md` for the rules.

## Where things are

| Path | What it is |
| ---- | ---------- |
| `cookiecutter.json` | The questions, their defaults (some derived from earlier answers with Jinja) and their prompts |
| `hooks/pre_gen_project.py` | Refuses answers that break Smarter's naming rules, before anything is generated |
| `hooks/post_gen_project.py` | Creates `src/`: every kind's folder, with a `.gitkeep`, and each group's README; links `.claude/skills`; installs the agent's permissions |
| `{{cookiecutter.repository_name}}/skills/smarter-app-*/` | How to design an application and write its manifests. Without Jinja |
| `{{cookiecutter.repository_name}}/.claude/permissions.json` | What an AI agent may do; the hook renames it to `settings.local.json` |
| `{{cookiecutter.repository_name}}/` | Every other generated file, rendered with Jinja |
| `tests/test_bake.py` | Generates repositories with different answers, and checks them |

## Jinja

Every file in `{{cookiecutter.repository_name}}/`, and its name, is rendered. `{{`, `{%` and `{#` start Jinja, so a
file that needs them literally, e.g. a GitHub expression `${{ ... }}` or `docker inspect --format '{{.State}}'`, wraps
them in `{% raw %}...{% endraw %}`. A manifest template's `${environment_platform_domain}` is safe: it has one brace.
`test_nothing_unrendered` catches a leftover tag. The hooks are rendered too, which is why the template repository's
own linters skip them.

## Adding a SAM kind

1. Add it to its group in `GROUPS` in `tests/test_bake.py`, and to the tree of the skill `smarter-app-kinds`, on the branch of its
   purpose. App Builder has that skill in every prompt, so keep it short.
2. Add its folder to `CORE`, `BACKOFFICE` or `FRONTOFFICE` in `hooks/post_gen_project.py`, with what goes in it, for the
   group's README. The group is that of its app in smarter, and a kind is in one group only. Add it to
   "Where a manifest goes" in the skill `smarter-app-architecture`.
3. Add a `check-jsonschema` hook for it to `{{cookiecutter.repository_name}}/.pre-commit-config.yaml`, matching
   `^src/(.+/)?<folder>/`, with the kind's schema from smarter's `main` branch.
4. Update the tree in `README.md`.

`test_every_kind_has_a_folder`, `test_one_kind_per_folder` and `test_readmes_list_every_folder` check that the three
agree.

## Releases

`.github/workflows/release.yml` runs semantic-release on each push to `main` (`release.config.js`). A `fix` or `perf` commit releases a
patch, a `feat` a minor version, and other types release nothing. It updates `CHANGELOG.md`, commits it to `main`, tags the
commit `v<version>` and creates the GitHub release. Never edit `CHANGELOG.md` or make a tag by hand.

App Builder generates from one release, `SMARTER_APP_APPBUILDER_TEMPLATE_VERSION` in smarter
(`smarter/smarter/common/conf/settings/llm.py`). Raise its default there after each release that App Builder should use.

## Testing

- `make test`: the bake tests. Fast, and need no network.
- `make lint-generated`: generates a repository, and runs its own pre-commit hooks, which download each kind's
  schema. To check a hook's pattern, copy a real manifest from `../stackademy/src` into the generated copy's folder,
  and run `pre-commit run check-jsonschema --files <it>` there.
