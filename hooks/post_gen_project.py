"""
Finish the generated project.

Create ``src/``, with one folder for every SAM kind, in one of its three groups, ``core/``, ``backoffice/`` and
``frontoffice/``, and a README in each group that lists its folders. Then link ``.claude/skills`` to ``skills/``, install
the rules of what an AI agent may do, and print the next steps.

A kind's group is that of its app in Smarter, ``smarter.apps.core``, ``smarter.apps.backoffice`` or
``smarter.apps.frontoffice``, so a person finds a resource in the same place in both.

The folders are listed once, here, in :data:`CORE`, :data:`BACKOFFICE` and :data:`FRONTOFFICE`, so the folders and the READMEs that describe them can't disagree. The template's tests check
that every SAM kind has a folder, and that ``.pre-commit-config.yaml`` validates each folder against its kind's schema.

Cookiecutter renders this file with the answers, then runs it in the generated project's root.
"""

import os
import shutil
from pathlib import Path
from typing import NamedTuple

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
    KindFolder("budgets", "Budget", "Limits on what the resources they list may spend on AI"),
    KindFolder("secrets", "Secret", "Every password, key and token that the other resources name"),
    KindFolder("auth-tokens", "SmarterAuthToken", "Smarter api keys, for programs that call the Smarter api"),
    KindFolder("custom-domains", "CustomDomain", "The organization's own domains, for its deployed assistants"),
)
"""The folders of ``src/core/``: who owns the resources, and the credentials and domains that they share."""

BACKOFFICE = (
    KindFolder("databases", "Database", "Databases of the app's own, and in scripts/ the SQL that makes their tables"),
    KindFolder("file-stores", "FileStore", "Private folders of the app's own, for the text files that it writes"),
    KindFolder("connections/sql", "SqlConnection", "How to reach a database that exists already"),
    KindFolder("connections/api", "ApiConnection", "How to reach a web API"),
    KindFolder("plugins/static", "Plugin", "Fixed answers that an assistant's model may look up as tools"),
    KindFolder("plugins/sql", "SqlPlugin", "SQL statements that an assistant's model may call as tools"),
    KindFolder("plugins/api", "ApiPlugin", "Web API calls that an assistant's model may make as tools"),
    KindFolder("plugins/skill", "SkillPlugin", "Skills: instructions and tools that an assistant loads when it needs them"),
    KindFolder("plugins/websearch", "WebsearchPlugin", "Web searches that an assistant's model may run"),
    KindFolder("plugins/image-search", "ImageSearchPlugin", "Image searches that an assistant's model may run"),
    KindFolder("plugins/files", "FileLibraryPlugin", "Libraries of files, from media/, that an assistant may hand out"),
    KindFolder("mcp-clients", "MCPClient", "Connections to MCP servers, whose tools an assistant may call"),
    KindFolder("vectorstores", "Vectorstore", "Stores of documents, indexed for search by meaning"),
    KindFolder("vectorsearches", "Vectorsearch", "Searches of a vector store that an assistant's model may run"),
    KindFolder("guardrails", "Guardrail", "Checks on every message, e.g. redacting personal data"),
    KindFolder("orchestrators", "Orchestrator", "Work that several assistants do together"),
    KindFolder("prompts", "Prompt", "Chat sessions with an assistant"),
    KindFolder("providers", "Provider", "AI providers, their api hosts and models"),
    KindFolder("proxies", "Proxy", "Gateways that existing AI applications send their provider calls through"),
    KindFolder("llm-hosts", "LLMHost", "Models that the organization hosts itself"),
    KindFolder("llm-host-computes", "LLMHostCompute", "The compute that self-hosted models run on"),
)
"""The folders of ``src/backoffice/``: what works behind the assistants."""

FRONTOFFICE = (
    KindFolder("llm-clients", "LLMClient", "The assistants: their AI model, instructions, chat window and tools"),
    KindFolder("interviews", "Interview", "Surveys, quizzes, bookings and other step-by-step conversations"),
    KindFolder("catalogs", "Catalog", "The items that an order Interview offers, with their prices"),
)
"""The folders of ``src/frontoffice/``: what people see and use."""

INTRODUCTIONS = {
    "core": (
        f"Who owns {ORGANIZATION}'s resources, and what they all share: the accounts, the people who may sign in, the AI "
        "budgets, every Secret, and the organization's own domains. Only a Smarter administrator may apply Accounts, "
        "Users and Budgets, e.g. with `manage.py load_from_github`."
    ),
    "backoffice": (
        "What works behind the assistants: the connections to databases and other systems, the tools and searches that "
        "use them, the Guardrails, the Orchestrators, and the AI models. People never see these resources: they see an "
        "assistant, which names them."
    ),
    "frontoffice": (
        "What people see and use, whether they are the public or the organization's own employees: the assistants, and "
        "the Interviews and Catalogs that people fill in and order from."
    ),
}
"""The first paragraph of each group's README, by group."""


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


def readme(group: str, folders: tuple[KindFolder, ...]) -> str:
    """
    Write a group's README: what the group is for, and a table of its folders and their kinds.

    :param group: The group, ``core``, ``frontoffice`` or ``backoffice``.
    :param folders: The group's folders.
    :returns: The README, in Markdown.
    """
    rows = [(f"`{f.path}/`", f.kind, f.holds) for f in folders]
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
        f"`{PREFIX}_catalog_db` in `src/backoffice/connections/sql/{SLUG}-catalog-db.yaml`.\n\n"
        "A folder may have subfolders, e.g. one per department. Give a subfolder an owner in `owners.yaml`, at the "
        "repository's root, to keep its resources in an account of their own: a platform that loads the repository then "
        "applies them as that owner. The web console's Apply page skips an owned folder.\n"
    )


def create_src(root: Path) -> None:
    """
    Create ``src/``: a folder for every SAM kind, in ``core/``, ``backoffice/`` or ``frontoffice/``, and their READMEs.

    :param root: The generated repository.
    """
    groups = {"core": CORE, "backoffice": BACKOFFICE, "frontoffice": FRONTOFFICE}
    for group, folders in groups.items():
        folder = root / "src" / group
        create_folders(folder, folders)
        (folder / "README.md").write_text(readme(group, folders))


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
    create_src(root)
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
