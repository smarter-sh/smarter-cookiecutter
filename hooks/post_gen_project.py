"""
Finish the generated project.

Create ``src/``, with a folder for every SAM kind in one of its three groups, ``core/``, ``backoffice/`` and
``frontoffice/``, and a README in each group that lists its folders. Then link ``.claude/skills`` to ``skills/``, install
the rules of what an AI agent may do, and print the next steps.

The folders are listed once, here, in :data:`CORE`, :data:`APPLICATION`, :data:`FRONTOFFICE_ONLY` and
:data:`BACKOFFICE_ONLY`, so the folders and the READMEs that describe them can't disagree. The template's tests check
that every SAM kind has a folder, and that ``.pre-commit-config.yaml`` validates each folder against its kind's schema.

Cookiecutter renders this file with the answers, then runs it in the generated project's root.
"""

import os
import shutil
from pathlib import Path
from typing import NamedTuple

DEPARTMENTS = {{ cookiecutter.backoffice_departments | tojson }}
"""The answer to ``backoffice_departments``: department folder names, separated by commas."""
REPOSITORY = {{ cookiecutter.repository_name | tojson }}
"""The generated repository's directory name."""
ORGANIZATION = {{ cookiecutter.organization_name | tojson }}
"""The organization the project belongs to, which the READMEs name."""
PREFIX = {{ cookiecutter.resource_prefix | tojson }}
"""The prefix of every resource's name, which the READMEs give as the naming rule."""
SLUG = {{ cookiecutter.project_slug | tojson }}
"""The project's slug, which the READMEs use in an example file name."""


class KindFolder(NamedTuple):
    """A folder of ``src/`` that holds the manifests of one SAM kind."""

    path: str
    """The folder, relative to its group, e.g. ``connections/sql``."""
    kind: str
    """The SAM kind of its manifests, e.g. ``SqlConnection``."""
    holds: str
    """What goes in it, for its group's README."""


CORE = (
    KindFolder("accounts", "Account", "One per account, e.g. the organization and each department, with its parent"),
    KindFolder("users", "User", "The people who may sign in, and the accounts each belongs to"),
    KindFolder("secrets", "Secret", "The Secrets that the organization's own resources need, e.g. its users' password"),
    KindFolder("budgets", "Budget", "Limits on what the resources they list may spend on AI"),
    KindFolder("auth-tokens", "SmarterAuthToken", "Smarter api keys, for programs that call the Smarter api"),
    KindFolder("providers", "Provider", "AI providers, their api hosts and models"),
    KindFolder("llm-hosts", "LLMHost", "Models that the organization hosts itself"),
    KindFolder("llm-host-computes", "LLMHostCompute", "The compute that self-hosted models run on"),
    KindFolder("custom-domains", "CustomDomain", "The organization's own domains, for its deployed assistants"),
    KindFolder("proxies", "Proxy", "Gateways that existing AI applications send their provider calls through"),
)
"""The folders of ``src/core/``: the organization, and the platform resources it shares."""

APPLICATION = (
    KindFolder("llm-clients", "LLMClient", "The assistants: their AI model, instructions, chat window and tools"),
    KindFolder("prompts", "Prompt", "Chat sessions with an assistant"),
    KindFolder("plugins/static", "Plugin", "Fixed answers that an assistant's model may look up as tools"),
    KindFolder("plugins/sql", "SqlPlugin", "SQL queries that an assistant's model may call as tools"),
    KindFolder("plugins/api", "ApiPlugin", "Web API calls that an assistant's model may make as tools"),
    KindFolder("plugins/skill", "SkillPlugin", "Skills: instructions and tools that an assistant loads when it needs them"),
    KindFolder("plugins/websearch", "WebsearchPlugin", "Web searches that an assistant's model may run"),
    KindFolder("plugins/image-search", "ImageSearchPlugin", "Image searches that an assistant's model may run"),
    KindFolder("plugins/files", "FileLibraryPlugin", "Libraries of files, from media/, that an assistant may hand out"),
    KindFolder("mcp-clients", "MCPClient", "Connections to MCP servers, whose tools an assistant may call"),
    KindFolder("connections/sql", "SqlConnection", "How to reach a database"),
    KindFolder("connections/api", "ApiConnection", "How to reach a web API"),
    KindFolder("secrets", "Secret", "The passwords and keys that the connections name"),
    KindFolder("vectorstores", "Vectorstore", "Stores of documents, indexed for search by meaning"),
    KindFolder("vectorsearches", "Vectorsearch", "Searches of a vector store that an assistant's model may run"),
    KindFolder("guardrails", "Guardrail", "Checks on every message, e.g. redacting personal data"),
)
"""The folders of an application: ``src/frontoffice/``, and each department of ``src/backoffice/``."""

