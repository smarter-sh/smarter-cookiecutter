"""
Test the template: generate ("bake") repositories with different answers, and check what comes out.

They need only cookiecutter and pre-commit (requirements/local.txt), whose PyYAML reads the generated YAML. Running a
generated repository's own hooks is ``make lint-generated``, which the Test workflow runs too.
"""

import ast
import json
import re
import tempfile
import tomllib
import unittest
from pathlib import Path

import yaml
from cookiecutter.exceptions import FailedHookException
from cookiecutter.main import cookiecutter

TEMPLATE = Path(__file__).resolve().parent.parent
"""The template repository's root, which holds ``cookiecutter.json``."""
UNRENDERED = ("{{ cookiecutter", "{{cookiecutter", "{%")
"""Jinja markers that must not survive rendering."""
SCHEMA_URL = re.compile(r"/contract/sam/(?P<kind>[A-Za-z]+)\.schema\.json$")
"""The url of a kind's JSON Schema, which Smarter publishes, with the kind's name in it."""
GROUPS = {
    "core": {"Account", "AuthToken", "Budget", "CustomDomain", "Secret", "User"},
    "backoffice": {
        "ApiConnection",
        "ApiPlugin",
        "Database",
        "FileLibraryPlugin",
        "FileStore",
        "Guardrail",
        "ImageSearchPlugin",
        "LLMHost",
        "LLMHostCompute",
        "MCPClient",
        "Orchestrator",
        "Prompt",
        "Provider",
        "Proxy",
        "SkillPlugin",
        "SqlConnection",
        "SqlPlugin",
        "StaticPlugin",
        "Vectorsearch",
        "Vectorstore",
        "WebsearchPlugin",
    },
    "frontoffice": {"Catalog", "Interview", "LLMClient"},
}
"""
The kinds of each group of ``src/``: those of the apps in Smarter's group of the same name, ``smarter/apps/<group>/``.

Add a new kind here, and a folder for it in the hook.
"""
SAM_KINDS = GROUPS["core"] | GROUPS["backoffice"] | GROUPS["frontoffice"]
"""Every SAM kind, as ``SAMKinds`` in smarter-types defines them, except the deprecated Plugin and SmarterAuthToken."""


def bake(output: Path, **answers: str) -> Path:
    """
    Generate a repository from the template without prompting, and return its directory.

    Answers that aren't given take their defaults from ``cookiecutter.json``. The pre- and post-generation hooks run,
    as they do for a user.

    :param output: The directory to generate the repository in.
    :param answers: Answers to the template's questions, by question name, e.g. ``project_name="Northwind Help"``.
    :returns: The generated repository's directory, inside ``output``.
    :raises FailedHookException: when the pre-generation hook refuses an answer.
    """
    return Path(cookiecutter(str(TEMPLATE), no_input=True, output_dir=str(output), extra_context=answers))


def kind_folders(project: Path) -> dict[str, set[str]]:
    """
    Find the folders of ``src/`` that hold a kind's manifests, by the kind's name.

    A folder holds a kind's manifests when a hook of ``.pre-commit-config.yaml`` validates a manifest in it against
    that kind's schema, so this reads the hooks, and tries each leaf folder of ``src/`` against each hook's pattern.

    :param project: The generated repository.
    :returns: The folders, relative to the repository, by kind.
    """
    config = yaml.safe_load((project / ".pre-commit-config.yaml").read_text())
    hooks = [hook for repo in config["repos"] for hook in repo["hooks"] if hook["id"] == "check-jsonschema"]
    leaves = [
        path for path in (project / "src").rglob("*") if path.is_dir() and not any(map(Path.is_dir, path.iterdir()))
    ]
    found: dict[str, set[str]] = {}
    for hook in hooks:
        kind = SCHEMA_URL.search(hook["args"][-1]).group("kind")
        for leaf in leaves:
            folder = leaf.relative_to(project).as_posix()
            if re.search(hook["files"], f"{folder}/example.yaml"):
                found.setdefault(kind, set()).add(folder)
    return found