FRONTOFFICE_ONLY = (
    KindFolder("interviews", "Interview", "Surveys, quizzes, bookings and other step-by-step conversations"),
    KindFolder("catalogs", "Catalog", "The items that an order Interview offers, with their prices"),
)
"""The folders that only ``src/frontoffice/`` has: what the public fills in and orders."""

BACKOFFICE_ONLY = (KindFolder("orchestrators", "Orchestrator", "Work that several assistants do together"),)
"""The folders that only a department of ``src/backoffice/`` has: work across its assistants."""

INTRODUCTIONS = {
    "core": (
        f"The organization itself, and the platform resources it shares: the accounts that own {ORGANIZATION}'s "
        "resources, the people who may sign in, the AI budgets, and the providers, models, domains and proxies that "
        "the applications use. A platform applies these first, because the other folders' resources belong to them, "
        "and only a Smarter administrator may apply most of them, e.g. with `manage.py load_from_github`."
    ),
    "frontoffice": (
        f"What {ORGANIZATION}'s public uses: the assistants of its website, the tools they call, the connections "
        "those tools use, the Secrets those connections need, and the Interviews and Catalogs that people fill in."
    ),
    "backoffice": (
        f"What {ORGANIZATION}'s own people use: one folder per department, each with its own assistants, the tools "
        "they call, the connections to the department's data, and the Secrets those connections need. To keep a "
        "department's resources in an account of its own, declare the account in `src/core/accounts/`, and give the "
        "department's folder an owner in `owners.yaml`, at the repository's root: a platform that loads the repository "
        "then applies the folder as that owner, in that account. The web console's Apply page skips an owned folder. "
        "To add a department, copy a department's folder."
    ),
}
"""The first paragraph of each group's README, by group."""


def departments(answer: str) -> list[str]:
    """
    Split the answer to ``backoffice_departments`` into department folder names.

    :param answer: The departments, separated by commas, e.g. ``it, hr``. May be empty.
    :returns: The names, stripped of spaces, without empty ones, e.g. ``["it", "hr"]``.
    """
    return [name.strip() for name in answer.split(",") if name.strip()]


def create_folders(base: Path, folders: tuple[KindFolder, ...]) -> None:
    """
    Create each folder under a base folder.

    Git keeps no empty folder, so each one holds a ``.gitkeep``, which Smarter ignores, since it isn't YAML.

    :param base: The folder to create them in, e.g. ``src/frontoffice``.
    :param folders: The folders.
    """
    for folder in folders:
        path = base / folder.path
        path.mkdir(parents=True, exist_ok=True)
        (path / ".gitkeep").touch()


def readme(group: str, folders: tuple[KindFolder, ...], location: str) -> str:
    """
    Write a group's README: what the group is for, and a table of its folders and their kinds.

    :param group: The group, ``core``, ``frontoffice`` or ``backoffice``.
    :param folders: The folders of each of its applications, or of the group itself.
    :param location: How the table writes a folder's location, with ``{path}`` for the folder, e.g. ``<dept>/{path}/``.
    :returns: The README, in Markdown.
    """
    rows = [(f"`{location.format(path=f.path)}`", f.kind, f.holds) for f in folders]
    widths = [max(len(row[i]) for row in rows + [("Folder", "Kind", "What goes in it")]) for i in range(3)]

    def line(cells: tuple[str, str, str]) -> str:
        """
        Format one row of the table, with each cell padded to its column's width, as Prettier aligns it.

        :param cells: The row's three cells.
        :returns: The row, in Markdown.
        """
        return "| " + " | ".join(cell.ljust(width) for cell, width in zip(cells, widths)) + " |"

    table = [line(("Folder", "Kind", "What goes in it")), "| " + " | ".join("-" * w for w in widths) + " |"]
    table += [line(row) for row in rows]
    return (
        f"# src/{group}/\n\n{INTRODUCTIONS[group]}\n\n"
        + "\n".join(table)
        + "\n\nEach folder holds manifests of one kind, which the checks validate against that kind's JSON Schema: see "
        f"`.pre-commit-config.yaml`. Name each resource `{PREFIX}_<what it is>`, and its file the same in hyphens, e.g. "
        f"`{PREFIX}_catalog_db` in `connections/sql/{SLUG}-catalog-db.yaml`.\n"
    )


def create_src(root: Path, names: list[str]) -> None:
    """
    Create ``src/``: a folder for every SAM kind in ``core/``, ``frontoffice/`` and each department of ``backoffice/``.

    Without departments, the backoffice folders are created in ``src/backoffice/`` itself.

    :param root: The generated repository.
    :param names: The departments' folder names, or none.
    """
    src = root / "src"
    create_folders(src / "core", CORE)
    create_folders(src / "frontoffice", APPLICATION + FRONTOFFICE_ONLY)
    backoffice = src / "backoffice"
    for department in [backoffice / name for name in names] or [backoffice]:
        create_folders(department, APPLICATION + BACKOFFICE_ONLY)
    (src / "core" / "README.md").write_text(readme("core", CORE, "{path}/"))
    (src / "frontoffice" / "README.md").write_text(readme("frontoffice", APPLICATION + FRONTOFFICE_ONLY, "{path}/"))
    location = "<dept>/{path}/" if names else "{path}/"
    (backoffice / "README.md").write_text(readme("backoffice", APPLICATION + BACKOFFICE_ONLY, location))


def link_skills(root: Path) -> None:
    """
    Link ``.claude/skills`` to ``skills/``, or copy it where symlinks aren't allowed.

    Claude Code reads skills from ``.claude/skills``. A symlink keeps one copy, in ``skills/``, where other agents find
    them too. Cookiecutter doesn't copy symlinks reliably on every platform, so the hook makes it.

    :param root: The generated repository.
    """
    link = root / ".claude" / "skills"
    link.parent.mkdir(exist_ok=True)
    if link.exists() or link.is_symlink():  # e.g. generated again, with --overwrite-if-exists
        return
    try:
        os.symlink("../skills", link, target_is_directory=True)
    except OSError:
        # Windows without symlink rights: a copy works, but must be refreshed when skills/ changes.
        shutil.copytree(root / "skills", link)


def install_permissions(root: Path) -> None:
    """
    Install the rules of what an AI agent may do, as ``.claude/settings.local.json``, which Claude Code reads.

    The template keeps them as ``.claude/permissions.json``, because git would leave a file of the final name out of the
    template: the generated ``.gitignore`` names it, and applies to the template's own folder too. Rules that exist
    already are kept, e.g. when the project is generated again, because the person may have changed them.

    :param root: The generated repository.
    """
    source = root / ".claude" / "permissions.json"
    target = root / ".claude" / "settings.local.json"
    if target.exists():
        source.unlink()
        return
    source.rename(target)


CACHES = (".mypy_cache", "__pycache__", ".pytest_cache")
"""Caches that an editor or a test run may leave in the template's folder, which Cookiecutter would copy."""


def remove_caches(root: Path) -> None:
    """
    Remove the caches that an editor or a test run left in the template, and Cookiecutter copied.

    :param root: The generated repository.
    """
    for name in CACHES:
        for path in list(root.rglob(name)):
            if path.is_dir():
                shutil.rmtree(path)


def main() -> None:
    """Finish the generated project, in the current directory, and print the next steps."""
    root = Path.cwd()
    remove_caches(root)
    create_src(root, departments(DEPARTMENTS))
    link_skills(root)
    install_permissions(root)
    print(f"""
Created {REPOSITORY}.

Next steps:
  cd {REPOSITORY}
  git init -b main
  make init      # a Python virtual environment, and the checks, which then run before each commit
  git add . && git commit -m "chore(repo): start the project"

Then put it on GitHub, describe the project in docs/Design.md, and add its manifests to src/: README.md explains each
step.
""")


if __name__ == "__main__":
    main()