class TestDefaults(unittest.TestCase):
    """
    Test a repository generated with the default answers.

    The defaults are what ``cookiecutter --no-input`` and CI generate, so they must always produce a working
    repository.
    """

    @classmethod
    def setUpClass(cls):
        """
        Generate one repository, with the default answers, for every test in the class.

        Sets ``cls.tmp``, the temporary directory, and ``cls.project``, the generated repository.

        :raises FailedHookException: when the hooks refuse the default answers.
        """
        cls.tmp = tempfile.TemporaryDirectory()
        cls.project = bake(Path(cls.tmp.name))

    @classmethod
    def tearDownClass(cls):
        """Remove the generated repository and its temporary directory."""
        cls.tmp.cleanup()

    def test_names(self):
        """
        Test that the names derived from ``project_name`` reach the repository.

        :raises AssertionError: when the directory, the skill or the resource prefix differ from the defaults'.
        """
        self.assertEqual(self.project.name, "acme-support")
        self.assertTrue((self.project / "skills/acme-support-development/SKILL.md").is_file())
        self.assertIn("`acme_support_<what it is>`", (self.project / "CLAUDE.md").read_text())

    def test_says_which_release_generated_it(self):
        """
        Test that ``.smarter-cookiecutter`` names the template and its release, by which a tool knows the repository.

        :raises AssertionError: when the file isn't these two keys, or its version isn't that of ``cookiecutter.json``.
        """
        version = json.loads((TEMPLATE / "cookiecutter.json").read_text())["_version"]
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        origin = yaml.safe_load((self.project / ".smarter-cookiecutter").read_text())
        template = "https://github.com/smarter-sh/smarter-cookiecutter"
        self.assertEqual(origin, {"template": template, "version": version})

    def test_every_kind_has_a_folder(self):
        """
        Test that every SAM kind has a folder in ``src/``, which the checks validate against its schema.

        :raises AssertionError: when a kind has no folder, a hook names a kind that doesn't exist, or a leaf folder of
            ``src/`` is validated against no schema.
        """
        found = kind_folders(self.project)
        self.assertEqual(SAM_KINDS - set(found), set(), "kinds without a folder")
        self.assertEqual(set(found) - SAM_KINDS, set(), "hooks of kinds that SAMKinds doesn't have")
        validated = {folder for folders in found.values() for folder in folders}
        leaves = {
            path.relative_to(self.project).as_posix()
            for path in (self.project / "src").rglob("*")
            if path.is_dir() and not any(p.is_dir() for p in path.iterdir())
        }
        self.assertEqual(leaves - validated, set(), "folders of src/ that no hook validates")

    def test_one_kind_per_folder(self):
        """
        Test that no folder is validated against two kinds' schemas.

        :raises AssertionError: when a folder matches the patterns of two hooks.
        """
        owners: dict[str, str] = {}
        for kind, folders in kind_folders(self.project).items():
            for folder in folders:
                self.assertNotIn(folder, owners, f"{folder} is both {owners.get(folder)} and {kind}")
                owners[folder] = kind

    def test_groups(self):
        """
        Test that every kind has exactly one folder, in its own group.

        :raises AssertionError: when a kind is in the wrong group, or has a folder in several.
        """
        found = kind_folders(self.project)
        for group, kinds in GROUPS.items():
            for kind in sorted(kinds):
                with self.subTest(kind=kind):
                    self.assertEqual(len(found[kind]), 1, found[kind])
                    self.assertTrue(min(found[kind]).startswith(f"src/{group}/"), found[kind])

    def test_architecture_skill_lists_every_folder(self):
        """
        Test that the skill that App Builder reads puts each folder in the group that the repository has it in.

        :raises AssertionError: when a folder is missing from its group's line, or is on another's.
        """
        text = (self.project / "skills" / "smarter-app-architecture" / "SKILL.md").read_text()
        section = text.split("## Where a manifest goes")[1].split("A department that owns")[0]
        # each group is one item of the list: "- `src/<group>/`, what it is for: `<folder>/`, `<folder>/` ...".
        items = {re.match(r"`src/(\w+)/`", item).group(1): item for item in section.split("\n- ")[1:]}
        listed = {f"src/{group}/{path}" for group, item in items.items() for path in re.findall(r"`([a-z/-]+)/`", item)}
        listed -= {f"src/{group}/src/{group}" for group in items}
        folders = {folder for found in kind_folders(self.project).values() for folder in found}
        self.assertEqual(listed, folders)

    def test_a_departments_subfolder_is_checked(self):
        """
        Test that a manifest in a subfolder, e.g. a department's, is validated as its kind.

        :raises AssertionError: when the Secret hook's pattern misses it.
        """
        config = yaml.safe_load((self.project / ".pre-commit-config.yaml").read_text())
        hooks = [hook for repo in config["repos"] for hook in repo["hooks"] if hook["id"] == "check-jsonschema"]
        kinds = [
            SCHEMA_URL.search(hook["args"][-1]).group("kind")
            for hook in hooks
            if re.search(hook["files"], "src/core/secrets/hr/payroll.yaml")
        ]
        self.assertEqual(kinds, ["Secret"])

    def test_readmes_list_every_folder(self):
        """
        Test that each group's README lists each of its folders, by its path and its kind.

        :raises AssertionError: when a group's README misses a folder of the group.
        """
        for kind, folders in kind_folders(self.project).items():
            for folder in folders:
                parts = folder.split("/")
                group = self.project / "src" / parts[1]
                text = (group / "README.md").read_text()
                in_group = "/".join(parts[2:])
                self.assertIn(f"`{in_group}/`", text, folder)
                self.assertIn(f"| {kind} ", text, folder)

    def test_no_manifests(self):
        """
        Test that the template generates no manifest: it sets up the structure, and the user writes the manifests.

        :raises AssertionError: when a generated file declares a Smarter ``apiVersion``.
        """
        for path in self.project.rglob("*"):
            if path.is_file() and path.suffix in (".yaml", ".yml", ".tpl"):
                self.assertNotRegex(path.read_text(), r"(?m)^apiVersion:\s*smarter\.sh/", path)

    def test_folders_kept_by_git(self):
        """
        Test that every empty folder holds a ``.gitkeep``, so that git keeps it.

        :raises AssertionError: when a folder is empty.
        """
        for path in self.project.rglob("*"):
            if path.is_dir() and ".git" not in path.parts and not path.is_symlink():
                self.assertTrue(any(path.iterdir()), f"{path.relative_to(self.project)} is empty")

    def test_root_files(self):
        """
        Test that the repository has its root files, and Smarter's files say what they must.

        ``owners.yaml`` and ``scripts/scripts.yaml`` start empty, as Smarter accepts them, and ``.smarterignore`` keeps
        a platform to ``src/``.

        :raises AssertionError: when a root file is missing, or one of Smarter's files is wrong.
        """
        for name in (
            ".gitignore",
            ".pre-commit-config.yaml",
            ".smarterignore",
            ".yamllint.yaml",
            "CLAUDE.md",
            "Makefile",
            "README.md",
            "owners.yaml",
            "pyproject.toml",
            "requirements.txt",
            "docs/Design.md",
            "scripts/scripts.yaml",
            ".github/CODEOWNERS",
            ".github/workflows/checks.yml",
            ".github/workflows/test.yml",
        ):
            self.assertTrue((self.project / name).is_file(), name)
        self.assertEqual(yaml.safe_load((self.project / "owners.yaml").read_text()), {"owners": []})
        self.assertEqual(yaml.safe_load((self.project / "scripts/scripts.yaml").read_text()), {"scripts": []})
        ignored = (self.project / ".smarterignore").read_text().split()
        for folder in ("/scripts/", "/data/", "/media/", "/docs/", "/skills/", "/tests/"):
            self.assertIn(folder, ignored)
        self.assertNotIn("/src/", ignored)

    def test_pyproject(self):
        """
        Test that ``pyproject.toml`` describes the generated project, and lists the packages that requirements.txt does.

        :raises AssertionError: when it names another project, or its dependencies and requirements.txt differ.
        """
        project = tomllib.loads((self.project / "pyproject.toml").read_text())["project"]
        self.assertEqual(project["name"], "acme-support")
        self.assertEqual(project["description"], "AI applications that answer questions from our own data.")
        self.assertEqual(project["authors"], [{"name": "Acme Corp"}])
        self.assertIn("your-github-account/acme-support", project["urls"]["Repository"])
        requirements = [
            line.strip()
            for line in (self.project / "requirements.txt").read_text().splitlines()
            if line.strip() and not line.startswith("#")
        ]
        self.assertEqual(sorted(project["dependencies"]), sorted(requirements))

    def test_yaml_parses(self):
        """
        Test that every generated YAML file is valid YAML once rendered.

        :raises yaml.YAMLError: when a generated YAML file doesn't parse.
        """
        for path in self.project.rglob("*"):
            if path.is_file() and path.suffix in (".yaml", ".yml"):
                yaml.safe_load(path.read_text())

    def test_python_parses(self):
        """
        Test that every generated Python file is valid Python.

        :raises SyntaxError: when a generated Python file doesn't parse.
        """
        for path in self.project.rglob("*.py"):
            ast.parse(path.read_text(), filename=str(path))

    def test_nothing_unrendered(self):
        """
        Test that no Jinja tag is left in a generated file.

        :raises AssertionError: when a generated file holds a Jinja marker.
        """
        for path in self.project.rglob("*"):
            if path.is_file():
                text = path.read_text(errors="ignore")
                for marker in UNRENDERED:
                    self.assertNotIn(marker, text, f"{path.relative_to(self.project)} has {marker}")

    def test_no_caches(self):
        """
        Test that no editor's or test run's cache reaches the generated repository.

        :raises AssertionError: when a ``.mypy_cache``, ``__pycache__`` or ``.pytest_cache`` folder is generated.
        """
        for name in (".mypy_cache", "__pycache__", ".pytest_cache"):
            self.assertEqual(list(self.project.rglob(name)), [], name)

    def test_skills_link(self):
        """
        Test that ``.claude/skills`` links to ``skills/``, where Claude Code and other agents find the skills.

        :raises AssertionError: when the link is missing or points elsewhere.
        """
        link = self.project / ".claude" / "skills"
        self.assertTrue(link.is_symlink())
        self.assertEqual(str(link.readlink()), "../skills")

    def test_permissions(self):
        """
        Test that the agent's permissions are installed, that git ignores them, and that an agent can't change them.

        :raises AssertionError: when the file is missing, isn't ignored, or misses a rule that protects the person.
        """
        claude = self.project / ".claude"
        self.assertFalse((claude / "permissions.json").exists())
        rules = json.loads((claude / "settings.local.json").read_text())["permissions"]
        self.assertEqual(set(rules), {"allow", "ask", "deny"})
        for rule in ("Edit(.claude/**)", "Read(**/*.private.yaml)", "Bash(sudo *)", "Bash(rm -rf *)"):
            self.assertIn(rule, rules["deny"])
        for rule in ("Bash(git commit*)", "Bash(git push*)", "Edit(CLAUDE.md)", "Edit(skills/**)"):
            self.assertIn(rule, rules["ask"])
        self.assertNotIn("Bash", rules["allow"])
        self.assertIn(".claude/settings.local.json", (self.project / ".gitignore").read_text().splitlines())

    def test_permissions_of_the_person_are_kept(self):
        """
        Test that generating a project again keeps the rules that the person changed.

        :raises AssertionError: when they are replaced.
        """
        with tempfile.TemporaryDirectory() as tmp:
            settings = bake(Path(tmp)) / ".claude" / "settings.local.json"
            settings.write_text("{}")
            cookiecutter(str(TEMPLATE), no_input=True, output_dir=tmp, overwrite_if_exists=True)
            self.assertEqual(settings.read_text(), "{}")
            self.assertFalse((settings.parent / "permissions.json").exists())

    def test_skills(self):
        """
        Test that each skill is valid, and that ``CLAUDE.md`` and the skills' README tell an agent about it.

        :raises AssertionError: when a skill's name isn't its folder's, its description is missing or longer than the
            specification allows, or a file that lists the skills misses it.
        """
        guides = [(self.project / name).read_text() for name in ("CLAUDE.md", "skills/README.md")]
        skills = sorted((self.project / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 9)
        for skill in skills:
            name = skill.parent.name
            with self.subTest(skill=name):
                _, frontmatter, body = skill.read_text().split("---\n", 2)
                about = yaml.safe_load(frontmatter)
                self.assertEqual(about["name"], name)
                self.assertTrue(0 < len(about["description"]) <= 1024)
                self.assertTrue(body.strip())
                for guide in guides:
                    self.assertIn(f"`{name}`", guide)

    def test_catalogue_of_kinds(self):
        """
        Test that the catalogue, ``smarter-app-kinds``, has every kind once in its tree, and no other.

        :raises AssertionError: when a kind is missing from the tree, is in it twice, or isn't one of Smarter's.
        """
        text = (self.project / "skills" / "smarter-app-kinds" / "SKILL.md").read_text()
        tree = text.split("```text\n")[1].split("```")[0]
        # a kind's line in the tree: a branch, the kind's name, then dots up to its description.
        listed = re.findall(r"── (\w+) \.+ \S", tree)
        self.assertEqual(sorted(listed), sorted(SAM_KINDS))

    def test_shared_skills_are_not_rendered(self):
        """
        Test that the ``smarter-app-*`` skills are generated exactly as the template has them.

        :raises AssertionError: when rendering changes one, because Smarter's App Builder reads the template's text.
        """
        sources = sorted((TEMPLATE / "{{cookiecutter.repository_name}}" / "skills").glob("smarter-app-*/SKILL.md"))
        self.assertEqual(len(sources), 8)
        for source in sources:
            generated = self.project / "skills" / source.parent.name / "SKILL.md"
            self.assertEqual(generated.read_text(), source.read_text(), source.parent.name)


class TestOtherAnswers(unittest.TestCase):
    """Test a repository generated with other answers than the defaults."""

    @classmethod
    def setUpClass(cls):
        """
        Generate one repository with other answers for every test in the class.

        Sets ``cls.tmp``, the temporary directory, and ``cls.project``, the generated repository.
        """
        cls.tmp = tempfile.TemporaryDirectory()
        cls.project = bake(
            Path(cls.tmp.name),
            project_name="Northwind Help",
            organization_name="Northwind Traders",
            annotation_domain="northwind.example",
        )

    @classmethod
    def tearDownClass(cls):
        """Remove the generated repository and its temporary directory."""
        cls.tmp.cleanup()

    def test_names(self):
        """
        Test that the answers reach the files.

        :raises AssertionError: when the directory, the prefix or the annotation domain differ from the answers.
        """
        self.assertEqual(self.project.name, "northwind-help")
        self.assertIn("northwind_help_<what it is>", (self.project / "CLAUDE.md").read_text())
        self.assertIn("northwind.example/", (self.project / "README.md").read_text())


class TestAnswersChecked(unittest.TestCase):
    """Test that the pre-generation hook refuses answers that break the conventions the repository documents."""

    def assertRefused(self, **answers):
        """
        Assert that the pre-generation hook refuses the answers, and that nothing is generated.

        :param answers: Answers to the template's questions, by question name; the others take their defaults.
        :raises AssertionError: when generation succeeds, or leaves files behind.
        """
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FailedHookException):
                bake(Path(tmp), **answers)
            self.assertEqual(list(Path(tmp).iterdir()), [], "nothing is generated")

    def test_quotes_in_free_text(self):
        """
        Test that quotes and backslashes in the free-text answers still make a valid ``pyproject.toml``.

        :raises AssertionError: when ``pyproject.toml`` doesn't parse, or loses the answers.
        """
        description = 'Answers "what\'s my balance?" for C:\\ users'
        with tempfile.TemporaryDirectory() as tmp:
            project = bake(Path(tmp), project_description=description, organization_name='Acme "Corp"')
            parsed = tomllib.loads((project / "pyproject.toml").read_text())["project"]
        self.assertEqual(parsed["description"], description)
        self.assertEqual(parsed["authors"], [{"name": 'Acme "Corp"'}])

    def test_bad_names(self):
        """
        Test that a slug and a prefix that Smarter's names don't allow are refused.

        :raises AssertionError: when one of them is accepted.
        """
        self.assertRefused(project_slug="Not A Slug")
        self.assertRefused(resource_prefix="Acme-Support")
        self.assertRefused(resource_prefix="a" * 31)

    def test_bad_domain_and_owner(self):
        """
        Test that an annotation domain without a dot, and a GitHub owner with spaces, are refused.

        :raises AssertionError: when either is accepted.
        """
        self.assertRefused(annotation_domain="acme")
        self.assertRefused(github_owner="not an owner")


if __name__ == "__main__":
    unittest.main()
